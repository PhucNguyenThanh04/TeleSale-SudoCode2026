from contextvars import ContextVar
from contextlib import aclosing
import asyncio
import re

from app.agent.guardrails.checks import check_answer, mask_pii


active_stream = ContextVar('guarded_chat_stream', default=None)
active_turn_progress = ContextVar('turn_progress', default=None)
_INTERNAL = re.compile(r'<\/?(?:think|analysis|tool_call)|"(?:tool_calls|function_call)"', re.I)
_OPENING_BOUNDARY = re.compile(r'[.!?,](?=\s)\s*|\n+')
_OPENING_CLAIM = re.compile(
    r'(?i)\d|@|\b(?:giá|tiền|đồng|triệu|nghìn|còn hàng|hết hàng|tồn|kho|khuyến mãi|ưu đãi|giảm|miễn phí|tặng|quà|'
    r'ship|giao|vận chuyển|bảo hành|đổi|trả|hoàn|chính sách|đơn|mã|size|màu|sku|chuyển khoản|cod|'
    r'đã tạo|đã lên|đã đặt|đã gửi|đã cập nhật|xác nhận|cam kết|chắc chắn|chính hãng|đúng|có|không|được|chưa)\b')
_OPENING_PREAMBLE = re.compile(r'(?i)\b(?:chờ em|đợi em|để em|em đang|em sẽ|em kiểm tra|em tra)\b')
_OPENING_UNITS = 1
_OPENING_ADDRESS = re.compile(r'(?i)\s*(?:dạ|vâng)\b[^.!?,\n]{0,30}?(?:[.!?,](?=\s)\s*|\n+)')


def _address_opening(text: str) -> str:
    match = _OPENING_ADDRESS.match(text)
    if match is None or len(match.group().split()) > 5:
        return ''
    head = match.group()
    return '' if _OPENING_CLAIM.search(head) or _OPENING_PREAMBLE.search(head) else head


def internal_output(text):
    return text.lstrip().startswith(('{', '[', '<')) or bool(_INTERNAL.search(text))


def _chunk_text(chunk) -> str:
    if getattr(chunk, 'tool_calls', None) or getattr(chunk, 'tool_call_chunks', None):
        return ''
    content = getattr(chunk, 'content', None)
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        return ''.join(block.get('text', '') for block in content
                       if isinstance(block, dict) and block.get('type') == 'text')
    return ''



class GuardedStream:
    def __init__(self, publish=None, *, progressive: bool = False):
        self.publish = publish or self._enqueue
        self.progressive = progressive
        self.published = ''
        self.state = None
        self._queue = asyncio.Queue()
        self._pending = None
        self._disconnected = False
        self._sequence = 0
        self._finalized = False
        self._buffer = ''
        self._message_id = None
        self._held = False
        self._units = 0
        self.prefix_only = True

    async def _enqueue(self, text):
        if self._disconnected:
            return False
        self._sequence += 1
        accepted = asyncio.get_running_loop().create_future()
        self._pending = accepted
        self._queue.put_nowait(({'event': 'delta', 'seq': self._sequence, 'text': text}, accepted))
        return await accepted

    def terminal(self, event):
        if not self._disconnected:
            self._queue.put_nowait((event, None))

    def disconnect(self):
        self._disconnected = True
        if self._pending is not None and not self._pending.done():
            self._pending.set_result(False)

    async def events(self):
        while True:
            event, accepted = await self._queue.get()
            if accepted is not None and not accepted.done():
                accepted.set_result(True)
            yield event
            if event['event'] != 'delta':
                return

    def _opening_allowed(self, candidate: str, state) -> bool:
        cumulative = self.published + candidate
        if (_address_opening(candidate) != candidate or internal_output(cumulative) or mask_pii(cumulative) != cumulative
                or _OPENING_CLAIM.search(cumulative) or _OPENING_PREAMBLE.search(cumulative)
                or state.get('tool_failed')):
            return False
        from app.mcp_servers.mcp_shared.commerce_evidence import build_commerce_evidence
        _, reason = check_answer(cumulative.strip(), build_commerce_evidence(state), state.get('safe_text', ''))
        return reason is None

    async def feed(self, chunk, state):
        self.state = state
        if not self.progressive or self._disconnected or self._finalized:
            return
        msg_id = getattr(chunk, 'id', None)
        if msg_id is not None and msg_id != self._message_id:
            self._buffer = ''
            self._message_id = msg_id
            if not self.published:
                self._held = False
        if self._held:
            return
        if getattr(chunk, 'tool_calls', None) or getattr(chunk, 'tool_call_chunks', None):
            self._buffer = ''
            return
        self._buffer += _chunk_text(chunk)
        while self._units < _OPENING_UNITS:
            match = _OPENING_BOUNDARY.search(self._buffer)
            if match is None:
                return
            candidate = self._buffer[:match.end()]
            if not self._opening_allowed(candidate, state):
                self._held = True
                return
            await self._append(candidate)
            self._units += 1
            self._buffer = self._buffer[match.end():]
        self._held = True

    async def _append(self, text):
        if text and await self.publish(text):
            self.published += text

    async def finish(self, verified, state):
        verified = mask_pii(verified.strip())
        if (not verified or internal_output(verified)
                or state.get('verified_answer') != verified):
            state['reply_error'] = 'agent_reply_unavailable'
            return self.published
        if self._finalized:
            return self.published
        self._finalized = True
        self.prefix_only = False
        if not self.published:
            await self._append(verified)
            return self.published
        tail = verified
        opening = ' '.join(self.published.split()).casefold()
        if ' '.join(verified.split()).casefold().startswith(opening):
            words = list(re.finditer(r'\S+', verified))
            tail = verified[words[len(self.published.split()) - 1].end():]
        else:
            tail = verified[len(_address_opening(verified)):]
        tail = tail.lstrip()
        if tail and self.published.rstrip().endswith(',') and re.match(r'(?:Em|Mình|Dạ|Vâng)\b', tail):
            tail = tail[0].lower() + tail[1:]
        if tail:
            await self._append(('' if self.published[-1].isspace() else ' ') + tail)
        return self.published


async def invoke_agent(agent, inputs, *, config, state):
    stream = active_stream.get()
    result = None
    async with aclosing(agent.astream(inputs, config=config, stream_mode=['messages', 'values'])) as events:
        async for mode, value in events:
            if mode == 'messages' and stream is not None:
                await stream.feed(value[0], state)
            elif mode == 'values':
                result = value
    if result is None:
        raise RuntimeError('agent_stream_incomplete')
    return result

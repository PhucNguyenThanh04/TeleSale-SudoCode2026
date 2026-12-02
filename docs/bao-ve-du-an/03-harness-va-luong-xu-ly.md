# 03 — Harness và luồng xử lý

## Một lượt từ đầu đến cuối

```mermaid
sequenceDiagram
    participant UI as Trình duyệt
    participant BE as Backend
    participant RT as Runtime
    participant AG as Agent / LLM
    participant MCP as MCP tools
    participant MEM as Memory / worker
    UI->>BE: start / tin nhắn có client_msg_id
    BE->>RT: Định danh kênh, session, ngày nghiệp vụ
    RT->>RT: Khóa phiên, đối chiếu retry, CRM
    RT->>MEM: Đọc lượt, profile, episodes
    RT->>AG: Context đã lọc + lời khách
    AG->>MCP: Đề xuất tool qua gateway được kiểm soát
    MCP-->>AG: Bằng chứng hoặc lỗi
    AG-->>RT: Bản nháp
    RT->>RT: Verify / phục hồi có giới hạn
    RT-->>BE: Nội dung đã duyệt
    BE-->>UI: Hiển thị / phát
    RT->>MEM: Lưu lượt và bằng chứng
    MEM->>MEM: Worker trích xuất, kiểm tra, cập nhật
```

Đây là sơ đồ khái niệm: riêng voice còn có xác nhận playback để lưu đúng phần đã nghe. Nguồn: [runtime](../../ai-services/app/agent/harness/runtime.py), [graph](../../ai-services/app/agent/graph.py), [agent nodes](../../ai-services/app/agent/harness/agent_nodes.py).

## Bốn node graph

| Node | Cần giải thích |
|---|---|
| `accept` | Chuẩn bị lượt, che dữ liệu nhạy cảm và ngữ cảnh đầu vào |
| `retrieve_context` | Nạp thông tin có nguồn của khách; memory không cấp quyền mua mới |
| `run_agent` | Model chọn tool, quan sát kết quả, soạn câu trả lời trong giới hạn |
| `verify` | Kiểm bằng chứng thương mại, nguồn chính sách, biên nhận và nội dung câu trả lời |

Graph hiện tại là `START → accept → retrieve_context → run_agent → verify → END`. Runtime bao ngoài thực hiện định danh, khóa phiên, replay, delivery và persistence. Khi trình bày, phân biệt graph với toàn bộ vòng đời runtime.

## Tool call được kiểm như thế nào?

Agent chỉ thấy công cụ nghiệp vụ do `BusinessTools` cung cấp. Harness bổ sung định danh tin cậy, ngày và khóa thao tác; kiểm schema, quyền sở hữu, ngân sách tool và bằng chứng. Với ghi, có bước xem xét quyền thực hiện theo lượt hiện tại; Order MCP kiểm tiếp tại nơi giao dịch.

Ví dụ khách nói “để tôi hỏi người nhà”: thông tin này là trở ngại cần nhớ, không phải đồng ý mua. Ví dụ “đồng ý mua đôi size 39 vừa báo”: cần gắn với đúng SKU, số lượng, quote, tồn kho và khách đang được xác minh.

Mặc định Compose đặt `AGENT_MAX_TOOL_CALLS=8`, `LLM_MAX_TOKENS=1024`. Đây là giới hạn cấu hình, không phải số lần tool/model bắt buộc mỗi lượt. Các lần review và sửa câu có thể thêm lần gọi model ngoài vòng tạo câu chính.

## Verify, fallback và latency

Giá/KM cần quote hiện tại; kết quả tạo đơn cần receipt; thông số cần nguồn của đúng sản phẩm. Verify có khả năng yêu cầu phục hồi trong giới hạn. Runtime factory bật một lần repair và safe fallback khi bị từ chối. Mã hiện tại có nhánh fallback trong `agent_nodes.py`; không tuyên bố mọi câu trả lời đều sinh tự do từ model hoặc toàn bộ fallback đã được xóa.

Vì chỉ phát nội dung đã kiểm, thời điểm người dùng thấy câu đầu phải chờ sinh và kiểm câu. “Có streaming” chỉ nói về giao thức truyền; không tự chứng minh token đầu đến sớm. Điều này giúp giải thích TTFT gần Total trong báo cáo.

## Retry và lỗi ghi không chắc chắn

- Cùng `client_msg_id` và nội dung/định danh hợp lệ có thể phát lại lượt đã lưu.
- Retry mâu thuẫn không được coi là lượt cũ hợp lệ.
- Idempotency giảm nguy cơ tạo trùng do gửi lại cùng thao tác; không có nghĩa mọi yêu cầu giống câu chữ đều bị cấm.
- Nếu giao dịch đã ghi nhưng câu trả lời chưa lưu, cần phục hồi dựa trên operation ledger/đơn thuộc khách. Không phát lại thao tác ghi một cách mù quáng.
- Khóa session trong tiến trình hỗ trợ thứ tự lượt; chưa chứng minh khóa phân tán giữa nhiều replica.

## API cần biết khi bị hỏi

| Ranh giới | Endpoint |
|---|---|
| Người dùng → backend | `/api/auth/login`, `/api/auth/me`, `/api/auth/logout` |
| Chat WebSocket | `/api/chat/stream` |
| Voice WebSocket | `/api/calls/stream` |
| Chuẩn bị session nội bộ | `POST /v1/chat/sessions/prepare` |
| Lượt nội bộ | `POST /v1/chat/turns`, `/v1/chat/turns/stream` |
| Memory/playback nội bộ | `POST /v1/chat/turns/memory`, `/v1/chat/turns/playback` |
| Timeline | `POST /api/chat/timeline`, nội bộ `/v1/chat/sessions/timeline` |

Stream AI trả NDJSON; backend chuyển thành sự kiện WebSocket. Endpoint AI cần `X-AI-Internal-Token`; UI dùng đăng nhập của backend. Nguồn: [API AI](../../ai-services/app/api/chat.py), [API chat backend](../../backend/app/api/text.py), [schema AI](../../ai-services/app/schemas/agent.py). Không dùng schema backend cũ để suy payload của endpoint AI.

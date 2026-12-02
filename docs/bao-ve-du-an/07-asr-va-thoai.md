# 07 — ASR và thoại

## Phân biệt hai đường xử lý

| | Đánh giá file offline | Phục vụ thoại trong Compose |
|---|---|---|
| Mã chính | `speech/asr.py`, `speech/evaluate.py` | `speech/serving/models.py`, `listen.py` |
| ASR | faster-whisper; preset Whisper/PhoWhisper | sherpa-onnx, Gipformer `g-group-ai-lab/gipformer1.5-68M-rnnt` |
| Model số liệu lịch sử | Có đo whisper-turbo B0/B1/B2 | Không gán số WER whisper-turbo cho Gipformer |
| VAD | Silero qua pipeline offline | Silero ONNX |
| TTS | Công cụ sinh dataset riêng | VieNeu sidecar |
| Thiết bị | Theo run: CPU/GPU | Compose mặc định provider CPU |

Nguồn: [ASR offline](../../speech/asr.py), [models serving](../../speech/serving/models.py), [VieNeu](../../speech/serving/vieneu_sidecar.py), [Compose](../../docker-compose.yml).

## Luồng thoại

Micro trình duyệt → WebSocket/audio → VAD phân đoạn lời nói → ASR tạo transcript → harness text dùng chung → câu trả lời đã duyệt → TTS → trình duyệt phát audio. Backend xử lý sự kiện ngắt lời và báo phần đã phát; trí nhớ không nên ghi toàn bộ đoạn mà khách chưa nghe.

Nguồn: [voice call](../../backend/app/services/voice_call.py), [voice turn](../../backend/app/services/voice_turn.py), [player](../../frontend/audio.js), [playback API](../../ai-services/app/api/chat.py).

Các nguy cơ cần hiểu: VAD cắt câu quá sớm; nghe sai số/SKU/size; người dùng ngắt khi đang ghi giao dịch; TTS chậm trên CPU; hai tầng transcript và response có thể làm tăng lỗi. Một file audio xử lý nhanh hơn thời lượng của nó chưa đủ chứng minh TTFA tốt cho hội thoại.

## B0/B1/B2 là gì?

- B0: VAD + nhận dạng + cleanup.
- B1: thêm lexicon và chuẩn hóa TN/ITN, dùng cùng raw decode B0.
- B2: thêm hotwords bên cạnh chuẩn hóa.

TN chuyển văn bản về dạng đọc, ITN chuyển dạng nói về biểu diễn chuẩn như chữ số; cách đo phải đồng nhất quy tắc normalization với BTC. WER giảm mạnh từ B0 sang B1 có thể đến từ thống nhất cách viết, không phải model “nghe tốt hơn”. Hotwords hỗ trợ từ miền nghiệp vụ nhưng cũng có thể làm lệch từ khác.

## Chỉ số

`WER = (S + D + I) / N`: thay thế, xóa, chèn trên số từ chuẩn. CER dùng ký tự. Entity accuracy đánh giá các thực thể như số tiền/SKU/địa chỉ theo bộ trích và nhãn; không suy ra từ WER. Diarization đánh giá phân người nói, khác nhận dạng từ. TTFA đo từ lúc khách dừng nói đến audio đầu tiên, gồm phần cần thiết của VAD/ASR/harness/TTS/transport.

## Số liệu được phép dùng

| Nguồn | Bộ đo | Kết quả B2 | Cách ghi chú |
|---|---|---|---|
| [HTML benchmark 10/11](../../speech/asr-benchmark-report.html) | Proxy BTC D01–D04, 4 file TTS edge | WER 7,2%; CER 3,6%; entity 93,1% | Audio proxy, chưa phải audio chấm chính thức |
| Cùng HTML, bảng Team22 | 22 file, 1.175 giây | WER 14,3%; CER 10,2%; entity 71,9% | Bộ tổng hợp; lexicon từng chỉnh trên bộ này |
| [Slide lịch sử 28/11](../btc-m1-slides.md) | 120 file VieNeu, ghi 134 phút | WER 8,4%; CER 5,2%; entity 78,1%; diarization 83,5% | Số được báo cáo; checkout không kèm score/raw audio để xác minh lại |

Slide còn ghi WER BTC 4 hội thoại 10,7% và diarization 97,1%. Đây khác bộ proxy 7,2% trong HTML; không trộn hai bộ thành cùng kết quả. `dataset/dataset_ASR/` hiện chỉ có file dẫn tải; không coi thư mục tồn tại là đã có audio.

## Cách trả lời khi hỏi M2

“Repo đã có đường thoại với VAD, ASR, TTS và xử lý ngắt lời. Các số liệu WER được báo cáo theo pipeline offline riêng. Nhóm chưa có bằng chứng trong checkout này để xác nhận TTFA p95 ≤2,5 giây và đồng thời ít nhất hai phiên của toàn hệ thống, nên không kết luận đã đạt toàn bộ M2.”

## Runbook ASR offline

Lấy bộ audio theo hướng dẫn tải trong [README gốc](../../README.md), đặt đúng cấu trúc `audio/` và `ground_truth.json`. Ví dụ dưới dùng đường dẫn được README công bố; phải kiểm dữ liệu thực sau giải nén. Chạy từ repo root với môi trường riêng:

```bash
python3.12 -m venv .venv-asr
source .venv-asr/bin/activate
python -m pip install -r config/requirements/asr.txt
python -m speech --data-dir ./BTC-Data-Vong1-TEAMS transcribe --model whisper-turbo --audio ./dataset/dataset_ASR/goi-audio/team-new-vieneu/audio --out ./results-submission/asr-defense
python -m speech --data-dir ./BTC-Data-Vong1-TEAMS eval --dataset ./dataset/dataset_ASR/goi-audio/team-new-vieneu --runs ./results-submission/asr-defense
```

`transcribe` có thể tải model và thực hiện inference tốn tài nguyên; chưa chạy trong lần biên soạn. Cấu hình ví dụ không đủ tái tạo số cũ nếu khác thiết bị, normalization, hotwords, profile hoặc dữ liệu. Muốn kiểm B0/B1/B2 phải dùng lệnh `baseline` và lưu đầy đủ manifest theo CLI.

Để transcript ASR đi vào harness, repo có `prepare-replay`, `export-replay`, `verify-replay`: cắt lời khách theo annotation, nhận dạng một lần thành bundle cố định rồi kiểm hash/thứ tự. Cần mapping customer/session/ngày, không gửi cả lời nhân viên lẫn khách như một câu của khách. Xem [speech/replay.py](../../speech/replay.py) và [mapping mẫu](../../speech/examples/replay_sessions.example.json).

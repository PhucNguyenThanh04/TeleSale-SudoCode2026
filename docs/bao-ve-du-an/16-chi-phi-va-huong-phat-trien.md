# 16 — Chi phí và hướng phát triển

## Chi phí: trình bày phương pháp, không bịa đơn giá

Theo [giải đáp mentor](../../BTC-Data-Vong1-TEAMS/GIAI-DAP-MENTOR.md), cần ước tính chi phí/cuộc gọi. Repo hiện chưa có đủ ledger usage và hóa đơn để đưa một số tiền thực tế được xác minh. Giá nhà cung cấp thay đổi; trước khi nộp bảng tiền, dùng bảng giá/hóa đơn chính thức tại ngày tính, ghi đơn vị tiền và thuế nếu có.

```text
C_model = Σ_j (input_tokens_j × input_price_j
             + output_tokens_j × output_price_j) / 1.000.000

C_call = C_model_trong_luot
       + C_review_va_repair
       + C_memory_worker
       + C_embedding_va_knowledge_phan_bo
       + C_ASR_TTS
       + C_ha_tang_phan_bo
```

Chỉ số j là mọi lần gọi model có tính phí, không chỉ câu cuối. Nếu endpoint tính theo request hoặc gói thuê bao thì dùng cách tính thực tế, không ép vào công thức token. Không cộng đôi usage đã bao gồm review trong tổng token.

## Bảng điền trước bảo vệ

| Mục | Dữ liệu cần thu | Nguồn cần có |
|---|---|---|
| Generation/review | Input/output tokens, số lần gọi, model | Usage log đã che thông tin |
| Memory nền | Số job, retry và token | Worker logs/usage |
| Embedding | Số câu/chunk/token theo cách nhà cung cấp tính | Usage Cloudflare |
| ASR/TTS local | Thời gian máy, điện/chi phí thuê máy nếu có | Cấu hình máy và thời gian đo |
| Server/DB/index | Chi phí kỳ, số cuộc xử lý | Hóa đơn + volume thực tế |
| Mẫu số | Calls và successful calls riêng | Run report hoặc log phục vụ |

`Chi phí/cuộc thành công = tổng chi phí / số cuộc được định nghĩa thành công`. Đừng dùng TSR theo **kịch bản đa phiên** làm mẫu số **cuộc gọi** nếu chưa quy đổi rõ. Báo trung bình và phân bố khi đủ dữ liệu; một cuộc demo không đại diện toàn hệ thống.

## Giá trị kinh doanh cần kiểm sau này

Giả thuyết: giảm hỏi lặp giúp trải nghiệm tốt hơn; brief giảm thời gian nhân viên tiếp nhận; receipt và grounding giảm lỗi giao dịch. Muốn xác nhận, cần pilot có quyền sử dụng dữ liệu, định nghĩa conversion/complaint/handling time rõ và nhóm đối chứng phù hợp. Điểm TSR trên kịch bản không phải tỷ lệ chuyển đổi thương mại thực tế.

## Ưu tiên đề xuất sau cuộc thi

Các mục này là đề xuất trong tài liệu bảo vệ, chưa triển khai trong lần tổng hợp.

| Ưu tiên | Việc | Tiêu chí kiểm chứng |
|---|---|---|
| 1 | Khôi phục/bổ sung artifact và manifest của các run hội thoại | Replay scorer ra đúng bảng với cùng dữ liệu/release |
| 2 | Giảm TTFT có đo theo từng bước | p95 ≤3 giây trên đủ lượt; TSR/HR không hồi quy |
| 3 | Sửa lỗi quote theo địa điểm, action đổi size, thiếu receipt | Ca lỗi cũ và biến thể mới đều đạt, không overfit câu chữ |
| 4 | RAG multi-hop và unanswerable | Full recall/abstain cải thiện, false-abstain không xấu quá mức |
| 5 | Kiểm chất lượng memory trên dữ liệu độc lập | Đúng scope/phủ định/TTL; không rò giữa khách |
| 6 | Đo M2 từ micro tới audio đầu | TTFA và ≥2 phiên đồng thời, đúng playback khi ngắt |
| 7 | Cứng hóa vận hành | Secrets riêng, session coordination nhiều worker, quan sát lỗi và phục hồi |

## Đánh đổi cần giữ

- Cache giúp nhanh nhưng phải gắn ngày, khách, giỏ, địa điểm và release phù hợp.
- Chạy song song đọc độc lập có thể giảm latency; không song song hóa mù thao tác ghi phụ thuộc nhau.
- Model nhỏ hơn có thể rẻ/nhanh, nhưng cần đo lại tool selection, review và chất lượng câu.
- Tăng context có thể giữ thông tin nhưng tăng token và độ trễ; giảm context có thể mất nguồn cấp quyền ghi.
- Thêm nội dung tri thức có thể tăng recall và nhiễu; cần regression theo release.

Không đưa thời hạn hay phân công giả định thành cam kết của đội. Điền người phụ trách và thời gian sau khi đội thống nhất.

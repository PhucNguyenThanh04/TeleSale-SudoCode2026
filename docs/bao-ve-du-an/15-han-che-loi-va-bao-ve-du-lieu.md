# 15 — Hạn chế, lỗi và bảo vệ dữ liệu

## Các hạn chế cần chủ động nêu

| Vấn đề | Bằng chứng | Ý nghĩa khi bảo vệ |
|---|---|---|
| TTFT chưa đạt | K1 p95 5.046 ms, mục tiêu 3.000 ms | Không tuyên bố đạt toàn bộ M1 |
| Hiệu quả bộ nhớ chưa tuyệt đối | CCR K1 63,5% theo báo cáo | Vẫn bỏ sót ngữ cảnh ở một số ca |
| K1 có hồi quy | TEAM-35 mất điểm; CCR giảm | Vòng tri thức cần regression, không chỉ publish |
| RAG thiếu nguồn đa bước | Full recall@5 50% | Cần xử lý nhiều điều kiện và nguồn bổ sung |
| Câu không trả lời được | Abstain 12,5% | Cần tránh khẳng định khi dữ liệu thiếu |
| Có code voice, thiếu đo M2 | Chưa có TTFA/concurrency chứng minh | Tách năng lực triển khai và nghiệm thu |
| Bộ test dùng phát triển | README dataset tự ghi giới hạn | Không gọi bộ cuối là độc lập |
| Artifact hội thoại thiếu | Report trỏ checkout khác | Không thể replay điểm hội thoại chỉ từ bản này |

## Mười lỗi tiêu biểu từ báo cáo lịch sử

Nguồn: [báo cáo đánh giá](../bao-cao-danh-gia.md). Đây là lỗi được báo cáo, không phải lỗi mới vừa tái hiện, cũng không phải danh sách đã sửa xong.

| Ca | Lỗi được ghi nhận | Bài học |
|---|---|---|
| TEAM-02 | Thiếu thao tác đổi size vì dừng ở xác minh | Tránh chặn thừa nhưng vẫn đủ quyền |
| TEAM-07 | Bỏ sót thời hạn/phí trong câu hỏi chính sách | Giữ đủ các ý khi retrieval và trả lời |
| TEAM-13 | Thiếu bộ lọc giá mà scorer kỳ vọng | Phân biệt giá niêm yết, ngân sách và hợp đồng tool hiện tại |
| TEAM-20 | `exchange_product` thay vì `exchange_size` | Đúng action quan trọng như đúng SKU |
| TEAM-22 | Dừng ở preview hoặc kết luận quá hạn | Dùng đúng ngày nhận/điều kiện; phân biệt intake và approval |
| TEAM-25 | K0 nói chốt nhưng thiếu `order.create`; K1 đạt | Cần receipt thay vì chỉ lời hứa |
| TEAM-33 | K0 dùng địa chỉ cũ, nói sai freeship | Quote phải gắn địa điểm mới nhất |
| TEAM-35 | K1 dùng mốc giao cũ sau thông tin lịch nghỉ | Thông tin mới có thể làm bằng chứng cũ hết phù hợp |
| TEAM-36 | Trả bảo hành đúng nhưng thiếu tham số SKU mà scorer yêu cầu | Đúng lời và đúng hành động là hai yêu cầu |
| TEAM-43 | K0 thiếu hướng dẫn kênh hoàn tiền; K1 đạt | Trả lời đúng điểm khách hỏi về kênh dữ liệu nhạy cảm |

Phân tích sâu TEAM-33: thay đổi địa chỉ làm thay đổi điều kiện giao hàng → quote cũ không còn đúng ngữ cảnh → câu freeship trở thành claim sai. Trong báo cáo K0, 8 claim sai tổng thuộc trường freeship của ca này, dù HR giá/KM vẫn 0%. Đây là ví dụ vì sao phải nhìn HR tổng, không chỉ HR giá/KM.

## Các ranh giới bảo vệ đang có

- Đăng nhập backend bằng cookie JWT, mật khẩu hash và kiểm origin; xem [auth](../../backend/app/auth.py).
- AI nội bộ kiểm token; MCP có token và tài khoản DB theo service; xem [Compose](../../docker-compose.yml) và [grants](../../ai-services/app/bootstrap/mcp_grants.sql).
- Che PII và giới hạn dữ liệu vào model; kiểm giá/nguồn/biên nhận trước khi phát.
- Identity/ownership gắn với memory và đơn; erasure có hàng rào với worker trễ.
- Tri thức public được lọc và gắn source/release; hành động duyệt/publish có phân quyền.

Đây là cơ chế trong mã, không phải chứng nhận tuân thủ pháp lý hay kết quả pentest. Tránh khẳng định “chống prompt injection 100%”, “không thể lộ dữ liệu” hoặc “xóa hoàn toàn mọi bản sao”.

## Rủi ro cấu hình thực tế cần xử lý trước trình chiếu

`.env.example` chứa chuỗi giống API credential và secret mẫu. Tài liệu này không chép giá trị đó. Nếu là khóa đang hoạt động, đội cần thu hồi/đổi tại nhà cung cấp và thay bằng placeholder trong một thay đổi riêng được kiểm soát. Không chiếu terminal/file chứa khóa, không dùng khóa demo cho hệ thống thật. Lần tổng hợp này không sửa secret hoặc lịch sử Git.

## Cách nói về lỗi có sức thuyết phục

“Nhóm quan sát lỗi X ở vị trí Y trong báo cáo/trace. Nguyên nhân dự kiến là Z, nhưng chưa tách bằng phép thử riêng. Hướng xử lý là A và sẽ kiểm bằng B.” Phân biệt **quan sát**, **giả thuyết nguyên nhân**, **đề xuất sửa**, **kết quả đã kiểm**. Không nói “đã khắc phục” chỉ vì đã có ý tưởng.

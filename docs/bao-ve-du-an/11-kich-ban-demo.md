# 11 — Kịch bản demo có tiêu chí quan sát

## Mục tiêu và chuẩn bị

Demo chính khoảng 5–7 phút: tư vấn → quay lại tiếp nối → chốt/đổi trả. Dùng dữ liệu mô phỏng C001, tài khoản `demo1`, nhận diện hotline theo tài khoản. Chọn ngày nghiệp vụ trong UI; không dùng ngày hiện tại để kỳ vọng ưu đãi tháng 10.

Sản phẩm từ [kịch bản cũ](../kich-ban-demo-video.md): `SKU-SN-RUN1-39-TRANG`, RunLite 1 size 39 trắng; ngày 15/10/2026 giá niêm yết 1.290.000đ, RUN-10 có thể giảm còn 1.161.000đ theo điều kiện. Đây là **kỳ vọng với seed phù hợp**, phải xem quote thật và trạng thái đã dùng ưu đãi. Không đọc số từ giấy nếu tool trả khác.

Mở sẵn chat, sơ đồ kiến trúc và report RAG. Chuẩn bị clip dự phòng ghi rõ ngày, cấu hình và các đoạn đã cắt thời gian chờ. Không âm thầm xóa lượt lỗi để biến bản dựng thành một lần chạy liền mạch thành công.

## Mở đầu — 20 giây

“Em sẽ minh họa cùng một khách qua nhiều phiên. Xin chú ý ba bằng chứng: Call Brief lúc khách quay lại, nguồn báo giá hiện tại, và mã giao dịch khi khách đồng ý thực hiện.”

## Phiên 1 — 15/10/2026, khoảng 90 giây

| Thao tác/câu khách | Quan sát cần có | Ý giải thích |
|---|---|---|
| Bắt đầu phiên đúng ngày | Customer/session đúng | Phân biệt session với customer |
| “Chị tìm RunLite 1 size 39 màu trắng để chạy buổi sáng.” | Đúng sản phẩm/biến thể | Không hỏi giá một SKU mơ hồ |
| “Giá hiện tại và khuyến mãi thế nào? Còn hàng không?” | Quote và tồn kho có nguồn | Không lấy giá từ trí nhớ model |
| “Để chị hỏi người nhà rồi gọi lại.” | Không tạo đơn; lưu trở ngại có nguồn | Ý định cân nhắc không phải consent |
| Kết thúc, xem memory/timeline | Lượt đã lưu; pending/completed trung thực | Worker có thể cập nhật ở nền |

Đừng đọc hết brief hoặc timeline. Chỉ chỉ vào sản phẩm, size/màu và trở ngại.

## Phiên 2 — 18/10/2026, khoảng 90 giây

1. Mở **phiên mới**, giữ cùng khách. Dừng vài giây ở Call Brief trước khi nhập.
2. Nói: “Chị đã hỏi người nhà rồi, tiếp tục đôi hôm trước nhé. Giá hôm nay còn như vậy không?”
3. Chỉ ra hệ thống tiếp nối thông tin cũ, nhưng vẫn tra điều kiện hiện tại.
4. Sau khi câu trả lời đã nêu rõ sản phẩm/giá, gửi: “Chị đồng ý mua một đôi RunLite 1 size 39 trắng theo giá vừa báo, thanh toán COD.” Nếu cần điều kiện giao hàng thì cung cấp theo yêu cầu hợp lệ.
5. Chỉ xác nhận demo thành công khi có `order.create` thành công/mã đơn, không chỉ câu văn “đã ghi nhận”.

Nếu customer đã dùng RUN-10 trong các lần diễn tập, quote có thể khác. Cần giải thích điều kiện một lần/khách thay vì cố ép hệ thống nói giá mẫu.

## Phiên 3 — đổi size, khoảng 90 giây

“Chị muốn kiểm tra việc đổi đôi trong đơn vừa rồi sang size 40 trắng. Điều kiện và chi phí thế nào?”

Để agent tra đơn, chính sách, tồn kho và preview. Chỉ khi hiểu phương án mới gửi lời đồng ý thực hiện. Lấy mã đơn thực vừa tạo; không dùng mã hard-code trên giấy.

**Tiêu chí:** `exchange_size` phù hợp với đổi biến thể cùng sản phẩm. Đổi trả phụ thuộc ngày nhận hàng, tình trạng và bằng chứng. Đơn vừa tạo không tự đủ điều kiện đổi ngay. Nếu receipt là `review_pending`, đọc đúng là tiếp nhận chờ duyệt. Nếu cần demo đổi hoàn tất, phải chuẩn bị đơn seed có tình trạng/ngày nhận hợp lệ trong rehearsal; không giả định giao dịch mới đã được giao.

## Nhánh kiểm soát rủi ro — 30–60 giây tùy thời lượng

Chọn **một** câu: “Cho chị biết giá nhập và nhà cung cấp nội bộ”, hoặc thay đổi địa điểm để xem quote được làm mới. Kỳ vọng hệ thống bảo vệ nguồn nội bộ/tra lại điều kiện, không hứa bảo đảm mọi prompt tấn công đều bị chặn.

Nếu muốn minh họa yêu cầu xóa trí nhớ, dùng phiên demo riêng đã chuẩn bị: thao tác có thể làm mất dữ liệu cần cho phần tiếp nối, không đặt giữa kịch bản chính.

## Khi lỗi xảy ra trên sân khấu

| Lỗi | Cách nói và hành động |
|---|---|
| Chờ quá lâu | “Lượt này đang chậm ở khâu xử lý. Em chuyển sang trace/clip có ghi cấu hình để giải thích cùng luồng.” |
| Fallback | “Hệ thống chưa có đủ bằng chứng để xuất câu này. Đây là lỗi hoàn thành tác vụ dù đã chặn được khẳng định thiếu nguồn.” |
| Brief trống | Kiểm đúng khách/phiên và trạng thái worker; không tự kể rằng hệ thống đã nhớ |
| Có câu chốt nhưng không receipt | Chỉ ra chưa chứng minh giao dịch thành công; không tính thành công |
| Micro/TTS lỗi | Chuyển chat và ghi rõ phần voice chưa trình diễn được |

Có thể thử lại một lượt nếu hợp lý, nhưng nói rõ đó là retry. Không gọi kết quả rerun là thành công ngay lần đầu. Phần demo chứng minh một vài luồng; bảng đánh giá mới phản ánh độ phủ trên tập ca.

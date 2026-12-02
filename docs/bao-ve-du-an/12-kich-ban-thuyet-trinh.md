# 12 — Kịch bản thuyết trình

Thời lượng dưới là khung tự luyện vì repo không có lịch bảo vệ chính thức. Điều chỉnh theo BTC trước ngày thi. Dùng “nhóm” hoặc “em” phù hợp đội; không tự nhận công việc của thành viên khác.

## Bản 5 phút

| Thời gian | Nội dung |
|---|---|
| 0:00–0:40 | Vấn đề khách quay lại, hỏi lặp, dữ liệu thay đổi |
| 0:40–1:25 | Kiến trúc một harness + bốn MCP |
| 1:25–2:10 | Ba tầng memory và kiểm giá hiện tại |
| 2:10–3:30 | Demo rút gọn: phiên trước đã chuẩn bị → Brief → hỏi giá → chốt có receipt |
| 3:30–4:25 | Một bảng đối chứng memory, một dòng RAG |
| 4:25–5:00 | TTFT chưa đạt, giới hạn và hướng tiếp |

Nếu sử dụng phiên được chuẩn bị từ trước, nói rõ “đây là phiên trước đã lưu”, không giả làm vừa chạy xong. Không cố nhét cả ba cuộc demo vào bản 5 phút.

## Bản 10 phút — lời nói gợi ý

### 0:00–1:00: Bài toán

“Một khách thường không mua ngay trong lần tư vấn đầu. Họ có thể quay lại sau vài ngày, đổi ngân sách hoặc chuyển kênh. Nhóm xây TeleSale để tiếp nối đúng khách mà không hỏi lại những dữ kiện đã rõ. Đồng thời, hệ thống phải tránh dùng giá và chính sách cũ để xử lý giao dịch mới.”

### 1:00–2:00: Kiến trúc

“Backend nhận chat hoặc transcript từ speech rồi chuyển vào cùng harness. Harness dùng model để điều phối nhưng việc đọc sản phẩm, tạo đơn, lưu trí nhớ và tra chính sách đi qua bốn MCP. PostgreSQL giữ dữ liệu chuẩn; Qdrant giữ chỉ mục chính sách. Cách tách này cho phép kiểm quyền ở đúng nơi thực hiện giao dịch.”

### 2:00–3:10: Bộ nhớ và quyền ghi

“Working memory lưu lượt và bằng chứng. Episodic memory ghi diễn biến từng phiên; profile giữ dữ kiện có phạm vi và nguồn. Worker cập nhật ở nền sau khi lượt được lưu. Khi quay lại, khách có Call Brief, nhưng một giá từng được báo không được xem là giá còn hiệu lực. Hệ thống cần quote hiện tại và sự đồng ý của khách cho thao tác ghi.”

### 3:10–6:00: Demo hai phiên

“Đây là phiên tư vấn trước với lựa chọn sản phẩm và trở ngại còn mở. Em mở phiên mới cùng khách: brief giúp tiếp nối mà không hỏi lại toàn bộ. Khi khách hỏi giá và quyết định mua, xin chú ý tool báo giá theo ngày và mã đơn được trả về. Em dùng biên nhận để chứng minh thao tác đã thực hiện.”

Thao tác theo [kịch bản demo](11-kich-ban-demo.md). Nếu có lỗi, nêu trạng thái thực rồi dùng clip/trace. Giữ tối đa khoảng ba phút cho demo ở bản nói này.

### 6:00–7:30: Kết quả

“Trên cặp đối chứng được báo cáo với 48 kịch bản, RQR giảm từ 26,6% xuống 3,0%; CCR tăng từ 13,5% lên 65,6%; TSR tăng từ 62,5% lên 81,2%. Đây là số trên bộ test của đội, không phải bộ ẩn chính thức. Bộ tài liệu ghi rõ nguồn báo cáo và yêu cầu mang trace gốc để đối chiếu.”

“Riêng RAG có đủ artifact để replay: Recall@5 là 91,5%, nhưng full recall đa bước mới 50%. Nhóm đọc cả hai chỉ số vì tìm được một đoạn đúng chưa đủ cho câu cần nhiều nguồn.”

### 7:30–8:40: Vòng tri thức

“Feedback được chuyển thành gap có nguồn, tạo đề xuất rồi có người duyệt trước khi phát hành release. K0 sang K1 tăng một ca thành công nhưng CCR giảm. Chưa có ablation chứng minh riêng nội dung bổ sung tạo ra mức tăng, nên nhóm xem đây là kết quả quan sát, không khẳng định quan hệ nhân quả.”

### 8:40–10:00: Hạn chế và kết

“Điểm chưa đạt rõ nhất là TTFT p95, khoảng năm giây ở hai run Full được báo cáo, cao hơn ngưỡng ba giây. Duyệt trước khi phát góp phần vào độ trễ này. Phần thoại đã có pipeline nhưng chưa có đủ bằng chứng trong checkout để xác nhận toàn bộ M2. Hướng tiếp là đo theo từng bước, giảm thao tác lặp và kiểm lại bằng chứng mà không bỏ lớp xác minh.”

“Đóng góp nhóm muốn bảo vệ là khả năng tiếp nối tư vấn có nguồn, giao dịch có kiểm soát và đánh giá bằng trace. Nhóm có thể mở mã nguồn của từng ranh giới để giải thích thêm.”

## Bản 15 phút

Giữ nội dung 10 phút, thêm 2 phút cho phiên đổi trả, 1 phút cho quyền ghi/idempotency, 1 phút cho ASR offline so với serving và 1 phút phân tích lỗi TEAM-33. Nếu 15 phút đã gồm hỏi đáp, dùng bản nói 10 phút và chừa 5 phút cho giám khảo; không mặc định 15 phút là thời gian nói độc lập.

## Cách trả lời khi bị ngắt

Trả lời kết luận trong 15–25 giây → chỉ một bằng chứng → nêu một giới hạn nếu cần. Ví dụ: “Có cơ chế chống ghi trùng theo operation key, ở runtime và Order. Tuy nhiên khóa session hiện trong tiến trình; nhóm chưa chứng minh toàn bộ hành vi multi-replica.” Sau đó quay lại slide đang dở.

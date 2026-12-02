# 01 — Bài toán và yêu cầu

## Giới thiệu trong 30 giây

“TeleSale là trợ lý tư vấn bán hàng tiếng Việt qua chat và thoại. Hệ thống nhận diện khách quay lại, nhớ nhu cầu đã được xác minh, tra lại giá và chính sách theo ngày, rồi thực hiện giao dịch bằng công cụ có kiểm soát. Trọng tâm của nhóm là khả năng tiếp nối nhiều phiên tư vấn và chứng minh câu trả lời bằng dữ liệu nghiệp vụ.”

## Vấn đề và giá trị

Một khách có thể hỏi sản phẩm hôm nay, quay lại sau vài ngày, đổi ngân sách hoặc chuyển từ chat sang gọi. Nếu mỗi phiên bắt đầu từ đầu, khách bị hỏi lại; nếu dùng nguyên lịch sử cũ, hệ thống có thể báo khuyến mãi hết hạn hoặc tồn kho sai. Khi khách muốn mua, một câu “đã tạo đơn” cũng chưa đủ: cần giao dịch thực sự có biên nhận.

| Nhu cầu | Cách dự án xử lý | Bằng chứng nên chỉ |
|---|---|---|
| Tiếp nối cuộc tư vấn | Định danh CRM, hồ sơ, episode, Call Brief | Brief khi mở phiên mới và timeline |
| Giá và tồn kho thay đổi | Tool nhận ngày nghiệp vụ, SKU/biến thể cụ thể | Kết quả quote và inventory |
| Giao dịch đúng khách | Kiểm định danh, quyền ghi, nguồn và biên nhận | Tool call + mã đơn/trạng thái |
| Chính sách có phiên bản | RAG kèm nguồn, ngày và release | Đoạn chính sách trả về |
| Đánh giá có thể kiểm tra | Baseline/Full, trace schema BTC, scorer tham chiếu | Lệnh chấm và file kết quả |

Giá trị kinh doanh kỳ vọng: giảm công sức hỏi lại, hỗ trợ nhân viên tiếp nhận có ngữ cảnh và giảm rủi ro trả lời sai. Repo chưa chứng minh doanh thu tăng hoặc chi phí vận hành giảm bằng thử nghiệm thực tế với khách hàng.

## Phạm vi M1 và M2

Nguồn: [điều chỉnh đề BTC](../../BTC-Data-Vong1-TEAMS/DIEU-CHINH-DE.md), [giải đáp mentor](../../BTC-Data-Vong1-TEAMS/GIAI-DAP-MENTOR.md).

| Nội dung | M1 theo tài liệu BTC | Trạng thái nên trình bày |
|---|---|---|
| Chat trực tiếp với khách | Có, kèm Call Brief và timeline | Có UI và harness |
| ASR local | File ghi âm offline, dữ liệu BTC + ≥20 file đội | Có pipeline; số liệu phân theo bộ đo |
| LLM | Được dùng API, không fine-tune | Cấu hình model ngoài qua API; không gọi toàn hệ thống là local |
| Baseline | Cùng model/tham số, tắt bộ nhớ liên phiên | Runner có hai chế độ |
| TTFT p95 | ≤3.000 ms | Báo cáo hiện có chưa đạt |
| Total p95 | ≤8.000 ms | Báo cáo K0/K1 ghi nhận đạt |
| Call Brief | ≤5.000 ms | Báo cáo K0/K1 ghi nhận đạt |
| Đồng thời | Demo 1 phiên | Không suy rộng thành tải production |

M2 bổ sung thoại gần real-time (TTFA p95 ≤2,5 giây), ít nhất hai phiên đồng thời, diarization, simulator/judge theo quy tắc BTC. Có code thoại không đồng nghĩa đã nghiệm thu toàn bộ M2. Điểm chat không thay thế TTFA hay đánh giá hội thoại bằng audio.

## Điều nhóm có thể nhận là đóng góp

- Tích hợp một harness cho text, transcript và runner, có kiểm soát trước khi xuất câu trả lời.
- Bộ nhớ đa phiên có định danh, nguồn, phạm vi và cập nhật nền.
- Tool giao dịch được kiểm quyền ở harness và Order MCP; có chống ghi trùng.
- RAG theo phiên bản và quy trình duyệt tri thức trước khi phát hành.
- Bộ kịch bản riêng, công cụ xuất trace và phân tích lỗi dựa trên scorer BTC.

Phân biệt đóng góp tích hợp/kỹ thuật hệ thống với thuật toán nền: LangGraph, LangMem, mô hình ASR/LLM, MCP và Qdrant là thành phần sử dụng, không phải mô hình do nhóm tự huấn luyện. Chưa có căn cứ để tuyên bố “đầu tiên”, “tốt nhất” hoặc vượt các đội khác.

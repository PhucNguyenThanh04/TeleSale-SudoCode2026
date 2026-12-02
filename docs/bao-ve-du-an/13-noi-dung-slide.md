# 13 — Nội dung slide có thể chuyển sang PowerPoint

Mỗi slide dưới có một thông điệp, tối đa vài ý chính. Có thể dùng Mermaid từ chương kiến trúc làm hình. Ghi nguồn ở chân slide số liệu; tránh đưa toàn bộ bảng kỹ thuật lên màn hình.

## Slide 1 — TeleSale: tiếp nối tư vấn qua nhiều phiên

- Trợ lý telesale tiếng Việt qua chat và thoại.
- Nhớ nhu cầu có nguồn, kiểm lại dữ kiện thay đổi, giao dịch bằng tool.
- Điền tên đội và thành viên thực tế trước khi xuất bản trình chiếu.

Lời nói: nêu tình huống khách quay lại sau vài ngày. Hình: hai phiên nối với cùng customer.

## Slide 2 — Ba vấn đề cần giải quyết

- Hỏi lại thông tin đã biết gây đứt mạch tư vấn.
- Giá, tồn kho và chính sách cũ dễ dẫn tới trả lời sai.
- Một lời xác nhận bằng văn bản chưa chứng minh đã tạo giao dịch.

Lời nói: mỗi vấn đề gắn với memory, evidence và receipt; không đưa số thiệt hại thị trường chưa có nguồn.

## Slide 3 — Một harness, bốn miền nghiệp vụ

- Chat / transcript / eval cùng lõi xử lý.
- Catalog, Order, Memory, Knowledge qua MCP.
- PostgreSQL giữ nguồn chuẩn; Qdrant hỗ trợ retrieval.

Hình: [sơ đồ kiến trúc](02-kien-truc-he-thong.md). Chỉ giải thích mũi tên chính.

## Slide 4 — Một lượt được xử lý ra sao?

`Định danh → Context → Agent/Tools → Verify → Phát → Lưu`

- Model đề xuất, code kiểm ranh giới và quyền ghi.
- Câu cuối phải phù hợp bằng chứng và biên nhận.
- Retry dùng định danh lượt/khóa thao tác.

Nguồn: runtime + graph; nhớ graph chỉ có bốn node, không nhầm sơ đồ khái niệm với tên node.

## Slide 5 — Bộ nhớ ba tầng

| Working | Episodic | Profile |
|---|---|---|
| Lượt đã commit | Lần tư vấn, trở ngại | Dữ kiện có nguồn và scope |

- Worker cập nhật nền; Call Brief dùng ở phiên mới.
- Trí nhớ không thay quote hiện tại hoặc consent mua hàng.

Lời nói: ví dụ khách đổi ngân sách một phòng.

## Slide 6 — Demo tiếp nối và giao dịch

- Phiên trước: chọn RunLite, còn cân nhắc.
- Phiên sau: Brief → tra giá hiện tại → khách đồng ý → mã đơn.
- Quan sát memory status và receipt.

Chuyển sang UI; có clip dự phòng được ghi nhãn rõ.

## Slide 7 — Đánh giá có đối chứng

- Bộ đội: 48 kịch bản, 118 calls, 323 lượt khách, 38 ca khó.
- Full/baseline giữ cùng cấu hình theo run đối chứng được báo cáo.
- Trace schema BTC; extractor + scorer tham chiếu.

Ghi chú: bộ phát triển của đội, không phải test ẩn hay test hoàn toàn độc lập.

## Slide 8 — Kết quả memory (run đối chứng lịch sử)

| Metric | Baseline | Full |
|---|---:|---:|
| RQR ↓ | 26,6% | 3,0% |
| CCR ↑ | 13,5% | 65,6% |
| TSR ↑ | 62,5% | 81,2% |

Chân slide: nguồn `docs/bao-cao-danh-gia.md`, cặp `20261127T113656Z-0cb1b876`; số báo cáo lịch sử, cần trace gốc khi đối chiếu. Không dùng số K0/K1 thay các ô của bảng này.

## Slide 9 — RAG: kết quả và khoảng trống

- Artifact 60/60, replay offline khớp report.
- Recall@5 91,5%; multi-hop full recall@5 50,0%.
- Abstain unanswerable 12,5%: còn yếu.

Chân slide: `results-rag/e2e-score-03/report.json`. Không đổi “91,5% recall” thành “91,5% câu trả lời đúng”.

## Slide 10 — Vòng cải tiến tri thức

`Feedback → Gap → Draft → Review → Release → Đo lại`

- K0: 38/48 ca thành công; K1: 39/48 theo báo cáo.
- CCR giảm 69,8% → 63,5%.
- Chưa tách riêng tác động nội dung bổ sung; không kết luận mọi chỉ số cùng tăng.

Ghi chú: không ghép nhận xét cũ “chưa có K1” của slide lịch sử với báo cáo K0/K1 mới hơn.

## Slide 11 — Giới hạn và đánh đổi

- TTFT p95 K1 5.046 ms > ngưỡng M1 3.000 ms.
- Đánh giá offline ASR khác pipeline voice phục vụ hiện tại.
- Chưa chứng minh TTFA, tải nhiều phiên và chất lượng production.

Lời nói: xác nhận thiếu sót trước khi nêu hướng cải tiến.

## Slide 12 — Đóng góp và bước tiếp

- Tiếp nối đa phiên dựa trên nguồn và định danh.
- Giao dịch có bằng chứng, quyền ghi và receipt.
- Kết quả có phương pháp kiểm tra, có phân tích hồi quy.
- Ưu tiên tiếp: giảm latency có đo, sửa lỗi nghiệp vụ, mở rộng kiểm thử độc lập.

Kết: “Nhóm sẵn sàng mở mã nguồn hoặc artifact tương ứng cho từng phần.” Để sẵn appendix gồm bảng tool, ASR, lỗi TEAM-33 và công thức chi phí.

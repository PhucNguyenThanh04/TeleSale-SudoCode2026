# 18 — Tờ ôn nhanh trước khi thi

## Một câu giới thiệu

TeleSale là trợ lý telesale tiếng Việt có bộ nhớ đa phiên, tra dữ kiện theo ngày và thực hiện giao dịch qua công cụ có kiểm chứng.

## Sáu ý kỹ thuật phải nói được

1. Backend xử lý giao tiếp/định danh; harness dùng chung cho chat, transcript và eval.
2. Graph: `accept → retrieve_context → run_agent → verify`; runtime bao ngoài lo replay/lưu/delivery.
3. Bốn MCP: Catalog, Order, Memory, Knowledge; 12 tool nghiệp vụ model được đề xuất.
4. Memory: working = lượt; episodic = phiên; profile = dữ kiện có scope/nguồn. Worker cập nhật nền.
5. Quote hiện tại + consent + ownership + receipt mới chứng minh giao dịch; trí nhớ cũ không cấp quyền mua.
6. RAG hybrid dense/BM25 + RRF; policy có release, ngày hiệu lực và quyền nguồn.

## Những số quan trọng

| Nội dung | Số cần nhớ | Ghi chú luôn đi kèm |
|---|---|---|
| Bộ đội | 48 kịch bản, 118 calls, 323 lượt, 38 ca khó | Đếm từ JSON, bộ dùng phát triển |
| Đối chứng RQR | 26,6% → 3,0%; giảm 88,7% tương đối | Cặp lịch sử cùng run được báo cáo |
| Đối chứng CCR/TSR | 13,5% → 65,6%; 62,5% → 81,2% | Không ghép với K0/K1 khác run |
| K0 → K1 TSR | 38/48 → 39/48 | Tăng một ca, CCR giảm |
| TTFT K1 | p95 5.046 ms | Chưa đạt ngưỡng 3.000 ms |
| RAG | Recall@5 91,5%; full multi-hop 50%; abstain unanswerable 12,5% | Artifact replay khớp, không phải mọi câu đều đúng |
| ASR | Offline Whisper khác serving Gipformer | Không dùng WER của model này cho model kia |

Nguồn và phạm vi: [kết quả](09-ket-qua-va-cach-dien-giai.md), [ASR](07-asr-va-thoai.md), [sổ bằng chứng](17-ban-do-ma-nguon-va-bang-chung.md).

## Ba điều tuyệt đối không nói nhầm

- HR=0% không có nghĩa hệ thống không bao giờ bịa; chỉ trên claim được scorer đối chiếu.
- Có voice không có nghĩa đã đạt M2; chưa có đủ TTFA/concurrency trong checkout.
- Review pending/preview/ticket không có nghĩa hoàn tiền hoàn tất hoặc tổng đài thật đã nối máy.

## Luồng demo tối thiểu

Phiên cũ có sản phẩm/size/màu → mở phiên mới cùng khách → chỉ Brief → hỏi lại giá hiện tại → khách đồng ý → chỉ receipt/mã đơn. Nếu lỗi, nói đúng trạng thái và chuyển clip/trace đã chuẩn bị.

## Công thức trả lời phản biện

**Kết luận ngắn → một bằng chứng → giới hạn → cách kiểm tiếp.**

“Nhóm có cơ chế X ở file Y. Kết quả đã kiểm là Z trên bộ này. Chưa có dữ liệu để kết luận W; phép đo cần thêm là V.”

## Trước khi lên sân khấu

Đúng ngày nghiệp vụ; đúng customer; khóa API không xuất hiện; clip dự phòng mở được; phân biệt cặp đối chứng với K0/K1; không nói đã chạy test/model mới nếu chỉ đọc báo cáo.

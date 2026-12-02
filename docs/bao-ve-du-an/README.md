# Bộ tài liệu bảo vệ TeleSale — Sudo Code 2026

Biên soạn ngày **01/12/2026**, đối chiếu checkout gốc tại commit `95ee5c21f3af761bc02c23e4c7ea315600ee418b`. Đây là tài liệu học và trình bày bằng tiếng Việt, tổng hợp từ mã nguồn, gói BTC và kết quả có trong repo; không phải kết quả chấm chính thức của BTC.

## Bắt đầu từ đâu?

- Còn 30 phút: đọc [tờ ôn nhanh](18-on-nhanh-truoc-khi-thi.md), [kịch bản nói](12-kich-ban-thuyet-trinh.md) và [câu hỏi phản biện](14-cau-hoi-phan-bien.md).
- Còn một buổi: đọc thêm [kiến trúc](02-kien-truc-he-thong.md), [bộ nhớ](04-bo-nho-va-dinh-danh.md), [kết quả](09-ket-qua-va-cach-dien-giai.md), rồi tập [demo](11-kich-ban-demo.md).
- Muốn nắm từ A–Z: đọc theo thứ tự bên dưới, mở mã nguồn được liên kết và hoàn thành [checklist diễn tập](19-checklist-dien-tap.md).

## Mục lục

| File | Mục đích |
|---|---|
| [01 — Bài toán, phạm vi, yêu cầu BTC](01-bai-toan-va-yeu-cau.md) | Giải thích làm cho ai, giải quyết gì, M1/M2 |
| [02 — Kiến trúc hệ thống](02-kien-truc-he-thong.md) | Thành phần, sơ đồ, lựa chọn công nghệ |
| [03 — Harness và luồng một lượt](03-harness-va-luong-xu-ly.md) | Agent, kiểm chứng, replay, lỗi và streaming |
| [04 — Bộ nhớ và định danh](04-bo-nho-va-dinh-danh.md) | Working/episodic/profile, TTL, nguồn, đa phiên |
| [05 — MCP, tool và giao dịch](05-mcp-cong-cu-va-giao-dich.md) | 12 tool, quyền đọc/ghi, giá, đơn, biên nhận |
| [06 — RAG và vòng cải tiến tri thức](06-rag-va-vong-tri-thuc.md) | Hybrid retrieval, ngày hiệu lực, duyệt và release |
| [07 — ASR và thoại](07-asr-va-thoai.md) | Offline/online, VAD, TTS, ngắt lời, chỉ số |
| [08 — Dataset và phương pháp đánh giá](08-du-lieu-va-danh-gia.md) | Corpus, baseline, công thức, lệnh chấm |
| [09 — Kết quả và cách diễn giải](09-ket-qua-va-cach-dien-giai.md) | Bảng số liệu có nguồn và giới hạn kết luận |
| [10 — Cài đặt và vận hành demo](10-cai-dat-va-van-hanh.md) | Môi trường, cấu hình, khởi động, xử lý sự cố |
| [11 — Kịch bản demo](11-kich-ban-demo.md) | Các bước thao tác, lời nói, tiêu chí quan sát |
| [12 — Kịch bản thuyết trình](12-kich-ban-thuyet-trinh.md) | Bản 5/10/15 phút và lời mở/kết |
| [13 — Nội dung slide](13-noi-dung-slide.md) | 12 slide, thông điệp và ghi chú diễn giả |
| [14 — Câu hỏi phản biện](14-cau-hoi-phan-bien.md) | Câu trả lời ngắn và hướng đào sâu |
| [15 — Hạn chế, lỗi và bảo vệ dữ liệu](15-han-che-loi-va-bao-ve-du-lieu.md) | Điểm chưa đạt, lỗi đã báo cáo, phạm vi bảo đảm |
| [16 — Chi phí và hướng phát triển](16-chi-phi-va-huong-phat-trien.md) | Công thức ước tính, đánh đổi và ưu tiên đề xuất |
| [17 — Bản đồ mã nguồn và bằng chứng](17-ban-do-ma-nguon-va-bang-chung.md) | File cần mở, thuật ngữ, nguồn thiếu/cũ |
| [18 — Tờ ôn nhanh](18-on-nhanh-truoc-khi-thi.md) | Một trang ý chính để học trước buổi thi |
| [19 — Checklist diễn tập](19-checklist-dien-tap.md) | Chuẩn bị, phân vai, luyện hỏi đáp, kiểm tra cuối |

## Quy ước bằng chứng

1. **Mã nguồn/cấu hình hiện tại:** chứng minh đã có cơ chế; không tự chứng minh chất lượng thực tế.
2. **Artifact đã chấm lại offline:** hiện có với RAG; tái tính kết quả đã lưu, không gọi lại model.
3. **Số liệu báo cáo lịch sử:** hội thoại K0/K1, cặp đối chứng, ASR; ghi rõ nguồn và thiếu trace gốc trong checkout khi có.
4. **Đề xuất/kỳ vọng demo:** hướng phát triển và lời thoại mẫu, không cam kết lần chạy nào cũng thành công.

Khi có mâu thuẫn, dùng code hiện tại cho hành vi triển khai, artifact cùng run cho số liệu, và tài liệu BTC trong repo cho yêu cầu cuộc thi. Không ghép số đẹp của các run khác nhau thành một thí nghiệm. Các tài liệu BTC ở đây là bản được đóng gói cùng dự án; không suy ra các thông báo mới hơn của ban tổ chức.

## Phạm vi công việc biên soạn

Chỉ bổ sung tài liệu. Không sửa ứng dụng, không chạy đánh giá model live, không khởi động stack hay thay đổi database. Đã chấm lại RAG offline vào thư mục tạm; chi tiết ở [bản đồ bằng chứng](17-ban-do-ma-nguon-va-bang-chung.md). Những mục cần đội bổ sung như thời lượng thi chính thức, phân công thành viên, chi phí thực tế và trace hội thoại được ghi thành checklist chuẩn bị, không tự tạo số liệu.

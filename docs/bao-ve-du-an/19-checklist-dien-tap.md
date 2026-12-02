# 19 — Checklist diễn tập và bàn giao

## Một đến ba ngày trước bảo vệ

- [ ] Xác nhận thời lượng chính thức và phần hỏi đáp; chọn bản nói 5/10/15 phút phù hợp.
- [ ] Điền tên đội, thành viên, đóng góp thực tế và người phụ trách demo.
- [ ] Thống nhất chỉ dùng số liệu đúng nguồn trong chương 09; ai cũng phân biệt “đã replay” và “số báo cáo”.
- [ ] Mang trace/report/release còn thiếu từ đúng run lịch sử nếu đội còn giữ; kiểm hash trước dùng.
- [ ] Chuẩn bị source commit bản nộp để mở code, không sửa ứng dụng ngay trước giờ thi.
- [ ] Hoàn thiện bảng chi phí từ usage/giá có nguồn nếu nội dung này được yêu cầu.
- [ ] Kiểm credential đã công khai, thay khóa thật khi cần; không đưa khóa vào slide/clip.
- [ ] Tập demo trên đúng máy, ngày nghiệp vụ, customer, stock/promo state dự kiến.
- [ ] Tạo clip dự phòng, ghi rõ run và các đoạn cắt chờ; không che lỗi để suy diễn độ ổn định.

## Phân vai gợi ý

| Vai trò | Cần thuộc | Người thực tế |
|---|---|---|
| Người trình bày | Bài toán, giá trị, kết quả, giới hạn | Đội điền |
| Người giải thích AI | Harness, memory, tool, RAG | Đội điền |
| Người vận hành | Stack, demo, log, clip dự phòng | Đội điền |
| Người giải thích eval/speech | Baseline, extractor, ASR/TTFA | Đội điền |

Một người có thể giữ nhiều vai. Phân vai theo đóng góp thực tế, không nhận phần việc chưa làm khi bị hỏi.

## Ba vòng tập

1. **Tập hiểu:** tự vẽ sơ đồ không nhìn tài liệu; giải thích một lượt và chỉ được file nguồn của từng bước.
2. **Tập nói:** bấm giờ, chỉ giữ nội dung quan trọng; mỗi người khác hỏi ít nhất ba câu từ chương 14.
3. **Tập sự cố:** giả lập mất mạng/Brief pending/không có receipt bằng tình huống thảo luận hoặc clip; luyện chuyển bằng chứng mà vẫn mô tả đúng thất bại.

Không cần chạy 48 kịch bản live chỉ để luyện nói. Muốn có số liệu mới phải chủ động bố trí thời gian, tài nguyên và ghi run độc lập.

## 30 phút trước khi thi

- [ ] Slide, các file Markdown và sơ đồ mở được offline.
- [ ] Stack sẵn sàng; một lượt smoke demo đã kiểm nếu định trình diễn trực tiếp.
- [ ] Micro/loa/trình duyệt/độ phóng chữ phù hợp; nếu chỉ trình bày chat thì không kéo thêm voice vào phút cuối.
- [ ] Tắt thông báo, đóng `.env`, secret, terminal chưa lọc.
- [ ] Chọn đúng ngày tháng 10 của kịch bản; không nhầm với ngày hệ điều hành.
- [ ] Không còn giao dịch/ưu đãi đã dùng từ rehearsal làm sai kỳ vọng mà đội chưa biết.
- [ ] Clip và report dự phòng đặt sẵn; biết chuyển sang chúng khi cần.
- [ ] Người nói nắm rõ TTFT chưa đạt và không nhận toàn bộ M2.

## Tự chấm khả năng bảo vệ

| Câu tự kiểm | Đạt khi |
|---|---|
| Giải thích bài toán trong 30 giây? | Có khách hàng, tình huống và kết quả mong muốn rõ |
| Giải thích một lượt trong 60 giây? | Có định danh, context, tool, verify, lưu |
| Chứng minh memory liên phiên? | Mở được Brief/timeline đúng khách và nêu nguồn |
| Phân biệt dữ kiện cũ và quyền hiện tại? | Không lấy lịch sử làm giá/consent mới |
| Giải thích một bảng metric? | Biết công thức, mẫu số, run, nguồn và giới hạn |
| Thừa nhận một lỗi? | Có ca cụ thể và tiêu chí kiểm hướng sửa |
| Trả lời câu ngoài bằng chứng? | Nói chưa có dữ liệu, không bịa số |

## Kiểm tra phạm vi bộ tài liệu này

| Yêu cầu mục tiêu | Tài liệu đáp ứng |
|---|---|
| Tổng hợp A–Z dựa trên repo gốc | 01–10, 15–17 và nguồn liên kết |
| Chuẩn bị bảo vệ cuộc thi | 11–14, 18–19 |
| Tách Markdown theo mục | README + 19 chương trong cùng thư mục |
| Có cách kiểm chứng | Công thức/lệnh replay chương 08, bảng nguồn chương 17 |
| Phân biệt thực tế với dự định | Quy ước ở README, giới hạn ở 09/15, đề xuất ở 16 |

Checklist chưa đánh dấu là việc người dùng/đội cần thực hiện khi chuẩn bị buổi thi, không phải khẳng định các bước đó đã được chạy bởi người biên soạn.

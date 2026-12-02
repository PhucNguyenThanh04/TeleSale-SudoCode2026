# 04 — Bộ nhớ và định danh khách

## Ba tầng bộ nhớ

| Tầng | Nội dung | Khóa/phạm vi | Ví dụ |
|---|---|---|---|
| Working | Lượt khách, câu đã phát, tool và kết quả | `session_id`, `turn_no` trong `runtime.turns` | Khách vừa sửa size từ 39 thành 40 |
| Episodic | Lần tư vấn, sản phẩm, trở ngại, câu hỏi mở, hành động tiếp | Namespace `customers/{customer_id}/episodes` | Phiên trước chưa mua vì cần hỏi người nhà |
| Profile | Dữ kiện tương đối bền có nguồn, phạm vi và hạn dùng | Namespace `customers/{customer_id}/facts` | Ngân sách phòng khách, màu ưa thích |

Nguồn: [Memory service](../../ai-services/app/mcp_servers/mcp_memory/services/memory.py), [projection LangMem](../../ai-services/app/mcp_servers/mcp_memory/repos/langmem_projection.py), [context](../../ai-services/app/agent/harness/context.py).

“Nhớ” ở đây là lưu và truy xuất thông tin ngoài model, không phải cập nhật trọng số hoặc fine-tune LLM sau cuộc gọi.

## Ghi gì và ghi khi nào?

1. Lưu lượt hội thoại và bằng chứng công cụ. Với voice, xét phần khách thực sự đã nghe qua playback acknowledgement.
2. Khách được xác minh thì có thể xếp job trích xuất LangMem cùng giao dịch lưu lượt.
3. Worker đề xuất facts/episode; các bước admission kiểm customer, session, nguồn lượt, giá trị, scope, revision và hàng rào xóa.
4. Review ngữ nghĩa giúp kiểm phủ định, điều kiện, người thứ ba và sửa ý; chỉ đề xuất đạt kiểm tra mới vào projection.
5. Lượt sau đọc dữ liệu đã commit; trong lúc worker chưa xong vẫn có lịch sử nguồn để tiếp nối, trong giới hạn context.

Việc lưu lượt và cập nhật profile là hai mốc khác nhau. UI có thể báo `turn_saved=true` nhưng `status=pending`. Không hứa mọi profile cập nhật ngay khi chữ cuối xuất hiện.

Nguồn: [worker](../../ai-services/app/mcp_servers/mcp_memory/distiller_worker.py), [fact review](../../ai-services/app/agent/memory/fact_review.py), [schema update](../../ai-services/app/schemas/agent.py).

## Call Brief là gì?

Call Brief là bản ngữ cảnh ngắn cho phiên tiếp theo: khách đã tư vấn gì, từng báo giá bao nhiêu, còn vướng gì, dữ kiện nào đã biết và nên làm gì tiếp. Schema ở [brief.py](../../ai-services/app/schemas/brief.py).

Ví dụ minh họa: “Khách đã chọn RunLite 1 size 39 trắng, còn hỏi người nhà; có giá được báo ở phiên cũ.” Brief giúp không hỏi lại size/màu vô ích. Giá cũ chỉ là lịch sử; khi mua ở ngày mới phải có quote và tồn kho hiện tại. `must_not_ask` là hướng dẫn tránh hỏi lặp, không cấm xác nhận khi thông tin mâu thuẫn hoặc hết hạn.

## Định danh đa kênh

Backend gắn người dùng demo với khách và định danh kênh; runtime tra CRM. Hotline, Facebook và Zalo chỉ dùng chung trí nhớ khi ánh xạ đến cùng khách được xác minh. Một số điện thoại xuất hiện trong câu chat không tự trở thành bằng chứng sở hữu. Dữ liệu BTC còn có trường hợp hai người chung số điện thoại: hệ thống cần coi đây là tình huống mơ hồ, không gộp lịch sử tùy tiện.

Nguồn: [session identity](../../ai-services/app/agent/harness/session_identity.py), [backend auth](../../backend/app/auth.py). Trạng thái và mức bảo đảm phải đọc theo ranh giới cụ thể; đăng nhập demo không tương đương một quy trình KYC sản xuất.

## Dữ kiện thay đổi, TTL và phạm vi

| Tình huống | Nguyên tắc |
|---|---|
| “Ngân sách phòng khách tăng lên 5,5 triệu” | Thay dữ kiện mới trong đúng scope; không xóa ngân sách phòng ngủ |
| “Tôi không thích màu trắng” | Không biến từ khóa “trắng” thành sở thích dương |
| “Em tôi thích đôi này” | Không gán sở thích người thứ ba cho chủ tài khoản |
| Giá/tồn kho ngày cũ | Giữ như lịch sử, kiểm lại bằng tool trước khi giao dịch |
| Dữ kiện hết hạn | Lọc khi đọc/đòi nguồn mới theo chính sách từng loại |
| Địa chỉ riêng tư quá cũ | Ràng buộc tham chiếu giao hàng; code có mốc 180 ngày cho delivery reference |
| Yêu cầu xóa trí nhớ | Hàng rào erasure chặn job cũ tái tạo dữ liệu |

TTL không phải một số ngày chung cho mọi loại dữ liệu. Revision giải quyết thứ tự cập nhật; TTL giải quyết độ mới. Xóa AI memory cũng không tự có nghĩa xóa mọi chứng từ thương mại ở hệ thống khác.

## Câu trả lời 20 giây

“Bộ nhớ của nhóm có lịch sử lượt, tóm tắt từng phiên và hồ sơ có nguồn. Dữ kiện mới chỉ thay dữ kiện cũ trong đúng phạm vi, sau kiểm định danh và bằng chứng. Khi khách quay lại, hệ thống dựng Call Brief để tiếp nối, còn giá và tồn kho phải được tra lại.”

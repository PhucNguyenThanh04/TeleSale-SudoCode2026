# 05 — MCP, công cụ và giao dịch

## Vì sao cần tool?

LLM phù hợp diễn giải nhu cầu và hội thoại; giá hiện tại, tồn kho, quyền đổi trả và trạng thái đơn cần nguồn nghiệp vụ. MCP cung cấp ranh giới gọi công cụ có schema. MCP tự nó không chống ảo giác: chất lượng còn phụ thuộc dữ liệu, authorization và verify trong ứng dụng.

## 12 công cụ nghiệp vụ

Nguồn: [tên tool](../../ai-services/app/agent/implementations/tool_names.py), [BusinessTools](../../ai-services/app/agent/implementations/business_agent.py).

| Tên chuẩn trong trace | Loại | Khi dùng / đầu ra |
|---|---|---|
| `catalog.search` | Đọc | Tìm SKU/biến thể theo tên, danh mục, thuộc tính |
| `catalog.get_details` | Đọc | Thông số có nguồn của đúng sản phẩm |
| `inventory.check` | Đọc | Tồn kho theo ngày |
| `pricing.get_quote` | Đọc | Báo giá một đơn vị, ưu đãi/điều kiện liên quan |
| `pricing.quote_order` | Đọc | Báo giá giỏ theo từng đơn vị hàng |
| `order.status` | Đọc | Đơn thuộc khách đang được xác minh |
| `order.preview_update` | Đọc | Dự kiến đổi/trả, tiền chênh lệch, điều kiện thiếu |
| `order.create` | Ghi | Tạo đơn có biên nhận và mã đơn |
| `order.update` | Ghi | Đổi size/sản phẩm, trả, đổi địa chỉ theo schema |
| `schedule.callback` | Ghi | Ghi lịch hẹn theo quy tắc lịch làm việc |
| `handoff.transfer` | Ghi | Tạo ticket và HandoffBrief |
| `policy.search` | Đọc | Đoạn chính sách, nguồn, điều kiện và release |

Model thấy alias như `catalog_search`; trace dùng tên chuẩn `catalog.search`. `crm.get_customer`, `memory.read/write/timeline/turn_status/replay` và các tool `eval.*` là nhóm nội bộ, không cộng vào 12 tool model đề xuất.

## Ví dụ tư vấn đến mua hàng

1. Khách hỏi giày RunLite 1 size 39 trắng → tìm đúng variant.
2. Tra quote theo ngày tư vấn; dùng SKU chính xác, số lượng và địa điểm khi điều kiện cần.
3. Nếu khách đồng ý mua, cần bằng chứng tồn kho hiện tại và quyền ghi theo lượt.
4. Gọi `order.create`; chỉ nói đã tạo khi nhận biên nhận thành công.
5. Nếu không chắc giao dịch đã thành công, tra/khôi phục theo operation ledger, không tự tạo lại đơn khác.

Giá niêm yết không phải giá thanh toán. Khi khách chỉ nêu ngân sách thực trả, lọc cứng giá niêm yết có thể loại sản phẩm sau KM vẫn mua được. Model-facing field hiện tại là `max_list_price_vnd`; tên MCP chuẩn vẫn là `max_price_vnd`. Đây là điểm cần phân biệt khi thảo luận lỗi tham số trong báo cáo lịch sử.

## Hai tầng kiểm quyền ghi

**Harness:** xác minh khách, proposal, yêu cầu hiện tại, ngữ cảnh đã công bố, quote/tồn kho và tool budget. **Order MCP:** kiểm quyền/ownership và điều kiện nghiệp vụ tại nơi ghi. Lời khách trong lịch sử, ghi nhớ “muốn mua”, hay bản nháp model không thay consent hiện tại.

Nguồn: [authorization harness](../../ai-services/app/agent/harness/authorization.py), [write authorization](../../ai-services/app/mcp_servers/mcp_order/write_authorization.py).

## Những trạng thái dễ nói quá

| Có bằng chứng | Được nói | Không suy ra |
|---|---|---|
| `order.preview_update` | “Dự kiến phí/hoàn tiền là…” | Đã tạo yêu cầu hoặc đã hoàn tiền |
| `order.update` trả `review_pending` | “Đã tiếp nhận yêu cầu chờ duyệt” | Đã duyệt đổi trả / đã đến lấy hàng |
| `handoff.transfer` có ticket | “Đã tạo phiếu bàn giao” | Nhân viên thật đã bắt máy |
| `schedule.callback` trả lịch | Lịch thực tế theo receipt | Lịch người dùng đề nghị chắc chắn được giữ nguyên |
| Quote ở địa chỉ cũ | Đã từng báo giá tại địa chỉ đó | Freeship ở địa chỉ mới |

## HandoffBrief

Handoff cần tóm tắt cuộc trò chuyện, lý do chuyển, câu hỏi còn mở, bước tiếp theo và thông tin sản phẩm/giá có nguồn nếu có. Handoff thành công là task success chỉ khi kịch bản cần chuyển máy; chuyển mọi yêu cầu không thể đạt TSR chung. Đây là mô phỏng theo [giải đáp BTC](../../BTC-Data-Vong1-TEAMS/GIAI-DAP-MENTOR.md), chưa tích hợp PBX/call-center routing thực tế.

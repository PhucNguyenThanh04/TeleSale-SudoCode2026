# 02 — Kiến trúc hệ thống

## Sơ đồ tổng thể

```mermaid
flowchart LR
    U[Khách / trình duyệt] --> B[Backend FastAPI :8000]
    B --> A[AI service / Harness :8001]
    B <--> S[Speech ASR / VAD :18110]
    S --> T[VieNeu TTS :18111]
    E[Eval runner] --> H[Harness dùng chung]
    A --> H
    H --> L[LLM API]
    H --> C[Catalog MCP :8011]
    H --> O[Order MCP :8012]
    H --> M[Memory MCP :8013]
    H --> K[Knowledge MCP :8014]
    C --> P[(PostgreSQL)]
    O --> P
    M --> P
    K --> P
    K --> Q[(Qdrant)]
    K --> CF[Cloudflare embedding]
    W[LangMem worker] --> P
    W --> L
    KW[Knowledge worker] --> P
    KW --> L
    B --> R[(Redis)]
```

Các cổng trên sơ đồ là cổng dịch vụ trong Compose; cổng host khác ở một số service. Nguồn: [docker-compose.yml](../../docker-compose.yml), [factory harness](../../ai-services/app/agent/factory.py).

## Vai trò và ranh giới

| Thành phần | Việc chính | Không nên nhầm |
|---|---|---|
| Frontend HTML/CSS/JS | Chat, voice, login, timeline, màn hình knowledge | Không phải React app dù backend dùng agent kiểu ReAct |
| Backend | Xác thực người dùng, gắn định danh, WebSocket, kết nối AI/speech | Không tự quyết định giá hoặc tự thay harness |
| AI service | Điều phối lượt, context, tool, kiểm chứng và lưu | Không có quyền mặc nhiên tin mọi câu model sinh |
| Catalog MCP | CRM, tìm sản phẩm, chi tiết, tồn kho, báo giá | Giá niêm yết khác giá cuối |
| Order MCP | Giao dịch và biên nhận | Handoff tạo ticket mô phỏng, không tổng đài thật |
| Memory MCP + worker | Lượt bền vững, hồ sơ và episode | Redis không phải kho trí nhớ liên phiên chính |
| Knowledge MCP + worker | Truy hồi và vòng đời tri thức | Qdrant là chỉ mục, không thay PostgreSQL làm nguồn chuẩn |

## Công nghệ và đánh đổi

- **FastAPI/Pydantic:** HTTP/WebSocket và hợp đồng dữ liệu có kiểu. Validation schema không bảo đảm nội dung model đúng nghĩa.
- **LangGraph:** biểu diễn các bước xử lý rõ ràng; dễ quan sát điểm đọc context, gọi agent và verify. Loop gọi tool chủ yếu nằm bên trong bước agent, không phải mỗi tool là một node graph riêng.
- **LangChain/agent implementations:** model đề xuất tool theo schema nghiệp vụ. Repo có implementation ReAct và Deep Agent; xem [bộ chọn implementation](../../ai-services/app/agent/implementations/__init__.py) trước khi phát biểu cấu hình đang chạy.
- **MCP/FastMCP:** tách hợp đồng công cụ và quyền theo miền. Đánh đổi là thêm hop mạng, timeout, xác thực và cấu hình.
- **PostgreSQL:** nguồn dữ liệu có giao dịch cho nghiệp vụ, lượt, job và phiên bản. Không nên gọi toàn bộ JSONB là schema quan hệ chuẩn hóa hoàn toàn.
- **Qdrant:** kết hợp vector ngữ nghĩa và sparse keyword; phải kiểm sự khớp giữa chỉ mục và release nguồn.
- **Docker Compose:** đóng gói nhiều service để tái lập trên một máy. Chưa phải bằng chứng autoscale, HA hay Kubernetes production.

## Dữ liệu lưu ở đâu?

Nguồn: [schema runtime/knowledge](../../ai-services/app/bootstrap/schema.sql).

| Nhóm | Ví dụ thực tế | Ý nghĩa |
|---|---|---|
| Lượt và session | `runtime.turns`, `chat_sessions`, `chat_messages` | Lịch sử, danh tính, đầu vào/đầu ra đã lưu |
| Giao dịch | `tool_orders`, `tool_updates`, `tool_callbacks`, `tool_handoffs`, `promo_uses` | Kết quả nghiệp vụ mô phỏng và lượt dùng KM |
| Chống lặp | `tool_operations`, `write_operations` | Gắn thao tác với khóa bền vững |
| Worker bộ nhớ | `langmem_distillation_jobs`, store LangMem | Tác vụ nền và projection profile/episode |
| Xóa trí nhớ | `erasure_requests`, `erasure_suppressions` | Chặn tác vụ trễ tái ghi dữ liệu đã yêu cầu xóa |
| Tri thức | `knowledge.gaps`, `revisions`, `decisions`, `releases`, `active`, `policy_sources` | Vết nguồn, duyệt, bản phát hành và nguồn chuẩn |

## Cách giải thích trong một phút

“Backend chịu trách nhiệm giao tiếp và định danh. Harness nhận một lượt text, lấy ngữ cảnh khách, để model đề xuất tool rồi kiểm chứng câu trả lời. Bốn MCP tách dữ liệu sản phẩm, giao dịch, trí nhớ và chính sách. PostgreSQL giữ trạng thái bền vững; Qdrant hỗ trợ tìm chính sách; worker cập nhật hồ sơ ở nền. Text, voice và đánh giá cùng dùng lõi harness, nhưng mỗi kênh có thêm độ trễ riêng.”

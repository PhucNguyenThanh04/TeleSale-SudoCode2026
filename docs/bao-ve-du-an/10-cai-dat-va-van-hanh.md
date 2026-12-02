# 10 — Cài đặt và vận hành

Các lệnh là runbook cho người vận hành. Biên soạn tài liệu không đồng nghĩa đã chạy stack thành công trên máy này. Không chạy live eval chỉ để kiểm tài liệu.

## Chuẩn bị

- Python 3.12, Docker Engine/Desktop đang chạy, Compose ≥2.20 theo README.
- Lần đầu cần mạng tải image, dependency, tokenizer và model thoại; đủ dung lượng cho model/volume. Repo chưa cung cấp phép đo RAM/VRAM tối thiểu đáng tin cho toàn stack, nên cần thử trên máy trình diễn.
- Có gói `BTC-Data-Vong1-TEAMS` đi kèm. Bộ scenario chạy từ `dataset/dataset_harness_texttotext`.
- Cấu hình khóa LLM và Cloudflare thuộc quyền sử dụng của đội. Không hiển thị `.env` hoặc secret khi trình chiếu.

## Linux / macOS / WSL2

Từ repo root:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
cp -n .env.example .env
python -m pip install -r config/requirements/host.txt
```

Sửa cấu hình cục bộ bằng trình soạn thảo; kiểm `LLM_BASE_URL`, `LLM_MODEL`, `LLM_API_KEY`, `CLOUDFLARE_ACCOUNT_ID`, `CLOUDFLARE_API_TOKEN`. `.env.example` hiện có giá trị dạng credential; không coi chúng là bí mật an toàn để dùng chung và không sao chép vào tài liệu public. Nếu là khóa thật đã công khai, đội cần thu hồi/đổi khóa ở nhà cung cấp.

README cũ nói chỉ cần điền Cloudflare token; khả năng dùng khóa LLM sẵn có không được bảo đảm. Dùng thông tin hợp lệ của đội và ghi lại model thực tế. Compose fallback model khác với giá trị trong file example, nên không đoán model của một run từ tên project.

```bash
docker compose up -d --build
python seed_btc.py --data-dir ./BTC-Data-Vong1-TEAMS
docker compose ps
```

Seed là thao tác ghi dữ liệu và chuẩn bị tri thức; có thể gọi embedding. Chờ seed báo sẵn sàng; trạng thái TCP healthy chưa chứng minh model, dữ liệu và chỉ mục đều dùng được. Model thoại có thể tải lâu ở lần đầu và backend phụ thuộc speech healthy.

## Windows PowerShell

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
if (!(Test-Path .env)) { Copy-Item .env.example .env }
python -m pip install -r config/requirements/host.txt
docker compose up -d --build
python seed_btc.py --data-dir ./BTC-Data-Vong1-TEAMS
docker compose ps
```

Cũng phải kiểm cấu hình trước khi khởi động. Có thể dùng [compose_up.py](../../scripts/compose_up.py) theo workflow cũ, nhưng bộ hướng dẫn chính dùng trực tiếp Docker Compose như README hiện tại.

## Mở demo và cổng mặc định

| Giao diện/service | Địa chỉ host mặc định |
|---|---|
| Chat | `http://127.0.0.1:8000/chat` |
| Voice | `http://127.0.0.1:8000/` |
| Knowledge | `http://127.0.0.1:8000/knowledge` (cần quyền reviewer cho API) |
| AI | `127.0.0.1:18001` → container 8001 |
| MCP Catalog/Order/Memory/Knowledge | `18011/18012/18013/18014` → `8011/8012/8013/8014` |
| PostgreSQL / Qdrant / Speech | `15432` / `16333` / `18110` |

Tài khoản demo mặc định được công bố trong [README](../../README.md): `demo1` / `demo1-btc-2026`, `demo2` / `demo2-btc-2026`. Đây là tài khoản mô phỏng, không dùng như mật khẩu production. Người dùng thường không tự có quyền reviewer.

## Kiểm tra trước khi demo

1. Đăng nhập, mở phiên đúng customer và ngày nghiệp vụ.
2. Gửi một câu hỏi sản phẩm, quan sát câu trả lời và trạng thái memory.
3. Mở phiên mới; kiểm Brief/timeline, xác nhận không đọc lịch sử của người khác.
4. Nếu demo voice, kiểm micro, loa/tai nghe, quyền trình duyệt và ngắt lời.
5. Chỉ giữ log đã che dữ liệu để trình chiếu. Không dùng `docker compose config` không lọc trên màn hình vì có thể in giá trị nhạy cảm.

## Xử lý sự cố

| Triệu chứng | Kiểm đầu tiên | Hướng xử lý |
|---|---|---|
| Web chưa lên | `docker compose ps`, speech/vieneu health | Chờ tải model, đọc log service cụ thể |
| AI 401 | Token nội bộ và đồng nhất secret | Sửa cấu hình, không tắt auth để demo |
| Chat trả lỗi hoặc timeout | AI/LLM endpoint, model, mạng | Kiểm log đã lọc; chuyển bằng chứng ghi hình nếu không khôi phục kịp |
| Policy không trả nguồn | Seed, Cloudflare token, Qdrant, tokenizer/release | Chẩn đoán đúng dependency, không bịa chính sách |
| Memory pending | LangMem worker và model | Chờ job, xem trạng thái; không nói profile đã commit |
| KM “biến mất” | Ngày nghiệp vụ | Dùng ngày kịch bản; thời gian máy hiện tại khác reference date BTC |
| Eval không tìm scenario | Tham số `--scenarios` | Chỉ rõ dataset hiện tại, không dùng mặc định thư mục rỗng |
| Output eval tồn tại | Đường dẫn đầu ra | Chọn tên run mới, không ghi đè chứng cứ |

Ví dụ đọc log cục bộ: `docker compose logs --tail=80 ai` hoặc thay `ai` bằng `langmem-worker`, `mcp-knowledge`, `speech`. Log vẫn có thể chứa dữ liệu, phải rà soát trước khi chia sẻ.

Dừng stack: `docker compose down`. Không thêm `-v` nếu muốn giữ volume. Không dùng SQL xóa lịch sử theo script demo cũ trên dữ liệu cần giữ; rehearsal nên dùng dữ liệu mô phỏng đã thống nhất và ghi nhận trạng thái ban đầu.

# 17 — Bản đồ mã nguồn, thuật ngữ và bằng chứng

## Mở file nào khi giám khảo hỏi?

| Câu hỏi | Điểm bắt đầu |
|---|---|
| Chạy những service nào? | [docker-compose.yml](../../docker-compose.yml), [Dockerfile](../../Dockerfile) |
| Bắt đầu harness ở đâu? | [factory.py](../../ai-services/app/agent/factory.py), [runtime.py](../../ai-services/app/agent/harness/runtime.py) |
| Các node và vòng gọi tool? | [graph.py](../../ai-services/app/agent/graph.py), [agent_nodes.py](../../ai-services/app/agent/harness/agent_nodes.py), [BusinessTools](../../ai-services/app/agent/implementations/business_agent.py) |
| Chọn implementation/model? | [implementations](../../ai-services/app/agent/implementations/__init__.py), [LLM builder](../../ai-services/app/infarstructure/llm.py), [Settings](../../ai-services/app/configs.py) |
| Định danh khách? | [session_identity.py](../../ai-services/app/agent/harness/session_identity.py), [backend auth](../../backend/app/auth.py) |
| Quyền ghi? | [authorization.py](../../ai-services/app/agent/harness/authorization.py), [write_authorization.py](../../ai-services/app/mcp_servers/mcp_order/write_authorization.py) |
| Kiểm câu trả lời? | [checks.py](../../ai-services/app/agent/guardrails/checks.py), [semantic_grounding.py](../../ai-services/app/agent/guardrails/semantic_grounding.py) |
| Context, Brief? | [context.py](../../ai-services/app/agent/harness/context.py), [brief.py](../../ai-services/app/schemas/brief.py) |
| Lưu/trích memory? | [memory service](../../ai-services/app/mcp_servers/mcp_memory/services/memory.py), [worker](../../ai-services/app/mcp_servers/mcp_memory/distiller_worker.py), [fact review](../../ai-services/app/agent/memory/fact_review.py) |
| Database? | [schema.sql](../../ai-services/app/bootstrap/schema.sql), [grants](../../ai-services/app/bootstrap/mcp_grants.sql) |
| Hybrid RAG? | [qdrant.py](../../ai-services/app/mcp_servers/mcp_knowledge/repos/qdrant.py), [knowledge.py](../../ai-services/app/mcp_servers/mcp_knowledge/services/knowledge.py), [policy-runtime.json](../../config/policy-runtime.json) |
| Duyệt/publish tri thức? | [lifecycle](../../ai-services/app/knowledge/services/lifecycle.py), [publish](../../ai-services/app/knowledge/services/publish.py), [API reviewer](../../backend/app/api/knowledge.py) |
| UI chat/voice? | [chat.js](../../frontend/chat.js), [call.js](../../frontend/call.js), [audio.js](../../frontend/audio.js) |
| ASR offline/serving? | [asr.py](../../speech/asr.py), [serving/models.py](../../speech/serving/models.py) |
| Entry point nộp BTC? | [seed_btc.py](../../seed_btc.py), [run_eval.py](../../run_eval.py), [run_knowledge_eval.py](../../run_knowledge_eval.py) |
| Extractor/scorer? | [extractor.py](../../ai-services/eval_harness/extractor.py), [reference_eval.py](../../BTC-Data-Vong1-TEAMS/eval/reference_eval.py) |

Không cần mở toàn file lớn trên sân khấu. Tìm tên hàm/field theo câu hỏi, chỉ ranh giới input → kiểm tra → output. Tên thư mục `infarstructure` là cách viết thực tế trong repo.

## Kiểm thử sẵn có nên biết

| Chủ đề | Ví dụ file kiểm thử trong repo |
|---|---|
| Authorization | [test_authorization_generalization.py](../../ai-services/test/test_authorization_generalization.py) |
| Memory / erasure | [test_langmem_admission.py](../../ai-services/test/test_langmem_admission.py), [test_memory_erasure_workflow.py](../../ai-services/test/test_memory_erasure_workflow.py) |
| Policy / release | [test_policy_bm25.py](../../ai-services/test/test_policy_bm25.py), [test_policy_publish.py](../../ai-services/test/test_policy_publish.py) |
| Voice/playback | [test_voice_playback.py](../../ai-services/test/test_voice_playback.py), [test_voice_interruptions.py](../../backend/test/test_voice_interruptions.py) |
| Đóng gói | [test_btc_submission_compose.py](../../test/test_btc_submission_compose.py), [test_btc_eval_cli.py](../../test/test_btc_eval_cli.py) |

Liệt kê file chứng minh repo có các bài kiểm tra; không phải tuyên bố chúng đã chạy pass trong lần soạn tài liệu. Thay đổi chỉ ở Markdown nên kiểm tra tập trung vào nội dung, nguồn, số liệu và liên kết; không chạy full test suite hay live benchmark.

## Sổ bằng chứng

| Mã | Nguồn | Trạng thái khi biên soạn | Dùng cho |
|---|---|---|---|
| E01 | Commit `95ee5c21f3af761bc02c23e4c7ea315600ee418b` | Đọc HEAD; checkout sạch trước thêm tài liệu | Mốc mã nguồn được mô tả |
| E02 | `dataset/dataset_harness_texttotext/TEAM-*.json` | Parse trực tiếp: 48/118/323/38 | Quy mô dataset, không phải kết quả model |
| E03 | `docs/bao-cao-danh-gia.md` | Đọc báo cáo; thiếu trace gốc trong checkout | Số hội thoại lịch sử và 10 lỗi |
| E04 | `docs/btc-m1-slides.md` | Slide lịch sử có khác biệt thời điểm với E03 | Cặp đối chứng, số ASR 120 file được báo cáo |
| E05 | `results-rag/e2e-02`, `e2e-judge-02`, nhãn người | Đã replay `rag_eval score`, exit 0 | Tái tính metric RAG |
| E06 | `results-rag/e2e-score-03/report.json` | So sánh object JSON toàn bộ bằng report mới: bằng nhau | Xác nhận số RAG, provenance, calibration |
| E07 | `speech/asr-benchmark-report.html` | Đọc bảng và giới hạn; không chạy ASR | Số proxy BTC/Team22 ngày 10/11 |
| E08 | Gói BTC: README/điều chỉnh/giải đáp/scorer | Đọc nguồn local đi kèm dự án | Yêu cầu, công thức, phạm vi mô phỏng |
| E09 | Manifest dataset đội | SHA-256 khớp 48/48 scenario, 1/1 metadata, 28/28 tệp BTC được kê | Tính toàn vẹn nguồn, không thay thẩm định nhãn |

Replay E05 đã chạy bằng `ai-services/.venv/bin/python`, đầu ra tạm `/tmp/telesale-docs-rag-gwsrj4u0/score` ngày 01/12/2026. Đây là vị trí kiểm tra tạm có thể bị dọn; nguồn bền vững là artifact gốc đã liên kết. Lệnh tái lập chuẩn nằm ở [chương đánh giá](08-du-lieu-va-danh-gia.md).

## Những nguồn cũ/thiếu phải phân biệt

| Vấn đề kiểm tra được | Cách xử lý trong bộ mới |
|---|---|
| `docs/btc-m1-evaluation-report.md` được report liên kết nhưng không tồn tại | Dùng số như báo cáo lịch sử, không tạo liên kết giả |
| `results-submission/btc-eval/` không có trong checkout | Không tuyên bố đã replay điểm chat |
| Report trỏ `/home/thanh-phuc/test_final/TeleSale-SudoCode2026/...` | Không giả định checkout khác là artifact của mã hiện tại |
| `eval/scenario_final/` tồn tại nhưng không có scenario JSON | Lệnh mới luôn dùng `dataset/dataset_harness_texttotext` |
| README dataset còn nhắc `docs/evaluation/...` và đường dẫn bố cục cũ | Xem là ghi chú lịch sử, dùng bản đồ nguồn hiện có |
| `dataset/dataset_ASR/` chỉ có `link_drive.txt` | Không tuyên bố đã kiểm audio 120 file |
| Slide cũ nói K1 chưa hoàn tất, report sau có K0/K1 | Ghi riêng mốc và dùng report sau cho bảng K0/K1 |
| `ai-services/docs/text-harness-contract.md` nói một số controller/fallback đã bỏ | Code hiện tại vẫn có heuristic/fallback; tài liệu mới ưu tiên mã |
| ASR HTML và slide 120 file khác dataset/run | Giữ riêng bảng, không chọn số tốt nhất rồi bỏ bối cảnh |

Không sửa hoặc xóa tài liệu nộp cũ trong lần tổng hợp để tránh thay đổi dấu vết của bản đã nộp. Bản mới giải thích rõ các khác biệt.

## Thuật ngữ để trả lời nhanh

| Thuật ngữ | Nghĩa trong dự án |
|---|---|
| Harness | Lớp điều phối và kiểm soát vòng đời một lượt agent |
| Session / turn / customer | Một phiên / một lượt / chủ thể liên phiên |
| Grounding | Gắn khẳng định với bằng chứng phù hợp |
| Receipt | Kết quả xác nhận của thao tác nghiệp vụ |
| Idempotency | Cùng thao tác được gửi lại không tạo thêm hiệu ứng ngoài ý muốn |
| Replay | Phát lại kết quả đã lưu hoặc chấm lại artifact; nói rõ loại replay |
| Projection | Dạng dữ liệu đã xử lý từ nguồn để phục vụ đọc |
| TTL / revision | Hạn dùng / phiên bản cập nhật |
| Dense / sparse / RRF | Vector ngữ nghĩa / biểu diễn từ khóa / gộp thứ hạng |
| Release / manifest | Phiên bản tri thức / danh mục và hash để kiểm nguồn |
| PII | Thông tin định danh cá nhân cần được bảo vệ |
| Ablation | Thay một thành phần có kiểm soát để đánh giá đóng góp |
| Regression | Ca/chỉ số xấu đi sau thay đổi |
| p95 | Mốc phân vị 95%, không phải thời gian tối đa |
| TTFT / Total / TTFA | Đến phần text đầu / toàn câu / audio đầu, theo ranh giới đo |

## Gói bằng chứng nên mang tới buổi thi

Commit bản nộp, bộ scenario/manifest, hai trace đối chứng và report, scorer BTC tương ứng, release/hash, RAG artifacts, score ASR cùng cấu hình/audio có quyền sử dụng, clip demo được ghi nhãn, bảng chi phí có nguồn. Nếu thiếu, nêu thiếu; không tự tạo trace hoặc nhãn để khớp con số.

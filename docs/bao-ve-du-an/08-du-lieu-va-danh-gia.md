# 08 — Dữ liệu và phương pháp đánh giá

## Bản đồ dataset

| Nguồn | Nội dung | Mức chứng minh |
|---|---|---|
| [Gói BTC](../../BTC-Data-Vong1-TEAMS/README.md) | Catalog, inventory theo ngày, promotions, CRM, policy, schemas, scorer | Nguồn chuẩn chung theo bản đóng gói |
| [Dataset đội](../../dataset/dataset_harness_texttotext/) | 48 file `TEAM-*.json`, 118 calls, 323 customer turns, 38 hard cases | Đếm trực tiếp khi biên soạn |
| [Public sample](../../BTC-Data-Vong1-TEAMS/test_set/public_sample/) | 7 kịch bản mẫu | Dùng kiểm định dạng/lệnh chạy, không thay test ẩn |
| [RAG QA](../../BTC-Data-Vong1-TEAMS/rag/qa_labeled.json) | 60 câu, 6 nhóm | Đo retrieval và trả lời có nguồn |
| [Held-out nguồn](../../eval/held_out/) | 20 kịch bản nguồn bổ sung | Không gọi bộ gộp cuối là test độc lập |
| [ASR](../../dataset/dataset_ASR/) | Hiện chỉ có chỉ dẫn tải | Cần audio và ground truth để chấm mới |

README BTC mô tả 40 sản phẩm, 96 biến thể, 14 KM, 50 khách, có bẫy thời gian và dùng chung số điện thoại. Đây là số được công bố trong gói BTC, không phải lượng dữ liệu khách thật đã triển khai.

Dataset đội có `calls` là object theo `call_1`, `call_2`…, mỗi call có các câu khách viết sẵn và kỳ vọng. Các kịch bản bổ sung từng dùng cho phát triển; “held-out” trong tên thư mục không đủ chứng minh độc lập ở bộ cuối. TEAM-46 chứa transcript nhiễu tổng hợp, không phải thí nghiệm WER.

Đã kiểm SHA-256 theo `_manifest.json`: **48/48 scenario, 1/1 metadata và 28/28 tệp BTC được kê trong manifest đều khớp**. Điều này chứng minh file hiện tại khớp manifest, không chứng minh nhãn đúng hoặc dataset độc lập.

## Dữ liệu được tạo và gán nhãn như thế nào?

Kịch bản text mô tả persona, khách, ngày/độ trễ giữa phiên, câu khách, điều kiện thành công, thông tin không nên hỏi lại và ground truth. `_source_map.json` giữ đối chiếu nguồn; các phần metadata bắt đầu bằng `_` không phải kịch bản để tính số ca. Có supplemental checks và yêu cầu ngữ nghĩa ngoài scorer BTC; thiếu đánh giá ngữ nghĩa không được tự coi là pass.

Đường audio có [các dialogue JSON](../../speech/dialogues/), công cụ `validate` kiểm nội dung/giá theo BTC, `synth` sinh âm thanh và ground truth/segments, cùng cấu hình giọng và xử lý kênh/nhiễu. Các engine hỗ trợ là khả năng của code, không chứng minh mọi dataset đã dùng cùng engine. Bảng ASR phải ghi đúng tập, giọng, nhiễu và quy tắc chuẩn hóa của run.

Khi được hỏi chất lượng nhãn: nêu ai viết/rà nhãn theo manifest, kiểm nhất quán với catalog/policy bằng công cụ, rồi thừa nhận thiếu đánh giá độc lập nếu chưa có. Dữ liệu tổng hợp giúp bao phủ ca biên nhưng không thay thế phân bố khách thật.

## Full và baseline

`baseline_no_memory` tắt truy xuất bộ nhớ giữa các phiên, vẫn giữ lịch sử trong phiên. `full` bật bộ nhớ liên phiên. Để so sánh có kiểm soát cần cùng model, tham số, seed, dữ liệu, kịch bản, ngày nghiệp vụ, release tri thức và môi trường. Không dùng baseline của một run làm đối chứng nhân quả cho mọi Full chạy sau.

Seed có thể giúp tái lập nhưng không bảo đảm API model luôn trả cùng câu. Cần lưu model/config, trace hash, release ID, execution health và phiên bản scorer. Nếu chỉ thay memory thì kết luận mới sát tác động của memory; thay cả tri thức/model/harness thì có biến nhiễu.

## Công thức và giới hạn scorer BTC

Nguồn: [reference_eval.py](../../BTC-Data-Vong1-TEAMS/eval/reference_eval.py).

| Metric | Cách hiểu đúng |
|---|---|
| RQR ↓ | Câu hỏi thừa / tổng câu hỏi agent **trong calls có `must_not_ask`**; câu xác nhận lặp cùng slot từ lần hai tính thừa |
| CCR ↑ | Slot bắt buộc carry-over đã xuất hiện qua `facts_used`/tham số tool so với tổng slot yêu cầu; không phải điểm hiểu ngữ nghĩa toàn bộ lịch sử |
| TSR ↑ | Kịch bản đạt các điều kiện success trong scorer / tổng kịch bản; tool/args và nội dung có thể cùng quyết định |
| HR ↓ | Claim sai / claim đối chiếu được với ground truth; tách giá/KM; claim không có nhãn không vào mẫu số |
| Turn count | Độ dài trace; bộ câu khách cố định không tự chứng minh hội thoại ngắn hơn ngoài đời |
| Calls-to-Close | Số thứ tự call có `order.create`, trung bình trên kịch bản có chốt theo scorer; cần xem receipt khi đánh giá nghiệp vụ thật |
| p95 | Phân vị theo implementation BTC trên toàn lượt phù hợp, bỏ warm-up theo runner; tối thiểu 100 lượt theo hướng dẫn BTC |

Extractor do đội sinh `questions[]`/`claims[]`. Bỏ sót câu hỏi/claim có thể làm RQR/HR nhìn tốt giả tạo. BTC yêu cầu chấm tay ngẫu nhiên 20 lượt; xem [extractor](../../ai-services/eval_harness/extractor.py). HR=0% chỉ có nghĩa không thấy sai trong tập claim được chấm của run đó.

## Lệnh tái lập cho người vận hành

Các lệnh chạy Full/Baseline bên dưới **gọi model và ghi dữ liệu đánh giá**. Chỉ thực hiện khi đã chủ động chuẩn bị tài nguyên; chúng không được chạy trong lần biên soạn tài liệu này. Từ repo root, sau cài đặt/seed và kích hoạt venv:

```bash
python run_eval.py --scenarios ./dataset/dataset_harness_texttotext --config baseline_no_memory --out ./results-submission/defense-run/baseline.jsonl
python run_eval.py --scenarios ./dataset/dataset_harness_texttotext --config full --out ./results-submission/defense-run/full.jsonl
python ./BTC-Data-Vong1-TEAMS/eval/reference_eval.py --scenarios ./dataset/dataset_harness_texttotext --trace ./results-submission/defense-run/full.jsonl --baseline ./results-submission/defense-run/baseline.jsonl --out ./results-submission/defense-run/btc_score.json
```

Dùng tên đầu ra mới cho mỗi lần. Trước khi chấm, hai `.report.json` phải `status=completed`, `execution_health=healthy`, cùng `knowledge_release_id`. Không dựa vào exit code đơn lẻ nếu trace bị thiếu. `run_eval.py` mặc định seed 7; ghi rõ nếu đổi.

Chấm lại RAG đã lưu **offline**, không tạo câu trả lời mới, chạy từ repo root:

```bash
PYTHONPATH=ai-services python -m rag_eval score --run ./results-rag/e2e-02 --judgments ./results-rag/e2e-judge-02 --human-labels ./results-rag/human_labels-e2e-02.json --out ./results-submission/rag-defense-replay
```

`rag_eval run` và `judge` là tác vụ live khác với `score`. Replay chỉ tái tính metric từ artifact, không xác nhận model sẽ lặp lại điểm đó ở lần chạy mới.

## Mẫu nhật ký một thí nghiệm

Ghi: commit; thời điểm; scenario path/hash; model và tham số; seed; release/hash; môi trường máy; cấu hình Full/baseline; số ca/lượt; trạng thái run; trace/scorer path; warm-up; metric và mẫu số; mẫu chấm tay extractor; lỗi còn lại. Không điền giá trị chưa có bằng 0.

# 09 — Kết quả và cách diễn giải

## Đọc bảng theo nguồn

**Hội thoại:** các số dưới được tổng hợp từ [báo cáo hiện có](../bao-cao-danh-gia.md) và [slide lịch sử](../btc-m1-slides.md). Checkout không có trace hội thoại `results-submission/btc-eval/` hay `docs/btc-m1-evaluation-report.md`, nên lần biên soạn này không xác minh lại điểm hội thoại từ trace. Không gọi các bảng này là kết quả live mới hoặc điểm chính thức BTC.

### A. Cặp Baseline–Full được báo cáo là cùng run

Run lịch sử `20261127T113656Z-0cb1b876`, 48 kịch bản; nguồn báo cáo mô tả cùng model, seed và release.

| Metric | Baseline | Full | Cách nói |
|---|---:|---:|---|
| RQR ↓ | 26,6% | 3,0% | Giảm 88,7% tương đối theo số làm tròn |
| CCR ↑ | 13,5% | 65,6% | Tăng 52,1 điểm phần trăm |
| TSR ↑ | 62,5% | 81,2% | Tăng 18,7 điểm phần trăm theo bảng báo cáo |
| HR giá/KM ↓ | 0,0% | 0,0% | Không có claim giá/KM sai trong phần được scorer chấm |
| Lượt/kịch bản | 6,73 | 6,73 | Câu khách cố định, không suy ra giảm lượt thực tế |

`(26,6 − 3,0) / 26,6 × 100 ≈ 88,7%`. Đừng nhầm mức giảm 23,6 **điểm phần trăm** với giảm 88,7 **phần trăm tương đối**. Tỷ lệ làm tròn có thể làm chênh lệch khác kết quả tính trực tiếp từ phân số.

### B. Hai Full K0 và K1 ở đợt đo sau

| Chỉ số | K0 | K1 |
|---|---:|---:|
| RQR | 1,9% (1/53) | 2,1% (1/48) |
| CCR | 69,8% (67/96) | 63,5% (61/96) |
| TSR | 79,2% (38/48) | 81,2% (39/48) |
| TSR ca khó | 76,3% (29/38) | 78,9% (30/38) |
| HR tổng | 8,2% (8/98) | 0,0% (0/86) |
| HR giá/KM | 0,0% (0/65) | 0,0% (0/62) |
| Guardrail violations theo scorer | 0 | 0 |
| TTFT p50 / p95 | 2.591 / 5.126 ms | 2.590 / 5.046 ms |
| Total p50 / p95 | 2.591 / 5.126 ms | 2.590 / 5.046 ms |
| Brief p50 / p95 | 167 / 285 ms | 159 / 261 ms |

K0 run `704c7426-1d2b-4ca3-b703-50e26675cb77`, release `policy-79dd0a921214cb762c5e4514232d9522`. K1 run `4b2a6781-cf37-47d0-a584-ae86b198a553`, release `policy-0dda84a377d562a2f63c2fc972316929`.

K1 đạt thêm TEAM-25 và TEAM-43, mất TEAM-35: tổng cộng tăng một ca. CCR giảm 6,3 điểm phần trăm; RQR tăng dù tử số vẫn 1 vì mẫu số giảm. Hai lần chạy chưa đủ chứng minh cải tiến có ý nghĩa thống kê hoặc do riêng Knowledge Gap Loop. Báo cáo ghi 0 lượt retrieval FAQ `KG-` và 34 lần `policy.search` ở mỗi run.

### C. Đối chiếu ngưỡng

| Tiêu chí | Kết luận theo báo cáo |
|---|---|
| RQR giảm ≥40% | Cặp đối chứng A ghi nhận đạt |
| TSR ≥70% | K0/K1 ghi nhận đạt |
| HR giá/KM ≤5% | K0/K1 ghi nhận đạt |
| Total p95 ≤8.000 ms | K0/K1 ghi nhận đạt |
| Call Brief ≤5.000 ms | K0/K1 ghi nhận đạt |
| TTFT p95 ≤3.000 ms | **Chưa đạt** |
| TTFA M2 ≤2.500 ms | Không có phép đo trong hai run trên |

Đạt các chỉ số chọn lọc không thay thế toàn bộ nghiệm thu M1/M2. Brief cần khai báo precomputed parts và ranh giới đo đúng theo [hướng dẫn BTC](../../BTC-Data-Vong1-TEAMS/eval/huong-dan-do-latency.md).

## D. RAG có artifact và đã replay

Nguồn: [report JSON](../../results-rag/e2e-score-03/report.json), [report Markdown](../../results-rag/e2e-score-03/report.md). Ngày biên soạn đã chạy `rag_eval score` trên run/judgments/nhãn người đã lưu, exit 0; JSON mới bằng JSON cũ khi parse toàn bộ.

| Metric | Kết quả | Phạm vi |
|---|---:|---|
| Coverage | 60/60, 0 execution failed | Bộ QA của run RAG |
| BTC Recall@3 / @5 | 84,7% / 91,5% | Any-hit cấp câu hỏi, không phải tỷ lệ mọi gold chunk |
| Multi-hop full recall@3 / @5 | 41,7% / 50,0% | Cần đủ các đoạn cho câu đa bước |
| Abstain unanswerable | 12,5% | Điểm yếu, cao hơn mới tốt ở nhóm này |
| Abstain restricted | 100% | Theo business judge ở tập restricted |
| False abstain | 4,3% | Từ chối nhầm câu có thể trả lời |
| Correctness | 0,90 (60 câu) | Theo bộ chấm câu trả lời của run |
| Version accuracy | 1,00 (6 câu) | Mẫu nhỏ |
| Numeric accuracy | 0,75 (4 câu) | Mẫu nhỏ |
| Restricted leakage | 0,00 (5 câu) | Không suy ra mọi tình huống đều an toàn |
| Faithfulness | 0,9785 (52 câu) | Không đồng nghĩa factual F1 |
| Factual correctness F1 | 0,4355 (60 câu) | Đọc cùng faithfulness để thấy thiếu/sai nội dung |
| Judge–human agreement | 96,67%, κ≈0,839 (30 mẫu) | Nhãn trong repo ghi reviewer thanh-phuc, blind stratified review |

Generator và judge của run đều ghi `gemma4:31b`; có nguy cơ thiên lệch chung. Có nhãn người trong artifact không có nghĩa đã có hội đồng thẩm định độc lập. Replay xác minh tính toán, không thẩm định lại ngữ nghĩa nhãn hoặc độ tin cậy của model.

## Bốn câu nên thuộc

1. “Kết quả đối chứng cho thấy lợi ích bộ nhớ trên bộ test của đội; trace gốc cần mang kèm khi bảo vệ để kiểm tra trực tiếp.”
2. “K1 tăng một ca thành công nhưng CCR giảm; nhóm báo cả cải thiện và hồi quy.”
3. “RAG có Recall@5 cao, song full recall đa bước chỉ 50% và từ chối câu thiếu dữ kiện còn yếu.”
4. “TTFT chưa đạt; duyệt trước khi phát là một nguyên nhân kiến trúc, chưa phải lý do miễn ngưỡng.”

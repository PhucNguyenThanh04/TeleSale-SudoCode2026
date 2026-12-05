# TeleSale SudoCode 2026 — Tờ ôn phản biện hệ thống

**Giới thiệu trong 20 giây.** TeleSale tư vấn qua chat và thoại bằng cùng một Agent Harness. LLM hiểu yêu cầu và đề xuất công cụ. Harness kiểm quyền trước thao tác ghi và kiểm câu trả lời trước khi phát. Bộ nhớ giúp tiếp nối từng khách qua nhiều phiên, còn RAG cung cấp chính sách theo nguồn và ngày áp dụng.

## Vẽ được luồng một lượt

```text
Chat hoặc thoại → Backend (thoại qua VAD/ASR) → Agent Harness
  accept → retrieve_context → run_agent ↔ MCP tools → verify
  → trả text hoặc phát TTS → commit_turn qua Memory MCP → PostgreSQL
      ├─ runtime.turns                     → lịch sử đã lưu
      ├─ runtime.langmem_distillation_jobs → LangMem worker
      └─ knowledge.events + knowledge.jobs → Knowledge worker
```

**Bốn MCP.** Catalog tra CRM, sản phẩm, giá và tồn kho. Order xử lý đơn, lịch gọi lại và bàn giao. Memory đọc và ghi lịch sử, facts, episodes. Knowledge tra chính sách bằng hybrid search (dense + BM25, hợp thứ hạng bằng RRF). Nguồn và phiên bản chính sách nằm trong PostgreSQL, chỉ mục phục vụ truy hồi nằm trong Qdrant. [Kiến trúc và luồng Harness](../tai-lieu-kien-truc.md)

## Những câu giám khảo dễ hỏi

| Câu hỏi | Ý trả lời |
|---|---|
| **LLM gọi tool được rồi, vì sao cần Harness?** | LLM đề xuất hành động. Nếu khách nói “để chị hỏi chồng”, Harness kiểm lời khách và chặn quyền ghi trước khi gọi tạo đơn. Order MCP kiểm lại giá và tồn kho. Bước verify cuối lượt dùng biên nhận để kiểm câu xác nhận gửi khách. |
| **Phiên đầu có tư vấn được khi chưa có hồ sơ?** | Có. Agent dùng lời khách, lịch sử trong phiên và kết quả tool. Working giữ lời khách và bằng chứng theo lượt. Episode ghi diễn biến theo phiên. Profile giữ facts theo khách và phạm vi. Call Brief được dựng khi đọc cho khách quay lại đủ điều kiện. |
| **Hai worker lấy nội dung của agent bằng cách nào?** | Khi commit lượt, Memory MCP ghi hội thoại và xếp job đủ điều kiện trong cùng giao dịch. Hai worker là container Python chạy nền, cùng truy cập PostgreSQL. Mỗi worker tự lấy job từ hàng đợi của mình. |
| **LangMem chưng cất từng lượt hay đợi xong phiên?** | Theo từng lượt đã lưu của khách có `customer_id`. Job dẫn về lượt nguồn và mang bằng chứng tool. Worker đọc tối đa **5 lượt gồm lượt nguồn** để hiểu ngữ cảnh, gọi LLM, kiểm bằng chứng, rồi cập nhật facts và episode theo phiên. `turn_saved=true` và `pending` có thể xuất hiện cùng lúc. |
| **Knowledge worker tự đổi chính sách được không?** | Worker lấy sự kiện từ feedback, eval hoặc tín hiệu như `no_evidence`. Mặc định nó phân loại theo tín hiệu và đối chiếu từ khóa với nguồn công khai. Nó có thể tạo gap và bản nháp. Nội dung dùng khi tư vấn phải qua duyệt và kích hoạt release. |
| **Đơn đã tạo nhưng mất kết nối thì sao?** | Kiểm bản ghi thao tác ghi trước khi thử lại. Yêu cầu gửi lại cùng ID và nội dung có thể phát lại câu trả lời đã lưu nếu có. Nếu giao dịch đã ghi mà thiếu câu trả lời, cần phục hồi hoặc tra đơn trước khi xác nhận với khách. |
| **Khách ngắt lời giữa câu xác nhận thì sao?** | Thoại dùng xác nhận playback để lưu phần phản hồi đã phát. Biên nhận tool ghi riêng sự kiện nghiệp vụ. Hai dữ kiện cho biết giao dịch đã xảy ra và khách đã nghe đến đâu. |

Nguồn đọc sâu [Memory và định danh](04-bo-nho-va-dinh-danh.md) · [Giao dịch](05-mcp-cong-cu-va-giao-dich.md) · [Knowledge Gap Loop](06-rag-va-vong-tri-thuc.md) · [Thoại](07-asr-va-thoai.md).

## Cách bảo vệ kết quả đo

- **Memory giúp gì?** So Full và Baseline trên cùng kịch bản, model, cấu hình và bản chính sách, thay quyền đọc memory liên phiên. Đo tỷ lệ hỏi lặp (RQR), dùng lại ngữ cảnh (CCR) và hoàn thành tác vụ (TSR). Báo cáo lịch sử ghi RQR **26,6% → 3,0%**, giảm **88,7% tương đối**. Trace gốc hội thoại của run này thiếu trong checkout.
- **RAG mạnh, yếu ở đâu?** Recall@5 **91,5%** đo tìm được ít nhất một nguồn đúng, còn tỷ lệ tìm đủ nguồn cho câu đa bước là **50%**. Ca Q57 có báo giá tham chiếu khác đáp án bộ chấm. Kiểm nguồn quy tắc, dữ liệu giá và đường gọi tool thực tế trước khi quy lỗi. Trace Q57 dùng tool tham chiếu của bộ eval.
- **Đã đạt độ trễ và M2 chưa?** K1 ghi TTFT p95 **5.046 ms**, cao hơn ngưỡng **3.000 ms**. TTFA cần đo riêng trên luồng audio thực tế từ khi khách dừng nói đến audio đầu tiên. WER offline dùng pipeline khác với ASR đang phục vụ trong Compose.

Khi trả lời, chốt **kết luận → bằng chứng → giới hạn → phép thử tiếp theo**. [Kết quả và phạm vi đo](09-ket-qua-va-cach-dien-giai.md) · [Trace RAG Q57](../../results-rag/e2e-02/trace.jsonl#L57)

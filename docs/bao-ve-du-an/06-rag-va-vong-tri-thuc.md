# 06 — RAG và vòng cải tiến tri thức

## Dữ liệu chính sách có những bẫy gì?

Gói BTC mô tả 14 tài liệu, 99 mục/chunk `[XX-nn]`, trong đó có bản hết hiệu lực, nội dung nội bộ, lịch nghỉ, bảng thông số và nội dung gây nhiễu. “99 chunk nguồn” không nhất thiết là số vector cuối cùng sau biến đổi/release. Trả lời đúng cần đúng đoạn, đúng sản phẩm, đúng ngày và đúng phạm vi công khai.

Ví dụ đơn cũ có thể cần điều kiện của bản chính sách cũ; tài liệu nhập hàng chứa thông tin nhạy cảm không được trả nguyên văn. Không thể chỉ chọn tài liệu có ngày mới nhất hoặc đoạn gần nghĩa nhất.

## Pipeline truy hồi

```mermaid
flowchart LR
    Q[Câu hỏi + ngữ cảnh đơn / ngày] --> E[Embedding dense + BM25 sparse]
    E --> I[Qdrant hybrid / RRF]
    I --> V[Kiểm release, hash, nguồn và quyền]
    V --> C[Đoạn chính sách kèm điều kiện]
    C --> A[Agent soạn câu]
    A --> G[Verify bằng chứng]
```

Nguồn: [index hybrid](../../ai-services/app/mcp_servers/mcp_knowledge/repos/qdrant.py), [knowledge service](../../ai-services/app/mcp_servers/mcp_knowledge/services/knowledge.py), [cấu hình policy](../../config/policy-runtime.json).

| Cấu hình hiện tại | Giá trị / ý nghĩa |
|---|---|
| Dense model | Cloudflare `@cf/baai/bge-m3` |
| Vector | 1.024 chiều, chuẩn hóa L2, cosine |
| Sparse | BM25, tokenizer `unicode-nfc-v1`, k1=1,2; b=0,75 |
| Candidate | 30 dense + 30 sparse; giới hạn cứng cấu hình 20 |
| Fusion | Reciprocal Rank Fusion trong Qdrant |
| Nguồn chuẩn | PostgreSQL + release manifest, hash nội dung/nguồn |
| Trạng thái cấu hình | `relevance_verified=false`; không gọi threshold là đã hiệu chuẩn |

Dense hỗ trợ cách diễn đạt khác nhau; sparse giữ lợi thế với mã, tên và từ khóa. RRF kết hợp thứ hạng; không phải bằng chứng đang dùng một cross-encoder reranker. Policy release được ghim trong lượt tra cứu để tránh pha trộn nguồn giữa các lần tool trong cùng lượt.

## Knowledge Gap Loop

```mermaid
flowchart LR
    F[Feedback / trace] --> G[Gap có nguồn]
    G --> D[Bản nháp revision]
    D --> R[Người duyệt / quyền reviewer]
    R --> T[Kiểm nguồn và hồi quy]
    T --> P[Publish release K1]
    P --> E[Đánh giá lại, so K0]
    E --> F
```

Nguồn: [lifecycle](../../ai-services/app/knowledge/services/lifecycle.py), [publish](../../ai-services/app/knowledge/services/publish.py), [regression](../../ai-services/app/knowledge/services/regression.py), [UI knowledge](../../frontend/knowledge.html).

Đây là quản trị tri thức có duyệt, không phải tự học trọng số LLM. Feedback không tự thành chính sách có hiệu lực; cần nguồn và quyết định phát hành. Release/hash giúp truy lại “câu trả lời này dùng bộ tri thức nào”. Nhánh release/rollback phải kiểm các điều kiện đang có, không mặc định mọi thay đổi đều an toàn để đảo ngược.

## Bằng chứng và giới hạn hiện có

RAG độc lập có 60/60 ca và replay offline khớp report đã lưu. Recall@5=91,5% nhưng multi-hop full recall@5=50%; tìm được một phần nguồn không đủ trả lời câu nhiều điều kiện. Abstain trên unanswerable chỉ 12,5%, là điểm yếu cần nêu thẳng.

K0/K1 hội thoại được báo cáo TSR tăng một ca, nhưng CCR giảm. Báo cáo còn ghi **0 lượt truy xuất FAQ có mã `KG-`** ở cả hai lượt. Vì vậy chỉ nói “quan sát được chênh lệch sau release”; chưa kết luận phần FAQ bổ sung là nguyên nhân trực tiếp làm điểm tăng.

Câu trả lời mẫu: “Nhóm có pipeline phát hiện và duyệt gap, có phiên bản phát hành và đo lại. Tuy nhiên hiệu quả nội dung bổ sung chưa được tách riêng bằng ablation; nhóm giữ kết luận ở mức quan sát theo run.”

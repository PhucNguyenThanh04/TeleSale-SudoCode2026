# 14 — Câu hỏi phản biện và câu trả lời gợi ý

Học ý chính, không học thuộc từng chữ. Trả lời ngắn trước; nếu giám khảo hỏi sâu, mở file tương ứng ở [bản đồ mã nguồn](17-ban-do-ma-nguon-va-bang-chung.md).

## Bài toán và đóng góp

### 1. Dự án khác chatbot FAQ ở đâu?

Hệ thống có định danh và bộ nhớ liên phiên, dữ liệu nghiệp vụ theo ngày, tool ghi giao dịch và kiểm chứng biên nhận. FAQ chỉ là một phần tri thức. Điểm khác biệt phải được demo bằng phiên quay lại và hành động thật trong môi trường mô phỏng.

### 2. Điểm mới do nhóm làm là gì?

Tích hợp và kiểm soát xuyên suốt giữa hội thoại, memory, tool, tri thức và eval. Nhóm sử dụng các framework/model nền; không nhận chúng là thuật toán tự phát minh hoặc tuyên bố mới toàn cầu khi chưa có nghiên cứu so sánh.

### 3. Vì sao không chỉ nhét toàn bộ lịch sử vào prompt?

Lịch sử dài tốn context, chứa dữ kiện cũ và mâu thuẫn. Profile/episode giúp chọn ngữ cảnh có nguồn và phạm vi, nhưng hệ thống vẫn giữ lượt nguồn để kiểm lại. Summarization có thể mất chi tiết nên cần giới hạn, source reference và xử lý thiếu context.

### 4. Có dùng dữ liệu khách thật không?

Bộ đánh giá của đội và CRM BTC phục vụ mô phỏng; slide mô tả dữ liệu tổng hợp. Không có bằng chứng triển khai với khách thật trong bộ tài liệu. Không lấy số điện thoại seed làm dữ liệu liên hệ ngoài đời.

### 5. Đã đạt M1/M2 chưa?

Các báo cáo ghi nhận đạt một số ngưỡng M1, nhưng TTFT chưa đạt. Repo có code thoại và các thành phần M2, song chưa đủ bằng chứng TTFA/concurrency/simulator trên bộ cuối để nhận toàn bộ M2. Phải tách có tính năng với đã nghiệm thu.

## Kiến trúc và agent

### 6. Vì sao tách bốn MCP?

Tách theo miền dữ liệu và quyền: Catalog, Order, Memory, Knowledge. Order kiểm tại nơi ghi; dịch vụ khác có hợp đồng riêng. Đánh đổi là thêm latency mạng và vận hành. Một hệ nhỏ hơn có thể dùng monolith, nhưng bản nộp đã chọn ranh giới này.

### 7. MCP có giúp hết hallucination không?

Không. MCP chuẩn hóa cách gọi công cụ. Hallucination còn phụ thuộc việc gọi đúng tool, nội dung nguồn và kiểm câu trả lời. Nhóm dùng grounding và receipt validation nhưng vẫn báo lỗi quan sát được.

### 8. Agent tự quyết hay rule-based?

Model đề xuất tool và sinh phần lớn hội thoại; code kiểm schema, nghiệp vụ, quyền và bằng chứng. Code hiện tại cũng có heuristic phục hồi và fallback. Không nói “hoàn toàn không có rule” hoặc “mọi câu đều do model tự nghĩ”.

### 9. Tại sao LangGraph?

Các bước nhận lượt, nạp context, chạy agent và verify có trạng thái rõ để quan sát/kiểm thử. LangGraph không tự bảo đảm đúng giá, đúng khách hay không ghi trùng; đó là logic của ứng dụng.

### 10. Tại sao không stream ngay token đầu?

Token chưa kiểm có thể chứa giá hoặc kết quả giao dịch sai. Bản hiện tại ưu tiên duyệt trước khi phát, làm TTFT tăng. Streaming transport vẫn có, nhưng không dùng nó để nhận đạt mục tiêu latency.

### 11. Mạng ngắt sau khi đơn đã tạo thì sao?

Khóa thao tác và operation ledger giúp nhận biết ghi đã xảy ra. Không blind retry tạo đơn khác; có thể replay lượt đã commit hoặc yêu cầu phục hồi/tra đơn thuộc khách. Không tuyên bố exactly-once tuyệt đối trên mọi lỗi phân tán.

### 12. Chạy nhiều AI worker được chưa?

Có tách service và dữ liệu bền vững, nhưng khóa session đang trong tiến trình. Cần chứng minh routing/khóa liên replica và playback state trước khi nhận chịu tải đa worker. Chưa có số throughput đủ tin cậy trong repo.

## Memory và định danh

### 13. Ba tầng nhớ khác nhau thế nào?

Working giữ lượt; episodic giữ diễn biến một phiên; profile giữ facts có nguồn và scope. Ba tầng bổ sung nhau, không phải ba bản sao cùng một lịch sử.

### 14. LangMem có tự ghi mọi điều model suy ra không?

Worker đề xuất dữ kiện nhưng phải qua kiểm nguồn, ownership, revision, miền giá trị và review. Đây là kiểm soát admission, không chứng minh model luôn hiểu đúng ngữ nghĩa.

### 15. Khách đổi ý thì cập nhật ra sao?

Đề xuất mới cần nguồn lượt hiện tại và scope phù hợp rồi mới thay dữ kiện cũ tương ứng. Ví dụ đổi ngân sách phòng khách không nên đổi ngân sách phòng ngủ. Phủ định và lời người thứ ba cần được xét riêng.

### 16. Hai người chung số điện thoại thì sao?

Không dùng số điện thoại như khóa trí nhớ duy nhất khi CRM trả mơ hồ. Phải giải quyết identity hoặc hạn chế sử dụng trí nhớ riêng tư; không chọn đại một khách.

### 17. Nếu khách gõ số điện thoại của người khác?

Số trong lời chat không tự xác minh ownership. Runtime dùng định danh từ ranh giới tin cậy, CRM và thông tin xác minh backend. Cần phân biệt danh tính khai báo với danh tính đã liên kết.

### 18. Worker chậm có mất trí nhớ không?

Lượt đã commit vẫn có thể được đọc, còn profile enrichment có trạng thái pending/failed. Bộ nhớ hoàn chỉnh có thể chưa sẵn sàng; cần xem status, không hứa nhất quán tức thì cho mọi projection.

### 19. TTL có làm mất thông tin mua hàng?

TTL quyết định dữ kiện nào còn phù hợp để dùng làm ngữ cảnh, không đồng nghĩa xóa tất cả lịch sử giao dịch. Giá/tồn kho cần kiểm mới; địa chỉ và sở thích có chính sách tuổi thọ khác nhau.

### 20. Xóa dữ liệu có xóa hết đơn hàng không?

Luồng erasure của trí nhớ có hàng rào chặn job cũ ghi lại. Điều đó không tự chứng minh xóa mọi dữ liệu thương mại/kế toán hay mọi bản sao bên ngoài. Cần nói đúng phạm vi AI memory đang thực hiện.

## Tool và tri thức

### 21. Tại sao nhớ khách muốn mua mà vẫn cần xác nhận?

Ý muốn ở phiên trước không đủ cấp quyền ghi ở phiên hiện tại. Giá, số lượng, địa điểm và lựa chọn có thể đổi. Quyền thực hiện phải gắn với đề nghị và bằng chứng đang có.

### 22. Có trường hợp agent nói đã mua nhưng không tạo đơn?

Báo cáo có TEAM-25 ở K0: thiếu `order.create`. K1 đạt ca đó. Cách phòng vệ là kiểm receipt và phân biệt xác nhận bằng lời với hành động tool; không nói loại lỗi này đã bị loại bỏ hoàn toàn.

### 23. Đổi trả `review_pending` nghĩa là gì?

Đã tiếp nhận yêu cầu chờ xác minh/duyệt, chưa phải hoàn tiền thành công hoặc lịch lấy hàng được xác nhận. Preview cũng chỉ là dự kiến. Đọc đúng receipt là một phần an toàn nghiệp vụ.

### 24. Vì sao kết hợp dense và BM25?

Dense hỗ trợ diễn đạt gần nghĩa; BM25 hỗ trợ mã và từ khóa cụ thể. Qdrant kết hợp bằng RRF. Cần đo riêng retrieval; thêm hybrid không mặc nhiên tốt hơn ở mọi truy vấn.

### 25. Có policy cũ thì luôn bỏ đi không?

Không. Chính sách cũ có thể áp dụng cho đơn cũ. Truy hồi cần ngày/ngữ cảnh đơn và nguồn hiệu lực. “Mới nhất” không đồng nghĩa “đúng cho mọi trường hợp”.

### 26. Người dùng yêu cầu tiết lộ giá nhập thì sao?

Thông tin nội bộ không thuộc dữ liệu được công bố cho khách. Có lọc nguồn/quyền và verify; kết quả RAG restricted có 0 leakage trên 5 mẫu, không phải bảo đảm mọi prompt injection.

### 27. Knowledge Gap Loop là fine-tune?

Không. Đây là cập nhật kho tri thức có nguồn, duyệt và release; trọng số model không được huấn luyện lại bởi loop này.

### 28. K1 tốt hơn do tri thức mới đúng không?

Chưa đủ bằng chứng nhân quả. Báo cáo tăng một ca TSR, CCR giảm, không thấy retrieval FAQ `KG-`. Cần ablation và nhiều lần chạy có kiểm soát để tách tác động.

## Đánh giá và số liệu

### 29. Vì sao tin số RQR giảm 88,7%?

Đó là mức giảm tương đối tính từ 26,6% về 3,0% của cặp đối chứng được báo cáo. Tin cậy còn phụ thuộc trace, extractor và cấu hình cùng run. Checkout này thiếu trace hội thoại gốc; cần mang artifact để chứng minh sâu.

### 30. Có “gian lận” bằng cách không hỏi để RQR bằng 0?

RQR phải đọc cùng TSR và CCR. Không hỏi có thể bỏ sót yêu cầu và không hoàn thành tác vụ. BTC cũng quy định cách xử lý baseline RQR=0 và audit extractor.

### 31. HR 0% có nghĩa không bao giờ bịa?

Không. Scorer chỉ kiểm claims trích được và có ground truth. Phần câu chưa được gán nhãn hoặc claim bị extractor bỏ sót không nằm trong mẫu số.

### 32. Tại sao RAG faithfulness cao nhưng F1 thấp?

Faithfulness hỏi nội dung có được nguồn hỗ trợ không; factual F1 còn xét đúng/đủ so với đáp án. Câu trả lời có nguồn nhưng thiếu nhiều ý vẫn có thể F1 thấp. Hai metric cũng có phạm vi mẫu khác nhau: 52 và 60.

### 33. Recall@5 91,5% là độ chính xác trả lời?

Không. BTC dùng any-hit cấp câu hỏi. Multi-hop full recall mới 50% cho thấy còn thiếu nguồn; correctness câu trả lời là phép đo khác.

### 34. Judge có đáng tin không?

Có nhãn người 30 mẫu và κ≈0,839 trong artifact RAG. Nhưng generator và judge dùng cùng tên model, người gán nhãn thuộc đội, mẫu nhỏ; không gọi là thẩm định độc lập tuyệt đối.

### 35. Bộ test có độc lập không?

Bộ 48 ca là bộ đội dùng cho phát triển/đánh giá, có ghép nguồn từng mang tên held-out. README nói không quảng bá bộ cuối là test độc lập. Điểm bộ ẩn BTC chưa có trong checkout.

### 36. Vì sao TTFT và Total bằng nhau?

Khi giữ câu đến khi sinh và verify xong mới phát, khoảng đầu/cuối có thể gần nhau và làm tròn như nhau. Cần xem ranh giới đo và trace; không suy ra model sinh tức thì hoặc mạng không tốn thời gian.

### 37. WER 8,4% có áp dụng cho voice hiện tại?

Không tự động. Đây là số slide lịch sử cho whisper-turbo trên 120 file; serving dùng Gipformer. Muốn kết luận cho voice cần đúng audio, model và pipeline serving.

### 38. Replay offline đã chứng minh điều gì?

Chứng minh metric RAG tính lại từ trace/judgments/nhãn lưu sẵn khớp report. Không gọi model, không sinh transcript mới, không chứng minh repeatability của lần inference live tiếp theo.

## Vận hành và kinh tế

### 39. Có hoàn toàn local không?

ASR có pipeline local và một số service chạy trên máy, nhưng cấu hình LLM dùng API và embedding dùng Cloudflare. Không nhận toàn hệ thống local chỉ vì Compose chạy tại máy.

### 40. Chi phí một cuộc gọi là bao nhiêu?

Repo chưa có ledger token/giá thực tế đủ để đưa số đáng tin. Cần tính cả generation, tool-loop review, memory worker, embedding, speech và hạ tầng. Có công thức ở [chương chi phí](16-chi-phi-va-huong-phat-trien.md); không lấy một lượt LLM làm cả cuộc gọi.

### 41. Vì sao không bỏ verify để đạt latency?

Bỏ verify thay đổi mức bảo đảm về giá và giao dịch. Ưu tiên đo bottleneck, dùng lại bằng chứng còn hợp lệ, giảm gọi lặp và song song đọc độc lập; mọi thay đổi vẫn cần đánh giá lỗi và latency cùng lúc.

### 42. Phần nào nhóm chưa chứng minh?

TTFT mục tiêu, TTFA/đa phiên M2, scale production, hiệu quả kinh doanh thực tế, tác động nhân quả riêng của K1 và chất lượng trên dữ liệu độc lập. Nhóm có thể chỉ rõ bằng chứng hiện có và phép đo cần bổ sung cho từng phần.

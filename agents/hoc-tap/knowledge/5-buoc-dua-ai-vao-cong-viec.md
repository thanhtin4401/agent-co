# 5 bước đưa AI vào toàn bộ công việc (mà vẫn kiểm soát được)

- Nguồn: bài chia sẻ của người sáng lập Chạm Station, người dùng cung cấp
- Ngày nạp: 2026-11-17
- Chủ đề: tổ chức công việc với AI agent, quản lý tri thức (second brain / company brain)

## Ý chính (tóm tắt nhanh)

1. **Second Brain**: một thư mục hàng trăm file `.md` (dùng Obsidian) ghi cách mình viết, ra quyết định, bài học, sản phẩm, khách hàng, bối cảnh. Nối thẳng vào Claude để mọi cuộc hội thoại đều đọc được, không phải giải thích lại từ đầu.
2. **Company Brain**: não doanh nghiệp, tách khỏi não cá nhân. Gồm 1 file vai trò điều hành (nạp cho agent điều phối mỗi sáng), 1 file tri thức đã kiểm chứng (mọi agent đọc trước khi làm), thư mục **Staging** (agent tự ghi bài học thô) và **Canon** (tri thức đã duyệt hằng tuần).
3. **Trợ lý AI đa kênh**: trợ lý chỉ đọc não công ty, không bao giờ đọc Second Brain. Đặt ở kênh khách hàng thích (Zalo, Facebook, Telegram…), giới hạn những gì được nói, có quy tắc phân loại khách và chuyển ngay khách tiềm năng cho chủ.
4. **Agent đọc mọi cuộc họp và báo cáo**: ghi âm họp, agent biến transcript thành biên bản có cấu trúc (bài học, việc mình nợ ai, ai nợ mình, trích dẫn, kết quả). Kết quả đưa ngược vào Second Brain / Company Brain để bộ não dày lên theo thời gian.
5. **Mỗi agent chỉ 1 việc, tách ngân sách, có file log**: ví dụ agent đọc email sáng, agent quản lý lịch và nhắc trước sự kiện, agent viết theo brand voice, agent gạn lọc tri thức, agent đóng gói nội dung cho "văn phòng" mỗi sáng. Mỗi lần chạy có log (làm gì, tốn bao nhiêu token, lỗi gì); chạy bằng khoá API riêng để so sánh và tối ưu chi phí.

## Nguyên văn

5 bước để đưa AI vào toàn bộ công việc của bạn (mà vẫn kiểm soát được toàn bộ cv)

Đây là kinh nghiệm mình đang tổ chức công việc thực tế cho cá nhân & cty Chạm Station. Mình nghĩ ai cũng có thể áp dụng & chắc chắn sẽ thấy hiệu quả khác biệt hoàn toàn so với việc bạn chỉ mở chatgpt, claude, gemini lên và hỏi đáp hay quăng vào đó một file, tài liệu rồi yêu cầu phân tích cái này, đọc cái kia... Làm đi và quay lại đây cám ơn mình sau cũng được:

### 1. Second Brain (Xây bộ não thứ 2 cho AI đọc)

Hiện mình đang dùng Obsidian để tổ chức dữ liệu cho bộ não thứ 2 . Đơn giản đây là một thư mục chứa hàng trăm file .md. Ghi mọi thứ: cách mình viết, cách mình quyết định, bài học, sản phẩm, khách hàng, bối cảnh dự án/ công ty...

Second Brain hiện có hơn hơn 100 trang, nối thẳng vào Claude qua một thư mục (Ngoc's brain) để AI dùng được toàn bộ nội dung đó mỗi khi mình mở bất cứ một đoạn hội thoại nào.

Khi có Second Brain bạn sẽ không cần phải làm kiểu các project đơn lẻ trong chế độ chat hay cowork nữa, mỗi lần nói chuyện với AI nó sẽ đọc toàn bộ second brain và bạn không bao giờ phải giải thích lại từ đầu.

### 2. Company Brain: não doanh nghiệp, tách khỏi Second Brain.

Second Brain là não cá nhân (cách bạn suy nghĩ). Company Brain là não doanh nghiệp: ở đây chứa giá, lịch sử quyết định, hồ sơ khách, đặc tả sản phẩm, bài học thực chiến, kết quả kinh doanh...

Ở gốc dự án, mình có 2 file quan trọng (hình dưới):

- Một file ghi vai trò điều hành (mình nạp cho các agents điều phối mỗi sáng khi mở "văn phòng")
- Một file ghi mọi tri thức đã kiểm chứng của công ty (mọi agent đều đọc trước khi làm việc)

Và 2 thư mục:

- Staging: nơi agent tự ghi bài học thô khi làm việc
- Canon: nơi chứa tri thức đã kiểm chứng, do mình duyệt mỗi tuần

Công ty/ dự án không có Company Brain thì không có trí nhớ chung dành riêng cho các agents

### 3. Xây một trợ lý AI sống đa kênh

Trợ lý của mình tên là CHẠM đã được train dựa vào não công ty (nhớ chỗ này nha: trợ lý chỉ nên đọc não cty/ dự án - không bao giờ cho phép nó đọc second brain).

Hãy cho trợ lý sống ở kênh mà khách hàng của bạn thích, đó có thể là zalo, là facbook, là telegram... Cấp quyền cho nó và giới hạn những gì trợ lý có thể được nói. Các nguyên tắc phân loại đánh giá khách hàng và chuyển ngay cho bạn khi nhận ra một khách quan trọng - tiềm năng (dựa trên chuỗi tư vấn)

### 4. Cho agent tham gia mọi cuộc họp, đọc mọi bản ghi, đọc các kết quả - báo cáo

Mỗi cuộc họp zoom, google meet, phỏng vấn khách, cuộc gọi quan trọng của mình đều được record. Sau đó có một agent biến transcript thành biên bản có cấu trúc: điều học được, việc mình nợ ai, việc ai nợ mình, trích dẫn đáng nhớ, kết quả tháng quý này là gì...

(sắp tới Claude mở chức năng cluade meeting thì việc này sẽ đơn giản hơn). Tất cả những kết quả mà agent (nghe được - và viết lại) đều nên đưa ngược trở lại vào second brain hoặc compay brain để làm dày bộ não theo thời gian -> các agent thực thi việc sẽ lại đọc -> một vòng lặp như kiểu kinh nghiệm, bài học cty được tích lũy và các nhân viên mới vào sẽ tiếp tục làm việc dựa trên những thứ đã được tích lũy từ trước.

### 5. Mỗi agent chỉ nên làm 1 việc, tách ngân sách, 1 file log

Hiện nay mình chỉ tạo ra các agent chạy qua Hermes và Claude
- 1 agent chỉ đọc email mỗi sáng (báo cái nào quan trọng & nên làm gì với email đó)
- 1 agent chỉ vào google lịch, xếp lịch, đọc lịch từ hệ thống của mình và làm nhiệm cụ nhắc trước mỗi sự kiện 1 ngày trước 15 phút
- 1 agent viết nội dung theo giọng mình (brand voice)
- 1 agent gạn lọc tri thức của dự án/ cty
- 1 agent đóng gói nội dung cho "văn phòng" nạp mỗi sáng
- ...

Mỗi agent 1 việc rõ ràng, môi lần chạy, có log ghi lại. Mình biết agent nào làm gì, tốn bao nhiêu token, xảy ra lỗi gì... (mình thích chạy agent qua Hermes vì nó có khả năng tự sửa - tự viết skill)

Ngân sách thì mình chạy các agent qua khóa API riêng, mục đích là để so sánh, và tìm cách tối ưu chi phí qua thời gian.

Áp dụng thử 5 bước này vào dự án/ công việc hoặc công ty bạn sẽ thấy tiết kiệm được rất nhiều chi phí cả thời gian nữa

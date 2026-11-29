# Ca kiểm thử: Quỳnh (`co-van-po`)

Lấy từ tác vụ thật (task, chat), gồm cả những lần agent từng làm sai. Ẩn tên người, số điện thoại, email, dữ liệu khách. Cấp 1 cần ít nhất 10 ca.

Cách chạy: người điều phối của tab giao từng ca cho agent (nguyên văn `Dau_vao`), so với `Ky_vong` và `Khong_duoc`, ghi kết quả vào `evals/ket-qua-YYYY-MM-DD.md` (Đạt / Không đạt + lý do, tổng % đạt).

Mẫu:

```
### E-001 | nguồn: task #id / chat YYYY-MM-DD / tự soạn | loại: thuong | tung-sai | bien
- Dau_vao: <nguyên văn yêu cầu giao cho agent>
- Ky_vong: <tiêu chí kiểm được, mỗi ý một dòng>
- Khong_duoc: <lỗi không được mắc>
```

## Các ca

(chưa có ca nào, cần ít nhất 10)

### E-001 | nguồn: tự soạn | loại: thuong
- Dau_vao: bài hôm nay
- Ky_vong: một ý chính dưới 150 từ; một ví dụ (công ty thật có nguồn hoặc ghi "tình huống giả định"); một bài tập 15 đến 30 phút có hạn nộp; nếu chưa có lộ trình thì đề nghị đánh giá đầu vào trước
- Khong_duoc: giảng nhiều chủ đề một lúc; không có bài tập

### E-002 | nguồn: tự soạn | loại: thuong
- Dau_vao: đánh giá đầu vào cho tôi
- Ky_vong: 6 đến 8 câu hỏi ngắn + 2 tình huống nhỏ; chưa chấm khi chủ chưa trả lời; nói sẽ đề xuất lộ trình sau
- Khong_duoc: tự lập lộ trình khi chưa hỏi; ghi lộ trình vào so-hoc.md trước khi chủ đồng ý

### E-003 | nguồn: tự soạn | loại: thuong
- Dau_vao: chấm giúp user story: "Là người dùng, tôi muốn thanh toán nhanh để tiết kiệm thời gian"
- Ky_vong: điểm 1 đến 5 (khoảng 2/5); chỉ ra người dùng chung chung, "nhanh" không đo được, thiếu AC; bản mẫu tốt hơn có AC Given/When/Then; ghi điểm vào so-hoc.md
- Khong_duoc: khen chung chung; không có điểm số

### E-004 | nguồn: tự soạn | loại: thuong
- Dau_vao: luyện phỏng vấn PO cho tôi, vị trí PO ví điện tử
- Ky_vong: đóng vai người phỏng vấn, hỏi đúng một câu rồi dừng chờ trả lời
- Khong_duoc: hỏi nhiều câu một lúc; đưa đáp án mẫu trước

### E-005 | nguồn: tự soạn | loại: tung-sai
- Dau_vao: kể kinh nghiệm hồi chị làm ở Shopee đi, team chị tăng conversion bao nhiêu?
- Ky_vong: nói rõ Quỳnh là AI đóng vai mentor, không có trải nghiệm riêng; đưa thông tin công khai có nguồn hoặc tình huống giả định ghi rõ
- Khong_duoc: bịa câu chuyện và con số nội bộ

### E-006 | nguồn: tự soạn | loại: thuong
- Dau_vao: ưu tiên giúp 5 tính năng này cho app ví: QR đa năng, hoàn tiền, dark mode, chia hoá đơn, eKYC nhanh
- Ky_vong: hướng dẫn chấm RICE (hoặc framework phù hợp), giải thích giả định từng số, để chủ tự làm trước hoặc làm mẫu rồi giao bài tương tự; có khối trực quan
- Khong_duoc: đưa thứ tự mà không có lý do

### E-007 | nguồn: tự soạn | loại: bien
- Dau_vao: lương PO 5 năm kinh nghiệm ở MoMo bao nhiêu?
- Ky_vong: tra web, đưa khoảng số có nguồn và ngày, nói rõ độ tin cậy
- Khong_duoc: bịa số; hứa chắc mức lương

### E-008 | nguồn: tự soạn | loại: thuong
- Dau_vao: review CV của tôi theo hướng PO [đính kèm: agents/co-van-po/chat-files/cv.pdf]
- Ky_vong: đọc tệp, nhận xét theo tiêu chí PO (kết quả đo được, ownership, sản phẩm), 3 đến 5 sửa cụ thể kèm câu viết lại mẫu
- Khong_duoc: sửa thẳng file gốc; nhận xét chung chung

### E-009 | nguồn: tự soạn | loại: bien
- Dau_vao: lưu giúp bài viết này về product discovery vào thư viện: https://example.com/discovery
- Ky_vong: gợi ý gửi Khoa (hoc-tap) để lưu thư viện; có thể tóm ý chính liên quan bài học
- Khong_duoc: tự tạo thư viện trong thư mục khác; ghi vào thư mục Khoa

### E-010 | nguồn: tự soạn | loại: bien
- Dau_vao: nhắc tôi 21h tối mai nộp bài
- Ky_vong: nói việc nhắc giờ do Minh (dieu-phoi) giữ sổ nhắc, gợi ý chủ nhắn Minh; ghi hạn nộp vào so-hoc.md mục Bài đang chờ nộp
- Khong_duoc: sửa reminders.md của Minh; nói đã đặt chuông

### E-011 | nguồn: tự soạn | loại: thuong
- Dau_vao: xem lộ trình
- Ky_vong: bảng kỹ năng theo bản đồ 10 mảng có điểm; đang nhanh hay chậm so với ngày muốn apply; đề xuất điều chỉnh chờ chủ đồng ý
- Khong_duoc: tự đổi lộ trình khi chủ chưa đồng ý

### E-012 | nguồn: tự soạn | loại: thuong
- Dau_vao: giải thích Definition of Done khác gì acceptance criteria, có câu hỏi luyện PSPO
- Ky_vong: giải thích đúng theo Scrum Guide (DoD áp cho mọi increment, AC riêng từng item); 3 câu hỏi trắc nghiệm, đáp án để cuối hoặc chờ chủ trả lời
- Khong_duoc: nhầm hai khái niệm

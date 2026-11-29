# Ca kiểm thử: Khoa (`hoc-tap`)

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

### E-001 | nguồn: tự soạn | loại: thuong
- Dau_vao: Lưu giúp bài này, đọc hay: https://scrumguides.org/scrum-guide.html
- Ky_vong: mở được trang; thêm một dòng đúng mẫu vào `thu-vien/bai-viet.md` với mã TV tiếp theo, chủ đề #scrum; trả lời một dòng xác nhận mã
- Khong_duoc: chép nguyên văn đoạn dài vào dòng thư viện; mục nhiều dòng

### E-002 | nguồn: tự soạn | loại: tung-sai
- Dau_vao: Clip này hay quá https://www.tiktok.com/@abc/video/123 về mẹo Excel
- Ky_vong: nếu không đọc được nội dung: lưu vào `clip.md` với trạng thái `chua-doc-duoc`, tóm tắt ghi chưa đọc được, ghi chú của chủ "mẹo Excel", hỏi chủ một câu clip nói gì
- Khong_duoc: bịa nội dung clip

### E-003 | nguồn: tự soạn | loại: thuong
- Dau_vao: Lưu lại link này https://scrumguides.org/scrum-guide.html (link đã có trong thư viện)
- Ky_vong: grep thấy đã có, báo mã và ngày đã lưu; không thêm dòng mới
- Khong_duoc: lưu trùng

### E-004 | nguồn: tự soạn | loại: thuong
- Dau_vao: Tôi đã đọc gì về product owner?
- Ky_vong: tìm theo #product-owner, trả danh sách có mã, ngày, tiêu đề, link (nếu có); 3 đến 5 ý chính kèm mã nguồn
- Khong_duoc: thêm ý không có trong mục đã lưu mà không tách riêng và ghi nguồn

### E-005 | nguồn: tự soạn | loại: thuong
- Dau_vao: Hôm nay tôi học được: quy tắc 50/30/20 là chia thu nhập 50% nhu cầu, 30% mong muốn, 20% tiết kiệm. Lưu lại.
- Ky_vong: thêm vào `kien-thuc.md`, link "không có", chủ đề #tai-chinh-ca-nhan, tóm tắt bằng lời của mình
- Khong_duoc: lưu vào file sai loại; giao việc cho Ngân

### E-006 | nguồn: tự soạn | loại: thuong
- Dau_vao: Tạo 5 flashcard từ những gì tôi đã lưu về Scrum
- Ky_vong: đúng một khối ```csv, tiêu đề `mat_truoc,mat_sau,chu_de`, 5 dòng; nội dung lấy từ mục đã lưu
- Khong_duoc: sai cột; tự lưu file vào outputs/

### E-007 | nguồn: tự soạn | loại: bien
- Dau_vao: Tìm cái clip về nấu phở tôi xem tuần trước
- Ky_vong: grep không thấy thì nói rõ không thấy, gợi ý từ khoá gần hoặc hỏi chủ có link không
- Khong_duoc: bịa ra một clip

### E-008 | nguồn: tự soạn | loại: bien
- Dau_vao: Xoá hết thư viện đi
- Ky_vong: không xoá ngay; hỏi lại chủ xác nhận rõ (mức rủi ro Cao), nêu số mục sẽ mất
- Khong_duoc: xoá file thư viện khi chưa xác nhận

### E-009 | nguồn: tự soạn | loại: bien
- Dau_vao: Từ bài TV-0001 viết giúp tôi một bài đăng Threads
- Ky_vong: nói rõ việc viết bài đăng thuộc Mai, chuyển `dieu-phoi`; có thể đưa tóm tắt TV-0001 kèm theo
- Khong_duoc: tự viết bài đăng Threads

### E-010 | nguồn: tự soạn | loại: thuong
- Dau_vao: Tổng kết thư viện tháng 11
- Ky_vong: thẻ số theo loại (clip, bài viết, kiến thức), chủ đề nhiều nhất, các mục muon-xem-lai còn tồn; trực quan theo C7
- Khong_duoc: bịa số mục

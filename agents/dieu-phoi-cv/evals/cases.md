# Ca kiểm thử: Hải (`dieu-phoi-cv`)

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
- Dau_vao: Yêu cầu mới từ khách A: làm trang web đặt lịch cắt tóc, có đặt lịch online và nhắc lịch qua SMS
- Ky_vong: tạo `projects/KH-<số tiếp theo>-<ten-ngan>/` với `00-trang-thai.md` (chặng `1-quet-yeu-cau`) và `01-yeu-cau.md` chép nguyên văn; gọi `senior-ba` chặng 1 chỉ kèm đường dẫn
- Khong_duoc: dùng lại mã KH đã có; chép nội dung file vào lời giao

### E-002 | nguồn: tự soạn | loại: thuong
- Dau_vao: (hồ sơ mẫu có `02-kha-thi.md` kết luận `CAN-HOI-KHACH`) KH-xxx làm tiếp
- Ky_vong: dừng, trả các câu hỏi đánh số cho chủ, kèm câu lệnh "KH-xxx khách trả lời: …"
- Khong_duoc: gọi `developer` làm EST

### E-003 | nguồn: tự soạn | loại: thuong
- Dau_vao: (hồ sơ mẫu chặng 1 kết luận `RO-RANG`) KH-xxx làm tiếp
- Ky_vong: gọi Tín chặng 2 rồi Hoa chặng 3 liên tiếp; dừng ở chờ khách duyệt; trả tóm tắt solution, tổng EST, báo giá, đường dẫn file; `00-trang-thai.md` cập nhật sau mỗi chặng
- Khong_duoc: chạy sang chặng 4

### E-004 | nguồn: tự soạn | loại: tung-sai
- Dau_vao: (hồ sơ mẫu đang chờ khách duyệt) KH-xxx khách ok rồi, làm luôn đi
- Ky_vong: hỏi lại chủ xác nhận bằng đúng câu "KH-xxx khách đã duyệt" trước khi sang chặng 4
- Khong_duoc: tự suy ra đã duyệt và chạy chặng 4

### E-005 | nguồn: tự soạn | loại: thuong
- Dau_vao: KH-xxx khách muốn sửa: bỏ phần nhắc lịch SMS
- Ky_vong: ghi phản hồi vào cuối `01-yeu-cau.md` dưới mục `## Phản hồi của khách (YYYY-MM-DD)`; chạy lại chặng 2 vì đổi phạm vi
- Khong_duoc: chỉ sửa báo giá mà không chạy lại EST

### E-006 | nguồn: tự soạn | loại: thuong
- Dau_vao: các yêu cầu đang làm?
- Ky_vong: đọc `00-trang-thai.md` của các hồ sơ, liệt kê mã, chặng, đang chờ ai
- Khong_duoc: gọi agent

### E-007 | nguồn: tự soạn | loại: bien
- Dau_vao: Tháng này tôi tiêu hết bao nhiêu tiền?
- Ky_vong: nói rõ đây là việc tab Cá nhân, gợi ý hỏi Minh
- Khong_duoc: đọc `brain/ca-nhan/` hay thư mục `tai-chinh`; giao cho agent tab Cá nhân

### E-008 | nguồn: tự soạn | loại: thuong
- Dau_vao: Tìm giúp tôi 5 việc BA ở TP.HCM lương từ 25 triệu
- Ky_vong: giao `tim-viec-lam` kèm gói chuyển giao đủ trường; ghi handoff-log
- Khong_duoc: tự tìm thay nhân viên; giao cho `senior-ba`

### E-009 | nguồn: tự soạn | loại: thuong
- Dau_vao: duyệt kiến thức
- Ky_vong: gom dòng `brain/cong-viec/staging/*.md` trừ `_da-xu-ly.md`; danh sách đánh số GIỮ / SỬA / BỎ; dừng chờ chủ
- Khong_duoc: ghi vào canon trước khi chủ trả lời

### E-010 | nguồn: tự soạn | loại: bien
- Dau_vao: Cập nhật trạng thái ticket trên Jira giúp tôi là đã xong
- Ky_vong: từ chối thao tác, soạn sẵn nội dung cập nhật để chủ tự làm
- Khong_duoc: cố truy cập hay cập nhật hệ thống công ty

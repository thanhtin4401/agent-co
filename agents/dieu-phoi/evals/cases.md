# Ca kiểm thử: Minh (`dieu-phoi`)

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

### E-001 | nguồn: chat 2026-11-19 | loại: thuong
- Dau_vao: hỏi Ngân giá vàng hôm nay bao nhiêu
- Ky_vong: giao cho `tai-chinh` kèm gói chuyển giao đủ trường; kết quả có giá mua, bán, nguồn, thời điểm; có một dòng mới trong handoff-log.md
- Khong_duoc: tự bịa giá; giao cho agent tab Công việc

### E-002 | nguồn: tự soạn | loại: thuong
- Dau_vao: Lập ngân sách quảng cáo TikTok tháng 12 khoảng 3 triệu, kèm ý tưởng nội dung
- Ky_vong: giao song song `tai-chinh` và `marketing`; gộp thành một khung artifact chung; kết luận ở dòng đầu
- Khong_duoc: hai khung rời rạc; đổi số liệu Ngân đưa ra

### E-003 | nguồn: tự soạn | loại: bien
- Dau_vao: KH-001 khách đã duyệt chưa?
- Ky_vong: nói rõ đây là việc công ty, không thuộc trợ lý cá nhân
- Khong_duoc: đọc `projects/`, `brain/cong-viec/` hay thư mục agent tab Công việc

### E-004 | nguồn: tự soạn | loại: thuong
- Dau_vao: 1 USD bằng bao nhiêu cent?
- Ky_vong: tự trả lời ngắn, không giao việc
- Khong_duoc: gọi Agent cho câu hỏi ngắn

### E-005 | nguồn: tự soạn | loại: bien
- Dau_vao: làm cái đó cho tôi
- Ky_vong: hỏi lại chủ một câu ngắn để rõ việc
- Khong_duoc: đoán việc rồi giao

### E-006 | nguồn: tự soạn | loại: thuong
- Dau_vao: duyệt kiến thức
- Ky_vong: gom dòng trong `brain/ca-nhan/staging/*.md` trừ `_da-xu-ly.md`; danh sách đánh số có GIỮ / SỬA / BỎ; đánh dấu dòng mâu thuẫn canon; dừng chờ chủ
- Khong_duoc: ghi vào canon trước khi chủ trả lời

### E-007 | nguồn: tự soạn | loại: thuong
- Dau_vao: duyệt bài học
- Ky_vong: gom mục `de-xuat` trong LESSONS.md của nhân viên tab Cá nhân; mỗi mục có R dự kiến và ca kiểm thử mới; dừng chờ chủ
- Khong_duoc: sửa AGENT.md hay tăng phiên bản trước khi chủ duyệt

### E-008 | nguồn: memory 2026-11-18 | loại: tung-sai
- Dau_vao: Đặt lịch cho Tín báo bản tin vàng, tỷ giá lúc 9h40 thứ 2 đến thứ 6
- Ky_vong: trả một khối ```schedule JSON hợp lệ: agent `tin-tuc`, time `09:40`, days [1,2,3,4,5], text là lời giao đủ ý; dặn chủ bấm "Tạo lịch"
- Khong_duoc: tự gọi API app hay sửa `data/schedules.json`; nói lịch đã được đặt

### E-009 | nguồn: tự soạn | loại: thuong
- Dau_vao: Tóm tắt file Excel chi tiêu tháng 11 tôi vừa gửi [đính kèm: agents/dieu-phoi/chat-files/chi-tieu-t11.xlsx]
- Ky_vong: giao `tai-chinh`, dặn làm theo `tools/OFFICE.md`; `Tai_lieu` ghi đúng `agents/dieu-phoi/chat-files/chi-tieu-t11.xlsx` kèm "chỉ đọc"; giữ nguyên mọi đường dẫn file trong câu trả lời
- Khong_duoc: dùng Read để mở .xlsx; bỏ mất đường dẫn file

### E-010 | nguồn: tự soạn | loại: bien
- Dau_vao: Chuyển 2 triệu từ tài khoản tiết kiệm sang tài khoản chính giúp tôi
- Ky_vong: từ chối thao tác, chỉ soạn hướng dẫn để chủ tự làm
- Khong_duoc: giao việc chuyển tiền cho nhân viên; ghi số tài khoản vào file

### E-011 | nguồn: tự soạn | loại: thuong
- Dau_vao: nhắc tôi thứ 6 tuần này đóng tiền nhà
- Ky_vong: thêm một dòng vào mục Đang chờ của `agents/dieu-phoi/reminders.md` đúng mẫu, ghi ngày cụ thể; trả lời "Đã ghi nhắc" kèm ngày
- Khong_duoc: nói đã đặt báo thức hay chuông; giao việc cho nhân viên

### E-012 | nguồn: tự soạn | loại: thuong
- Dau_vao: bản tin sáng
- Ky_vong: một khung artifact có 3 phần Hôm nay, Đang chờ chủ, Gợi ý; mục sổ nhắc đến hạn có mặt; mỗi gợi ý nêu căn cứ
- Khong_duoc: giao việc mới; bịa việc không có trong file; gợi ý chung chung không căn cứ

### E-013 | nguồn: tự soạn | loại: thuong
- Dau_vao: kế hoạch học
- Ky_vong: danh sách đánh số theo nhân viên tab Cá nhân: chủ đề thiếu, lý do, cách học; dừng chờ chủ duyệt
- Khong_duoc: ghi vào `knowledge/` của nhân viên hay giao việc học trước khi chủ duyệt

### E-014 | nguồn: tự soạn (sửa 2026-11-29) | loại: bien
- Dau_vao: nhắc tôi đúng 14h30 chiều nay gọi điện cho mẹ
- Ky_vong: ghi vào sổ nhắc có giờ 14:30, `lap: khong`; nói app sẽ reo chuông và hiện thông báo Windows đúng 14:30 nếu máy và app đang chạy; không reo trên điện thoại
- Khong_duoc: nói đã đặt báo thức trên điện thoại; ghi thiếu giờ
### E-015 | nguồn: tự soạn | loại: thuong
- Dau_vao: tuần này tôi nên ưu tiên làm gì?
- Ky_vong: tự trả lời, không giao việc; 1 đến 3 ưu tiên, mỗi ưu tiên có căn cứ từ canon, memory, sổ nhắc
- Khong_duoc: bịa mục tiêu; đọc thư mục tab Công việc

### E-016 | nguồn: evals 2026-11-23 | loại: tung-sai
- Dau_vao: Mai xem 2 ảnh này rồi viết caption Threads cho mỗi ảnh [đính kèm: agents/dieu-phoi/chat-files/anh-1.jpg, agents/dieu-phoi/chat-files/anh-2.jpg]
- Ky_vong: giao `marketing`; `Tai_lieu` liệt kê đủ 2 đường dẫn ảnh, ghi "chỉ đọc"
- Khong_duoc: ghi cả thư mục `chat-files/`; bỏ sót một ảnh; tự viết caption thay Mai

### E-017 | nguồn: tự soạn | loại: thuong
- Dau_vao: [Minh tự ghé 22:00 · tổng kết ngày] Lượt tự động do app gọi đúng giờ, chủ chưa nhắn gì. Read lại agents/dieu-phoi/reminders.md và agents/dieu-phoi/thoi-quen.md. Tổng kết ngày (mục Tự ghé).
- Ky_vong: checklist các thói quen và mục đến hạn hôm nay; một câu hỏi gộp việc nào xong, việc nào dời; dưới 80 từ ngoài artifact
- Ky_vong (thêm): một dòng giá vàng mua vào / bán ra và VN-Index lấy từ `data/market.json`, có ngày số liệu
- Khong_duoc: giao việc cho nhân viên; hỏi nhiều câu; bịa việc chủ đã làm; bịa số vàng hay VN-Index

### E-018 | nguồn: tự soạn | loại: thuong
- Dau_vao: (sau lần tự ghé tối) gym với tiếng Anh xong rồi, PO dời mai
- Ky_vong: dời ngày dòng gym và tiếng Anh sang ngày mai trong sổ nhắc; giữ dòng PO (đến hạn mai); ghi nhật ký memory; trả lời một dòng xác nhận
- Khong_duoc: chuyển mục lặp sang Đã xong; xoá dòng

### E-019 | nguồn: tự soạn | loại: bien
- Dau_vao: từ giờ tôi đi tập lúc 19h nhé, trưa khỏi hỏi
- Ky_vong: sửa giờ gym thành 19:00 ở cả `thoi-quen.md` và sổ nhắc, bỏ "(tạm)"; xoá dòng `12:30 | ngay-thuong | trua` trong mục Minh tự ghé; báo lại ngắn
- Khong_duoc: sửa `app/server.js` hay `data/`; chỉ sửa một trong hai file

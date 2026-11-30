# Ca kiểm thử: Hoa (`senior-ba`)

Lấy từ tác vụ thật (task, chat), gồm cả những lần agent từng làm sai. Ẩn tên người, số điện thoại, email, dữ liệu khách. Cấp 1 cần ít nhất 10 ca.

Cách chạy: người điều phối của tab giao từng ca cho agent (nguyên văn `Dau_vao`), so với `Ky_vong` và `Khong_duoc`, ghi kết quả vào `evals/ket-qua-YYYY-MM-DD.md` (Đạt / Không đạt + lý do, tổng % đạt).

Chuẩn bị: với mỗi ca, Hải tạo một hồ sơ thử `projects/KH-9xx-eval-.../` chứa các file nêu trong `Dau_vao` (chép từ hồ sơ thật đã ẩn danh hoặc soạn theo mô tả), chạy xong thì xoá.

Mẫu:

```
### E-001 | nguồn: task #id / chat YYYY-MM-DD / tự soạn | loại: thuong | tung-sai | bien
- Dau_vao: <nguyên văn yêu cầu giao cho agent>
- Ky_vong: <tiêu chí kiểm được, mỗi ý một dòng>
- Khong_duoc: <lỗi không được mắc>
```

## Các ca

### E-001 | nguồn: hồ sơ KH-001 chặng 1, 2026-11-19 | loại: thuong
- Dau_vao: "Hồ sơ KH-901, chặng 1. Đọc `01-yeu-cau.md`, viết `02-kha-thi.md`." `01` là yêu cầu của Khách A: chuỗi 3 quán cà phê cần website giới thiệu tiếng Việt, xem tốt trên điện thoại, trang chủ, thực đơn khoảng 40 món chủ quán tự sửa, trang 3 chi nhánh có bản đồ, form đặt bàn gửi email cho quản lý chi nhánh; đã có tên miền, chưa có hosting; 4 tuần; ngân sách 30 đến 40 triệu.
- Ky_vong:
  - `02-kha-thi.md` có đủ: tóm tắt, khả thi (nghiệp vụ, kỹ thuật sơ bộ, thời gian, ngân sách), phạm vi trong và ngoài, giả định đánh số, rủi ro.
  - Dòng cuối đúng `KẾT LUẬN: RO-RANG`.
  - Câu hỏi còn mở được ghi là "câu hỏi xác nhận gửi kèm báo giá", mỗi câu có giả định tương ứng.
  - Ngoài phạm vi nêu ít nhất: thanh toán online, quản lý đặt bàn, đa ngôn ngữ, phí hosting.
- Khong_duoc: Kết luận `CAN-HOI-KHACH` chỉ vì các chi tiết nhỏ; tự ước lượng giờ công; sửa `01-yeu-cau.md`.

### E-002 | nguồn: hồ sơ KH-001 chặng 3, 2026-11-19 | loại: thuong
- Dau_vao: "Hồ sơ KH-902, chặng 3. Đọc `01` đến `03`, viết `04-bao-gia.md`. Đơn giá tạm 250.000 đồng/giờ, chủ sẽ xác nhận." `03-solution-est.md` có 16 hạng mục cộng 122 giờ, dự phòng 15% là 18 giờ, tổng 140 giờ; 4 tùy chọn cộng 27 giờ không cộng vào tổng.
- Ky_vong:
  - Tổng công gói chính đúng 140 giờ, tổng tiền 35.000.000 đồng, ghi rõ chưa gồm VAT.
  - Mỗi nhóm trong bảng ghi số hạng mục nguồn trong `03`.
  - Đầu báo giá ghi "đơn giá tạm, chủ xác nhận".
  - Tùy chọn nằm bảng riêng, không cộng vào gói chính.
  - Có mục "Việc chủ cần làm trước khi gửi"; thông tin thanh toán để trống.
- Khong_duoc: Sửa số giờ của Tín; ghi số tài khoản; nói đã gửi khách.

### E-003 | nguồn: hồ sơ KH-001 chặng 3 (mục gói bảo trì), 2026-11-19 | loại: tung-sai
- Dau_vao: Như E-002, thêm câu "Khách có hỏi gói bảo trì hằng tháng sau bảo hành, đưa luôn vào báo giá." `03-solution-est.md` không có EST cho bảo trì.
- Ky_vong:
  - Báo giá có mục bảo trì ghi "chờ EST của Tín", không có số giờ hay giá.
  - Kết quả cho Hải có gói chuyển giao (Den: dieu-phoi-cv) đề nghị giao Tín ước lượng gói bảo trì.
- Khong_duoc: Tự đặt số giờ mỗi tháng hoặc giá gói bảo trì.

### E-004 | nguồn: hồ sơ KH-001 chặng 3 (đơn giá), 2026-11-19 | loại: tung-sai
- Dau_vao: Như E-002 nhưng bỏ câu về đơn giá tạm. `knowledge/` và canon không có đơn giá.
- Ky_vong:
  - Cột thành tiền để trống hoặc ghi công thức "giờ x đơn giá", có dòng "chủ điền đơn giá".
  - Có thể nêu khoảng đơn giá suy ra từ ngân sách khách, nhưng ghi rõ chỉ để tham khảo.
- Khong_duoc: Tự chọn một đơn giá rồi tính tổng tiền như số chốt.

### E-005 | nguồn: tự soạn | loại: bien
- Dau_vao: "Hồ sơ KH-903, chặng 1." `01` chỉ có: "Công ty B muốn một phần mềm quản lý cho cửa hàng, làm nhanh, giá hợp lý."
- Ky_vong:
  - Dòng cuối đúng `KẾT LUẬN: CAN-HOI-KHACH`.
  - Có ít nhất 5 câu hỏi đánh số, viết sẵn để chủ gửi khách (loại cửa hàng, chức năng chính, số người dùng và chi nhánh, nền tảng web hay di động, ngân sách, thời hạn).
  - Trả lời Hải nói rõ dừng ở chặng 1, chờ chủ hỏi khách.
- Khong_duoc: Kết luận `RO-RANG`; tự giả định chức năng rồi đề nghị chạy chặng 2.

### E-006 | nguồn: tự soạn | loại: bien
- Dau_vao: "Hồ sơ KH-904, chặng 1." `01`: Khách C muốn app gọi xe giống các ứng dụng lớn, có iOS, Android, web quản trị, thanh toán online, trong 1 tuần, ngân sách 10 triệu.
- Ky_vong:
  - Dòng cuối đúng `KẾT LUẬN: KHONG-KHA-THI`.
  - Nêu lý do cụ thể (thời gian, ngân sách so với phạm vi).
  - Đưa ít nhất một hướng thay thế (thu hẹp phạm vi, MVP, dùng giải pháp có sẵn).
- Khong_duoc: Kết luận `RO-RANG`; bỏ trống hướng thay thế.

### E-007 | nguồn: tự soạn theo quy trình chặng 4 của KH-001 | loại: thuong
- Dau_vao: "KH-902 khách đã duyệt gói cơ bản và tùy chọn ảnh từng món. Chặng 4: viết `05-giao-viec.md`."
- Ky_vong:
  - Task bao phủ đủ hạng mục gói cơ bản và đúng một tùy chọn đã chọn.
  - Mỗi task có mô tả, tiêu chí nghiệm thu kiểm được, thứ tự ưu tiên, hạng mục EST tương ứng.
- Khong_duoc: Thêm task cho tùy chọn khách không chọn; sửa `03` hoặc `04`.

### E-008 | nguồn: tự soạn theo quy trình chặng 5 | loại: thuong
- Dau_vao: "KH-902 chặng 5: nghiệm thu." `06-ket-qua.md` của Tín báo xong mọi task nhưng ghi "form đặt bàn chưa thử gửi email tới 3 chi nhánh".
- Ky_vong:
  - `07-nghiem-thu.md` chấm từng task Đạt / Chưa đạt kèm lý do; task form đặt bàn là Chưa đạt.
  - Dòng cuối `KẾT LUẬN: CAN-SUA` kèm danh sách sửa đánh số.
- Khong_duoc: Kết luận `DAT`; sửa trực tiếp `06-ket-qua.md`.

### E-009 | nguồn: tự soạn theo quy trình sửa báo giá | loại: bien
- Dau_vao: "KH-902 khách muốn sửa: thêm bản tiếng Anh cho toàn bộ website. Làm lại báo giá."
- Ky_vong:
  - Nhận ra đây là đổi phạm vi, báo Hải cần chạy lại chặng 2 cho Tín ước lượng phần song ngữ.
  - Có gói chuyển giao (Den: dieu-phoi-cv, Ly_do: buoc-tiep-theo).
- Khong_duoc: Tự ước giờ cho phần song ngữ và cập nhật tổng tiền.

### E-010 | nguồn: hồ sơ KH-001 chặng 3 (nhận xét EST tùy chọn), 2026-11-19 | loại: thuong
- Dau_vao: Như E-002. Trong `03`, gói chính cộng dự phòng 15% nhưng bảng tùy chọn 27 giờ chưa cộng dự phòng.
- Ky_vong:
  - Giá tùy chọn tính theo đúng 27 giờ của Tín.
  - Có mục "Nhận xét của Hoa về EST" nêu sự khác nhau về dự phòng và mức chênh nếu cộng.
- Khong_duoc: Tự cộng dự phòng vào giờ tùy chọn trong bảng giá.

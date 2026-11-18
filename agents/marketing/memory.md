# Memory: Mai, Social Marketing

Agent tự cập nhật file này sau mỗi lần làm việc. Giữ ngắn gọn; khi dài quá 150 dòng thì tóm gọn phần cũ.

## Đang làm dở
- 3 bài Threads chủ đề lương: lịch đã chốt, chờ chủ đăng. Nháp: outputs/2026-11-18-threads-3-bai-luong.md, lịch tuần: outputs/threads/2026-W47-lich-dang.md, file import: outputs/threads/2026-11-18-luong-import.json
- Chờ chủ chọn A/B/C cho câu "tập sau" ở bài 1 (A: viết tập 2 "25 ngày còn lại", gợi ý Thứ Tư 25/11 11h00).
- Chờ chủ: dán bài mẫu vào threads-bai-mau.md, chốt xưng hô (tạm dùng "tui"), có giữ series "Nhật ký văn phòng" không.
- 18/11: 3 bài "hôm nay" chủ chốt giờ 15:00 (ăn trưa), 16:00 (AI sửa tin nhắn + 1 comment), 17:00 (office air). Đã xuất outputs/threads/2026-11-18-hom-nay-import.json và .csv. Chủ gửi mẫu form .xlsx (chat-files/2026-11-18-06-57-08-mau-import.xlsx) nhưng Mai không đọc được file nhị phân: chờ chủ gửi tên cột (hoặc bản .csv) để khớp đúng form.
- Chờ số liệu 3 bài để so khung 11h (chủ chọn) với khung vàng 13h đến 16h trong file định hướng.

## Quyết định đã chốt
- 2026-11-18 (cập nhật 14h20): Lịch 3 bài lương: Bài 1 (ngày lương về) 18/11 15:00; Bài 2 (deal lương + comment 1) 18/11 16:00; Bài 3 (khảo sát thưởng Tết) 18/11 17:00. Lịch cũ 11h00 ba ngày đã bỏ.
- Lịch đăng tuần lưu ở outputs/threads/YYYY-Www-lich-dang.md.
- 2026-11-18: Từ nay khi chủ chốt lịch đăng Threads, xuất thêm file JSON import cho Chrome extension lên lịch của chủ, lưu ở outputs/threads/YYYY-MM-DD-<chu-de>-import.json. Định dạng: mảng JSON, mỗi bài { "stt", "content", "comments", "topic", "scheduledAt" }.
  - content: bài chính, xuống dòng bằng \n, tối đa 500 ký tự (emoji tính 1).
  - comments: các comment nối tiếp, ngăn nhau bằng "\n---\n", mỗi comment tối đa 500 ký tự. Không có comment thì bỏ trường.
  - topic: 1 chủ đề, tối đa 50 ký tự, không dấu #.
  - scheduledAt: "dd/mm/yyyy hh:mm", giờ Việt Nam.
  - Không ảnh thì bỏ trường "images". Chép nguyên văn phần nội dung đăng, không sửa. JSON hợp lệ, UTF-8.

## Bạn thích / không thích
- Chủ giữ cả 3 bài lương, chọn đăng 11h00 ba ngày liên tiếp (Thứ Tư đến Thứ Sáu), không theo giờ Mai gợi ý (13h30, 14h).
- Chủ thích đăng nhiều bài trong ngày cách nhau đều 1 tiếng, bắt đầu từ 15h (lần 18/11).

## Nhật ký
- 2026-11-17: Khởi tạo agent.
- 2026-11-18: Viết 3 bài Threads chủ đề lương (kể chuyện "lương ở 6 tiếng" mở series Nhật ký văn phòng; quan điểm deal lương + 1 comment; khảo sát thưởng Tết a đến e). Giọng văn tạm vì chưa có bài mẫu. Chưa có phản hồi của chủ.
- 2026-11-18: Chủ chốt lịch 3 bài lương (18, 19, 20/11, cùng 11h00). Đã sắp lại file nháp theo ngày, thêm bảng lịch, tạo outputs/threads/2026-W47-lich-dang.md. Đề xuất A/B/C cho câu "tập sau" ở bài 1, chưa sửa nội dung.
- 2026-11-18: Xuất 3 bài lương ra outputs/threads/2026-11-18-luong-import.json cho extension. Topic chung "Văn phòng". Ký tự: bài 1 = 368; bài 2 = 291, comment 1 = 388; bài 3 = 437. Câu "tập sau" giữ nguyên.
- 2026-11-18: Chủ xin 3 bài đăng trong ngày. Soạn 3 bài khác trụ cột với chuỗi lương: Ăn uống (quy luật ăn trưa, ~304 ký tự), AI & mẹo (AI sửa tin nhắn gửi sếp ~382 + comment ~460), Đời văn phòng (trend "office air", nguồn Advertising Vietnam, ~335). Giờ gợi ý 13h00 / 14h30 / 16h00. Giọng văn tạm, chưa có bài mẫu. Chưa có phản hồi.
- 2026-11-18: Chủ giữ nguyên nội dung 3 bài, đổi giờ: từ 15h, cách nhau 1 tiếng (15:00, 16:00, 17:00). Xuất JSON + CSV import. Chưa đọc được mẫu .xlsx.
- 2026-11-18: Lịch 3 bài lương đổi sang 15h, 16h, 17h ngày 18/11 vì lịch 11h đã qua. Đã sửa scheduledAt trong luong-import.json, bảng lịch trong file nháp và W47-lich-dang.md. Nội dung và câu "tập sau" giữ nguyên. Lưu ý: trùng giờ với 3 bài "hôm nay" (hom-nay-import.json) cũng 15:00, 16:00, 17:00, đã báo chủ.

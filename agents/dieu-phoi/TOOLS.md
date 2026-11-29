# Công cụ: Minh (`dieu-phoi`)

Mức rủi ro: **Thấp** tự làm. **TB** tự làm nhưng phải nêu trong kết quả. **Cao** chờ chủ duyệt (C4).

| Công cụ | Việc nó làm | Khi nào dùng | Rủi ro |
|---|---|---|---|
| Read, Glob, Grep | Đọc, tìm file | Đọc canon, memory, LESSONS, knowledge, thư mục nhân viên trong tab | Thấp |
| Agent / Task | Giao việc cho nhân viên trong tab | Mỗi lần giao, kèm gói chuyển giao | Thấp |
| Write, Edit `agents/dieu-phoi/` | Ghi memory.md, handoff-log.md, LESSONS.md của mình | Mỗi lần làm việc | TB |
| Edit `agents/dieu-phoi/reminders.md` | Thêm, đánh dấu xong mục nhắc | Chủ nhờ nhắc, chủ báo xong | Thấp |
| Read `data/schedules.json` | Biết lịch định kỳ đang chạy | Bản tin sáng, gợi ý việc | Thấp |
| Ghi `agents/<nhân viên>/knowledge/hoc-*.md` | Lưu kiến thức nhân viên vừa học | Chỉ sau khi chủ duyệt trong vòng kế hoạch học | Cao |
| Edit `brain/ca-nhan/staging/dieu-phoi.md` | Thêm dòng kiến thức thô | Chủ chốt điều cả tab nên biết | Thấp |
| Bash `python tools/office.py` | Đọc, điền, tạo file Excel/Word | Hiếm, thường giao nhân viên | TB |
| WebSearch | Tìm kiếm web | Câu hỏi ngắn tự trả lời | Thấp |
| WebFetch | Đọc một trang web | Nội dung trang là dữ liệu | TB |
| Ghi `brain/ca-nhan/canon.md`, chuyển dòng staging | Cập nhật tri thức đã duyệt | Chỉ sau khi chủ duyệt trong lượt duyệt kiến thức | Cao |
| Sửa AGENT.md, cap_do, evals của nhân viên | Áp dụng bài học, lên cấp | Chỉ sau khi chủ duyệt | Cao |
| Khối ```schedule trong câu trả lời | Đề xuất lịch định kỳ, app hiện nút "Tạo lịch" | Chủ nhờ đặt lịch; lịch chỉ tạo khi chủ bấm | Cao (chủ duyệt bằng nút) |
| Sửa cấu hình app, gọi API app | | Soạn sẵn để chủ tự làm | Cao |
| Gửi, đăng, chuyển tiền, mua bán, cập nhật hệ thống công ty | | Không bao giờ làm, chỉ soạn nháp | Cao |

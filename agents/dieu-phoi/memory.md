# Memory: Minh — Điều phối

Agent tự cập nhật file này sau mỗi lần làm việc. Giữ ngắn gọn; khi dài quá 150 dòng thì tóm gọn phần cũ.

## Đang làm dở
- Kênh Threads @tin.tr_20s: đã điền định hướng + văn phong (nhiều mục "đề xuất" chờ chủ xác nhận) và số liệu 90 ngày. Còn thiếu: bài mẫu (`threads-bai-mau.md`). Có bài mẫu → giao Mai lên lịch đăng tuần đầu.

- 2026-11-18: Mai đã nháp 3 bài Threads chủ đề lương (`agents/marketing/outputs/2026-11-18-threads-3-bai-luong.md`), chờ chủ duyệt. Giọng tạm xưng "tui", chờ chủ chốt "tui"/"mình" và tên series "Nhật ký văn phòng".
- 2026-11-18: Chủ chốt lịch đăng 3 bài lương: 18/11, 19/11, 20/11 lúc 11h (bài 1, 2, 3). Lịch tuần: `agents/marketing/outputs/threads/2026-W47-lich-dang.md`. Chờ chủ chọn cách xử lý câu "tập sau" ở bài 1 (A: thêm tập 2 ngày 25/11, B: "follow để coi tập sau", C: bỏ).
- 2026-11-18: Chủ chọn cách lên lịch Threads: Mai xuất file JSON, chủ nhập vào extension tự viết `C:\Users\tnli\Documents\Social Extension\threads-scheduler` (định dạng xem README + parse.js của extension). File đợt lương: `agents/marketing/outputs/threads/2026-11-18-luong-import.json`. Agent không điều khiển extension.
- 2026-11-18: Đổi lịch 3 bài lương sang 18/11 lúc 15h, 16h, 17h (11h đã qua). Trùng giờ với bộ `2026-11-18-hom-nay-import.json` (cũng 15h, 16h, 17h), chờ chủ chọn cách xử lý.

## Quyết định đã chốt
- 2026-11-18: Threads: đời sống nhân viên văn phòng, giọng gần gũi Gen Z; tránh công kích chính trị và nội dung vi phạm pháp luật. Mục tiêu đề xuất: 10.000 follower trước 28/02/2027.
- 2026-11-18: Mai (marketing) phụ trách Threads của chủ: soạn bài theo văn phong chủ + lịch đăng tuần (`agents/marketing/outputs/threads/`). Chủ tự duyệt, tự đăng.
- 2026-11-18: Giá vàng trên TV = nhẫn tròn trơn 9999 Bảo Tín Mạnh Hải (không phải SJC).
- 2026-11-17: Chia app thành 2 tab. Cá nhân (Minh điều phối, bộ não `brain/ca-nhan/`: Ngân, Mai, Khoa, Tín) và Công việc (Hải `dieu-phoi-cv` điều phối, bộ não `brain/cong-viec/`: Bảo – BA). Hai bộ não tách biệt, agent không đọc bộ não tab kia. Chỉ chủ duyệt mới vào canon.
- 2026-11-17: Repo GitHub riêng tư `thanhtin4401/agent-co`; commit bằng email cá nhân tintran11.work@gmail.com, không dùng email công ty.

## Bạn thích / không thích
- (chưa có)

## Nhật ký
- 2026-11-17: Khởi tạo agent.
- 2026-11-17: Thêm âm thanh 8-bit (bật/tắt, phím M) vào app. Nạp tài liệu "5 bước đưa AI vào công việc" vào `agents/hoc-tap/knowledge/`. Claude Code của app chưa đăng nhập được (đang chờ người dùng xác nhận trên trình duyệt).
- 2026-11-18: Cấp web cho mọi agent; thêm nút Kết nối Claude, quản lý nhân sự (xoá phải xác nhận + gõ tên), nhạc nền, tâm trạng theo context 200k. Dựng mẫu Threads cho Mai.

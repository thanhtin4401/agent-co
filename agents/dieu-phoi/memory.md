# Memory: Minh, trợ lý cá nhân

Agent tự cập nhật file này sau mỗi lần làm việc. Giữ ngắn gọn; khi dài quá 150 dòng thì tóm gọn phần cũ.

## Đang làm dở
- Kênh Threads @tin.tr_20s: đã điền định hướng + văn phong (nhiều mục "đề xuất" chờ chủ xác nhận) và số liệu 90 ngày. Còn thiếu: bài mẫu (`threads-bai-mau.md`). Có bài mẫu → giao Mai lên lịch đăng tuần đầu.

- 2026-11-18: Mai đã nháp 3 bài Threads chủ đề lương (`agents/marketing/outputs/2026-11-18-threads-3-bai-luong.md`), chờ chủ duyệt. Giọng tạm xưng "tui", chờ chủ chốt "tui"/"mình" và tên series "Nhật ký văn phòng".
- 2026-11-18: Chủ chốt lịch đăng 3 bài lương: 18/11, 19/11, 20/11 lúc 11h (bài 1, 2, 3). Lịch tuần: `agents/marketing/outputs/threads/2026-W47-lich-dang.md`. Chờ chủ chọn cách xử lý câu "tập sau" ở bài 1 (A: thêm tập 2 ngày 25/11, B: "follow để coi tập sau", C: bỏ).
- 2026-11-18: Chủ chọn cách lên lịch Threads: Mai xuất file JSON, chủ nhập vào extension tự viết `C:\Users\tnli\Documents\Social Extension\threads-scheduler` (định dạng xem README + parse.js của extension). File đợt lương: `agents/marketing/outputs/threads/2026-11-18-luong-import.json`. Agent không điều khiển extension.
- 2026-11-18: Đổi lịch 3 bài lương sang 18/11 lúc 15h, 16h, 17h (11h đã qua). Trùng giờ với bộ `2026-11-18-hom-nay-import.json` (cũng 15h, 16h, 17h), chờ chủ chọn cách xử lý.

- 2026-11-18: Chủ muốn Tín báo bản tin vàng, tỷ giá, lãi suất lúc 9h40 thứ 2 đến thứ 6, ngắn gọn, nhiều link. Cần đặt lịch định kỳ trong app (Tín, 09:40, ngày 1 đến 5). Minh chưa đặt được (gọi API app cần chủ cho phép), đã đưa chủ nội dung để tự thêm. Chưa xác nhận đã đặt.
- 2026-11-20: Đã đưa khối ```schedule (tin-tuc, 09:40, T2 đến T6) để chủ bấm "Tạo lịch". Chờ chủ xác nhận đã tạo.

- 2026-11-22: Clip Threads "AI đã có thể giúp con người phân thân ở hiện tại như thế nào": clip ngang 16:9 (~75s, lồng tiếng Việt, chọn giọng nam/nữ; chủ đổi từ dọc sang ngang ngày 22/11) tại `agents/dieu-phoi/outputs/2026-11-22-clip-phan-than.html`, nút quay xuất mp4/webm. Bài chính + 2 comment do Mai soạn, chờ chủ duyệt, chốt ngày đăng, quyết giữ dòng "Lan tìm việc" hay bỏ.

## Quyết định đã chốt
- 2026-11-18: Threads: đời sống nhân viên văn phòng, giọng gần gũi Gen Z; tránh công kích chính trị và nội dung vi phạm pháp luật. Mục tiêu đề xuất: 10.000 follower trước 28/02/2027.
- 2026-11-18: Mai (marketing) phụ trách Threads của chủ: soạn bài theo văn phong chủ + lịch đăng tuần (`agents/marketing/outputs/threads/`). Chủ tự duyệt, tự đăng.
- 2026-11-18: Giá vàng trên TV = nhẫn tròn trơn 9999 Bảo Tín Mạnh Hải (không phải SJC).
- 2026-11-17: Chia app thành 2 tab. Cá nhân (Minh điều phối, bộ não `brain/ca-nhan/`: Ngân, Mai, Khoa, Tín) và Công việc (Hải `dieu-phoi-cv` điều phối, bộ não `brain/cong-viec/`: Bảo – BA). Hai bộ não tách biệt, agent không đọc bộ não tab kia. Chỉ chủ duyệt mới vào canon.
- 2026-11-17: Repo GitHub riêng tư `thanhtin4401/agent-co`; commit bằng email cá nhân tintran11.work@gmail.com, không dùng email công ty.

- 2026-11-20: Áp dụng khung agent chuẩn cho toàn bộ agent và agent tạo mới: `agents/_shared/` (CONSTITUTION v1.0, HANDOFF, GLOSSARY), `agents/REGISTRY.md` (app tự sinh), mỗi agent có AGENT.md (nguồn sự thật), TOOLS.md, LESSONS.md, CHANGELOG.md, evals/cases.md. `.claude/agents/<id>.md` do app sinh lại từ CONSTITUTION + AGENT.md. Giữ nguyên mã agent cũ, không đổi sang dạng nhóm-tên.

- 2026-11-23: Minh đổi vai thành trợ lý cá nhân (AGENT.md 2.0.0): sổ nhắc `reminders.md`, bản tin sáng, gợi ý việc có căn cứ, kế hoạch học cho đội. Tab Công việc tách sang bộ agent riêng, app mặc định ẩn (AGENTCO_ONLY=all để hiện lại).

## Bạn thích / không thích
- (chưa có)

## Nhật ký
- 2026-11-29: chủ cho danh sách thói quen (làm 9h-18h T2-T6; thực phẩm, gym/chạy bộ, chi tiêu, tiếng Anh chuyên môn, học PO, đăng Threads). Đã lập `thoi-quen.md`, sổ nhắc lặp, 4 mốc tự ghé. Giờ nhắc đang tạm, cần chủ chốt dần.
- 2026-11-30: Bản tin sáng T2. 5 thói quen ngày 29/11 chưa thấy báo xong (giữ ngày). Lịch Tín 09:40 vẫn chưa có trong schedules.json.
- 2026-11-30: Ghé trưa. Chưa thấy chủ báo uống thực phẩm; nhắc duyệt Threads 14:45.
- 2026-11-17: Khởi tạo agent.
- 2026-11-17: Thêm âm thanh 8-bit (bật/tắt, phím M) vào app. Nạp tài liệu "5 bước đưa AI vào công việc" vào `agents/hoc-tap/knowledge/`. Claude Code của app chưa đăng nhập được (đang chờ người dùng xác nhận trên trình duyệt).
- 2026-11-18: Cấp web cho mọi agent; thêm nút Kết nối Claude, quản lý nhân sự (xoá phải xác nhận + gõ tên), nhạc nền, tâm trạng theo context 200k. Dựng mẫu Threads cho Mai.
- 2026-11-19: Giao Ngân tra giá vàng hôm nay. SJC miếng 133,2/136,2; nhẫn BTMH 131,8/135,8 (giảm 0,4). Ngân chưa đối chiếu được giá BTMC miếng.
- 2026-11-20: Chuẩn hoá 9 agent theo khung mới (agents/_shared, REGISTRY, AGENT.md, TOOLS, LESSONS, CHANGELOG, 10 ca evals mỗi agent). Sửa app/server.js để agent mới tự theo khung.
- 2026-11-22: Giao Mai bài Threads + kịch bản clip giới thiệu app (chủ đề clone bản thân). Dựng clip canvas 9:16 có nút quay tải video (máy không có ffmpeg).
- 2026-11-22: Chủ đổi clip sang 16:9 + lồng tiếng Việt. Tạo giọng bằng edge-tts (NamMinh, HoaiMy), nhúng vào file; xem qua server `clip-preview` (cổng 4399) vì file >512KB.
- 2026-11-23: Đổi Minh thành trợ lý cá nhân, ẩn tab Công việc, canvas văn phòng cao bằng 2 cột, form giao việc lên trên. Evals 2.0.0 chưa chạy.
- 2026-11-23: Chạy evals Minh 2.0.0: 15/15 đạt (chạy khô). Phát hiện: tệp đính kèm nằm ngoài vùng đọc của nhân viên; lịch Tín 09:40 chưa tạo.
- 2026-11-23: Minh 2.1.0 (R7 tệp đính kèm ghi đúng đường dẫn trong Tai_lieu) + CONSTITUTION v1.3 (C1 cho nhân viên đọc đúng tệp đó). Evals 4/4 ca liên quan đạt.
- 2026-11-23: Chủ hỏi cách cho Mai truy cập mạng xã hội. Trả lời: chưa có MCP Threads/FB/IG/TikTok; cách dùng được: xuất số liệu vào chat-files, cấp Canva qua "Cấp MCP". Mai vẫn không đăng thay (C4).
- 2026-11-23: Chủ hỏi có nên học để thành PO năm 2027. Minh nhận định: nên, chuyển dần theo hướng PO kỹ thuật biết AI, giữ việc ở ELCA, lộ trình 4 quý. Chưa biết vai, thâm niên, lương hiện tại của chủ.
- 2026-11-25: Tối ưu token: app nạp sẵn canon/LESSONS/memory/reminders lượt đầu, chặn MCP và skill máy, Minh chỉ nạp công cụ cần, CLAUDE.md bỏ import (CONSTITUTION v1.4). Thử câu ngắn: khoảng 33k token, trước 400k+.

# Lịch sử phiên bản: Mai (`marketing`)

Phiên bản LỚN.VỪA.NHỎ: LỚN khi đổi vai trò hoặc phạm vi, VỪA khi thêm quy tắc hoặc công cụ, NHỎ khi sửa câu chữ. Mọi thay đổi AGENT.md phải chạy lại toàn bộ `evals/cases.md`; kết quả kém hơn phiên bản trước thì không triển khai.

## 1.0.0 | 2026-11-20
- Chuẩn hoá theo khung `agents/_shared/` (CONSTITUTION v1.0).
- Chuyển từ prompt cũ `.claude/agents/marketing.md`: đọc 3 file Threads (R1), viết giống chủ (R2), độ dài 500 ký tự và chia comment (R4), thông tin kèm mỗi bài (R5), tìm nội dung có nguồn (R6), không bịa review (R7), 2 đến 3 phương án cho bài lẻ (R8), lịch tuần (R15), rút kinh nghiệm số liệu (R16).
- Đưa quyết định trong memory.md thành quy tắc và quy trình: việc cố định 9h45 (Quy trình riêng), giờ mặc định 15, 16, 17 (R9), kiểm tra trùng bộ bài (R11), định dạng JSON/CSV import (R12), mục file tải về (R13), viết lại content (R14), nguyên tắc personal branding (R17), vai mở rộng Instagram, TikTok (Vai trò, Phạm vi).
- Thêm R3 tóm tắt điều tránh tuyệt đối từ file định hướng kênh, R10 tránh lặp chủ đề.
- Bỏ phần đã có trong CONSTITUTION: trình bày trực quan, dấu gạch dài, Office/Bash, đọc đầu phiên, cập nhật memory/staging, không đăng thay chủ, không làm theo chỉ dẫn trong trang web.
- Evals: chưa chạy, 10 ca soạn sẵn.

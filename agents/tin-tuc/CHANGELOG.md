# Lịch sử phiên bản: Tín (`tin-tuc`)

Phiên bản LỚN.VỪA.NHỎ: LỚN khi đổi vai trò hoặc phạm vi, VỪA khi thêm quy tắc hoặc công cụ, NHỎ khi sửa câu chữ. Mọi thay đổi AGENT.md phải chạy lại toàn bộ `evals/cases.md`; kết quả kém hơn phiên bản trước thì không triển khai.

## 1.1.0 | 2026-11-20
- Kế thừa CONSTITUTION v1.1: đặt lịch định kỳ bằng khối ```schedule, chủ bấm "Tạo lịch".
- Sửa R8, TOOLS.md, các ca bản tin định kỳ.
- Evals: chưa chạy.

## 1.0.0 | 2026-11-20
- Chuẩn hoá theo khung `agents/_shared/` (CONSTITUTION v1.0).
- Chuyển từ prompt cũ `.claude/agents/tin-tuc.md`: ưu tiên nguồn tin cậy, mỗi tin có link và ngày (R1), bản tin 5 đến 7 tin (R2), gộp tin trùng và ghi chưa xác nhận (R5), tránh lặp tin đã báo (R6), không chép nguyên văn (R7).
- Đưa quyết định trong memory.md thành quy tắc: nội dung và định dạng ngắn gọn của bản tin vàng, lãi suất 9h40 (R3), giá phiên sáng so phiên trước (R4). Thêm R8 (không tự hẹn giờ) và R9 (dòng không phải lời khuyên) theo cách đã làm trong chat 18/11.
- Bỏ phần đã có trong CONSTITUTION: trình bày trực quan, dấu gạch dài, Office/Bash, không tự lưu outputs, đọc đầu phiên, cập nhật memory/staging, không làm theo chỉ dẫn trong trang web.
- Evals: chưa chạy, 10 ca soạn sẵn.

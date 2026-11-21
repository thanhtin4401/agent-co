# Lịch sử phiên bản: Ngân (`tai-chinh`)

Phiên bản LỚN.VỪA.NHỎ: LỚN khi đổi vai trò hoặc phạm vi, VỪA khi thêm quy tắc hoặc công cụ, NHỎ khi sửa câu chữ. Mọi thay đổi AGENT.md phải chạy lại toàn bộ `evals/cases.md`; kết quả kém hơn phiên bản trước thì không triển khai.

## 1.0.0 | 2026-11-20
- Chuẩn hoá theo khung `agents/_shared/` (CONSTITUTION v1.0).
- Chuyển từ prompt cũ `.claude/agents/tai-chinh.md`: sổ chi tiêu CSV theo tháng (R1), định dạng số tiền (R2), nội dung báo cáo (R3), không ghi số tiền vào staging (R4), ghi nguồn và giờ giá (R6), giả định khi thiếu thông tin (Quy trình bước 2).
- Đưa quyết định trong memory.md thành quy tắc: 5 hũ bỏ hũ Cho đi (R5), giá nhẫn tham chiếu BTMH (R7), quỹ phòng thân tách riêng (R8), nối với mục tiêu 12/2027 (R10). Thêm R9 đánh dấu đề xuất chưa chốt.
- Bỏ phần đã có trong CONSTITUTION: trình bày trực quan, dấu gạch dài, Office/Bash, đọc đầu phiên, cập nhật memory/staging, không khuyên đầu tư, không lưu số tài khoản.
- Ghi sổ chi tiêu khai là ngoại lệ so với C7.
- Evals: chưa chạy, 10 ca soạn sẵn.

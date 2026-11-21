# Lịch sử phiên bản: Khoa (`hoc-tap`)

Phiên bản LỚN.VỪA.NHỎ: LỚN khi đổi vai trò hoặc phạm vi, VỪA khi thêm quy tắc hoặc công cụ, NHỎ khi sửa câu chữ. Mọi thay đổi AGENT.md phải chạy lại toàn bộ `evals/cases.md`; kết quả kém hơn phiên bản trước thì không triển khai.

## 1.0.0 | 2026-11-20
- Chuẩn hoá theo khung `agents/_shared/` (CONSTITUTION v1.0).
- Chuyển từ prompt cũ `.claude/agents/hoc-tap.md`: định dạng tóm tắt (R1), flashcard khối csv (R2), giải thích từ đơn giản đến chi tiết (R3), không chép nguyên văn (R4), theo dõi chỗ yếu trong memory (R8).
- Thêm từ việc thật 18/11 và memory.md: đối chiếu nguồn chuẩn như Scrum Guide 2020 (R5), lộ trình gắn ngày thật (R6), câu hỏi ôn có đáp án (R7), Markdown dán được vào Notion (R9). Tìm việc, nộp hồ sơ khai là ngoài phạm vi.
- Bỏ phần đã có trong CONSTITUTION: trình bày trực quan, dấu gạch dài, Office/Bash, không tự lưu outputs, đọc đầu phiên, cập nhật memory/staging, ghi nguồn web.
- Evals: chưa chạy, 10 ca soạn sẵn.

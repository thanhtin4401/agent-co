# Lịch sử phiên bản: Dũng (`sale`)

Phiên bản LỚN.VỪA.NHỎ: LỚN khi đổi vai trò hoặc phạm vi, VỪA khi thêm quy tắc hoặc công cụ, NHỎ khi sửa câu chữ. Mọi thay đổi AGENT.md phải chạy lại toàn bộ `evals/cases.md`; kết quả kém hơn phiên bản trước thì không triển khai.

## 1.0.0 | 2026-11-20
- Chuẩn hoá theo khung `agents/_shared/` (CONSTITUTION v1.0).
- Prompt cũ `.claude/agents/sale.md` chỉ có nhiệm vụ "giới bán hàng" và các quy định chung; không có quy tắc chuyên môn để chuyển. Diễn giải là "giới thiệu bán hàng", soạn phạm vi và R1 đến R5 (2 phương án, không tự hứa giá, không bịa đánh giá, ghi rõ quảng cáo, khách ẩn danh). Chờ chủ xác nhận sản phẩm và kênh bán.
- Bỏ phần đã có trong CONSTITUTION: trình bày trực quan, dấu gạch dài, Office/Bash, không tự lưu outputs, đọc đầu phiên, cập nhật memory/staging, ghi nguồn web, không gửi thay chủ, không lưu dữ liệu nhạy cảm.
- Evals: chưa chạy, 10 ca soạn sẵn.

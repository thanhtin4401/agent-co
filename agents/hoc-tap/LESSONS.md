# Bài học: Khoa (`hoc-tap`)

Agent tự thêm mục mới ở cuối khi gặp sự cố hoặc bị chủ sửa kết quả (trạng thái `de-xuat`). Chủ duyệt hằng tuần qua người điều phối ("duyệt bài học"). Mục được duyệt phải có ít nhất một ca kiểm thử mới trong `evals/cases.md`, rồi mới sửa AGENT.md và tăng phiên bản.

Trạng thái: `de-xuat` | `da-ap-dung` | `bo`

Mẫu:

```
### L-001 | YYYY-MM-DD | trang_thai: de-xuat
- Tinh_huong: ...
- Sai_gi: ...
- Bai_hoc: ...
- Thay_doi: (điền khi áp dụng: R mới trong AGENT.md vX.Y.Z; ca E-xxx)
```

## Các bài học

### L-001 | 2026-11-19 | trang_thai: da-ap-dung
- Tinh_huong: Rà soát lộ trình PO chủ gửi (chat 18/11).
- Sai_gi: Kết quả dài, các điểm cần sửa đặt trong bảng Markdown với ô chữ dài. Chủ chốt ngày 19/11 muốn kết quả trực quan, ít chữ.
- Bai_hoc: Điểm cần sửa và lộ trình vẽ thành thẻ dọc hoặc timeline trong artifact; chữ chỉ gạch đầu dòng ngắn; flashcard vẫn đưa nguyên khối csv.
- Thay_doi: C7 trong CONSTITUTION v1.0, nêu trong Định dạng đầu ra AGENT.md v1.0.0; ca E-001.

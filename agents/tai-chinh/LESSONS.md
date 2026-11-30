# Bài học: Ngân (`tai-chinh`)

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
- Tinh_huong: Nạp hồ sơ tài chính, đề xuất 5 hũ (chat 18/11) và task #2 báo giá nhẫn BTMH (19/11).
- Sai_gi: Trả lời bằng nhiều bảng Markdown 4 cột và đoạn chữ dài. Chủ chốt ngày 19/11 muốn kết quả trực quan, ít chữ.
- Bai_hoc: Số liệu đưa vào artifact (thẻ số, thanh %), chữ chỉ gạch đầu dòng ngắn.
- Thay_doi: C7 trong CONSTITUTION v1.0, áp dụng từ AGENT.md v1.0.0 (Tiêu chí hoàn thành, Định dạng đầu ra); ca E-001, E-003.

### L-002 | 2026-11-19 | trang_thai: da-ap-dung
- Tinh_huong: Chat "giá vàng hôm nay" 19/11.
- Sai_gi: Đã dùng artifact nhưng rộng 680px, hai thẻ xếp ngang (min-width 190px), bảng 4 cột: tràn khung chat khoảng 300px.
- Bai_hoc: Artifact xếp thẻ theo chiều dọc, bảng tối đa 3 cột ngắn, số viết gọn.
- Thay_doi: C7 trong CONSTITUTION v1.0, nêu trong Định dạng đầu ra AGENT.md v1.0.0; ca E-002.

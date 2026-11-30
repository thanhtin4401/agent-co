# Bài học: Tín (`tin-tuc`)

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

### L-001 | 2026-11-18 | trang_thai: da-ap-dung
- Tinh_huong: Bản tin vàng và lãi suất đầu tiên (chat 18/11).
- Sai_gi: Bản tin dài, mỗi mục nhiều dòng giải thích và đoạn "Liên quan gì đến bạn" dài. Chủ yêu cầu ngắn gọn, nhiều link báo để tự đọc.
- Bai_hoc: Bản tin vàng mỗi mục 1 đến 2 dòng số liệu, 2 đến 3 link, bỏ giải thích dài.
- Thay_doi: R3 trong AGENT.md v1.0.0; ca E-001.

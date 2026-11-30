# Bài học: Hoa (`senior-ba`)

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
- Tinh_huong: KH-001 chặng 3, knowledge và canon chưa có đơn giá giờ công. Prompt cũ yêu cầu để trống và ghi "chủ điền đơn giá".
- Sai_gi: Hoa dùng đơn giá đề xuất 250.000 đồng/giờ theo lời Hải, tính toàn bộ báo giá trên số đó. Có ghi chú "chủ xác nhận", nhưng quy tắc cũ và cách làm thực tế lệch nhau, dễ khiến số tạm bị gửi khách như số chốt.
- Bai_hoc: Đơn giá có ba trạng thái: lấy từ knowledge/canon, đơn giá tạm do Hải hoặc chủ đưa, hoặc để trống. Đơn giá tạm phải ghi rõ ở đầu báo giá và trình bày theo công thức giờ x đơn giá.
- Thay_doi: R5 trong AGENT.md v1.0.0; ca E-002, E-004.

### L-002 | 2026-11-19 | trang_thai: da-ap-dung
- Tinh_huong: KH-001 chặng 3, mục gói bảo trì sau bảo hành.
- Sai_gi: Hoa tự đặt số giờ mỗi tháng và giá cho gói bảo trì khi Tín chưa có EST (có chú thích "chưa có EST của Tín"), trái quy tắc "công lấy đúng EST của Tín".
- Bai_hoc: Hạng mục chưa có EST thì ghi "chờ EST của Tín" và đưa vào gói chuyển giao cho Hải, không tự đặt số.
- Thay_doi: R4 trong AGENT.md v1.0.0; ca E-003.

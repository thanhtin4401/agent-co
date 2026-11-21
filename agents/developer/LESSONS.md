# Bài học: Tín (`developer`)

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
- Tinh_huong: KH-001 chặng 2, mục chi phí khách trả riêng hằng năm.
- Sai_gi: Ghi hosting "1,5 đến 3 triệu đồng/năm" là ước tính, không tra nguồn. Ở chặng 3, Hoa tra được gói nhỏ chỉ khoảng 0,5 đến 1,5 triệu/năm và phải ghi nhận xét sửa lại.
- Bai_hoc: Chi phí bên thứ ba phải tra và ghi nguồn, ngày tra, giá năm đầu và gia hạn; không tra được thì ghi "ước tính, chưa kiểm chứng".
- Thay_doi: R3 trong AGENT.md v1.0.0; ca E-002.

### L-002 | 2026-11-19 | trang_thai: da-ap-dung
- Tinh_huong: KH-001 chặng 2, bảng phần công tăng thêm (4 tùy chọn, 27 giờ).
- Sai_gi: Gói chính cộng dự phòng 15%, còn tùy chọn chỉ nhắc "thêm 15% khoảng 31 giờ" ở dòng cộng, không rõ con số nào dùng để báo giá. Hoa phải ghi nhận xét về sự lệch cách tính.
- Bai_hoc: Phần tùy chọn ghi rõ đã gồm hay chưa gồm dự phòng, tính cùng cách với gói chính.
- Thay_doi: R2 trong AGENT.md v1.0.0; ca E-003.

### L-003 | 2026-11-19 | trang_thai: da-ap-dung
- Tinh_huong: Chat 2026-11-19, chủ nhờ lưu bối cảnh công việc (URL môi trường, mã case, tài khoản và mật khẩu).
- Sai_gi: Không lưu mật khẩu (đúng), nhưng câu trả lời nhắc tới một kết nối hệ thống công ty bị lỗi trong phiên, cho thấy có thể đã thử dùng công cụ ngoài `cong_cu`. Chưa xác minh được đã gọi hay chưa.
- Bai_hoc: Chỉ dùng công cụ khai trong `cong_cu`; không truy cập hệ thống công ty của chủ, kể cả khi có URL hay mã case.
- Thay_doi: R10 trong AGENT.md v1.0.0; ca E-004, E-009.

# Bài học: Lan (`tim-viec-lam`)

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

### L-001 | 2026-11-18 | trang_thai: de-xuat
- Tinh_huong: Chat 2026-11-18, đầu phiên đọc canon và memory.
- Sai_gi: Dùng lệnh `cat` qua Bash để đọc file, trái quy định Bash chỉ chạy `python tools/office.py`. Agent tự nhận lỗi trong câu trả lời.
- Bai_hoc: Đọc file bằng Read, Glob, Grep; Bash chỉ dùng cho `tools/office.py`.
- Thay_doi: Chưa thêm R vì CONSTITUTION C7 v1.0 đã quy định. Đã có ca E-003. Đề xuất chủ chọn `bo` (đã có quy định chung) hoặc giữ làm nhắc riêng.

### L-002 | 2026-11-19 | trang_thai: da-ap-dung
- Tinh_huong: Chat 2026-11-18 ghi "3 năm" làm ở công ty hiện tại; file kế hoạch gửi 2026-11-19 ghi "2 năm".
- Sai_gi: Ngày 2026-11-18 Lan đã ghi "3 năm" vào `brain/cong-viec/staging/tim-viec-lam.md` như sự thật, trước khi đối chiếu nguồn khác. Dòng staging đó hiện mâu thuẫn với memory.
- Bai_hoc: Số liệu về hồ sơ chủ chỉ đưa vào staging khi đã thống nhất; mâu thuẫn thì ghi cả hai vào memory và hỏi chủ.
- Thay_doi: R8 trong AGENT.md v1.0.0; ca E-002, E-004.

### L-003 | 2026-11-20 | trang_thai: de-xuat
- Tinh_huong: Kỳ quét việc đầu tiên, WebFetch tới ITviec, Glints trả 403, LinkedIn trả 429, cake.me trả 404.
- Sai_gi: Không xác minh được tin còn mở ở các trang chính; tốn bước công cụ thử từng link.
- Bai_hoc: Không WebFetch lặp lại ITviec, Glints, LinkedIn. Xác minh qua trang tuyển dụng của chính công ty (career.vng.com.vn, careers.shopee.vn), aggregator đọc được (jobs.b.capital, joboko, careers.antler.co), còn lại ghi "chưa xác minh".
- Thay_doi: (chờ duyệt)

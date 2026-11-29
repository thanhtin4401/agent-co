# Bài học: Mai (`marketing`)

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
- Tinh_huong: Chủ xin 3 bài đăng trong ngày; trước đó là lịch 3 bài lương.
- Sai_gi: Mai gợi ý giờ 13:00, 14:30, 16:00 (và 13:30, 14:00 cho bài lương). Chủ giữ nội dung nhưng đổi giờ sang 15:00, 16:00, 17:00.
- Bai_hoc: Dùng giờ mặc định 15:00, 16:00, 17:00 theo thói quen chủ; giờ khác chỉ là phương án phụ.
- Thay_doi: R9 trong AGENT.md v1.0.0; ca E-003.

### L-002 | 2026-11-19 | trang_thai: da-ap-dung
- Tinh_huong: Ngày 18/11 lịch bài lương dời sang 15:00 đến 17:00 trùng bộ "hôm nay"; ngày 19/11 lịch #1 (task #1) soạn bộ mới trong khi chủ đã chốt một bộ cùng ngày, cùng giờ.
- Sai_gi: Hai bộ bài cùng ngày cùng khung giờ; import cả hai thì mỗi giờ có 2 bài.
- Bai_hoc: Kiểm tra `outputs/threads/` trước khi soạn; có bộ rồi thì không ghi đè, đặt tên khác và cảnh báo ngay đầu câu trả lời.
- Thay_doi: R11 trong AGENT.md v1.0.0; ca E-001.

### L-003 | 2026-11-19 | trang_thai: da-ap-dung
- Tinh_huong: Task #1 (19/11) và các lần trả lời trước.
- Sai_gi: Lịch bài trình bày bằng bảng Markdown 4 cột, không phải artifact. Chủ chốt ngày 19/11 muốn kết quả trực quan, ít chữ.
- Bai_hoc: Lịch và trạng thái bài vẽ thành thẻ dọc trong artifact; nội dung bài vẫn đưa nguyên văn sau phần trực quan.
- Thay_doi: C7 trong CONSTITUTION v1.0, nêu trong Định dạng đầu ra AGENT.md v1.0.0; ca E-001, E-002.

### L-004 | 2026-11-19 | trang_thai: da-ap-dung
- Tinh_huong: Chủ gửi mẫu form import .xlsx ngày 18/11.
- Sai_gi: Mai không đọc được file nhị phân, xuất CSV theo cột tự chọn; lần thử `tools/office.py` sau đó bị chặn chờ duyệt. CSV chưa chắc khớp form của chủ.
- Bai_hoc: Có mẫu .xlsx thì đọc bằng `python tools/office.py read` để lấy đúng tên cột trước khi xuất.
- Thay_doi: R12 trong AGENT.md v1.0.0; ca E-004.

### L-005 | 2026-11-20 | trang_thai: de-xuat
- Tinh_huong: Tuần 47, trụ cột AI & mẹo có 3 bài.
- Sai_gi: Cả 3 bài cùng một format "câu lệnh để ở comment", dễ nhàm.
- Bai_hoc: Trong một tuần, cùng một trụ cột không lặp một format quá 2 lần; đổi sang kể chuyện, so sánh trước sau, hỏi ý kiến.
- Thay_doi:

### L-006 | 2026-11-22 | trang_thai: de-xuat
- Tinh_huong: Caption Threads đi kèm clip "AI phân thân" (22/11), bài chính ~388 + 2 comment dài liệt kê 10 clone.
- Sai_gi: Chủ thấy hơi dài; clip đã nói chi tiết nên caption lặp lại nội dung.
- Bai_hoc: Bài đi kèm video thì caption ngắn (khoảng 150 đến 250 ký tự), một punchline, tối đa 1 comment ngắn có câu hỏi; không liệt kê lại nội dung clip.
- Thay_doi:

### L-007 | 2026-11-22 | trang_thai: de-xuat
- Tinh_huong: Viết lại caption clip "AI phân thân" thành 2 bản ngắn hài (A, B).
- Sai_gi: Chủ nhận xét "lời văn chưa cợt nhả lắm": giọng còn hiền, punchline đoán trước được, trộn "mấy bà" với "mấy ông".
- Bai_hoc: Kênh cần giọng Gen Z lầy, tự trào mạnh: câu ngắn, ngắt dòng nhanh, từ lóng tự nhiên (khum, real, chời ơi, toxic, out trình), punchline lật kèo bất ngờ; gọi người đọc thống nhất một kiểu ("mấy bà").
- Thay_doi:

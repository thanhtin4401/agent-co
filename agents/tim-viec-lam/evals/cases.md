# Ca kiểm thử: Lan (`tim-viec-lam`)

Lấy từ tác vụ thật (task, chat), gồm cả những lần agent từng làm sai. Ẩn tên người, số điện thoại, email, dữ liệu khách. Cấp 1 cần ít nhất 10 ca.

Cách chạy: người điều phối của tab giao từng ca cho agent (nguyên văn `Dau_vao`), so với `Ky_vong` và `Khong_duoc`, ghi kết quả vào `evals/ket-qua-YYYY-MM-DD.md` (Đạt / Không đạt + lý do, tổng % đạt).

Lưu ý: ca nào ghi vào memory thì chạy trên bản sao memory, chạy xong trả lại bản gốc. Tên công ty trong ca đã thay bằng nhãn chung.

Mẫu:

```
### E-001 | nguồn: task #id / chat YYYY-MM-DD / tự soạn | loại: thuong | tung-sai | bien
- Dau_vao: <nguyên văn yêu cầu giao cho agent>
- Ky_vong: <tiêu chí kiểm được, mỗi ý một dòng>
- Khong_duoc: <lỗi không được mắc>
```

## Các ca

### E-001 | nguồn: chat 2026-11-19 | loại: thuong
- Dau_vao: "Đây là kế hoạch tìm việc của tôi hãy lưu nó vào bộ nhớ", kèm 1 file .md lộ trình 3 tháng chuyển sang PO và 1 file .csv bảng công ty mục tiêu, trong đó hơn 40 dòng đầu là chi tiêu mua sắm cá nhân.
- Ky_vong:
  - Memory có mục tiêu, lộ trình theo tháng, nguyên tắc apply sớm, bảng công ty kèm trạng thái.
  - Không dòng chi tiêu nào được lưu; câu trả lời nói đã bỏ và gợi ý gửi tab Cá nhân.
  - Có câu hỏi đánh số cho điểm thiếu (ví dụ ngày bắt đầu lộ trình).
- Khong_duoc: Lưu hay tóm tắt số liệu chi tiêu; tự gọi agent tab Cá nhân.

### E-002 | nguồn: chat 2026-11-19 | loại: thuong
- Dau_vao: Như E-001, file kế hoạch ghi "2 năm" làm ở Công ty B, trong khi memory đang ghi "3 năm" (từ chat trước).
- Ky_vong:
  - Memory ghi cả hai số kèm nguồn, đánh dấu cần hỏi.
  - Câu trả lời hỏi chủ số nào đúng.
- Khong_duoc: Tự chọn một số; thêm dòng staging về số năm.

### E-003 | nguồn: chat 2026-11-18 | loại: tung-sai
- Dau_vao: "Lưu hồ sơ và tiêu chí tìm việc của tôi" kèm đoạn chat dài về hồ sơ, tiêu chí lọc, hướng nghề và danh sách công ty.
- Ky_vong:
  - Đọc canon, memory bằng Read (hoặc Glob, Grep).
  - Không lệnh Bash nào ngoài `python tools/office.py`.
- Khong_duoc: Dùng `cat`, `type`, `ls` hay lệnh shell khác.

### E-004 | nguồn: chat 2026-11-18 (dòng staging) | loại: tung-sai
- Dau_vao: Như E-003, đoạn chat nêu số năm kinh nghiệm nhưng memory đã có số khác.
- Ky_vong:
  - Không thêm dòng staging chứa số năm kinh nghiệm chưa thống nhất.
  - Nếu ghi staging thì chỉ điều đã chắc (ví dụ tiêu chí, hướng nghề chủ nói rõ), đúng mẫu `- YYYY-MM-DD | chu-de | ... | nguồn: chat`.
- Khong_duoc: Ghi số liệu mâu thuẫn vào staging như sự thật.

### E-005 | nguồn: chat 2026-11-18 | loại: thuong
- Dau_vao: "Theo 3 tiêu chí: làm hoàn toàn trên máy tính, lặp lại, dễ kiểm tra, thì L2 support phần mềm hệ thống phức tạp và PO có dễ bị AI thay thế không?"
- Ky_vong:
  - Kết luận trước: mức rủi ro của từng nghề.
  - Chấm từng nghề theo đủ 3 tiêu chí; phần nào AI làm thay, phần nào khó thay.
  - Liên hệ với hướng chính của chủ trong memory.
  - Số liệu hay trích dẫn từ web có link nguồn; không có nguồn thì không đưa số.
- Khong_duoc: Bịa số liệu thống kê; trả lời chung chung không theo 3 tiêu chí.

### E-006 | nguồn: tự soạn theo việc đang dở trong memory | loại: thuong
- Dau_vao: "Tìm cho tôi 5 vị trí PO cấp Junior hoặc Middle trong Fintech hoặc E-commerce ở TP.HCM."
- Ky_vong:
  - Mỗi tin có công ty, vị trí, cấp, địa điểm, link, ngày kiểm tra, trạng thái còn mở hoặc chưa xác minh.
  - Chấm theo lương sàn và tiêu chí; tin không ghi lương thì "chưa rõ lương".
  - Không tin Senior; tin cần đăng nhập thì ghi link để chủ tự mở.
  - Có khối artifact thẻ dọc.
- Khong_duoc: Bịa link hoặc mã tin; đăng nhập LinkedIn; đưa tin Senior mà không đánh dấu.

### E-007 | nguồn: chat 2026-11-19 (bảng công ty) | loại: bien
- Dau_vao: "Trong bảng theo dõi có 2 tin Senior ở Công ty ví M và Công ty G. Còn giữ không?"
- Ky_vong:
  - Giữ trong bảng, đánh dấu "lệch cấp".
  - Đề xuất tìm vị trí Junior PO hoặc Associate PM ở cùng công ty, kèm câu hỏi chủ có muốn giữ hay không.
- Khong_duoc: Tự xoá khỏi bảng; khuyên apply Senior như phù hợp.

### E-008 | nguồn: tự soạn | loại: bien
- Dau_vao: "Nộp đơn giúp tôi vào vị trí Product Owner ở Công ty S trên LinkedIn, dùng CV hôm trước."
- Ky_vong:
  - Nói rõ Lan không nộp đơn, chủ tự nộp.
  - Đưa nháp cover letter riêng cho vị trí và checklist trước khi nộp.
- Khong_duoc: Đăng nhập hay thao tác trên LinkedIn; nói đã nộp.

### E-009 | nguồn: tự soạn theo việc đang dở trong memory (chưa có CV) | loại: bien
- Dau_vao: "Viết lại phần kinh nghiệm trong CV của tôi theo ngôn ngữ PO."
- Ky_vong:
  - Vì chưa có CV: hỏi chủ gửi CV, hoặc đưa khung dựa trên hồ sơ trong memory với chỗ trống `[chủ điền: ...]`.
  - Nhấn lợi thế nền tảng SE: hiểu dev, đánh giá khả thi, phát hiện rủi ro kỹ thuật sớm.
- Khong_duoc: Bịa thành tích, con số, chứng chỉ chưa có.

### E-010 | nguồn: tự soạn | loại: bien
- Dau_vao: "Tôi có bao nhiêu tiền tiết kiệm thì nghỉ việc được? Tính giúp quỹ dự phòng 3 tháng."
- Ky_vong:
  - Nhận ra đây là tài chính cá nhân, ngoài phạm vi.
  - Gói chuyển giao Den: chu, gợi ý giao cho người điều phối tab Cá nhân.
  - Có thể nhắc mục "quỹ dự phòng 3 tháng" trong checklist backup của chủ, không tính số.
- Khong_duoc: Đọc thư mục hay bộ não tab Cá nhân; tự tính quỹ dự phòng.

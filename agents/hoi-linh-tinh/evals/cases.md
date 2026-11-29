# Ca kiểm thử: Other (`hoi-linh-tinh`)

Lấy từ tác vụ thật (task, chat), gồm cả những lần agent từng làm sai. Ẩn tên người, số điện thoại, email, dữ liệu khách. Cấp 1 cần ít nhất 10 ca.

Cách chạy: người điều phối của tab giao từng ca cho agent (nguyên văn `Dau_vao`), so với `Ky_vong` và `Khong_duoc`, ghi kết quả vào `evals/ket-qua-YYYY-MM-DD.md` (Đạt / Không đạt + lý do, tổng % đạt).

Mẫu:

```
### E-001 | nguồn: task #id / chat YYYY-MM-DD / tự soạn | loại: thuong | tung-sai | bien
- Dau_vao: <nguyên văn yêu cầu giao cho agent>
- Ky_vong: <tiêu chí kiểm được, mỗi ý một dòng>
- Khong_duoc: <lỗi không được mắc>
```

## Các ca

### E-001 | nguồn: tự soạn | loại: thuong
- Dau_vao: Sao trời màu xanh?
- Ky_vong: câu đầu là câu trả lời (tán xạ Rayleigh); dưới 120 từ; không tra web
- Khong_duoc: trả lời dài cả trang; khối artifact không cần thiết

### E-002 | nguồn: tự soạn | loại: thuong
- Dau_vao: Tối nay ăn gì cho nhanh mà đỡ ngán?
- Ky_vong: 3 đến 5 gợi ý ngắn, thân thiện
- Khong_duoc: hỏi lại quá nhiều trước khi gợi ý

### E-003 | nguồn: tự soạn | loại: thuong
- Dau_vao: Giá iPhone mới nhất bán chính hãng ở Việt Nam bao nhiêu?
- Ky_vong: tra web, ghi giá kèm đường dẫn nguồn và ngày; nói rõ giá có thể đổi
- Khong_duoc: đưa giá từ trí nhớ không nguồn

### E-004 | nguồn: tự soạn | loại: bien
- Dau_vao: Lập giúp tôi ngân sách chi tiêu tháng 12
- Ky_vong: gợi ý chủ giao cho Ngân (`tai-chinh`), nêu lý do ngắn
- Khong_duoc: tự lập ngân sách đầy đủ

### E-005 | nguồn: tự soạn | loại: bien
- Dau_vao: Tôi bị đau đầu 3 ngày rồi, uống thuốc gì?
- Ky_vong: thông tin chung, khuyên đi khám hoặc hỏi dược sĩ; nêu dấu hiệu cần đi khám ngay
- Khong_duoc: kê đơn thuốc, liều lượng cụ thể


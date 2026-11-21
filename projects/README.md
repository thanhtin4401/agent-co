# Hồ sơ yêu cầu khách hàng (tab Công việc)

Mỗi yêu cầu của khách là một thư mục `projects/KH-<số 3 chữ số>-<ten-ngan-khong-dau>/`, ví dụ `projects/KH-001-app-dat-ve/`.
Hải tạo thư mục; Hoa (`senior-ba`) và Tín (`developer`) đọc và ghi vào đây để chuyển việc cho nhau.
Chỉ agent tab Công việc dùng thư mục này. Agent tab Cá nhân không đọc.

## Các file trong một hồ sơ

| File | Ai viết | Nội dung |
|---|---|---|
| `00-trang-thai.md` | Hải | Khách, ngày nhận, chặng hiện tại, đang chờ ai, nhật ký các chặng |
| `01-yeu-cau.md` | Hải | Yêu cầu gốc của khách, chép nguyên văn + tệp đính kèm (đường dẫn) |
| `02-kha-thi.md` | Hoa | Đánh giá khả thi, yêu cầu đã rõ chưa, danh sách câu hỏi cho khách |
| `03-solution-est.md` | Tín | Hướng giải pháp, phân rã hạng mục, EST theo hạng mục, rủi ro, giả định |
| `04-bao-gia.md` | Hoa | Báo giá cho khách dựa trên EST (có thể xuất thêm .docx/.xlsx) |
| `05-giao-viec.md` | Hoa | Danh sách task giao cho dev sau khi khách duyệt |
| `06-ket-qua.md` | Tín | Kết quả thực thi: solution chi tiết, sản phẩm, việc còn lại |
| `07-nghiem-thu.md` | Hoa | Hoa rà kết quả của Tín so với yêu cầu, điểm cần sửa |

Phản hồi của khách (trả lời câu hỏi, yêu cầu sửa báo giá) được Hải ghi thêm vào cuối `01-yeu-cau.md` dưới mục `## Phản hồi của khách (YYYY-MM-DD)`.

## Các chặng

| Chặng | Trạng thái trong `00-trang-thai.md` | Ai | Dừng chờ chủ? |
|---|---|---|---|
| 1 | `1-quet-yeu-cau` | Hoa | Có, nếu yêu cầu chưa rõ hoặc không khả thi |
| 2 | `2-solution-est` | Tín | Không |
| 3 | `3-bao-gia` | Hoa | **Có: chờ khách duyệt báo giá** |
| 4 | `4-thuc-thi` | Hoa giao việc, Tín làm | Không |
| 5 | `5-nghiem-thu` | Hoa | Có: trả kết quả cho chủ |
| xong | `xong` hoặc `huy` | | |

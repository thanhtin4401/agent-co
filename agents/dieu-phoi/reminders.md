# Sổ nhắc: Minh, trợ lý cá nhân

Minh đọc file này mỗi lần làm việc. App đọc file này mỗi phút: mục có giờ (HH:MM) và ngày đến hạn thì app **reo chuông trong app và hiện thông báo Windows đúng giờ** (khi máy và app đang chạy).

Mẫu một dòng:
`- [ ] YYYY-MM-DD HH:MM | việc cần làm | lap: khong / hang-ngay / ngay-thuong / cuoi-tuan / hang-tuan T2 / hang-thang 05 | nguon: chat YYYY-MM-DD`
- Không có giờ thì bỏ HH:MM (app không reo, Minh nhắc trong lần ghé).
- `ngay-thuong` = thứ 2 đến thứ 6, `cuoi-tuan` = thứ 7 và Chủ nhật.
- Ngày ở đầu dòng là **lần đến hạn kế tiếp**. Mục lặp: khi chủ báo xong lần này thì dời ngày sang lần kế tiếp (không chuyển sang Đã xong), nhờ vậy app không reo lại việc đã làm. Chủ chưa báo xong thì ngày giữ nguyên và app reo lại vào lần lặp sau.
- Mục không lặp: app reo một lần vào đúng ngày giờ. Chủ báo xong hoặc bỏ thì chuyển sang Đã xong.

## Đang chờ
- [ ] 2026-11-29 07:45 | Uống thực phẩm bổ sung | lap: hang-ngay | nguon: chat 2026-11-29
- [ ] 2026-11-30 14:45 | Duyệt và đăng bài Threads (giờ đăng 15:00, 16:00, 17:00) | lap: ngay-thuong | nguon: chat 2026-11-29
- [ ] 2026-11-29 18:30 | Đi tập gym hoặc chạy bộ | lap: hang-ngay | nguon: chat 2026-11-29
- [ ] 2026-11-29 20:00 | Học tiếng Anh chuyên môn | lap: hang-ngay | nguon: chat 2026-11-29
- [ ] 2026-11-29 20:45 | Học Product Owner với Quỳnh (nhắn "bài hôm nay") | lap: hang-ngay | nguon: chat 2026-11-29
- [ ] 2026-11-29 21:30 | Ghi chi tiêu trong ngày (nhắn Minh để chuyển Ngân) | lap: hang-ngay | nguon: chat 2026-11-29

## Đã xong
- (chưa có)

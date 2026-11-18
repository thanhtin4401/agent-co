# Bộ não Cá nhân (second brain)

Kiến thức chung của **tab Cá nhân**: mọi agent trong tab này học từ nhau qua đây. Mỗi agent vẫn có kho riêng trong `agents/<agent>/`; thư mục này chỉ chứa những gì cả đội Cá nhân cần biết.

Agent tab Công việc **không được đọc** thư mục này.

## Cấu trúc

| Đường dẫn | Là gì | Ai đọc | Ai ghi |
|---|---|---|---|
| `canon.md` | Tri thức **đã kiểm chứng**: về bạn, mục tiêu, quy tắc đã chốt, bài học đã duyệt | Mọi agent tab Cá nhân, trước mỗi lần làm việc | Chỉ bạn, hoặc Minh sau khi bạn duyệt |
| `staging/<agent>.md` | Bài học **thô**, chưa duyệt, do agent tự ghi | Minh (khi tổng hợp để duyệt) | Mỗi agent chỉ ghi file của mình |
| `staging/_da-xu-ly.md` | Lưu vết dòng đã duyệt / đã bỏ | Minh | Minh |

## Vòng lặp

1. **Làm việc:** agent đọc `canon.md` cùng memory riêng.
2. **Ghi bài học:** khi phát hiện điều agent khác cũng nên biết, thêm một dòng vào `staging/<agent>.md`.
3. **Duyệt hằng tuần:** nhắn Minh "duyệt kiến thức". Minh gom staging thành danh sách đề xuất; bạn chọn giữ / sửa / bỏ.
4. **Vào canon:** Minh chép phần được giữ vào `canon.md`, chuyển các dòng đã xử lý sang `staging/_da-xu-ly.md`.

## Định dạng một dòng staging

```
- 2026-11-17 | chu-de | Bài học viết ngắn gọn, một ý | nguồn: task #12 / chat
```

## Không được ghi ở đây

Mật khẩu, API key, số tài khoản ngân hàng, số thẻ, giấy tờ tùy thân, hay thông tin cá nhân của người khác.

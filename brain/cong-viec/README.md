# Bộ não Công việc (company brain)

Kiến thức chung của **tab Công việc**: dự án, khách hàng, quy trình, đặc tả, quyết định và bài học chuyên môn. Mọi agent trong tab Công việc học từ nhau qua đây.

Agent tab Công việc **không được đọc** `brain/ca-nhan/` hay thư mục của agent tab Cá nhân.

## Cấu trúc

| Đường dẫn | Là gì | Ai đọc | Ai ghi |
|---|---|---|---|
| `canon.md` | Tri thức **đã kiểm chứng** của công việc | Mọi agent tab Công việc, trước mỗi lần làm việc | Chỉ bạn, hoặc Hải sau khi bạn duyệt |
| `staging/<agent>.md` | Bài học **thô**, chưa duyệt, do agent tự ghi | Hải (khi tổng hợp để duyệt) | Mỗi agent chỉ ghi file của mình |
| `staging/_da-xu-ly.md` | Lưu vết dòng đã duyệt / đã bỏ | Hải | Hải |

## Vòng lặp

1. **Làm việc:** agent đọc `canon.md` cùng memory riêng.
2. **Ghi bài học:** khi phát hiện điều agent khác cũng nên biết, thêm một dòng vào `staging/<agent>.md`.
3. **Duyệt hằng tuần:** nhắn Hải "duyệt kiến thức". Hải gom staging thành danh sách đề xuất; bạn chọn giữ / sửa / bỏ.
4. **Vào canon:** Hải chép phần được giữ vào `canon.md`, chuyển các dòng đã xử lý sang `staging/_da-xu-ly.md`.

## Định dạng một dòng staging

```
- 2026-11-17 | chu-de | Bài học viết ngắn gọn, một ý | nguồn: task #12 / chat
```

## Không được ghi ở đây

Mật khẩu, API key, token, số tài khoản, giấy tờ tùy thân; dữ liệu cá nhân của khách hàng (số điện thoại, email, CMND…); tài liệu mật mà công ty không cho phép đưa vào công cụ AI.

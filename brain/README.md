# Hai bộ não của Agent Co.

App chia làm 2 tab, mỗi tab có đội agent và bộ não riêng:

| Tab | Bộ não | Điều phối | Ai được đọc |
|---|---|---|---|
| **Cá nhân** | `brain/ca-nhan/` (second brain: cách bạn nghĩ, mục tiêu, sở thích, đời sống) | Minh (`dieu-phoi`) | Chỉ agent tab Cá nhân |
| **Công việc** | `brain/cong-viec/` (company brain: dự án, khách hàng, quy trình, bài học chuyên môn) | Hải (`dieu-phoi-cv`) | Chỉ agent tab Công việc |

**Quy tắc tách biệt:** agent tab Công việc **không bao giờ** đọc `brain/ca-nhan/` hay thư mục của agent tab Cá nhân, và ngược lại. Như vậy chuyện riêng không lọt vào việc công ty, và tài liệu công ty không lẫn vào đời sống cá nhân.

Mỗi bộ não có cùng cấu trúc: `canon.md` (đã duyệt), `staging/<agent>.md` (bài học thô), `staging/_da-xu-ly.md` (lưu vết). Xem `README.md` trong từng thư mục.

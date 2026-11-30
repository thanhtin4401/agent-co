# Danh mục agent

<!-- File SINH TỰ ĐỘNG bởi app từ agents/agents.json + front matter của agents/<id>/AGENT.md. Đừng sửa tay: sửa AGENT.md hoặc thêm/xoá agent trong app. -->

| Mã | Tên | Tab | Vai trò | Phiên bản | Cấp | Phụ trách | Trạng thái | Chuyển giao tới |
|---|---|---|---|---|---|---|---|---|
| `dieu-phoi` | Minh | Cá nhân | Trợ lý cá nhân | 2.2.0 | 1 | Chủ | dang-chay | tai-chinh, marketing, hoc-tap, tin-tuc, sale, hoi-linh-tinh, co-van-po, chu |
| `dieu-phoi-cv` | Hải | Công việc | Điều phối | 1.0.1 | 1 | Chủ | dang-chay | senior-ba, developer, tim-viec-lam, chu |
| `tai-chinh` | Ngân | Cá nhân | Nhân viên tài chính | 1.0.0 | 1 | Chủ | dang-chay | dieu-phoi, chu |
| `marketing` | Mai | Cá nhân | Nhân viên social marketing | 1.0.0 | 1 | Chủ | dang-chay | dieu-phoi, chu |
| `hoc-tap` | Khoa | Cá nhân | Thư viện | 2.0.0 | 1 | Chủ | dang-chay | dieu-phoi, chu |
| `tin-tuc` | Tín | Cá nhân | Nhân viên cập nhật tin tức | 1.1.0 | 1 | Chủ | dang-chay | dieu-phoi, chu |
| `senior-ba` | Hoa | Công việc | Senior BA | 1.0.0 | 1 | Chủ | dang-chay | dieu-phoi-cv, chu |
| `tim-viec-lam` | Lan | Công việc | Tìm việc làm | 1.0.0 | 1 | Chủ | dang-chay | dieu-phoi-cv, chu |
| `developer` | Tín | Công việc | Developer | 1.0.0 | 1 | Chủ | dang-chay | dieu-phoi-cv, chu |
| `sale` | Dũng | Cá nhân | Nhân viên sale | 1.0.0 | 1 | Chủ | dang-chay | dieu-phoi, chu |
| `hoi-linh-tinh` | Other | Cá nhân | Hỏi linh tinh | 1.0.0 | 1 | Chủ | thu-nghiem | dieu-phoi, chu |
| `co-van-po` | Quỳnh | Cá nhân | Cố vấn PO | 1.1.0 | 1 | Chủ | thu-nghiem | dieu-phoi, hoc-tap, chu |
| `tp-idea-test` | Vy | Idea Test | Trưởng phòng | 1.0.0 | 1 | Chủ | thu-nghiem | chu |

## Cấp độ trưởng thành

| Cấp | Tên | Điều kiện đạt | Mức tự chủ |
|---|---|---|---|
| 1 | Thử nghiệm | AGENT.md đủ mục, từ 10 ca kiểm thử | Chủ duyệt mọi đầu ra |
| 2 | Có giám sát | Đạt từ 80% ca, chạy thật 2 tuần | Chủ duyệt thao tác TB và Cao |
| 3 | Ổn định | Đạt từ 90%, từ 30 ca, 1 tháng không sự cố nghiêm trọng | Chủ chỉ duyệt thao tác Cao |
| 4 | Tự chủ | Đạt từ 95%, từ 50 ca, đã ở cấp 3 được 3 tháng | Rà soát log định kỳ |

Agent chỉ lên cấp khi chủ xác nhận. Một sự cố nghiêm trọng làm agent tụt một cấp.

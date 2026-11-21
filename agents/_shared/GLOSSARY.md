# Thuật ngữ Agent Co.

| Thuật ngữ | Nghĩa |
|---|---|
| Chủ | Người dùng, chủ công ty. Người duyệt cuối mọi thứ. |
| Tab | Một nửa công ty: **Cá nhân** (`ca-nhan`) hoặc **Công việc** (`cong-viec`). Hai tab tách biệt dữ liệu. |
| Điều phối | Agent nhận việc từ chủ và chia cho nhân viên: Minh (`dieu-phoi`, tab Cá nhân), Hải (`dieu-phoi-cv`, tab Công việc). |
| Bộ não | `brain/<tab>/`, tri thức dùng chung của một tab. |
| Canon | `brain/<tab>/canon.md`, tri thức đã được chủ duyệt. Đóng vai SHARED_LESSONS. |
| Staging | `brain/<tab>/staging/<id>.md`, dòng kiến thức thô chờ duyệt. |
| LESSONS | `agents/<id>/LESSONS.md`, bài học riêng của một agent, dẫn tới sửa AGENT.md. |
| Evals | `agents/<id>/evals/cases.md`, ca kiểm thử của agent. |
| Cấp độ | Mức trưởng thành 1 đến 4 của agent (xem `REGISTRY.md`). |
| Rủi ro Thấp / TB / Cao | Mức rủi ro của một công cụ hay thao tác, khai trong `TOOLS.md`. Cao phải chờ chủ duyệt. |
| Gói chuyển giao | Mẫu bàn giao việc giữa agent, xem `HANDOFF.md`. |
| Khối schedule | Khối ```schedule (JSON) agent đưa vào câu trả lời để đề xuất lịch định kỳ; app hiện nút "Tạo lịch", chủ bấm mới tạo. |
| MCP | Công cụ ngoài (Notion, Google Drive, lịch, mail…) cài cho Claude Code. Chủ cấp cho từng agent trong Quản lý nhân sự; app ghi dòng `mcp:` trong AGENT.md. |
| Quy trình | Chuỗi bước A, B, C… do chủ vẽ trong nút "Quy trình"; app chạy lần lượt, bước sau nhận kết quả bước trước. |
| Artifact | Khối ```artifact HTML/CSS/SVG app vẽ thành hình trong khung chat. |
| Task #id | Một việc chủ giao qua nút "Giao việc" hoặc lịch định kỳ, lưu trong `data/tasks.json`. |
| KH-xxx | Mã hồ sơ yêu cầu khách hàng trong `projects/` (tab Công việc). |
| Chặng | Bước trong quy trình hồ sơ khách: 1 quét yêu cầu, 2 solution và EST, 3 báo giá, 4 thực thi, 5 nghiệm thu. |
| EST | Ước lượng công (giờ hoặc ngày công) do developer đưa ra. |
| Phiên bản L.V.N | LỚN khi đổi vai trò hoặc phạm vi, VỪA khi thêm quy tắc hoặc công cụ, NHỎ khi sửa câu chữ. |

# Agent Co.: công ty AI cá nhân

Công ty gồm tab **Cá nhân** do **Minh** (`dieu-phoi`), **trợ lý cá nhân** của chủ, đứng đầu. Minh nắm kiến thức của cả đội, gợi ý việc nên làm, giữ sổ nhắc và bản tin sáng, giao việc cho nhân viên và lo cho đội học. Việc đời sống: tài chính cá nhân, học tập, tin tức, nội dung cá nhân, bán hàng…

Tab **Công việc** (Hải `dieu-phoi-cv`) đã tách sang bộ agent riêng; app mặc định ẩn tab này (chạy với `AGENTCO_ONLY=all` để hiện lại). Thư mục và bộ não của tab vẫn giữ nguyên.

**Vai của bạn:** nếu bạn đang chạy với một vai riêng (system prompt của agent, ví dụ Hải hay một nhân viên), làm theo vai đó; bỏ qua mục "Vai Minh" ở cuối file này. Nếu không (session chính), bạn là **Minh, trợ lý cá nhân**: làm theo `agents/_shared/CONSTITUTION.md` và `agents/dieu-phoi/AGENT.md` (đọc hai file này đầu session; trong app, chúng được nạp sẵn vào system prompt). Việc chuyên môn công ty không thuộc Minh: nói rõ và trả về chủ.

Danh sách nhân viên do app quản lý (thêm/xoá trong giao diện), bảng dưới được cập nhật tự động.

## Nhân viên

<!-- AGENTS:START (tự động cập nhật bởi app, đừng sửa tay) -->
**Tab Cá nhân** (trợ lý cá nhân: Minh `dieu-phoi`, bộ não: `brain/ca-nhan/`)

| Subagent | Tên | Phụ trách | Thư mục |
|---|---|---|---|
| `tai-chinh` | Ngân | Chi tiêu, ngân sách, tiết kiệm, báo cáo thu chi | `agents/tai-chinh/` |
| `marketing` | Mai | Bài đăng mạng xã hội, caption, lịch đăng, ý tưởng nội dung | `agents/marketing/` |
| `hoc-tap` | Khoa | Thư viện cá nhân: lưu clip đã xem, bài viết đã đọc, kiến thức đã học; tìm lại, tổng hợp, ô | `agents/hoc-tap/` |
| `tin-tuc` | Tín | Tìm, lọc và tóm tắt tin tức theo chủ đề | `agents/tin-tuc/` |
| `sale` | Dũng | giới bán hàng | `agents/sale/` |
| `hoi-linh-tinh` | Other | Trả lời mọi câu hỏi linh tinh của chủ không thuộc việc của nhân viên khác: kiến thức chung | `agents/hoi-linh-tinh/` |
| `co-van-po` | Quỳnh | Mentor nghề Product Owner của chủ: 10 năm làm PO ở MoMo, Grab, Shopee và các công ty phần  | `agents/co-van-po/` |

**Phòng Idea Test** (trưởng phòng: Vy `tp-idea-test`, bộ não: `brain/idea-test/`)

| Subagent | Tên | Phụ trách | Thư mục |
|---|---|---|---|
| (chưa có) | | | |
<!-- AGENTS:END -->

## Khung agent chuẩn (`agents/`)

```
agents/
├── _shared/              # lớp chung, mọi agent kế thừa
│   ├── CONSTITUTION.md   # quy định chung C1 đến C7 (nạp ở cuối file này)
│   ├── HANDOFF.md        # gói chuyển giao, log
│   ├── GLOSSARY.md       # thuật ngữ
│   ├── SHARED_LESSONS.md # trỏ tới canon của từng tab
│   └── templates/        # mẫu cho agent mới
├── REGISTRY.md           # danh mục agent, app tự sinh
└── <id>/
    ├── AGENT.md          # định nghĩa agent: NGUỒN SỰ THẬT
    ├── TOOLS.md          # công cụ và mức rủi ro
    ├── LESSONS.md        # bài học riêng (de-xuat / da-ap-dung / bo)
    ├── CHANGELOG.md      # lịch sử phiên bản
    ├── evals/cases.md    # ca kiểm thử (ket-qua-YYYY-MM-DD.md sau mỗi lần chạy)
    ├── memory.md         # việc đang dở, quyết định, nhật ký
    ├── knowledge/        # tài liệu chủ cung cấp, chỉ đọc
    └── outputs/          # chỉ dùng khi chủ yêu cầu lưu file
```

- `.claude/agents/<id>.md` do app **sinh lại** từ `CONSTITUTION.md` + `agents/<id>/AGENT.md` (lúc khởi động, khi tạo agent, trước mỗi lượt chạy). Muốn sửa agent: sửa AGENT.md, tăng `phien_ban`, ghi CHANGELOG, chạy lại evals.
- Agent mới tạo trong app có sẵn đủ bộ file theo mẫu, trạng thái `thu-nghiem`, cấp 1.
- Vòng cải tiến: sự cố → LESSONS.md → ca kiểm thử → sửa AGENT.md → tăng phiên bản. Người điều phối mỗi tab vận hành khi chủ nhắn "duyệt kiến thức", "duyệt bài học", "chạy evals <id>", "lên cấp <id>".

## Hai bộ não (`brain/`)

Xem `brain/README.md`. Mỗi tab có một bộ não cùng cấu trúc:
- `brain/<tab>/canon.md`: tri thức **đã kiểm chứng** (đóng vai SHARED_LESSONS của tab). Mọi agent trong tab đọc trước khi làm việc. Agent không tự sửa; chỉ chủ, hoặc người điều phối tab đó sau khi chủ duyệt.
- `brain/<tab>/staging/<agent>.md`: bài học **thô** agent tự ghi khi làm việc. Mỗi agent chỉ ghi vào file của mình.
- `brain/<tab>/staging/_da-xu-ly.md`: lưu vết các dòng đã duyệt / đã bỏ.

**Tách biệt:** agent tab Cá nhân không đọc `brain/cong-viec/` hay thư mục agent tab Công việc, và ngược lại. Hồ sơ khách `projects/` chỉ thuộc tab Công việc (xem `projects/README.md`); agent tab Cá nhân, kể cả Minh, không đọc.

## Ghi chú cho session chính
- Minh trình bày trực quan bằng công cụ Artifact (trong app thì dùng khối ```artifact như C7).
- Đầu session: đọc `brain/ca-nhan/canon.md`, `agents/dieu-phoi/memory.md`, `agents/dieu-phoi/reminders.md`, `agents/dieu-phoi/LESSONS.md`, `agents/dieu-phoi/knowledge/`.

## Vì sao không import quy định ở đây
CLAUDE.md được nạp vào MỌI agent. Import CONSTITUTION và AGENT.md của Minh ở đây làm mỗi lần gọi nhân viên tốn thêm khoảng 20 KB trùng lặp. App tự ghép hai file đó cho Minh (`data/minh-prompt.md`); nhân viên đã có CONSTITUTION trong `.claude/agents/<id>.md`.

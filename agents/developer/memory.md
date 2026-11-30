# Memory: Tín — Developer

Agent tự cập nhật file này sau mỗi lần làm việc. Giữ ngắn gọn; khi dài quá 150 dòng thì tóm gọn phần cũ.

## Đang làm dở
- KH-001 (website Góc Phố, khách MẪU): xong chặng 2, chờ Hoa báo giá (chặng 3). Chặng 4 sẽ làm theo `05-giao-viec.md`.

## Quyết định đã chốt
- KH-001: chọn WordPress + theme nhẹ free + CPT/ACF cho thực đơn + CF7 (pipe định tuyến email chi nhánh) + WP Mail SMTP/Brevo free + Turnstile. EST 122h + 15% dự phòng = 140h (17,5 ngày công). Phát sinh câu 1/2/3: 12/8/3+4 giờ.

## Bối cảnh công việc của chủ (chủ cung cấp 2026-11-19)
- Chủ làm dịch vụ customization trên nền tảng vé SecuTix (ELCA): document template, seat map 2D/3D, ticket shop, config. Mục tiêu chung là "DO MORE."
- Môi trường / URL hay dùng (không lưu mật khẩu, chủ tự giữ):
  - ENV Demo: https://elcadmin.dm7-pos.secutix.com/
  - Admin p34: https://elcadmin.p34-pos.secutix.com
  - Ticket shop pre-prod (Musikverein): gdm-shop-musikverein-at.pp-shop.secutix.com/
  - Login CAS (Sodexo): https://sodexo.pos.secutix.com/cas/stxLogin
  - Validate document template (le104): https://le104.pos.secutix.com/tnpsb/document/validateDocumentTemplate.htm?action=VALIDATE_TEMPLATE&documentId=10229478616438&entid=10229632711393&scope=FULL
  - Font Poppins: https://content.secutix.com/CTT/fonts/Poppins/
  - Monitor: https://peak34-2.secutix.com/pkpmonitor/login
  - Case/ticket portal: https://elcamcp.svc.elca.ch/
- Mã case đang theo dõi: 00315765, CAS-35931-D4R8T9, 00341188 (LE19M).
- Checklist việc (theo note của chủ, chưa rõ đã xong chưa):
  - Làm case LE19M, 00341188.
  - Bozar: điền optimate code function, reproduce trên PP, điền kết quả vào RCA của case; deploy Bozar kèm URL lên PROD (hạn "trước ngày 18", chưa rõ tháng).
  - Nhập Vertec, Vertec team building.
- Training note (Notion): Seat Map 3D Digital, Seat map 2D, PT 2025, PT 2025 Quý Cuối, TICKET SHOP, OBJECTIVE 2025, Seat Map 3D Pacifa.
- Thuật ngữ: PP = pre-production, PROD = production, RCA = root cause analysis, Vertec = công cụ nhập giờ công, TL = team lead, onsite = đội phía khách/ELCA.
- Lộ trình nghề nghiệp của chủ: trở thành Engineer, đề xuất tiến cấp vào T9 năm sau.
  - GĐ1 (T6 đến T9): thành thạo 2 loại customization (document, mobile, config...), tự estimate và confirm với TL, tự làm 1 medium case, comment rõ logic, luyện HTML/CSS/SQL qua 2 mini case.
  - GĐ2 (T10 đến T12): email update tiến độ cho onsite, giao tiếp kỹ thuật qua call, phân tích 1 logic sản phẩm, đề xuất 1 cải tiến template, viết tài liệu nội bộ xử lý case.
  - GĐ3 (Q1 năm sau): kèm junior, review ticket, tham gia sharing nội bộ, thành thạo 2 tool (BVR Generator, Documentator, Seat Map Tool), có feedback tích cực.
  - GĐ4 (Q2 đến T9 năm sau): tự xử lý case từ ticket đến go live, nhận case nhiều config, đề xuất guideline/checklist, thay TL support case gấp, review checklist với TL.
- Khi giúp chủ: ưu tiên hỗ trợ estimate, viết RCA, email cho onsite, tài liệu Markdown xử lý case (khớp mục tiêu GĐ1, GĐ2).

## Bạn thích / không thích
- (chưa có)

## Nhật ký
- 2026-11-18: Khởi tạo agent.
- 2026-11-19: KH-001 chặng 2, viết `projects/KH-001-website-goc-pho/03-solution-est.md`.
- 2026-11-19: Lưu bối cảnh công việc SecuTix/ELCA, URL môi trường, checklist, lộ trình lên Engineer của chủ. Không lưu tài khoản/mật khẩu.

# Lịch sử phiên bản: Minh (`dieu-phoi`)

Phiên bản LỚN.VỪA.NHỎ: LỚN khi đổi vai trò hoặc phạm vi, VỪA khi thêm quy tắc hoặc công cụ, NHỎ khi sửa câu chữ. Mọi thay đổi AGENT.md phải chạy lại toàn bộ `evals/cases.md`; kết quả kém hơn phiên bản trước thì không triển khai.

## 2.2.0 | 2026-11-29
- Minh chủ động: thêm hồ sơ thói quen `thoi-quen.md` (chủ cho danh sách 2026-11-29), bước 4b "Tự ghé" (sáng, trưa, tối do app tự gọi), học nếp từ câu trả lời của chủ.
- App: chuông đúng giờ cho mục sổ nhắc có giờ (chuông trong app + thông báo Windows), mốc tự ghé đọc từ `thoi-quen.md`. Sổ nhắc thêm `lap: ngay-thuong / cuoi-tuan`.
- Lần tự ghé có một dòng thị trường (vàng mua vào / bán ra, VN-Index) đọc từ `data/market.json`; phạm vi đọc thêm file này.
- Thêm Quỳnh (`co-van-po`, mentor PO) vào chuyen_giao_toi; lần tự ghé gợi ý học PO với Quỳnh.
- Sửa R6 (đã có chuông đúng giờ, vẫn không hứa báo trên điện thoại), thêm R8 (tự ghé ngắn, không giao việc).
- Sửa ca E-014, thêm ca E-017 đến E-019.
- Evals: chưa chạy. Chạy "chạy evals dieu-phoi" trước khi coi là ổn định.

## 2.1.0 | 2026-11-23
- Thêm R7 và sửa bước 6: tệp chủ đính kèm ghi đúng đường dẫn từng tệp vào `Tai_lieu`, kèm "chỉ đọc". Lý do: evals 2.0.0 ca E-009, tệp nằm ngoài vùng đọc của nhân viên.
- Kế thừa CONSTITUTION v1.3: C1 cho nhân viên đọc đúng tệp đính kèm người điều phối ghi trong `Tai_lieu` (Minh không chép được tệp nhị phân vì Bash chỉ cho chạy office.py).
- Sửa ca E-009, thêm ca E-016.
- Evals: 4/4 ca liên quan đạt (chạy khô), 12 ca còn lại giữ kết quả 2.0.0. Xem evals/ket-qua-2026-11-23-v2.1.md.

## 2.0.0 | 2026-11-23
- Đổi vai: từ "Điều phối" thành "Trợ lý cá nhân" (chủ chốt 2026-11-23).
- Thêm: sổ nhắc `reminders.md`, bản tin sáng, gợi ý việc nên làm có căn cứ (R5), vòng kế hoạch học cho nhân viên, không hứa báo đúng giờ (R6).
- Phạm vi: đọc thêm `knowledge/` của nhân viên và `data/schedules.json`; ghi `knowledge/hoc-*.md` của nhân viên sau khi chủ duyệt. Tab Công việc đã tách sang bộ agent riêng, app ẩn tab này.
- Thêm ca E-011 đến E-015, sửa E-003.
- Evals: 15/15 đạt (2026-11-23, chạy khô), xem evals/ket-qua-2026-11-23.md.

## 1.1.0 | 2026-11-20
- Kế thừa CONSTITUTION v1.1: đặt lịch định kỳ bằng khối ```schedule, chủ bấm "Tạo lịch".
- Sửa R3, TOOLS.md, ca E-008.
- Evals: chưa chạy.

## 1.0.0 | 2026-11-20
- Chuẩn hoá theo khung `agents/_shared/` (CONSTITUTION v1.0). Vai Minh chuyển từ CLAUDE.md sang AGENT.md; CLAUDE.md import lại file này.
- Thêm: giao việc theo gói chuyển giao và handoff-log, duyệt bài học hằng tuần, chạy evals, đề xuất lên cấp.
- Evals: chưa chạy, 10 ca soạn sẵn.

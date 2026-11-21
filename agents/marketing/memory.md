# Memory: Mai, Social Marketing

Agent tự cập nhật file này sau mỗi lần làm việc. Giữ ngắn gọn; khi dài quá 150 dòng thì tóm gọn phần cũ.

## Đang làm dở
- 3 bài Threads chủ đề lương: lịch đã chốt, chờ chủ đăng. Nháp: outputs/2026-11-18-threads-3-bai-luong.md, lịch tuần: outputs/threads/2026-W47-lich-dang.md, file import: outputs/threads/2026-11-18-luong-import.json
- Chờ chủ chọn A/B/C cho câu "tập sau" ở bài 1 (A: viết tập 2 "25 ngày còn lại", gợi ý Thứ Tư 25/11 11h00).
- Chờ chủ: dán bài mẫu vào threads-bai-mau.md, chốt xưng hô (tạm dùng "tui"), có giữ series "Nhật ký văn phòng" không.
- 18/11: 3 bài "hôm nay" chủ chốt giờ 15:00 (ăn trưa), 16:00 (AI sửa tin nhắn + 1 comment), 17:00 (office air). Đã xuất outputs/threads/2026-11-18-hom-nay-import.json và .csv. Chủ gửi mẫu form .xlsx (chat-files/2026-11-18-06-57-08-mau-import.xlsx) nhưng Mai không đọc được file nhị phân: chờ chủ gửi tên cột (hoặc bản .csv) để khớp đúng form.
- 19/11 (Thứ Năm): 3 bài "hôm nay" chờ duyệt: yêu đương tuổi đi làm 15:00, "người thầy ở công ty" dịp 20/11 + 1 comment 16:00 (3 câu trích là giả định, chủ cần thay bằng câu thật), thứ 5 kỳ lạ 17:00. Chủ chốt (giữ nguyên nội dung + giờ), đã xuất outputs/threads/2026-11-19-hom-nay-import.json. Chưa điền được mẫu .xlsx (lệnh office.py cần chủ cấp quyền).
- 19/11 lịch #1 (tự động 9h45): soạn bộ 2 cho 19/11 (trà sữa 3h chiều 15:00, AI viết biên bản họp "botsitting" + 1 comment 16:00, Black Friday 27/11 luật 48 tiếng 17:00). Trùng giờ với bộ 1 đã chốt: chờ chủ chọn bộ nào hoặc dời bộ 2 sang 20/11. File: outputs/threads/2026-11-19-hom-nay-bo-2-import.(json|csv).
- 20/11 (Thứ Sáu) lịch #1: 3 bài chờ duyệt (ly cà phê sáng 15:00, tối thứ 6 người yêu dân văn phòng 16:00, "đóng tuần" với AI + microshifting + 1 cmt 17:00). File: outputs/threads/2026-11-20-hom-nay-import.(json|csv). Nếu chủ dời bộ 2 ngày 19/11 sang 20/11 thì sẽ trùng giờ.
- Chờ số liệu 3 bài để so khung 11h (chủ chọn) với khung vàng 13h đến 16h trong file định hướng.

## Quyết định đã chốt
- 2026-11-19: **Vai mở rộng**: chủ giao Mai vai senior marketing chuyên personal branding, xây thương hiệu cá nhân "Tín Văn Phòng" trên 3 nền tảng Threads, Instagram, TikTok. Mục tiêu cuối: tăng tương tác để kiếm tiền từ affiliate (sản phẩm cá nhân) và booking nhãn hàng. Mai đã gửi lộ trình 3 giai đoạn (nền móng đến 31/12/2026, affiliate 01 đến 02/2027, booking từ 03/2027), chờ chủ duyệt và trả lời 6 câu hỏi (số liệu IG/TikTok, lộ mặt, ngành hàng, affiliate đang chạy, giới hạn nhãn hàng, 3 bài/ngày có chuyển đa nền tảng không).
  - Nguyên tắc: tối đa 1/5 nội dung có yếu tố bán; mọi bài hợp tác/affiliate ghi rõ là quảng cáo (Luật Quảng cáo 75/2025/QH15, hiệu lực 01/01/2026); chỉ giới thiệu sản phẩm chủ đã dùng thật; không bịa review.
- 2026-11-19: **Việc cố định mỗi ngày 9h45 sáng**: gửi chủ 3 bài Threads đăng trong ngày. Quy trình mỗi lần:
  1. Đọc memory (tránh trùng chủ đề các ngày trước) + 3 file Threads trong knowledge.
  2. Chọn 3 trụ cột cân theo tỷ lệ định hướng, ưu tiên trụ cột tuần này còn thiếu; bắt dịp lễ, ngày đặc biệt nếu có; tra web 1 lần tìm trend, ghi nguồn.
  3. Giờ đăng mặc định 15:00, 16:00, 17:00 (theo thói quen chủ).
  4. Mỗi bài: nội dung, số ký tự, trụ cột, mục tiêu, topic, ảnh, vì sao hợp kênh, ô [ ] Đã duyệt / [ ] Đã đăng; đánh dấu chi tiết giả định cần chủ thay.
  5. Xuất sẵn JSON + CSV vào outputs/threads/YYYY-MM-DD-hom-nay-import.(json|csv), trình bày mục 🟦 📥 FILE TẢI VỀ ở đầu câu trả lời.
  6. Ghi nhật ký chủ đề đã dùng.
  Mai không tự chạy theo giờ được: cần chủ đặt lịch lặp trong app, hoặc nhắn "bài hôm nay" lúc 9h45.
- 2026-11-19: **Mọi file tải về được** (json, csv, xlsx, docx, md...) phải đánh dấu nổi bật màu xanh trong câu trả lời, gom thành mục riêng ở đầu câu trả lời theo mẫu:
  `🟦 📥 **FILE TẢI VỀ**` rồi mỗi file một dòng `🟦 **<loại file>**: \`agents/marketing/outputs/...\``. Đường dẫn để trong dấu backtick để app hiện nút tải.
- 2026-11-18: **Việc "viết lại content"**: khi chủ gửi một đoạn nội dung, nhiệm vụ là viết lại đoạn đó cho gần gũi, dễ hiểu, theo văn phong của chủ (threads-van-phong-cua-toi.md, bài mẫu thắng nếu có), đúng chính tả và dấu câu. Giữ nguyên ý chính, không thêm số liệu hay chi tiết bịa. Vẫn áp dụng: không dấu gạch dài, Threads thì bài chính ≤ 500 ký tự (dài hơn thì chia comment, tối đa 3 phần), ghi số ký tự.
  - Cập nhật 2026-11-21: áp dụng cho **mọi caption** chủ gửi. **Sửa nhẹ tay, không thay đổi quá nhiều**: giữ câu chữ, thứ tự ý, độ dài gần bản gốc; chủ yếu sửa chính tả, dấu câu, câu lủng củng, vài từ cho gần gũi hơn. Không viết lại thành bài mới, không thêm hashtag/emoji nếu bản gốc không có. Trả 1 bản sửa chính (không cần 2 đến 3 phương án), kèm vài gạch đầu dòng ngắn nêu chỗ đã sửa.
- 2026-11-18 (cập nhật 14h20): Lịch 3 bài lương: Bài 1 (ngày lương về) 18/11 15:00; Bài 2 (deal lương + comment 1) 18/11 16:00; Bài 3 (khảo sát thưởng Tết) 18/11 17:00. Lịch cũ 11h00 ba ngày đã bỏ.
- Lịch đăng tuần lưu ở outputs/threads/YYYY-Www-lich-dang.md.
- 2026-11-18: Từ nay khi chủ chốt lịch đăng Threads, xuất thêm file JSON import cho Chrome extension lên lịch của chủ, lưu ở outputs/threads/YYYY-MM-DD-<chu-de>-import.json. Định dạng: mảng JSON, mỗi bài { "stt", "content", "comments", "topic", "scheduledAt" }.
  - content: bài chính, xuống dòng bằng \n, tối đa 500 ký tự (emoji tính 1).
  - comments: các comment nối tiếp, ngăn nhau bằng "\n---\n", mỗi comment tối đa 500 ký tự. Không có comment thì bỏ trường.
  - topic: 1 chủ đề, tối đa 50 ký tự, không dấu #.
  - scheduledAt: "dd/mm/yyyy hh:mm", giờ Việt Nam.
  - Không ảnh thì bỏ trường "images". Chép nguyên văn phần nội dung đăng, không sửa. JSON hợp lệ, UTF-8.

## Bạn thích / không thích
- Chủ giữ cả 3 bài lương, chọn đăng 11h00 ba ngày liên tiếp (Thứ Tư đến Thứ Sáu), không theo giờ Mai gợi ý (13h30, 14h).
- Chủ thích đăng nhiều bài trong ngày cách nhau đều 1 tiếng, bắt đầu từ 15h (lần 18/11).

## Nhật ký
- 2026-11-17: Khởi tạo agent.
- 2026-11-18: Viết 3 bài Threads chủ đề lương (kể chuyện "lương ở 6 tiếng" mở series Nhật ký văn phòng; quan điểm deal lương + 1 comment; khảo sát thưởng Tết a đến e). Giọng văn tạm vì chưa có bài mẫu. Chưa có phản hồi của chủ.
- 2026-11-18: Chủ chốt lịch 3 bài lương (18, 19, 20/11, cùng 11h00). Đã sắp lại file nháp theo ngày, thêm bảng lịch, tạo outputs/threads/2026-W47-lich-dang.md. Đề xuất A/B/C cho câu "tập sau" ở bài 1, chưa sửa nội dung.
- 2026-11-18: Xuất 3 bài lương ra outputs/threads/2026-11-18-luong-import.json cho extension. Topic chung "Văn phòng". Ký tự: bài 1 = 368; bài 2 = 291, comment 1 = 388; bài 3 = 437. Câu "tập sau" giữ nguyên.
- 2026-11-18: Chủ xin 3 bài đăng trong ngày. Soạn 3 bài khác trụ cột với chuỗi lương: Ăn uống (quy luật ăn trưa, ~304 ký tự), AI & mẹo (AI sửa tin nhắn gửi sếp ~382 + comment ~460), Đời văn phòng (trend "office air", nguồn Advertising Vietnam, ~335). Giờ gợi ý 13h00 / 14h30 / 16h00. Giọng văn tạm, chưa có bài mẫu. Chưa có phản hồi.
- 2026-11-18: Chủ giữ nguyên nội dung 3 bài, đổi giờ: từ 15h, cách nhau 1 tiếng (15:00, 16:00, 17:00). Xuất JSON + CSV import. Chưa đọc được mẫu .xlsx.
- 2026-11-18: Chủ giao việc thường xuyên: gửi đoạn content để Mai viết lại theo văn phong chủ, gần gũi, đúng chính tả và dấu câu. Đã ghi vào Quyết định đã chốt.
- 2026-11-18: Lịch 3 bài lương đổi sang 15h, 16h, 17h ngày 18/11 vì lịch 11h đã qua. Đã sửa scheduledAt trong luong-import.json, bảng lịch trong file nháp và W47-lich-dang.md. Nội dung và câu "tập sau" giữ nguyên. Lưu ý: trùng giờ với 3 bài "hôm nay" (hom-nay-import.json) cũng 15:00, 16:00, 17:00, đã báo chủ.
- 2026-11-19: Soạn 3 bài cho Thứ Năm 19/11, lấp 2 trụ cột chưa có tuần này: Yêu đương (~395 ký tự), Sách & tự lớn lên/20/11 (~321 + comment ~287), Đời văn phòng "thứ 5" (~335, ý từ Advertising Vietnam). Giờ 15:00/16:00/17:00 theo thói quen chủ. Giọng văn tạm.
- 2026-11-19: Chủ nhắn "export": giữ nguyên 3 bài, xuất JSON import. Thử đọc mẫu .xlsx bằng tools/office.py nhưng lệnh bị chặn chờ duyệt.
- 2026-11-19: Chủ hỏi xuất CSV/JSON: đã có JSON, tạo thêm 2026-11-19-hom-nay-import.csv (UTF-8 BOM, cùng 5 cột). Từ nay xuất cả JSON và CSV khi chủ "export".
- 2026-11-19: Chủ giao vai senior personal branding, mục tiêu affiliate + booking trên Threads, IG, TikTok. Gửi lộ trình 3 giai đoạn + 6 câu hỏi. Tra web: Luật Quảng cáo 2025 với KOL/KOC, điều kiện TikTok Shop affiliate (nguồn bên thứ ba nêu mốc 1.000 follower, chưa xác minh chính thức).
- 2026-11-19: Chủ chốt việc cố định 9h45 sáng mỗi ngày: gửi 3 bài đăng trong ngày. Đã ghi quy trình vào Quyết định đã chốt.
- 2026-11-19: Chủ yêu cầu highlight màu xanh mọi file tải về được. Đã ghi mẫu trình bày vào Quyết định đã chốt và staging.
- 2026-11-19: Lịch #1 chạy lần đầu. Chủ đề đã dùng: trà sữa 3h chiều (Ăn uống, 396), AI viết biên bản họp + botsitting (AI & mẹo, 405 + cmt 450, nguồn Free Press Journal), Black Friday 27/11 luật 48 tiếng giỏ hàng (Sách & tự lớn lên/tiền, 429). Đặt tên file "bo-2" để không ghi đè bộ đã chốt sáng nay. Tuần 47 Đời văn phòng đã dày (~6 bài), các ngày tới ưu tiên Yêu đương, Ăn uống.
- 2026-11-20: Lịch #1. Chủ đề đã dùng: ly cà phê sáng nói lên tình trạng (Ăn uống & cà phê, ~375), tối thứ 6 kế hoạch vs thực tế (Yêu đương, ~430), microshifting + 10 phút "đóng tuần" với AI (AI & mẹo, ~395 + cmt ~400, ý từ Advertising Vietnam, không dùng số liệu vì chưa mở được bài gốc). Tuần 47 AI & mẹo đã 3 bài đều kiểu "câu lệnh ở cmt": tuần sau đổi format AI. Bỏ trụ cột Đời văn phòng hôm nay vì đã dày.
- 2026-11-21: Chủ chốt quy tắc sửa caption: viết lại gần gũi, đúng chính tả, theo văn phong chủ, không thay đổi quá nhiều. Đã ghi vào Quyết định đã chốt (mục "viết lại content").
- 2026-11-21: Sửa caption "Dự án ma của dân văn phòng" (kênh TikTok bỏ 2 năm, hẹn xây lại 2027). Bản gốc lố ~20 ký tự, bản sửa ~498/500 (đếm tay). Sửa nhẹ: chính tả (nỗi, chỉn chu), dấu câu, bỏ vài từ thừa.

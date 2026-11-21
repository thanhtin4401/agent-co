# KH-001: Solution và EST (chặng 2)

- Người viết: Tín (developer)
- Ngày: 2026-11-19
- Căn cứ: `01-yeu-cau.md`, `02-kha-thi.md` (kết luận RO-RANG, giả định 1 đến 8)
- Đơn vị EST: **giờ công**, quy đổi 8 giờ = 1 ngày công.

## 1. Hướng giải pháp

### 1.1 Phương án đề xuất (A): WordPress trên shared hosting

| Thành phần | Đề xuất | Ghi chú |
|---|---|---|
| CMS | WordPress bản mới nhất | Chủ quán đăng nhập trang quản trị tiếng Việt để sửa thực đơn, giờ mở cửa |
| Giao diện | Theme nhẹ miễn phí (GeneratePress hoặc Kadence) + block editor | Tùy biến màu, font, logo theo thương hiệu; không cần page builder nặng |
| Thực đơn | Custom post type "Món" + taxonomy "Nhóm món" + Advanced Custom Fields (bản free): giá, ẩn/hiện, thứ tự, ảnh (tùy chọn) | Màn hình sửa món chỉ có vài ô, ẩn các menu quản trị không cần thiết để chủ quán khỏi rối |
| Chi nhánh | Custom post type "Chi nhánh": địa chỉ, giờ mở cửa, số điện thoại, link nhúng Google Maps | Chủ quán tự sửa giờ mở cửa được |
| Bản đồ | Google Maps embed (iframe "Chia sẻ, Nhúng bản đồ") | Miễn phí, không cần API key |
| Form đặt bàn | Contact Form 7 | Ô chọn chi nhánh dùng cơ chế "pipe" của CF7: người dùng thấy tên chi nhánh, server nhận email quản lý tương ứng, email không lộ ra HTML |
| Gửi email | Plugin WP Mail SMTP + dịch vụ transactional email gói miễn phí (Brevo, khoảng 300 email/ngày) | Gửi từ địa chỉ trên tên miền của khách (ví dụ datban@tenmien), cấu hình SPF, DKIM, DMARC để không vào thư rác |
| Chống spam form | Cloudflare Turnstile (miễn phí, không bắt giải hình) + honeypot + giới hạn tần suất gửi | Turnstile thân thiện điện thoại hơn reCAPTCHA hình ảnh |
| Hosting | Shared hosting WordPress tại Việt Nam (gói khoảng 2 đến 5 GB SSD, có SSL Let's Encrypt, backup hằng ngày, có cPanel/DirectAdmin) | Đủ cho website giới thiệu 3 quán; khách đứng tên, thanh toán |
| Bảo mật, sao lưu | Plugin backup (UpdraftPlus free, lưu ra Google Drive của khách) + bản cập nhật tự động bản vá bảo mật + giới hạn đăng nhập sai | |
| SEO | Plugin SEO cơ bản (Yoast hoặc Rank Math bản free): tiêu đề, mô tả, sitemap | |

**Lý do chọn A**
- Yêu cầu cốt lõi "chủ quán tự sửa thực đơn" được đáp ứng ngay bằng trang quản trị quen thuộc, có tiếng Việt, nhiều người biết dùng; sau này khách dễ thuê người khác bảo trì.
- Toàn bộ plugin dùng bản miễn phí, chi phí định kỳ của khách thấp (chủ yếu là hosting).
- Hợp với ngân sách 30 đến 40 triệu và mốc 4 tuần: không phải tự viết backend, không phải dựng hạ tầng.

### 1.2 Phương án thay thế (B): Site tĩnh + headless CMS

Astro (site tĩnh) + Decap CMS hoặc Sanity cho thực đơn, host trên Netlify/Vercel/Cloudflare Pages, form gửi qua serverless function + dịch vụ email.

| Tiêu chí | A: WordPress | B: Site tĩnh + headless CMS |
|---|---|---|
| Chủ quán tự sửa | Dễ, giao diện quen, tiếng Việt | Được, nhưng giao diện CMS tiếng Anh, sửa xong phải chờ build vài phút mới thấy |
| Tốc độ, bảo mật | Tốt nếu theme nhẹ và cập nhật đều; cần backup | Rất tốt, gần như không có bề mặt tấn công |
| Chi phí hosting | Khoảng 1,5 đến 3 triệu/năm | Gần như 0 (gói miễn phí) |
| Công dev | Thấp hơn | Cao hơn khoảng 20 đến 30% (form, CMS, build pipeline) |
| Bảo trì sau bàn giao | Dễ tìm người làm | Cần dev biết JS |

**Kết luận:** chọn A. Chỉ cân nhắc B nếu khách ưu tiên không trả phí hosting hằng năm và chấp nhận công dev cao hơn.

### 1.3 Luồng đặt bàn (phương án A)
1. Khách điền: chi nhánh, ngày, giờ (khung 30 phút trong giờ mở cửa), số người, tên, số điện thoại.
2. Kiểm tra phía server: đủ trường, số điện thoại đúng định dạng Việt Nam, ngày không ở quá khứ, Turnstile hợp lệ, honeypot trống.
3. Gửi email tới quản lý chi nhánh được chọn (CC chủ quán nếu khách muốn). Tiêu đề có tên chi nhánh, ngày giờ, số người để quản lý đọc nhanh trên điện thoại.
4. Hiện thông báo "Đã nhận yêu cầu, quán sẽ gọi lại xác nhận". Không lưu đơn trên web (giả định 4 trong `02-kha-thi.md`).

## 2. Phân rã hạng mục và EST

| # | Hạng mục | Mô tả | EST (giờ) | Độ tin cậy |
|---|---|---|---|---|
| 1 | Quản lý dự án | Họp khởi động, chốt phạm vi, nhận và theo dõi nội dung, báo tiến độ hằng tuần | 10 | Trung bình |
| 2 | Setup môi trường | Tư vấn mua hosting, cài WordPress bản staging, SSL, theme, plugin nền, backup, bảo mật cơ bản | 6 | Cao |
| 3 | Thiết kế giao diện trên mẫu | Chọn theme, mockup trang chủ và trang thực đơn trên mẫu, áp màu/font/logo, tối đa 2 vòng chỉnh | 14 | Trung bình |
| 4 | Khung chung | Header, menu điều hướng, footer, nút gọi nhanh/Zalo/Facebook nổi trên điện thoại | 4 | Cao |
| 5 | Trang chủ | Giới thiệu thương hiệu, thư viện ảnh không gian, khối dẫn sang thực đơn, chi nhánh, đặt bàn | 8 | Cao |
| 6 | Trang thực đơn + quản trị món | Custom post type, nhóm món, trường giá/ẩn hiện/thứ tự, template hiển thị theo nhóm, làm gọn màn hình quản trị cho chủ quán | 14 | Trung bình |
| 7 | Trang chi nhánh | Custom post type chi nhánh, 3 khối địa chỉ, giờ mở cửa, nút gọi, Google Maps nhúng | 6 | Cao |
| 8 | Form đặt bàn | CF7: các trường, chọn ngày giờ, kiểm tra dữ liệu, định tuyến email theo chi nhánh, mẫu email, Turnstile + honeypot | 10 | Trung bình |
| 9 | Cấu hình gửi email | WP Mail SMTP + dịch vụ email, bản ghi SPF/DKIM/DMARC, thử gửi tới 3 email quản lý | 5 | Trung bình |
| 10 | Nhập liệu ban đầu | 40 món, nội dung trang chủ, 3 chi nhánh, tối ưu dung lượng ảnh không gian | 6 | Cao |
| 11 | SEO cơ bản | Tiêu đề, mô tả từng trang, sitemap, ảnh chia sẻ Facebook/Zalo, đăng ký Google Search Console | 3 | Cao |
| 12 | Responsive | Rà và chỉnh trên điện thoại (iOS, Android), máy tính bảng, máy tính | 8 | Trung bình |
| 13 | Kiểm thử | Kịch bản kiểm thử, thử form (đủ 3 chi nhánh, dữ liệu sai, spam), tốc độ tải trang, sửa lỗi | 10 | Trung bình |
| 14 | Vòng góp ý của khách | Khách duyệt bản staging, sửa nội dung và chi tiết hiển thị (1 vòng chính) | 8 | Thấp |
| 15 | Triển khai | Trỏ tên miền, chuyển staging lên chính thức, SSL, chuyển https, kiểm tra sau khi lên | 5 | Trung bình |
| 16 | Hướng dẫn chủ quán | Tài liệu ngắn có ảnh chụp màn hình (sửa món, giá, ẩn món, giờ mở cửa) + 1 buổi hướng dẫn | 5 | Cao |
| | **Cộng** | | **122** | |
| | Dự phòng rủi ro 15% | Lý do: vòng góp ý của khách và chất lượng nội dung chưa biết (hạng mục 3, 14 độ tin cậy thấp đến trung bình), email phụ thuộc DNS bên khách | **18** | |
| | **Tổng EST** | | **140 giờ = 17,5 ngày công** | |

Ghi chú cho Hoa: 140 giờ trong khung 30 đến 40 triệu tương đương khoảng 215.000 đến 285.000 đồng/giờ công. Nếu đơn giá nội bộ cao hơn, có thể cắt bớt: bỏ mockup riêng (dựng thẳng trên theme, giảm khoảng 6 giờ) hoặc gộp hướng dẫn thành tài liệu, không làm buổi trực tiếp (giảm khoảng 2 giờ).

## 3. Phần công tăng thêm nếu khách trả lời "có" (không cộng vào tổng)

| Câu hỏi (mục 6 của `02-kha-thi.md`) | Nếu "có" thì làm gì | EST thêm (giờ) | Độ tin cậy |
|---|---|---|---|
| Câu 1: Thực đơn khác nhau theo chi nhánh | Thêm trường "có bán ở chi nhánh" và giá riêng theo chi nhánh cho từng món; trang thực đơn có tab chọn chi nhánh; nhập liệu và hướng dẫn thêm | 12 | Thấp (phụ thuộc mức khác nhau giữa 3 quán) |
| Câu 2: Có ảnh từng món | Trường ảnh món, bố cục thẻ có ảnh, cắt và tối ưu khoảng 40 ảnh, nhập ảnh | 8 | Trung bình (giả định khách gửi ảnh đã chụp sẵn, cùng tỷ lệ) |
| Câu 3a: Gửi email xác nhận cho khách đặt bàn | Thêm ô email (không bắt buộc) vào form, mẫu email trả lời tự động, kiểm thử | 3 | Cao |
| Câu 3b: Lưu danh sách đặt bàn trên trang quản trị | Plugin Flamingo (miễn phí, đi kèm CF7) lưu đơn, lọc theo chi nhánh, xuất CSV, hướng dẫn | 4 | Trung bình |
| **Cộng nếu "có" cả 3 câu** | | **27** (thêm 15% dự phòng: khoảng 31 giờ, gần 4 ngày công) | |

Lưu ý: câu 3b chỉ là xem danh sách. Nếu khách muốn xác nhận/hủy đặt bàn, xem bàn trống hay nhắn SMS/Zalo thì là ngoài phạm vi, cần đánh giá lại.

## 4. Chi phí ngoài công dev (khách trả trực tiếp, ước theo năm)

| Khoản | Ước tính/năm | Ghi chú |
|---|---|---|
| Shared hosting WordPress tại Việt Nam | 1,5 đến 3 triệu đồng | Gói nhỏ, có SSL miễn phí và backup. Giá ước tính, cần kiểm tra báo giá nhà cung cấp khi chốt |
| SSL | 0 | Let's Encrypt đi kèm hosting |
| Dịch vụ gửi email (Brevo gói miễn phí) | 0 | Khoảng 300 email/ngày, dư cho đặt bàn 3 quán |
| Theme, plugin | 0 | Toàn bộ dùng bản miễn phí |
| Tùy chọn: theme bản trả phí (GeneratePress Premium hoặc Kadence Pro) | Khoảng 1,5 đến 2 triệu đồng | Chỉ khi cần thêm mẫu bố cục; không bắt buộc |
| Gia hạn tên miền | Theo nhà cung cấp hiện tại của khách | Khách đã có, không tính vào đây |
| **Tổng bắt buộc** | **Khoảng 1,5 đến 3 triệu đồng/năm** | Tối đa khoảng 5 triệu nếu chọn theme trả phí |

## 5. Kế hoạch 4 tuần

Tuần 1 tính từ ngày khách duyệt báo giá (giả định 8 của `02-kha-thi.md`).

| Tuần | Việc | Hạng mục | Mốc / cần từ khách |
|---|---|---|---|
| 1 | Họp khởi động; khách mua hosting, cấp quyền DNS; cài staging; chọn theme, làm mockup vòng 1 và 2 | 1, 2, 3 | Khách gửi đủ nội dung (logo, ảnh, giới thiệu, thực đơn, 3 chi nhánh, email quản lý) trước cuối tuần 1. Cuối tuần: khách chốt giao diện |
| 2 | Khung chung, trang chủ, trang thực đơn + quản trị món, trang chi nhánh | 4, 5, 6, 7 | Bản staging có thực đơn chạy được |
| 3 | Form đặt bàn, cấu hình email + DNS, nhập liệu, SEO, responsive | 8, 9, 10, 11, 12 | Cuối tuần: gửi link staging cho khách duyệt |
| 4 | Kiểm thử, sửa theo góp ý, triển khai lên tên miền, hướng dẫn chủ quán | 13, 14, 15, 16 | Khách duyệt staging đầu tuần 4; website chạy trên tên miền thật cuối tuần 4 |

Phân bổ giờ ước tính: tuần 1 khoảng 30 giờ, tuần 2 khoảng 32 giờ, tuần 3 khoảng 35 giờ, tuần 4 khoảng 25 giờ cộng phần dự phòng. Một dev làm được trong 4 tuần, còn dư thời gian chờ khách phản hồi.

## 6. Rủi ro, giả định, câu hỏi kỹ thuật

### 6.1 Rủi ro kỹ thuật

| # | Rủi ro | Mức | Hướng xử lý |
|---|---|---|---|
| 1 | Không có quyền sửa DNS đúng hạn, nên chưa cấu hình được email xác thực và trỏ tên miền | Cao | Xin quyền DNS ngay tuần 1; nếu chậm, dùng email gửi tạm từ dịch vụ và lùi bước trỏ tên miền |
| 2 | Email đặt bàn vào thư rác (nhất là khi email quản lý là Gmail cá nhân) | Trung bình | SPF/DKIM/DMARC, gửi thử tới cả 3 hộp thư, hướng dẫn quản lý đánh dấu "không phải spam" |
| 3 | Nội dung, ảnh đến trễ hoặc ảnh dung lượng lớn | Cao | Dựng bằng ảnh tạm; tiến độ tính từ ngày đủ nội dung; tối ưu ảnh khi nhập |
| 4 | Plugin bên thứ ba có lỗ hổng sau bàn giao | Trung bình | Dùng ít plugin, bật cập nhật bảo mật tự động, backup hằng ngày; đề xuất gói bảo trì (câu 7) |
| 5 | Shared hosting giá rẻ chậm | Thấp | Chọn nhà cung cấp có máy chủ tại Việt Nam, bật cache |

### 6.2 Giả định (bổ sung cho mục 4 của `02-kha-thi.md`)
1. Giữ nguyên giả định 1 đến 8 của Hoa.
2. Khung giờ đặt bàn dùng chung giờ mở cửa từng chi nhánh, bước 30 phút; không chặn theo số chỗ trống.
3. Số người tối đa mỗi lần đặt qua web là 20; nhóm lớn hơn gọi điện trực tiếp.
4. Hộp thư nhận đặt bàn là email sẵn có của quản lý (Gmail hoặc email công ty). Không tạo hộp thư mới trên tên miền.
5. Website chỉ có 4 trang chính trong yêu cầu, không có blog/tin tức.
6. Chỉ hỗ trợ trình duyệt bản hiện hành (Chrome, Safari, Edge, Firefox) trên iOS, Android, máy tính.
7. Khách tự mua hosting theo gói bên mình đề xuất (bên mình hướng dẫn), tài khoản quản trị bàn giao cho khách khi xong.

### 6.3 Phụ thuộc (khách cần cung cấp)
- Quyền chỉnh DNS tên miền (hoặc người phụ trách tên miền phối hợp).
- Tài khoản hosting (khách đăng ký, đứng tên).
- Nội dung theo giả định 1 của `02-kha-thi.md`, cộng link nhúng Google Maps hoặc địa chỉ chính xác trên Google Maps của 3 quán.
- Email quản lý từng chi nhánh, và email chủ quán nếu muốn nhận bản sao.

### 6.4 Câu hỏi kỹ thuật cho khách (không chặn báo giá, đã ghi thành giả định)
1. Tên miền đang ở nhà cung cấp nào, có đang dùng email theo tên miền không? (ảnh hưởng cách cấu hình SPF/DKIM; trùng câu 6 của Hoa)
2. Chủ quán có muốn nhận bản sao mọi email đặt bàn của cả 3 chi nhánh không?
3. Ba quán đã có trang Google Maps (Google Business Profile) chưa? Nếu có, nhúng đúng trang đó để hiện đánh giá và tên quán.
4. Có cần giới hạn số người tối đa hoặc khung giờ không nhận đặt bàn (giờ cao điểm) không?

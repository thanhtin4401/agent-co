# KH-001: Đánh giá khả thi (chặng 1)

- Người viết: Hoa (senior-ba)
- Ngày: 2026-11-19
- Căn cứ: `01-yeu-cau.md` (yêu cầu gốc, chưa có tệp đính kèm)

## 1. Tóm tắt hiểu yêu cầu

Chuỗi 3 quán cà phê "Góc Phố" (TP.HCM) cần một website giới thiệu, tiếng Việt, responsive (ưu tiên điện thoại), gồm:

| # | Hạng mục | Nội dung chính |
|---|---|---|
| 1 | Trang chủ | Giới thiệu thương hiệu, ảnh không gian (khách cung cấp ảnh) |
| 2 | Trang thực đơn | Khoảng 40 món, chia nhóm, có giá. Chủ quán tự thêm/sửa/xoá món qua trang quản trị, không cần dev |
| 3 | Trang chi nhánh | 3 chi nhánh: địa chỉ, giờ mở cửa, bản đồ Google Maps nhúng |
| 4 | Form đặt bàn | Chọn chi nhánh, ngày giờ, số người, tên, số điện thoại. Gửi email về quản lý của chi nhánh được chọn |
| 5 | Triển khai | Khách đã có tên miền, chưa có hosting: cần chọn hosting, cài đặt, trỏ tên miền, SSL |

Ràng buộc: hoàn thành trong 4 tuần, ngân sách khoảng 30 đến 40 triệu đồng.

## 2. Đánh giá khả thi

### 2.1 Nghiệp vụ
Rõ ràng, quy mô nhỏ, là dạng website giới thiệu phổ biến. Luồng nghiệp vụ duy nhất có xử lý là đặt bàn, và ở mức đơn giản: ghi nhận yêu cầu rồi gửi email, quán tự gọi lại xác nhận. Không có thanh toán, không có tài khoản khách hàng. **Khả thi.**

### 2.2 Kỹ thuật sơ bộ
- Phần trang tĩnh (trang chủ, chi nhánh) đơn giản. Bản đồ dùng Google Maps embed, không cần API key trả phí.
- "Tự sửa thực đơn" cần một trang quản trị nội dung (CMS). Có thể dùng CMS có sẵn (ví dụ WordPress) hoặc headless CMS nhẹ; Tín sẽ chọn ở chặng 2. Không phải tự xây từ đầu.
- Form đặt bàn gửi email theo chi nhánh: cần dịch vụ gửi mail (SMTP hoặc dịch vụ transactional email) để mail không vào spam, và chống spam form (captcha hoặc honeypot).
- Hosting: website quy mô này chạy tốt trên shared hosting hoặc VPS nhỏ. Chi phí hosting là chi phí định kỳ của khách, tách khỏi phí làm website.

**Khả thi**, không có thành phần kỹ thuật lạ.

### 2.3 Thời gian 4 tuần
Khả thi với điều kiện khách giao nội dung đúng hạn. Phác thảo tiến độ (để Tín đối chiếu khi EST):
- Tuần 1: chốt giao diện (wireframe/mockup), chọn và mua hosting, khách gửi nội dung.
- Tuần 2 đến 3: dựng trang, CMS thực đơn, form đặt bàn, nhập dữ liệu.
- Tuần 4: khách duyệt, sửa, triển khai lên tên miền, hướng dẫn chủ quán sửa thực đơn.

Điểm nghẽn chính là nội dung (ảnh, mô tả thương hiệu, thực đơn 40 món, email quản lý), không phải kỹ thuật.

### 2.4 Ngân sách 30 đến 40 triệu
Phù hợp với phạm vi 4 trang + quản trị thực đơn + form gửi email, nếu dùng giao diện dựa trên mẫu/CMS có sẵn và không làm thiết kế nhận diện thương hiệu từ đầu. Nếu khách muốn thiết kế UI hoàn toàn riêng, chụp ảnh, viết nội dung hoặc song ngữ thì sẽ vượt khung. Con số cụ thể chờ EST của Tín.

## 3. Phạm vi

### Trong phạm vi
- 4 hạng mục trang/chức năng ở mục 1, tiếng Việt, responsive.
- Trang quản trị cho chủ quán sửa thực đơn (nhóm món, tên, giá, ẩn/hiện món; ảnh món nếu có).
- Form đặt bàn gửi email đến quản lý chi nhánh tương ứng, có chống spam cơ bản.
- Cài đặt hosting, trỏ tên miền, SSL (https).
- SEO cơ bản (tiêu đề, mô tả trang, sitemap) và nút gọi/Zalo/Facebook nếu khách cung cấp link.
- Nhập dữ liệu ban đầu từ nội dung khách gửi.
- Hướng dẫn sử dụng trang quản trị (1 buổi hoặc tài liệu ngắn).

### Ngoài phạm vi (trừ khi khách yêu cầu và báo giá bổ sung)
- Thanh toán online, đặt món/giao hàng, tài khoản khách hàng, tích điểm.
- Quản lý đặt bàn (xác nhận, hủy, lịch bàn trống), gửi SMS/Zalo tự động cho khách.
- Đa ngôn ngữ.
- Thiết kế logo/nhận diện thương hiệu, chụp ảnh, viết nội dung marketing.
- Phí hosting, tên miền, dịch vụ email hằng năm (khách trả trực tiếp).
- Bảo trì dài hạn sau bàn giao (có thể báo giá gói riêng).

## 4. Giả định

1. Khách cung cấp đủ nội dung trong tuần 1: ảnh không gian, đoạn giới thiệu thương hiệu, thực đơn 40 món (nhóm, tên, giá), thông tin 3 chi nhánh, email quản lý từng chi nhánh, logo.
2. Giao diện dựng trên mẫu/theme có sẵn, tùy biến màu sắc, font, logo theo thương hiệu; tối đa 2 vòng chỉnh sửa giao diện.
3. Chỉ một tài khoản quản trị (chủ quán) sửa thực đơn; không phân quyền theo chi nhánh. Thực đơn dùng chung cho cả 3 chi nhánh.
4. Đặt bàn chỉ gửi email thông báo, không lưu và không quản lý trạng thái trên web; không kiểm tra bàn trống.
5. Khách không cần nhận email xác nhận tự động (form không thu email khách).
6. Hosting do bên làm đề xuất, khách đứng tên và thanh toán. Khách cấp quyền quản lý DNS của tên miền.
7. Không có ảnh từng món; nếu có thì khách cung cấp và hệ thống hỗ trợ ảnh món.
8. "Chạy trong 4 tuần" hiểu là website lên tên miền thật sau 4 tuần kể từ ngày khách duyệt báo giá.

## 5. Rủi ro

| # | Rủi ro | Mức | Hướng xử lý |
|---|---|---|---|
| 1 | Khách giao nội dung/ảnh trễ làm trễ mốc 4 tuần | Cao | Ghi rõ trong báo giá: tiến độ tính từ ngày đủ nội dung; dùng ảnh tạm để dựng song song |
| 2 | Khách mở rộng phạm vi giữa chừng (đặt món, quản lý đặt bàn, song ngữ) | Trung bình | Chốt phạm vi trong báo giá, phát sinh báo giá riêng |
| 3 | Email đặt bàn vào thư rác hoặc không tới | Trung bình | Dùng dịch vụ gửi mail có xác thực SPF/DKIM trên tên miền; test với cả 3 email |
| 4 | Form bị spam | Thấp | Captcha hoặc honeypot |
| 5 | Chủ quán thấy trang quản trị khó dùng | Thấp | Giao diện quản trị gọn, hướng dẫn 1 buổi, tài liệu ngắn |
| 6 | Kỳ vọng thiết kế cao hơn ngân sách | Trung bình | Gửi mẫu tham khảo/mockup sớm ở tuần 1 để chốt |

## 6. Câu hỏi xác nhận khi gửi báo giá

Không chặn việc ước lượng. Gửi kèm báo giá để khách xác nhận hoặc chỉnh giả định:

1. Thực đơn có giống nhau ở cả 3 chi nhánh không, hay mỗi chi nhánh có món/giá riêng?
2. Anh/chị có cần ảnh cho từng món trong thực đơn không? Nếu có, bên mình sẽ nhận ảnh từ anh/chị.
3. Khi có người đặt bàn, ngoài email cho quản lý chi nhánh, anh/chị có muốn khách nhận email xác nhận, hoặc lưu danh sách đặt bàn trên trang quản trị không?
4. Anh/chị đã có logo, màu sắc thương hiệu và website/mẫu tham khảo mình thích chưa?
5. Có cần nút liên kết Facebook, Instagram, Zalo, hoặc nút gọi điện nhanh không?
6. Tên miền đang quản lý ở nhà cung cấp nào, và anh/chị có thể cấp quyền chỉnh DNS không?
7. Sau bàn giao, anh/chị có cần gói bảo trì/hỗ trợ hằng tháng không?

## 7. Ghi chú cho Tín (chặng 2)
- Đề xuất công nghệ cho CMS thực đơn và hosting, kèm chi phí hosting/email ước tính hằng năm để Hoa ghi vào báo giá (phần khách trả riêng).
- EST tách hạng mục theo mục 1 và phạm vi ở mục 3; ghi riêng phần nào tăng công nếu khách trả lời "có" ở câu 1, 2, 3.

KẾT LUẬN: RO-RANG

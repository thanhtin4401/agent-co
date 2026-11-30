# KH-001: Báo giá (chặng 3), BẢN NHÁP cho chủ

- Người viết: Hoa (senior-ba)
- Ngày: 2026-11-19
- Căn cứ: `01-yeu-cau.md`, `02-kha-thi.md` (RO-RANG), `03-solution-est.md` của Tín (phương án A: WordPress trên shared hosting Việt Nam, tổng 140 giờ gồm dự phòng 15%)
- Trạng thái: bản nháp để chủ duyệt rồi tự gửi khách. Không gửi khách trực tiếp.
- Hiệu lực báo giá đề xuất: 30 ngày kể từ ngày gửi.

> Lưu ý cho chủ về đơn giá: `knowledge/` và canon chưa có đơn giá giờ công. Hoa dùng **đơn giá đề xuất 250.000 đồng/giờ** (nằm trong khoảng 215.000 đến 285.000 đồng/giờ mà Tín tính để vừa ngân sách khách 30 đến 40 triệu). **Chủ xác nhận hoặc điền lại đơn giá** trước khi gửi; mọi số tiền bên dưới tính lại theo công thức giờ x đơn giá.

---

## 1. Phạm vi công việc (gói cơ bản)

Website giới thiệu chuỗi 3 quán cà phê "Góc Phố", tiếng Việt, hiển thị tốt trên điện thoại, máy tính bảng, máy tính. Nền tảng: WordPress, giao diện dựng trên theme có sẵn và tùy biến theo thương hiệu.

### 1.1 Bao gồm
1. **Trang chủ**: giới thiệu thương hiệu, thư viện ảnh không gian (ảnh do khách cung cấp), các khối dẫn sang thực đơn, chi nhánh, đặt bàn.
2. **Trang thực đơn**: khoảng 40 món, chia nhóm, có giá. Thực đơn dùng chung cho 3 chi nhánh.
3. **Trang quản trị thực đơn**: chủ quán tự thêm, sửa, xóa, ẩn/hiện món, đổi giá, sắp xếp thứ tự, không cần dev. Màn hình quản trị tiếng Việt, đã làm gọn.
4. **Trang chi nhánh**: 3 chi nhánh, địa chỉ, giờ mở cửa, số điện thoại, bản đồ Google Maps nhúng. Chủ quán tự sửa giờ mở cửa được.
5. **Form đặt bàn**: chọn chi nhánh, ngày, giờ (bước 30 phút trong giờ mở cửa), số người (tối đa 20), tên, số điện thoại. Gửi email tới quản lý chi nhánh được chọn. Có chống spam (Cloudflare Turnstile, honeypot).
6. **Cấu hình gửi email**: gửi từ địa chỉ theo tên miền của khách, cấu hình xác thực SPF, DKIM, DMARC để hạn chế vào thư rác; thử gửi tới cả 3 email quản lý.
7. **Thiết kế giao diện trên mẫu**: chọn theme, mockup trang chủ và trang thực đơn, áp màu, font, logo; tối đa 2 vòng chỉnh giao diện.
8. **Khung chung**: header, menu, footer, nút gọi nhanh, Zalo, Facebook trên điện thoại (nếu khách cung cấp link).
9. **Nhập liệu ban đầu**: 40 món, nội dung trang chủ, 3 chi nhánh, tối ưu dung lượng ảnh.
10. **SEO cơ bản**: tiêu đề, mô tả từng trang, sitemap, ảnh chia sẻ Facebook/Zalo, đăng ký Google Search Console.
11. **Hạ tầng và triển khai**: hướng dẫn khách mua hosting, cài đặt, SSL (https), sao lưu tự động, bảo mật cơ bản; trỏ tên miền, đưa website lên tên miền thật.
12. **Kiểm thử**: trên điện thoại iOS, Android, máy tính bảng, máy tính; thử form với cả 3 chi nhánh.
13. **1 vòng góp ý chính** của khách trên bản chạy thử (staging).
14. **Hướng dẫn chủ quán**: tài liệu ngắn có ảnh chụp màn hình và 1 buổi hướng dẫn.
15. **Bàn giao** toàn bộ tài khoản quản trị website và hosting cho khách.

### 1.2 Không bao gồm
- Thanh toán online, đặt món, giao hàng, tài khoản khách hàng, tích điểm.
- Quản lý đặt bàn (xác nhận, hủy, xem bàn trống), gửi SMS/Zalo tự động cho khách.
- Lưu danh sách đặt bàn trên web, email xác nhận cho khách đặt bàn, thực đơn riêng theo chi nhánh, ảnh từng món (có ở mục 3 dưới dạng tùy chọn).
- Đa ngôn ngữ, blog/tin tức.
- Thiết kế logo, nhận diện thương hiệu, thiết kế UI hoàn toàn riêng, chụp ảnh, viết nội dung marketing.
- Phí hosting, tên miền, theme/plugin trả phí (khách trả trực tiếp, xem mục 4).
- Bảo trì sau thời gian bảo hành (có gói riêng, mục 5.4).
- Hỗ trợ trình duyệt cũ (chỉ hỗ trợ bản hiện hành của Chrome, Safari, Edge, Firefox).

---

## 2. Bảng báo giá gói cơ bản

Công lấy đúng EST của Tín (`03-solution-est.md`, mục 2). Đơn giá đề xuất: 250.000 đồng/giờ (chủ xác nhận).

| # | Nhóm hạng mục | Hạng mục theo EST của Tín | Công (giờ) | Thành tiền (đồng) |
|---|---|---|---|---|
| A | Quản lý dự án và thiết kế giao diện | 1. Quản lý dự án (10), 3. Thiết kế giao diện trên mẫu (14) | 24 | 6.000.000 |
| B | Dựng website và chức năng | 4. Khung chung (4), 5. Trang chủ (8), 6. Thực đơn + quản trị món (14), 7. Trang chi nhánh (6), 8. Form đặt bàn (10) | 42 | 10.500.000 |
| C | Hạ tầng, email, triển khai | 2. Setup môi trường (6), 9. Cấu hình gửi email (5), 15. Triển khai (5) | 16 | 4.000.000 |
| D | Nội dung và SEO | 10. Nhập liệu ban đầu (6), 11. SEO cơ bản (3) | 9 | 2.250.000 |
| E | Kiểm thử, góp ý, bàn giao | 12. Responsive (8), 13. Kiểm thử (10), 14. Vòng góp ý của khách (8), 16. Hướng dẫn chủ quán (5) | 31 | 7.750.000 |
| | **Cộng công việc** | | **122** | **30.500.000** |
| F | Dự phòng phát sinh nhỏ (15%) | Vòng góp ý, chất lượng nội dung, phụ thuộc DNS bên khách | 18 | 4.500.000 |
| | **TỔNG GÓI CƠ BẢN (chưa gồm VAT)** | | **140** | **35.000.000** |
| | VAT (nếu xuất hóa đơn; thuế suất chủ xác nhận, tạm tính 10%) | | | 3.500.000 |
| | **Tổng đã gồm VAT (tạm tính)** | | | **38.500.000** |

- Giá trên **chưa gồm VAT**. Nếu xuất hóa đơn, cộng VAT theo thuế suất hiện hành tại thời điểm xuất (bản nháp tạm tính 10%).
- Nằm trong ngân sách khách 30 đến 40 triệu, kể cả khi cộng VAT 10%.
- Gợi ý cho chủ: khi gửi khách có thể giữ dòng F riêng (minh bạch) hoặc phân bổ vào các nhóm A đến E; tổng không đổi.

---

## 3. Hạng mục tùy chọn (giá riêng, không cộng vào gói cơ bản)

Công lấy đúng EST của Tín (`03-solution-est.md`, mục 3), cùng đơn giá 250.000 đồng/giờ, chưa gồm VAT.

| # | Tùy chọn | Nội dung | Công (giờ) | Giá (đồng, chưa VAT) |
|---|---|---|---|---|
| T1 | Thực đơn riêng theo chi nhánh | Mỗi món có "bán ở chi nhánh nào" và giá riêng theo chi nhánh; trang thực đơn có tab chọn chi nhánh; nhập liệu và hướng dẫn thêm | 12 | 3.000.000 (tạm tính, chốt sau khi xem thực đơn 3 quán) |
| T2 | Ảnh từng món | Trường ảnh món, bố cục thẻ có ảnh, cắt và tối ưu khoảng 40 ảnh, nhập ảnh (khách gửi ảnh chụp sẵn, cùng tỷ lệ) | 8 | 2.000.000 |
| T3 | Email xác nhận cho khách đặt bàn | Thêm ô email (không bắt buộc) vào form, email trả lời tự động | 3 | 750.000 |
| T4 | Lưu danh sách đặt bàn trên trang quản trị | Xem danh sách, lọc theo chi nhánh, xuất file CSV. Chỉ xem, không xác nhận/hủy | 4 | 1.000.000 |
| | **Nếu chọn cả 4** | | **27** | **6.750.000** |

- Chọn cả 4 tùy chọn: tổng 41.750.000 đồng chưa VAT, **vượt ngân sách khách khoảng 1,75 triệu**. Nếu khách chọn nhiều tùy chọn, có thể cân đối bằng cách bỏ mockup riêng (dựng thẳng trên theme, giảm khoảng 6 giờ, tức 1.500.000 đồng) theo gợi ý của Tín.
- Chọn tùy chọn ngay khi duyệt báo giá thì tiến độ vẫn giữ 4 tuần (Tín ước thêm khoảng 4 ngày công nếu chọn cả 4, còn dư thời gian trong kế hoạch). Thêm sau khi đã bắt đầu thì báo lại tiến độ.

**Nhận xét của Hoa về EST (không sửa số của Tín):**
- Giá tùy chọn đang tính theo giờ gốc, **chưa cộng dự phòng 15%** như gói cơ bản (Tín ghi tổng 27 giờ, thêm dự phòng thành khoảng 31 giờ). Nếu chủ muốn đồng nhất, cộng khoảng 4 giờ, tức khoảng 1.000.000 đồng cho trường hợp chọn cả 4.
- T1 có độ tin cậy thấp (phụ thuộc mức khác nhau giữa 3 quán), nên ghi "tạm tính" khi gửi khách.
- Ước tính hosting của Tín (1,5 đến 3 triệu/năm) cao hơn mức giá gói nhỏ Hoa tra được (xem mục 4). Không ảnh hưởng giá dev, chỉ cập nhật phần chi phí khách trả riêng.

---

## 4. Chi phí khách trả riêng hằng năm (trả trực tiếp cho nhà cung cấp)

| Khoản | Ước tính/năm | Ghi chú, nguồn |
|---|---|---|
| Shared hosting WordPress tại Việt Nam (gói 3 đến 10 GB SSD) | **Khoảng 0,5 đến 1,5 triệu đồng** (chưa VAT) cho gói nhỏ nhà cung cấp trong nước; **khoảng 1,5 đến 3 triệu** nếu chọn gói WordPress cao hơn hoặc nhà cung cấp quốc tế sau khuyến mãi năm đầu | AZDIGI, gói Pro Hosting 12 tháng: AZ Pro 1 (3 GB) 29.000đ/tháng, AZ Pro 2 (6 GB) giá gốc 45.000đ/tháng, AZ Pro 3 (10 GB) giá gốc 65.000đ/tháng, AZ Pro 6 (45 GB) giá gốc 199.000đ/tháng, chưa VAT, đang giảm 50% (mã khuyến mãi tháng 11/2026). GoDaddy VN: WordPress cơ bản 109.999đ/tháng năm đầu, giá gốc 229.000đ/tháng (khoảng 2,7 triệu/năm khi gia hạn) |
| SSL (https) | 0 | Let's Encrypt đi kèm hosting |
| Dịch vụ gửi email (Brevo gói miễn phí) | 0 | Khoảng 300 email/ngày, dư cho đặt bàn 3 quán (theo `03-solution-est.md`) |
| Theme, plugin | 0 | Dùng bản miễn phí |
| Tùy chọn: theme trả phí (GeneratePress Premium hoặc Kadence Pro) | Khoảng 1,5 đến 2 triệu đồng | Không bắt buộc. Số của Tín, Hoa chưa tra lại |
| Gia hạn tên miền | Theo nhà cung cấp hiện tại của khách | Khách đã có tên miền, không phát sinh mới |
| **Tổng bắt buộc (ngoài tên miền)** | **Khoảng 0,5 đến 3 triệu đồng/năm**, tùy gói hosting | Khuyến nghị gói nhỏ nhà cung cấp trong nước, máy chủ tại Việt Nam, có backup hằng ngày |

Lưu ý:
- Giá tra ngày 2026-11-19, đang trong đợt khuyến mãi cuối năm; **giá gia hạn năm sau thường bằng giá gốc**, cao hơn giá năm đầu. Khi chốt nhà cung cấp, chủ/Tín kiểm tra lại giá gia hạn và điều kiện backup.
- Hoa chưa tra được bảng giá chi tiết của Vietnix và Tino (trang không đọc được), nên khoảng giá chủ yếu dựa trên AZDIGI và GoDaddy.

Nguồn tham khảo:
- AZDIGI, bảng giá Pro Hosting: https://azdigi.com/wordpress-hosting
- GoDaddy Việt Nam, dịch vụ hosting: https://www.godaddy.com/vi-vn/dich-vu-hosting
- Tino, WordPress hosting (tham khảo, chưa đọc được bảng giá chi tiết): https://tino.vn/wordpress-hosting

---

## 5. Tiến độ, thanh toán, bảo hành, bảo trì

### 5.1 Tiến độ 4 tuần
Tính từ ngày khách duyệt báo giá và thanh toán đợt 1. **Tiến độ phụ thuộc việc khách gửi đủ nội dung và cấp quyền DNS trong tuần 1**; nội dung đến trễ bao nhiêu ngày thì mốc bàn giao lùi tương ứng.

| Tuần | Công việc | Khách cần làm / mốc |
|---|---|---|
| 1 | Họp khởi động, cài bản chạy thử, chọn theme, mockup vòng 1 và 2 | Mua hosting theo hướng dẫn, cấp quyền DNS, gửi đủ nội dung (logo, ảnh, giới thiệu, thực đơn, 3 chi nhánh, email quản lý). Cuối tuần: **chốt giao diện** |
| 2 | Khung chung, trang chủ, trang thực đơn và quản trị món, trang chi nhánh | Bản chạy thử có thực đơn hoạt động |
| 3 | Form đặt bàn, cấu hình email, nhập liệu, SEO, tối ưu điện thoại | Cuối tuần: **gửi link bản chạy thử để khách duyệt** |
| 4 | Kiểm thử, sửa theo góp ý, đưa lên tên miền thật, hướng dẫn chủ quán | Khách góp ý đầu tuần 4. Cuối tuần: **website chạy trên tên miền thật** |

### 5.2 Mốc thanh toán đề xuất (40/40/20)

| Đợt | Thời điểm | Tỷ lệ | Số tiền (chưa VAT) |
|---|---|---|---|
| 1 | Khi khách duyệt báo giá, trước khi bắt đầu | 40% | 14.000.000 |
| 2 | Khi gửi bản chạy thử đủ chức năng để khách duyệt (cuối tuần 3) | 40% | 14.000.000 |
| 3 | Khi website chạy trên tên miền thật và bàn giao tài khoản (cuối tuần 4) | 20% | 7.000.000 |
| | **Tổng** | 100% | **35.000.000** |

- Tùy chọn (nếu có): thanh toán 100% cùng đợt 2.
- Lý do chọn 40/40/20 thay vì 50/50: khách thấy sản phẩm chạy được trước khi trả phần lớn, bên mình vẫn giữ 80% trước khi bàn giao tài khoản.
- Phương thức, thông tin chuyển khoản: chủ tự điền khi gửi (Hoa không ghi số tài khoản).

### 5.3 Bảo hành
- **3 tháng** kể từ ngày website lên tên miền thật: sửa miễn phí lỗi do bên mình gây ra (chức năng không chạy đúng phạm vi đã duyệt, form không gửi được email do cấu hình của bên mình, lỗi hiển thị trên trình duyệt được hỗ trợ).
- Không gồm: thay đổi/bổ sung yêu cầu, lỗi do khách tự cài thêm plugin/theme hoặc sửa mã, sự cố của nhà cung cấp hosting/tên miền, nội dung khách tự nhập.

### 5.4 Gợi ý gói bảo trì sau bảo hành (tùy chọn, báo giá riêng)
Khối lượng giờ dưới đây là đề xuất của Hoa, **chưa có EST của Tín**; cần Tín xác nhận trước khi chào khách.

| Gói | Nội dung | Giờ/tháng (đề xuất) | Giá tham khảo |
|---|---|---|---|
| Cơ bản | Cập nhật WordPress, theme, plugin hằng tháng; kiểm tra sao lưu; kiểm tra form đặt bàn và email; theo dõi website có chạy không; 1 giờ chỉnh sửa nhỏ | 2 | 500.000 đồng/tháng hoặc 5.000.000 đồng/năm (trả năm giảm 2 tháng) |
| Mở rộng | Như gói Cơ bản, thêm tối đa 3 giờ cập nhật nội dung, chỉnh giao diện nhỏ, báo cáo truy cập hằng tháng | 4 | 1.000.000 đồng/tháng |

---

## 6. Giả định của báo giá
1. Khách gửi đủ nội dung trong tuần 1: ảnh không gian, giới thiệu thương hiệu, thực đơn 40 món (nhóm, tên, giá), thông tin 3 chi nhánh, email quản lý từng chi nhánh, logo.
2. Giao diện dựng trên theme có sẵn, tối đa 2 vòng chỉnh giao diện và 1 vòng góp ý chính trên bản chạy thử.
3. Một tài khoản quản trị (chủ quán); thực đơn dùng chung 3 chi nhánh.
4. Đặt bàn chỉ gửi email thông báo, không lưu trên web, không kiểm tra bàn trống; quán tự gọi lại xác nhận.
5. Hộp thư nhận đặt bàn là email sẵn có của quản lý; không tạo hộp thư mới trên tên miền.
6. Khách tự đăng ký và đứng tên hosting theo hướng dẫn; cấp quyền chỉnh DNS tên miền.
7. Website gồm 4 trang chính, không có blog/tin tức.

---

## 7. Câu hỏi xác nhận gửi kèm báo giá

Gộp từ mục 6 của `02-kha-thi.md` và mục 6.4 của `03-solution-est.md`, đã bỏ trùng. Không chặn việc bắt đầu; nếu khách chưa trả lời, áp dụng giả định ở mục 6.

1. Thực đơn có giống nhau ở cả 3 chi nhánh không, hay mỗi chi nhánh có món/giá riêng? (liên quan tùy chọn T1)
2. Anh/chị có cần ảnh cho từng món không? Nếu có, anh/chị đã có ảnh chụp sẵn chưa? (tùy chọn T2)
3. Khi có người đặt bàn, anh/chị có muốn: (a) khách nhận email xác nhận tự động, (b) lưu danh sách đặt bàn trên trang quản trị? (tùy chọn T3, T4)
4. Chủ quán có muốn nhận bản sao mọi email đặt bàn của cả 3 chi nhánh không?
5. Có cần giới hạn số người tối đa mỗi lần đặt (bên em đang để 20 người) hoặc khung giờ không nhận đặt bàn (giờ cao điểm) không?
6. Tên miền đang quản lý ở nhà cung cấp nào, anh/chị có đang dùng email theo tên miền không, và có thể cấp quyền chỉnh DNS cho bên em không?
7. Ba quán đã có trang trên Google Maps (Google Business Profile) chưa? Nếu có, bên em nhúng đúng trang đó để hiện tên quán và đánh giá.
8. Anh/chị đã có logo, màu sắc thương hiệu và website/mẫu tham khảo mình thích chưa?
9. Có cần nút Facebook, Instagram, Zalo, hoặc nút gọi điện nhanh không? Nếu có, nhờ anh/chị gửi link và số điện thoại.
10. Sau 3 tháng bảo hành, anh/chị có cần gói bảo trì hằng tháng không?

---

## 8. Bản nháp tin nhắn/email gửi khách (chủ tự gửi)

**Tiêu đề email:** Báo giá website Góc Phố: 35 triệu, hoàn thành trong 4 tuần

Chào anh/chị,

Cảm ơn anh/chị đã tin tưởng gửi yêu cầu làm website cho chuỗi Góc Phố. Bên em gửi báo giá đính kèm, tóm tắt như sau:

- **Gói cơ bản: 35.000.000 đồng (chưa VAT)**, gồm trang chủ, trang thực đơn (anh/chị tự sửa món, giá trên trang quản trị), trang 3 chi nhánh có bản đồ, form đặt bàn gửi email về quản lý từng chi nhánh, chạy tốt trên điện thoại, cài đặt và đưa lên tên miền của anh/chị, hướng dẫn sử dụng.
- **Thời gian: 4 tuần** kể từ khi anh/chị duyệt báo giá và gửi đủ nội dung (logo, ảnh quán, thực đơn, thông tin chi nhánh).
- **Thanh toán 3 đợt:** 40% khi bắt đầu, 40% khi anh/chị xem bản chạy thử, 20% khi website chạy trên tên miền thật.
- **Bảo hành 3 tháng** sau khi website chạy chính thức.
- Chi phí hosting anh/chị trả trực tiếp cho nhà cung cấp, khoảng 0,5 đến 3 triệu đồng/năm tùy gói; bên em sẽ tư vấn gói phù hợp.
- Có một số tùy chọn thêm (ảnh từng món, thực đơn riêng từng quán, email xác nhận cho khách đặt bàn, lưu danh sách đặt bàn) với giá riêng trong báo giá.

Để chốt chính xác, nhờ anh/chị trả lời giúp bên em 10 câu hỏi ngắn ở cuối báo giá. Câu nào chưa rõ anh/chị cứ để trống, bên em sẽ gọi trao đổi thêm.

Báo giá có hiệu lực 30 ngày. Anh/chị cần điều chỉnh gì cứ nhắn em nhé.

Trân trọng,
[Tên chủ]
[Số điện thoại]

---

## Việc chủ cần làm trước khi gửi
1. Xác nhận đơn giá 250.000 đồng/giờ (hoặc điền đơn giá khác, tính lại các số).
2. Xác nhận thuế suất VAT và việc có xuất hóa đơn hay không.
3. Quyết định giữ dòng dự phòng riêng hay phân bổ vào các nhóm.
4. Nhờ Tín xác nhận khối lượng gói bảo trì (mục 5.4) nếu muốn chào ngay.
5. Điền tên, liên hệ, thông tin thanh toán vào bản gửi khách.

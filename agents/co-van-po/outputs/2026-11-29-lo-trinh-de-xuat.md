# ĐỀ XUẤT lộ trình học Product Owner 30 tuần (bản 3, chờ chủ duyệt)

Người soạn: Quỳnh (`co-van-po`), 2026-11-29. Trạng thái: **đề xuất**, chưa ghi vào `so-hoc.md`, chưa giao bài.
Bản 2 thay bản 12 tuần cùng ngày, theo các điểm chủ đã chốt trong `knowledge/hoc-vien.md`. Bản 3 (cùng ngày): gộp các khoá miễn phí trên pm.vietnamcos.com chủ chọn (mục "Khoá học đi kèm"), cột "Khoá đọc kèm" ở bảng tuần, dòng "Đọc kèm" ở chi tiết tuần. Nội dung còn lại giữ như bản 2.
Khung: tài liệu gốc của chủ `knowledge/lo-trinh-3-thang-goc.md`. Tham khảo thêm: https://bpmcourses.com/roadmap/ (ý nào lấy từ đây có ghi `[bpm]`).

## Khoá học đi kèm (pm.vietnamcos.com)
Nguồn: `knowledge/khoa-hoc-vietnamcos.md` (Minh đọc mục lục 2026-11-29). Quỳnh **chưa đọc nội dung từng bài**; chỉ gắn theo tên bài/phần. Quy mô theo số trang ghi. Mục lục xem tự do; làm quiz cần tài khoản miễn phí.

Khoá dùng (đều miễn phí):
- Scrum PO Bootcamp 10 buổi (10 bài, ~2h): https://pm.vietnamcos.com/courses/course/kien-thuc-co-ban-scrum-product-owner-bootcamp
- Scrum PO bản đủ (60 bài, ~10h), chỉ học phần chọn: https://pm.vietnamcos.com/courses/course/ki-n-th-c-c-b-n-scrum-product-owner
- PO Mindset (6 bài, ~1h): https://pm.vietnamcos.com/courses/course/product-owner-mindset-chu-so-huu-gia-tri-trong-scrum
- Product Management cơ bản (60 bài, ~10h), chỉ học phần chọn: https://pm.vietnamcos.com/courses/course/ki-n-th-c-c-b-n-product-management
- PRD & Product Spec Bootcamp 8 buổi (8 bài, ~1,5h): https://pm.vietnamcos.com/courses/course/viet-prd-product-spec-cho-pm-bootcamp
- PM Mindset: dẫn dắt không quyền lực (6 bài, ~1h): https://pm.vietnamcos.com/courses/course/product-manager-mindset-dan-dat-khong-quyen-luc
- Chứng chỉ BA Hoàn Chỉnh (60 bài, ~10h), chỉ học bài chọn: https://pm.vietnamcos.com/courses/course/ch-ng-tr-nh-ch-ng-ch-business-analyst-ho-n-ch-nh
- AI cho BA: Toàn tập (80 bài, ~13h), chỉ chủ đề 7 và 10: https://pm.vietnamcos.com/courses/course/ai-cho-ba-toan-tap

Cách dùng:
- Đọc khoá **thay** phần đọc trong buổi, không cộng thêm giờ. Tối đa khoảng 2 giờ đọc khoá mỗi tuần, giữ tỷ lệ khoảng 1 đọc : 3 làm.
- Bài đọc chỉ là đầu vào; điểm vẫn chấm trên bài tập của Quỳnh.
- Bỏ qua bài trùng 4 buổi chủ đã học (PMF, market research, product sense).

**Lưu ý PSPO:** user story, acceptance criteria, velocity, story point, burn-down, cùng các kỹ thuật ưu tiên (MoSCoW, WSJF, Kano) là thực hành phổ biến, **không có trong Scrum Guide 2020**. Ôn thi PSPO lấy Scrum Guide làm chuẩn; gặp chỗ khoá nói khác Scrum Guide thì ghi lại, mang hỏi Quỳnh.

Bỏ qua:
- Định giá B2B SaaS: lệch domain Fintech, E-commerce.
- BA chuyên sâu (khoá trả phí duy nhất, 499.000đ theo trang) và BA Fundamentals 8 tuần: chỉ cần nếu chủ chọn BA làm vai dự phòng.
- Phần còn lại của BA Hoàn Chỉnh và AI cho BA: ngoài trọng tâm PO.

Quỳnh chỉnh so với cách gắn của Minh (lý do ngắn):
- Bootcamp Scrum PO: buổi 1 đến 5 ở tuần 1, buổi 6 đến 10 ở tuần 5 (cùng lúc đọc trọn Scrum Guide). Tuần 2 để riêng cho Discover, giữ một ý (R3); tuần 1 đọc cả 10 buổi thì lệch tỷ lệ đọc/làm.
- PO Mindset: từ tuần 9 sang tuần 10 (tuần nhẹ). Tuần 9 đã có giả lập sự kiện Scrum và thi thử.
- PM Mindset: từ tuần 24 sang tuần 14, ngay tuần luyện nói "không". Tuần 24 chỉ còn PRD Bootcamp, tránh 2,5 giờ đọc một tuần.
- Phần chỉ số của PM cơ bản và SQL của BA Hoàn Chỉnh: tách theo đúng tuần (15 OKR/North Star, 16 funnel/cohort, 17 SQL, 18 A/B test) thay vì gộp 15 đến 18.
- Capstone BNPL, eKYC (tuần 20), e-commerce livestream (tuần 21): đọc **sau** khi PayLater đã có backlog, ưu tiên và chỉ số (tuần 7 đến 18), chỉ để so sánh, không chép.

## 0. Giả định
Đã chốt:
- G1. Thời gian: 45 phút tối T2 đến T6 (20:45 đến 21:30), 2 giờ mỗi ngày T7 và CN. Khoảng 7,75 giờ/tuần.
- G2. 30 tuần: T2 30/11/2026 đến CN 27/06/2027. T2 28/06 đến T4 30/06 là đệm. **Đi apply từ T5 01/07/2027.**
- G3. Domain Fintech và E-commerce; đích chính MoMo, Shopee; dự phòng theo `hoc-vien.md`.
- G4. Dự án xuyên suốt: PayLater tại Checkout (tình huống giả định). Công cụ: Jira bản miễn phí.
- G5. Ngày lễ trong lộ trình: Tết Dương lịch T6 01/01/2027 (tuần 5); Tết Nguyên đán mùng 1 là T7 06/02/2027 (tuần 10 nhẹ, tuần 11 nghỉ); 30/4 (T6) và 1/5 (T7) rơi vào tuần 22 (nhẹ).
- G6. Chủ đã có nền: khoá Breaking into PM, 4 buổi (sản phẩm tồn tại, PMF, market research/competitor, product sense), ghi chú PSPO. Bài 1.1 tuần 1 là đánh giá đầu vào; kết quả có thể làm Quỳnh đổi thứ tự tuần 2 đến 9 (sẽ báo chủ trước khi đổi).
- G7. Tiếng Anh (JD 9): mỗi tuần ít nhất 1 sản phẩm viết bằng tiếng Anh, tận dụng giờ học tiếng Anh 20:00.

Còn cần chủ chốt (ít, không chặn việc bắt đầu tuần 1):
- **[Cần chủ chốt, trước 01/02/2027]** Lịch nghỉ Tết thực tế ở công ty chủ. Nếu nghỉ khác tuần 10, 11 thì Quỳnh đổi chỗ 2 tuần nhẹ cho khớp.
- **[Cần chủ chốt, CN 28/03/2027]** Thi PSPO I hay không. Quyết theo điểm thi thử, xem mục 3.
- Chưa biết vai hiện tại của chủ: hỏi trong bài 1.1, dùng để chọn cách lấy kinh nghiệm thật ở mục 6.

## 1. Dự án
**Dự án chính: "PayLater tại Checkout"** (tình huống giả định). Một sàn thương mại điện tử (giả định) thêm lựa chọn "Mua trước, trả sau qua ví điện tử" ở bước thanh toán, cho đơn từ 300.000đ, trả trong 30 ngày hoặc chia 3 kỳ.
- Vì sao chọn: nối Fintech (ví, KYC, chấm điểm tín dụng, tuân thủ, đối soát) và E-commerce (checkout, giỏ hàng, huỷ đơn, hoàn tiền, khuyến mãi). Hợp cả MoMo lẫn Shopee.
- Toàn bộ do Quỳnh dựng. Không dùng số liệu nội bộ công ty thật. So sánh với sản phẩm thật chỉ dùng thông tin công khai, ghi nguồn.
- Mỗi tuần thêm 1 mảnh vào thư mục portfolio (Notion hoặc Google Drive của chủ). Tuần 25: case study hoàn chỉnh.

**Dự án 2 (nhỏ, tuần 20 đến 23): phân tích và đề xuất cải tiến 1 luồng của sản phẩm thật.** Chủ chọn 1 trong 2 ở tuần 20:
- (a) Luồng trả hàng, hoàn tiền trên một sàn thương mại điện tử (ví dụ Shopee).
- (b) Luồng chuyển tiền hoặc thanh toán hoá đơn trên một ví điện tử (ví dụ MoMo).
- Chỉ dựa trên những gì chủ thấy khi tự dùng app, tin tức và tài liệu công khai, có ghi nguồn. Ghi rõ "phân tích độc lập từ góc người dùng, không phải tài liệu của công ty". Không đoán số liệu nội bộ; cần số thì ghi "giả định".
- Đầu ra: 1 trang teardown + problem statement + 5 user story có AC + chỉ số đo. Thành case thứ 2 trong portfolio, dùng làm chủ đề nói chuyện khi phỏng vấn đúng công ty đó.

## 2. Nguyên tắc chung
- Không dạy lại 4 buổi đã học; dùng lại ngay trong bài 1.3, tuần 3, 4, 6.
- Mỗi tối một ý, một bài (R3). Bài tối 30 đến 45 phút; bài lớn để T7, CN.
- Tỷ lệ học/làm khoảng 1 đọc : 3 thực hành và lấy phản hồi `[bpm]`. Chủ nộp, Quỳnh chấm thang 1 đến 5.
- **Bài dưới 3 điểm phải làm lại** trong tuần đó hoặc tuần nhẹ kế tiếp. Tuần 5, 22 dành riêng để làm lại bài yếu.
- Hạn nộp mặc định: bài tối nộp trước 22:00 hôm sau; bài cuối tuần nộp trước 21:00 CN.
- Mỗi tuần T6 để nhẹ hơn (đệm, nộp bù, hoặc bài tiếng Anh ngắn), vì cuối tuần làm việc thường mệt.
- Ngoài phạm vi bài học: quỹ dự phòng 3 tháng chi tiêu: chuyển Ngân (`tai-chinh`). "Cửa thoát phụ kiếm tiền ngoài lương" và "Kịch bản 7 ngày sống sót": không phải bài học PO, trả về chủ / Minh. Nhắc giờ học: Minh.

## 3. PSPO I: có cần không?
**Trả lời ngắn:** học Scrum là bắt buộc; **thi lấy chứng chỉ là tuỳ chọn, Quỳnh nghiêng về nên thi nếu điểm thi thử đạt ngưỡng trước cuối tháng 3/2027**, vì chủ chuyển nghề và chưa có chức danh PO.

Căn cứ:
- Tài liệu gốc của chủ xếp chứng chỉ là "lợi thế" (JD 10) và ghi "không bắt buộc". Quỳnh không có số liệu về tỷ lệ JD của MoMo, Shopee đòi PSPO; sẽ tự kiểm ở tuần 17 (xem dưới), không đoán.
- Thông tin kỳ thi theo scrum.org (đọc 2026-11-29): 200 USD mỗi lần thi (có thể cộng thuế), 80 câu, 60 phút, đạt 85%, tiếng Anh (có tiếng Nhật, tiếng Trung), không bắt buộc học khoá, mật khẩu không hết hạn nhưng chỉ dùng 1 lần, **chứng chỉ trọn đời, không phí gia hạn**. Nguồn: https://www.scrum.org/assessments/professional-scrum-product-owner-i-certification

Ưu điểm (với trường hợp của chủ):
- Là tín hiệu khách quan trên CV, LinkedIn rằng chủ hiểu Scrum và vai PO, bù một phần cho việc chưa có chức danh PO.
- Ôn thi buộc đọc kỹ Scrum Guide; kiến thức này dùng ngay khi phỏng vấn (nhận định của Quỳnh: câu hỏi về Scrum, sprint, backlog rất hay gặp trong phỏng vấn PO) và khi làm việc với dev.
- Rẻ và nhẹ so với các chứng chỉ khác trong tài liệu gốc (CSPO phải học khoá 500 đến 1000 USD). Trọn đời, không gia hạn.
- Thi online, tự chọn ngày, không phụ thuộc lịch lớp.

Nhược điểm:
- Không thay được kinh nghiệm, product sense, case study. Nhà tuyển dụng vẫn hỏi "bạn đã làm gì".
- 200 USD mỗi lần; trượt phải mua lần mới.
- Tốn khoảng 15 phút x 2 buổi/tuần trong 6 tuần ôn, cộng 1 buổi thi.
- Thi tiếng Anh, có câu hỏi bẫy chữ; cần luyện quen đề.

Khi nào đáng thi:
- Điểm thi thử đạt ngưỡng Quỳnh đặt: **3 lần liên tiếp Product Owner Open từ 95% trở lên** (ngưỡng an toàn của Quỳnh, không phải quy định của scrum.org; đề thật khó hơn đề Open).
- Và trong 5 JD PO thật (đang tuyển, công khai) chủ đọc ở tuần 17, có ít nhất 1 JD ghi PSPO/CSPO/chứng chỉ Scrum là lợi thế hoặc yêu cầu. Nếu không JD nào nhắc, vẫn có thể thi nhưng không cần vội.
- Và ngân sách tháng đó thoải mái (báo Ngân đưa 200 USD vào ngân sách nếu chủ quyết thi).

**Đề xuất của Quỳnh:** học Scrum xuyên suốt (bắt buộc). Thi thử để đo ở tuần 1, 5, 9. Luyện đều tuần 12 đến 17. **Điểm quyết định: CN 28/03/2027 (cuối tuần 17).** Đạt điều kiện thì thi thật trong tuần 18 (29/03 đến 04/04). Chưa đạt thì luyện thêm, quyết lại CN 11/04 (cuối tuần 19). Không thi muộn hơn CN 25/04 (tuần 21), để chứng chỉ kịp lên CV ở tuần 26. Nếu chủ quyết không thi: bỏ giờ luyện, chuyển sang thêm bài SQL hoặc mock phỏng vấn; kiến thức Scrum vẫn được kiểm trong mock.

## 4. Năm giai đoạn

| GĐ | Tuần | Ngày | Trọng tâm |
|---|---|---|---|
| 1 | 1 đến 6 | 30/11/2026 đến 10/01/2027 | Nền Scrum, khám phá vấn đề (Discover, Define, Develop) |
| 2 | 7 đến 12 | 11/01 đến 21/02/2027 | Backlog, sprint, domain nhẹ quanh Tết, kỹ thuật đủ dùng phần 1 |
| 3 | 13 đến 19 | 22/02 đến 11/04/2027 | Kỹ thuật phần 2, ưu tiên, roadmap, chỉ số, SQL, A/B test, AI/LLM, mốc PSPO |
| 4 | 20 đến 25 | 12/04 đến 23/05/2027 | Domain sâu, dự án 2, stakeholder, PRD và thuyết trình tiếng Anh, case study |
| 5 | 26 đến 30 | 24/05 đến 27/06/2027 | Chuẩn bị đi apply: CV, LinkedIn, thư, portfolio, 10 công ty, mock phỏng vấn nhiều vòng |

Ánh xạ Double Diamond `[bpm]`: Discover = tuần 2, 3; Define = tuần 4; Develop = tuần 6; Deliver = tuần 7 đến 9, 12, 13. Phần ưu tiên, dữ liệu, domain và tìm việc lấy từ tài liệu gốc.

## 5. Bảng tổng quan theo tuần

| Tuần | Ngày | Chủ đề | JD | Kỹ năng mềm | Sản phẩm portfolio | Khoá đọc kèm |
|---|---|---|---|---|---|---|
| 1 | 30/11 đến 06/12 | Vai PO trong Scrum, khởi động PayLater | 1, 3, 10 | Quản lý thời gian | Product brief VN/EN + bảng Jira | Scrum PO Bootcamp buổi 1 đến 5 |
| 2 | 07/12 đến 13/12 | Discover 1: Mom Test, phỏng vấn người dùng | 4, 8 | Lắng nghe chủ động, Empathy | Kịch bản + ghi chú 2 đến 3 cuộc phỏng vấn | PM cơ bản: user research (1 bài) |
| 3 | 14/12 đến 20/12 | Discover 2: phỏng vấn thêm, JTBD, desk research đối thủ | 4, 8, 9 | Empathy, Thích nghi | 5 bản ghi ẩn danh + bảng đối thủ | PM cơ bản: user research (tiếp) |
| 4 | 21/12 đến 27/12 | Define: insight, job map, persona, problem statement | 4, 8 | Tư duy phản biện | Affinity map, job map, persona, problem statement | PM cơ bản: persona, journey map |
| 5 | 28/12 đến 03/01 | **Tuần nhẹ** (Tết DL): làm lại bài yếu, đọc trọn Scrum Guide | 10, 1 | Thích nghi (retro) | Bản sửa của bài điểm thấp nhất | Scrum PO Bootcamp buổi 6 đến 10 |
| 6 | 04/01 đến 10/01 | Develop: ý tưởng, trade-off, user flow, wireframe | 4, 6, 8 | Thuyết phục | Ma trận trade-off, user flow, wireframe, decision note EN | PM cơ bản: value proposition, lean/MVP |
| 7 | 11/01 đến 17/01 | Story map, user story, INVEST, Jira | 2, 3 | Giao tiếp | Story map + 12 story trên Jira | Scrum PO bản đủ: backlog, user story, chia epic |
| 8 | 18/01 đến 24/01 | Acceptance criteria, chia nhỏ, DoR/DoD | 2, 6 | Giao tiếp, Lắng nghe | 5 story có AC (EN) + DoR/DoD | Scrum PO bản đủ: DoD |
| 9 | 25/01 đến 31/01 | Sự kiện Scrum thực hành: planning, refinement, review, retro; thi thử PSPO lần 3 | 1, 3, 6, 10 | Lắng nghe, Giao tiếp | Sprint 1 trên Jira + biên bản refinement | Scrum PO bản đủ: sự kiện Scrum, ước lượng |
| 10 | 01/02 đến 07/02 | **Tuần nhẹ** (trước Tết): từ điển domain | 8, 9 | Empathy | Từ điển 20 thuật ngữ VN/EN | PO Mindset (tuỳ chọn) |
| 11 | 08/02 đến 14/02 | **Nghỉ Tết**: 1 bài tuỳ chọn, quan sát người thân dùng ví | 8 | Empathy | 5 quan sát (tuỳ chọn) |  |
| 12 | 15/02 đến 21/02 | Kỹ thuật 1: web/app, API, sequence diagram thanh toán | 5, 6 | Thích nghi và học nhanh | Sơ đồ hệ thống + sequence diagram | BA HC: API basics, API documentation |
| 13 | 22/02 đến 28/02 | Kỹ thuật 2: webhook, idempotency, đối soát, luồng eKYC; câu hỏi cho dev | 5, 6, 8 | Giao tiếp | 1 trang "API bằng lời PO" + 10 câu hỏi cho dev | BA HC: system integration, ERD |
| 14 | 01/03 đến 07/03 | Ưu tiên: RICE, MoSCoW, Kano, nói "không" | 7, 6 | Ra quyết định, Thuyết phục | Backlog xếp hạng RICE + email nói "không" | BA HC: ưu tiên; PM Mindset |
| 15 | 08/03 đến 14/03 | Roadmap theo outcome, OKR, Product Goal | 7, 8 | Ra quyết định | Roadmap Now/Next/Later + OKR | PM cơ bản: KPI, OKR, North Star |
| 16 | 15/03 đến 21/03 | Chỉ số: North Star, metric tree, funnel, retention | 8, 4 | Tư duy phản biện | Metric tree + phân tích funnel | PM cơ bản: funnel, cohort |
| 17 | 22/03 đến 28/03 | SQL 1 + **điểm quyết định PSPO** (CN 28/03) | 8, 5, 10 | Tư duy phản biện, Ra quyết định | 8 câu SQL + bảng 5 JD thật | BA HC: 2 bài SQL cho BA |
| 18 | 29/03 đến 04/04 | SQL 2 + A/B test; **thi PSPO I nếu đạt** | 8, 4, 10 | Tư duy phản biện | Kế hoạch A/B test + đọc kết quả; chứng chỉ nếu đạt | PM cơ bản: A/B test |
| 19 | 05/04 đến 11/04 | AI/LLM trong sản phẩm | 5, 8, 4 | Thích nghi và học nhanh | 1 trang đề xuất tính năng AI cho PayLater | PRD Bootcamp: spec AI/LLM; AI cho BA chủ đề 7, 10 |
| 20 | 12/04 đến 18/04 | Domain Fintech sâu; chọn dự án 2 | 8, 4, 9 | Empathy | Bản đồ domain Fintech + teardown luồng ví (công khai) | BA HC: capstone BNPL, eKYC |
| 21 | 19/04 đến 25/04 | Domain E-commerce sâu; dự án 2: khám phá | 8, 4 | Empathy, Tư duy phản biện | Teardown dự án 2 + problem statement | BA HC: e-commerce livestream |
| 22 | 26/04 đến 02/05 | **Tuần nhẹ** (30/4, 1/5): làm lại 2 bài điểm thấp nhất | tuỳ bài | Thích nghi (retro) | Bản sửa bài yếu |  |
| 23 | 03/05 đến 09/05 | Dự án 2: giải pháp, 5 story có AC, chỉ số | 2, 4, 8 | Giao tiếp | Case 2: 1 trang hoàn chỉnh |  |
| 24 | 10/05 đến 16/05 | Stakeholder + PRD tiếng Anh PayLater | 6, 9 | Thuyết phục và ảnh hưởng | Bản đồ stakeholder + PRD EN | PRD Bootcamp (các bài còn lại) |
| 25 | 17/05 đến 23/05 | Thuyết trình tiếng Anh, sprint review EN, case study PayLater | 6, 9, 1 | Giao tiếp, Thuyết phục | Case study 1 hoàn chỉnh + bản trình bày 5 phút EN |  |
| 26 | 24/05 đến 30/05 | Kho thành tích STAR + CV VN/EN | 1, 9, 10 | Giao tiếp | CV VN/EN + kho thành tích | Bài lộ trình nghề (PM cơ bản, Scrum PO bản đủ) |
| 27 | 31/05 đến 06/06 | LinkedIn, thư xin việc, mô tả bản thân 60 giây, trang portfolio | 1, 9 | Giao tiếp, Thuyết phục | LinkedIn + thư mẫu + trang portfolio gom 2 case |  |
| 28 | 07/06 đến 13/06 | 10 công ty, đọc JD thật, 3 người giới thiệu; mock vòng 1 (HR, behavioral) | 1, 6, 9 | Giao tiếp | Bảng 10 công ty + nháp tin cho 3 người |  |
| 29 | 14/06 đến 20/06 | Mock vòng 2 (product sense, execution) và vòng 3 (case fintech, e-commerce) | 4, 7, 8 | Ra quyết định, Tư duy phản biện | Bộ câu trả lời mẫu đã sửa |  |
| 30 | 21/06 đến 27/06 | Mock vòng 4 tổng hợp bằng tiếng Anh; kế hoạch apply tháng 7 | 1 đến 10 | Tất cả | Kế hoạch apply 4 tuần đầu tháng 7 + bảng kỹ năng chấm lại |  |

BA HC = Chứng chỉ BA Hoàn Chỉnh. Ô trống: tuần đó không đọc khoá. Link và lưu ý PSPO ở mục "Khoá học đi kèm".

Phân bổ thời gian dư (so với bản 12 tuần): thêm 1 tuần Discover (tuần 3), 1 tuần sự kiện Scrum (tuần 9), 1 tuần kỹ thuật (tuần 13), tách roadmap (15), SQL 2 tuần (17, 18), AI/LLM riêng (19), domain 2 tuần (20, 21), dự án 2 (20 đến 23), PRD và thuyết trình EN tách 2 tuần (24, 25), tìm việc 5 tuần (26 đến 30), 4 tuần nhẹ/nghỉ (5, 10, 11, 22).

## 6. Lấy "kinh nghiệm liên quan" (JD 1) trong lúc vẫn đi làm
JD 1 đòi người "hiểu quy trình tạo sản phẩm, không phải người mới hoàn toàn". Dự án tự thực hành chỉ là một phần. Quỳnh đề xuất chạy song song từ tuần 4, mỗi tháng 1 việc thật, ghi lại theo STAR vào kho thành tích (tuần 26 dùng lại). Chọn việc nào tuỳ vai hiện tại (hỏi ở bài 1.1).

Ở công ty hiện tại (chủ tự trao đổi với quản lý, Quỳnh chỉ giúp soạn nháp):
- Xin viết requirement hoặc user story cho 1 thay đổi nhỏ (công cụ nội bộ, báo cáo, quy trình).
- Xin dự 1 buổi refinement, sprint review hoặc demo của đội dev/IT, ghi chú điều học được.
- Nhận làm UAT hoặc viết test case nghiệm thu cho 1 tính năng.
- Thu thập phản hồi người dùng nội bộ cho 1 công cụ đang dùng, tổng hợp thành 1 trang đề xuất.
- Đo trước và sau 1 cải tiến nhỏ mình đề xuất (thời gian xử lý, số lỗi), để có số liệu thật.

Ngoài công ty:
- Nhận làm PO/BA tình nguyện cho 1 dự án nhỏ (nhóm cộng đồng, startup của bạn bè, tổ chức phi lợi nhuận): viết backlog, chạy 1 đến 2 sprint.
- Side project nhỏ của chính chủ (ví dụ 1 công cụ trên Notion hoặc 1 bot đơn giản có dùng AI), làm như sản phẩm thật: vấn đề, người dùng, backlog, đo.

Quy tắc trung thực khi đưa vào CV: chỉ ghi việc đã làm thật, đúng vai thật ("hỗ trợ viết requirement", không tự gọi là "Product Owner" nếu chức danh không phải). Không đưa dữ liệu nội bộ hay tên khách hàng của công ty vào portfolio; nói ở mức khái quát và số đã được phép công bố.

## 7. Chi tiết từng tuần

### Tuần 1 (30/11 đến 06/12): Vai PO trong Scrum, khởi động PayLater
- JD 1, 3, 10. Kỹ năng mềm: quản lý thời gian (Pomodoro, giờ học cố định 20:45).
- Ôn nối: buổi 2 (PMF), buổi 3 (competitor) dùng trong bài 1.3.
- **1.1 Đánh giá đầu vào** (T2 30/11, 40 phút): trả lời 6 câu hồ sơ (vai hiện tại, thâm niên, đã học gì, đã thi PSPO chưa, mảng thấy yếu nhất, việc nào ở công ty gần với PO nhất) + 2 câu tình huống Quỳnh gửi; tự chấm 10 mảng kỹ năng 1 đến 5 (so với bản đồ năng lực trước khi học `[bpm]`). Quỳnh chấm lại và báo nếu cần đổi thứ tự lộ trình.
- **1.2 PO làm gì trong một sprint** (T3 01/12, 45 phút): đọc phần Product Owner, Product Backlog, Product Goal trong Scrum Guide 2020; viết 10 dòng "trách nhiệm của PO" và 5 dòng "điều PO không làm".
- T4 02/12: đệm, nộp bù hoặc sửa 1.2 theo nhận xét. Nếu không phải sửa: đọc Scrum PO Bootcamp buổi 1 đến 2 (~25 phút), ghi 3 dòng "điều khớp / khác với Scrum Guide đã đọc hôm qua".
- **1.3 Product brief 1 trang cho PayLater** (T5 03/12 và T6 04/12, 2 x 45 phút): vấn đề, người dùng mục tiêu, giả thuyết PMF, 3 đối thủ/giải pháp thay thế (nguồn công khai, ghi link), chỉ số thành công dự kiến.
- **1.4 Dựng bảng Jira** (T7 05/12, 90 phút + 30 phút đọc, trong 2 giờ cuối tuần): đọc trước Scrum PO Bootcamp buổi 3 đến 5 (~35 phút; nếu T4 chưa đọc buổi 1, 2 thì đọc buổi 1 đến 3); rồi tạo dự án Scrum "PayLater" trên Jira bản miễn phí, 1 Product Goal, 3 epic nháp, cột Backlog / Sprint / Done; chụp màn hình nộp.
- **1.5 Đo mức Scrum + bản tiếng Anh** (CN 06/12, 60 phút): làm 1 lần Product Owner Open trên scrum.org (miễn phí, chỉ để biết mức, ghi điểm); viết lại product brief bằng tiếng Anh, bản ngắn 150 từ.
- Đọc kèm tuần 1: Scrum PO Bootcamp buổi 1 đến 5 (~1h, T4 và T7). Buổi 6 đến 10 để tuần 5. Ôn thi lấy Scrum Guide làm chuẩn.
- Đầu ra portfolio: product brief VN/EN, ảnh bảng Jira. Điểm PO Open lần 1 ghi vào sổ.

### Tuần 2 (07/12 đến 13/12): Discover 1, phỏng vấn người dùng
- JD 4, 8. Kỹ năng mềm: lắng nghe chủ động (ghi chú, nhắc lại để xác nhận), empathy.
- Ý chính `[bpm]`: phỏng vấn không dẫn dắt theo The Mom Test (hỏi hành vi đã xảy ra, không hỏi ý định); tách "câu hỏi nghiên cứu" và "câu hỏi phỏng vấn".
- **2.1 Câu hỏi nghiên cứu** (T2 07/12, 30 phút): đọc 1 bài thuộc phần user research của khoá PM cơ bản (~10 phút, chọn theo tên bài trong mục lục; thay phần đọc nền); rồi viết 3 câu hỏi nghiên cứu cho PayLater (điều mình muốn biết), không phải câu để hỏi người dùng (20 phút).
- **2.2 Kịch bản phỏng vấn** (T3 08/12, 45 phút): 10 câu theo Mom Test, có câu mở đầu, câu đào sâu ("lần gần nhất là khi nào?", "lúc đó bạn làm gì?"), câu kết. Quỳnh chấm.
- **2.3 Sửa kịch bản + tập dượt** (T4 09/12, 45 phút): sửa theo nhận xét; tập 15 phút với Quỳnh đóng vai người dùng khó nói, Quỳnh chỉ ra câu nào đang dẫn dắt.
- **2.4 Tuyển người phỏng vấn** (T5 10/12, 30 phút): viết tiêu chí chọn (đã từng mua trả góp/trả sau hoặc dùng ví cho đơn trên 300.000đ trong 3 tháng qua); soạn tin mời ngắn, chủ tự gửi cho 3 người quen; hẹn lịch T7.
- **2.5 Tiếng Anh** (T6 11/12, 30 phút): dịch 5 câu hỏi hay nhất sang tiếng Anh, giữ đúng tinh thần không dẫn dắt.
- **2.6 Phỏng vấn 2 đến 3 người** (T7 12/12, 2 giờ): mỗi cuộc 20 đến 30 phút; ghi chú nguyên văn, không ghi họ tên thật (gọi P1, P2, P3). Quỳnh không liên hệ ai.
- **2.7 Rút job + retro** (CN 13/12, 60 phút): từ ghi chú, viết 3 job statement "Khi ..., tôi muốn ..., để ..."; thêm 5 dòng retro "mình đã hỏi sai ở đâu, lần sau sửa gì".
- Đọc kèm tuần 2: chỉ 1 bài user research của PM cơ bản (2.1). Không đọc Scrum tuần này, để tuần 2 chỉ một ý là phỏng vấn người dùng.
- Đầu ra portfolio: kịch bản phỏng vấn, ghi chú ẩn danh, 3 job statement.

### Tuần 3 (14/12 đến 20/12): Discover 2
- Đọc kèm: PM cơ bản, phần user research: 1 đến 2 bài, đọc thay phần chuẩn bị của 3.1 (T2), không cộng giờ.
- Bài: (3.1) sửa kịch bản theo retro tuần 2; (3.2) phỏng vấn thêm 2 người khác nhóm (ví dụ người chưa từng dùng trả sau) vào T7; (3.3) desk research: bảng so sánh 3 giải pháp trả sau/trả góp công khai trên thị trường, ghi nguồn từng ô; (3.4) bản tóm tắt 5 phát hiện bằng tiếng Anh (150 từ).
- Đầu ra: 5 bản ghi ẩn danh, bảng đối thủ có nguồn.

### Tuần 4 (21/12 đến 27/12): Define
- Đọc kèm: PM cơ bản, bài persona và journey map, đọc trước 4.3.
- Bài: (4.1) affinity map gom 4 đến 6 chủ đề (T2, T3); (4.2) job map 8 bước khi thanh toán đơn lớn, đánh dấu chỗ đau; (4.3) 1 persona chính, 1 phụ, mỗi thông tin trỏ tới ghi chú phỏng vấn; (4.4) 3 problem statement, chấm theo tần suất, mức đau, phù hợp chiến lược, chọn 1 và giải thích (ôn buổi 4 product sense).
- Bắt đầu mục 6: chọn 1 việc "kinh nghiệm thật" cho tháng 1.

### Tuần 5 (28/12 đến 03/01): Tuần nhẹ, Tết Dương lịch
- Đọc kèm: Scrum PO Bootcamp buổi 6 đến 10 (~1h), chia 2 tối T2, T3; đối chiếu với Scrum Guide khi làm 5.2. Chỗ khoá khác Scrum Guide thì ghi lại.
- Chỉ T2 đến T5 và 1 buổi cuối tuần. T6 01/01 nghỉ.
- Bài: (5.1) làm lại bài điểm thấp nhất tuần 1 đến 4; (5.2) đọc trọn Scrum Guide 2020 (khoảng 14 trang), tóm 1 trang; (5.3) làm 1 lần Scrum Open và PO Open lần 2, ghi câu sai; (5.4) retro 4 tuần đầu: giữ gì, bỏ gì, đổi gì.

### Tuần 6 (04/01 đến 10/01): Develop
- Đọc kèm: PM cơ bản, bài value proposition và lean/MVP, đọc trước 6.2 (1 tối, ~20 phút, phần còn lại của buổi làm bài).
- Bài: (6.1) 10 ý tưởng giải pháp, không chấm; (6.2) ma trận đánh đổi 3 ý theo giá trị người dùng, kinh doanh, công sức, rủi ro (tín dụng, tuân thủ); (6.3) user flow checkout có PayLater, có nhánh lỗi (không đủ hạn mức, KYC chưa xong, huỷ đơn); (6.4) wireframe 4 màn hình (giấy hoặc Figma); (6.5) decision note tiếng Anh 200 từ "Why we chose X over Y".

### Tuần 7 (11/01 đến 17/01): Story map, user story
- Đọc kèm: Scrum PO bản đủ, bài backlog, user story, chia epic, đọc trước 7.2. User story không có trong Scrum Guide.
- Bài: (7.1) story map (Jeff Patton `[bpm]`), kẻ đường cắt MVP; (7.2) 12 user story, kiểm theo INVEST; (7.3) đưa lên Jira: epic, story, nhãn MVP; (7.4) viết lại 3 story bằng tiếng Anh.

### Tuần 8 (18/01 đến 24/01): Acceptance criteria, chia nhỏ, DoR/DoD
- Đọc kèm: Scrum PO bản đủ, bài DoD (và bài chia epic nếu tuần 7 chưa đọc), đọc trước 8.3.
- Bài: (8.1) AC Given/When/Then cho 3 story MVP, có ca lỗi; (8.2) tách story "Trả sau 3 kỳ" thành 4 story theo các kiểu chia (luồng, quy tắc, dữ liệu, ca lỗi); (8.3) DoR và DoD cho đội giả định; (8.4) 5 story hoàn chỉnh bằng tiếng Anh. Làm lại bài nào dưới 3 điểm ngay trong tuần.

### Tuần 9 (25/01 đến 31/01): Sự kiện Scrum thực hành
- Đọc kèm: Scrum PO bản đủ, bài sự kiện Scrum và ước lượng, đọc trước 9.1. Velocity, story point không có trong Scrum Guide; ôn thi theo Scrum Guide.
- Bài: (9.1) sprint planning giả lập: chọn story cho sprint 1, viết Sprint Goal; (9.2) refinement giả lập 2 giờ T7: Quỳnh đóng vai dev và QC hỏi vặn 5 story, chủ sửa; (9.3) sprint review và retro giả lập ngắn; (9.4) thi thử PO Open lần 3 (CN), ghi điểm.
- Ôn PSPO gắn với thực hành: mỗi sự kiện Scrum đối chiếu lại Scrum Guide.

### Tuần 10 (01/02 đến 07/02): Tuần nhẹ trước Tết
- Đọc kèm: PO Mindset (6 bài, ~1h), tuỳ chọn, thay cho 10.2 nếu chủ muốn.
- 2 đến 3 bài nửa đầu tuần: (10.1) từ điển domain 20 thuật ngữ VN/EN (KYC, eKYC, AML, đối soát, chargeback, hạn mức, nợ xấu, COD, fulfillment, voucher...); (10.2) tuỳ chọn: đọc 1 bài công khai về trả sau tại Việt Nam, tóm 5 dòng có nguồn.

### Tuần 11 (08/02 đến 14/02): Nghỉ Tết
- Đọc kèm: Không.
- Không giao bài bắt buộc. Tuỳ chọn: quan sát 1 người thân mua sắm hoặc chuyển tiền lì xì qua ví, ghi 5 quan sát (không ghi tên, không chụp thông tin cá nhân).

### Tuần 12 (15/02 đến 21/02): Kỹ thuật 1
- Đọc kèm: BA HC, bài API basics và API documentation, đọc trước 12.2 (thay phần tìm hiểu chung, vẫn đọc 1 tài liệu API thật).
- Từ tuần này: 15 phút đầu buổi T2 và T4 luyện PSPO (Open, câu sai, đối chiếu Scrum Guide), tới tuần 17.
- Bài: (12.1) sơ đồ app, backend, cơ sở dữ liệu, bên thứ ba (cổng thanh toán, chấm điểm tín dụng) cho PayLater; (12.2) đọc 1 tài liệu API thanh toán công khai (ghi nguồn), giải thích request, response, mã lỗi; (12.3) sequence diagram: đặt đơn, gọi ví, xác nhận, cập nhật đơn; (12.4) 10 thuật ngữ kỹ thuật VN/EN.

### Tuần 13 (22/02 đến 28/02): Kỹ thuật 2
- Đọc kèm: BA HC, bài system integration và ERD, đọc trước 13.2.
- Bài: (13.1) webhook và idempotency bằng lời PO: chuyện gì xảy ra khi người dùng bấm thanh toán 2 lần; (13.2) đối soát: vẽ luồng đối soát cuối ngày giữa sàn và ví (giả định); (13.3) luồng eKYC: các bước, chỗ người dùng bỏ cuộc; (13.4) 10 câu hỏi kỹ thuật PO cần hỏi dev; (13.5) 1 trang "API explained for PO" bằng tiếng Anh.

### Tuần 14 (01/03 đến 07/03): Ưu tiên
- Đọc kèm: BA HC, bài ưu tiên (MoSCoW, WSJF, Kano) trước 14.2; PM Mindset (6 bài, ~1h) chia T7, CN trước 14.4.
- Bài: (14.1) RICE cho 12 story, ghi rõ giả định Reach, Impact; (14.2) MoSCoW và Kano trên cùng backlog, giải thích chỗ lệch với RICE; (14.3) nói "không" (tình huống giả định: sếp kinh doanh muốn thêm "giảm 50k khi dùng PayLater" vào sprint đang chạy), viết 150 từ; (14.4) đóng vai 15 phút: Quỳnh là sếp kinh doanh ép, chủ giữ quan điểm bằng dữ liệu.

### Tuần 15 (08/03 đến 14/03): Roadmap, OKR
- Đọc kèm: PM cơ bản, phần KPI, OKR, North Star, đọc trước 15.2.
- Bài: (15.1) roadmap Now/Next/Later theo outcome; (15.2) 1 Objective, 3 Key Result; (15.3) nối Product Goal (Scrum) với OKR và roadmap, 1 trang; (15.4) viết roadmap update bằng tiếng Anh gửi stakeholder giả định.

### Tuần 16 (15/03 đến 21/03): Chỉ số
- Đọc kèm: PM cơ bản, phần funnel và cohort, đọc trước 16.2.
- Bài: (16.1) North Star cho PayLater, 3 tầng chỉ số con, 2 chỉ số bảo vệ (tỷ lệ nợ quá hạn, khiếu nại); (16.2) funnel checkout với bộ số giả định Quỳnh đưa, tìm bước rơi nhiều nhất, 2 giả thuyết; (16.3) đọc bảng retention theo cohort (số giả định), rút 3 nhận xét; (16.4) tóm tắt 1 dashboard bằng tiếng Anh 5 dòng.

### Tuần 17 (22/03 đến 28/03): SQL 1 + điểm quyết định PSPO
- Đọc kèm: BA HC, 2 bài SQL cho BA, đọc trước 17.1 (thay phần tự tìm tài liệu SQL).
- Bài: (17.1) SELECT, WHERE, ORDER BY trên bảng đơn hàng giả định (trang chạy SQL trực tuyến miễn phí); (17.2) GROUP BY, COUNT, SUM: doanh thu theo phương thức thanh toán; (17.3) JOIN đơn hàng và người dùng; (17.4) đọc 5 JD PO thật đang tuyển công khai (ưu tiên MoMo, Shopee và danh sách dự phòng), ghi link và ngày đọc, đếm JD nhắc chứng chỉ Scrum; (17.5) CN 28/03: thi thử PO Open lần cuối của đợt, **chủ quyết thi PSPO hay không** theo mục 3.

### Tuần 18 (29/03 đến 04/04): SQL 2 + A/B test (+ thi PSPO I nếu đạt)
- Đọc kèm: PM cơ bản, phần A/B test, đọc trước 18.3.
- Bài: (18.1) tính conversion từng bước funnel bằng SQL; (18.2) cohort đơn giản bằng SQL; (18.3) kế hoạch A/B test: giả thuyết, biến thể, chỉ số chính, chỉ số bảo vệ, cỡ mẫu sơ bộ, thời gian chạy; (18.4) đọc kết quả A/B giả định, quyết định ship hay không; (18.5) nếu quyết thi: thi PSPO I T7 03/04 hoặc CN 04/04 (60 phút thi + 30 phút ôn), tuần đó bỏ bớt 18.2.

### Tuần 19 (05/04 đến 11/04): AI/LLM trong sản phẩm
- Đọc kèm: PRD Bootcamp, bài spec cho tính năng AI/LLM, trước 19.2; AI cho BA chủ đề 7 (prompt) và 10 (user story), tối đa 60 phút trong tuần, chọn bài theo tên.
- Bài: (19.1) LLM làm được gì, không làm được gì, ảo giác (hallucination) là gì, nói bằng lời PO; (19.2) 1 ý tưởng AI cho PayLater (ví dụ trợ lý giải thích lịch trả nợ), viết user story + AC có ca AI trả lời sai; (19.3) rủi ro (sai thông tin tài chính, quyền riêng tư, tuân thủ) và cách giảm; (19.4) cách đo chất lượng (bộ câu hỏi mẫu, tỷ lệ trả lời đúng, tỷ lệ chuyển sang người thật); (19.5) 1 trang đề xuất bằng tiếng Anh.
- PSPO dự phòng: chưa đạt ở tuần 17 thì CN 11/04 quyết lại.

### Tuần 20 (12/04 đến 18/04): Domain Fintech sâu
- Đọc kèm: BA HC, capstone BNPL fintech và bài eKYC ngân hàng (cuối tuần): so với PayLater của mình, ghi 3 điểm khác, không chép.
- Bài: (20.1) bản đồ domain Fintech: ví, thanh toán, KYC, tín dụng, tuân thủ, các bên liên quan; (20.2) teardown 1 luồng công khai trên 1 app ví (ví dụ nạp tiền hoặc trả sau), chụp màn hình, 3 điểm tốt, 3 điểm cải tiến, có nguồn; (20.3) đọc 1 văn bản hoặc bài báo công khai về quy định thanh toán, ví điện tử, tóm 5 dòng có nguồn; (20.4) chọn dự án 2, (a) hoặc (b) ở mục 1.

### Tuần 21 (19/04 đến 25/04): Domain E-commerce sâu + dự án 2 khám phá
- Đọc kèm: BA HC, capstone e-commerce livestream, đọc trước 21.1 để so cách vẽ domain.
- Bài: (21.1) bản đồ domain E-commerce: catalog, search, giỏ hàng, checkout, logistics, khuyến mãi, trả hàng; (21.2) dự án 2: tự đi hết luồng, chụp màn hình, ghi chỗ khó; (21.3) phỏng vấn nhanh 2 người từng dùng luồng đó (ẩn danh); (21.4) problem statement dự án 2.
- Hạn chót thi PSPO: CN 25/04.

### Tuần 22 (26/04 đến 02/05): Tuần nhẹ, 30/4 và 1/5
- Đọc kèm: Không.
- T2 đến T4 và 1 buổi cuối tuần. Bài: (22.1) làm lại 2 bài điểm thấp nhất từ tuần 6 đến 21; (22.2) retro nửa sau, Quỳnh chấm lại bảng 10 mảng kỹ năng; (22.3) cập nhật kho thành tích (mục 6).

### Tuần 23 (03/05 đến 09/05): Dự án 2 hoàn thiện
- Đọc kèm: Không.
- Bài: (23.1) 3 giải pháp, chọn 1, lý do; (23.2) 5 user story có AC; (23.3) chỉ số thành công và chỉ số bảo vệ; (23.4) gom thành case 2 một trang, ghi rõ nguồn và "phân tích độc lập"; bản tiếng Anh.

### Tuần 24 (10/05 đến 16/05): Stakeholder + PRD tiếng Anh
- Đọc kèm: PRD Bootcamp, các bài còn lại (trừ bài AI đã đọc tuần 19), đọc trước 24.2.
- Bài: (24.1) ma trận quyền lực, mức quan tâm cho PayLater (kinh doanh, rủi ro, pháp chế, CSKH, dev, design); (24.2) PRD tiếng Anh (3 buổi): background, problem, goals, non-goals, user stories, metrics, risks, open questions; (24.3) viết 2 bản tóm tắt cùng nội dung: cho CEO (5 dòng) và cho dev (ladder of abstraction `[bpm]`).

### Tuần 25 (17/05 đến 23/05): Thuyết trình tiếng Anh + case study
- Đọc kèm: Không.
- Bài: (25.1) dàn ý 5 phút trình bày PayLater bằng tiếng Anh; (25.2) tự quay video tập 2 lần, nghe lại, sửa; (25.3) sprint review giả lập bằng tiếng Anh: Quỳnh đóng vai stakeholder khó tính; (25.4) case study PayLater 6 đến 8 slide hoặc 1 trang Notion: bối cảnh, vấn đề, khám phá, giải pháp, ưu tiên, chỉ số, bài học; ghi rõ "dự án tự thực hành, tình huống giả định".

### Tuần 26 (24/05 đến 30/05): Kho thành tích + CV
- Đọc kèm: Bài về lộ trình nghề trong PM cơ bản và Scrum PO bản đủ, đọc trước 26.1.
- Bài: (26.1) 8 đến 10 thành tích và feedback (việc hiện tại + mục 6), viết theo STAR, gắn JD 1, 2, 4, 6; (26.2) CV PO tiếng Việt 1 trang có mục "Product projects" trỏ tới 2 case; (26.3) CV tiếng Anh; (26.4) Quỳnh review, chủ sửa 1 vòng. Lưu CV trên Drive cá nhân.

### Tuần 27 (31/05 đến 06/06): LinkedIn, thư, portfolio
- Đọc kèm: Không.
- Bài: (27.1) LinkedIn: headline, About, Featured (2 case), bằng tiếng Anh; (27.2) thư xin việc mẫu có chỗ đổi tên công ty + mô tả bản thân 60 giây (VN và EN); (27.3) trang portfolio Notion gom 2 case + PRD + chứng chỉ (nếu có); (27.4) tự quay mô tả bản thân 60 giây, sửa 1 lần.

### Tuần 28 (07/06 đến 13/06): 10 công ty, người giới thiệu, mock vòng 1
- Đọc kèm: Không.
- Bài: (28.1) bảng 10 công ty (MoMo, Shopee là đích chính, còn lại từ danh sách dự phòng), mỗi nơi: JD đang mở (link, ngày đọc), 1 dòng "vì sao hợp", 1 dòng "case nào của mình liên quan"; thêm 1 dòng vai dự phòng gần PO theo tài liệu gốc (BA, IT Consultant, Project Coordinator); (28.2) chọn 3 người có thể giới thiệu, soạn nháp tin hỏi thăm (chủ tự gửi); (28.3) mock vòng 1 (T7, 2 giờ): giới thiệu bản thân, điểm mạnh, lý do muốn chuyển việc, 3 câu behavioral theo STAR; Quỳnh hỏi từng câu, chấm từng câu.

### Tuần 29 (14/06 đến 20/06): Mock vòng 2 và 3
- Đọc kèm: Không.
- Bài: (29.1) mock vòng 2 (T7): 2 câu product sense, 2 câu execution (chỉ số tụt, ưu tiên khi thiếu người); (29.2) mock vòng 3 (CN): 1 case fintech, 1 case e-commerce, 1 câu Scrum; (29.3) buổi tối: làm lại các câu dưới 3 điểm, viết bản trả lời mẫu của chính mình.

### Tuần 30 (21/06 đến 27/06): Mock tổng hợp + kế hoạch apply
- Đọc kèm: Không.
- Bài: (30.1) mock vòng 4 bằng tiếng Anh, trộn mọi nhóm câu (T7); (30.2) luyện lại 2 câu yếu nhất (CN); (30.3) kế hoạch apply tháng 7: nộp nơi nào tuần nào, ưu tiên nơi có người giới thiệu; (30.4) Quỳnh chấm lại bảng 10 mảng kỹ năng, so với tuần 1.
- 28 đến 30/06: đệm. Từ 01/07: apply (chủ tự nộp; Quỳnh soạn nháp thư, chuẩn bị phỏng vấn theo từng công ty).

## 8. Mốc kiểm tra
- CN 20/12 (tuần 3): xem tốc độ; chậm quá 1 tuần thì dùng tuần 5 để bù.
- CN 03/01 (tuần 5): retro 1, làm lại bài yếu.
- CN 31/01 (tuần 9): PayLater có backlog, sprint 1 trên Jira; thi thử PSPO lần 3.
- CN 28/03 (tuần 17): **điểm quyết định PSPO I.**
- CN 04/04 (tuần 18): thi PSPO I nếu đạt điều kiện. Hạn chót CN 25/04.
- CN 02/05 (tuần 22): retro 2, chấm lại bảng kỹ năng giữa kỳ.
- CN 23/05 (tuần 25): 2 case study hoàn chỉnh.
- CN 06/06 (tuần 27): CV, LinkedIn, portfolio xong.
- CN 27/06 (tuần 30): mock 4 vòng xong, bảng kỹ năng cuối kỳ, kế hoạch apply. Từ 01/07/2027 đi apply.

## 9. Độ phủ 10 yêu cầu JD và kỹ năng mềm
JD (mục III tài liệu gốc):
1. Kinh nghiệm liên quan: tuần 1, 9, 25, 26 đến 30; việc thật song song ở mục 6.
2. User Story & AC: tuần 7, 8, 23.
3. Công cụ (Jira/Confluence/Notion): tuần 1, 7, 9, dùng liên tục.
4. Phân tích & giải quyết vấn đề: tuần 2 đến 4, 6, 16, 18, 20, 21, 23, 29.
5. Kiến thức công nghệ căn bản: tuần 12, 13, 17, 19.
6. Giao tiếp & làm việc nhóm: tuần 6, 8, 9, 12 đến 14, 24, 25, 28.
7. Lập kế hoạch & ưu tiên: tuần 14, 15, 29.
8. Product mindset: tuần 2 đến 4, 6, 10, 11, 13, 15, 16, 19 đến 21, 23.
9. Tiếng Anh: mỗi tuần 1 sản phẩm EN; tập trung tuần 24, 25, 27, 30.
10. Chứng chỉ: tuần 1, 5, 9 (đo), 12 đến 17 (luyện), 17 (quyết), 18 đến 21 (thi nếu chọn).

Kỹ năng mềm (mục I): Giao tiếp (7, 8, 9, 13, 23, 25 đến 28), Tư duy phản biện (4, 16 đến 18, 21, 29), Lắng nghe chủ động (2, 8, 9), Ra quyết định (14, 15, 17, 29), Quản lý thời gian (1, xuyên suốt), Thích nghi và học nhanh (3, 5, 12, 19, 22), Thuyết phục và ảnh hưởng (6, 14, 24, 25, 27), Empathy (2, 3, 10, 11, 20, 21). Đủ 8/8.

Backup Plan (tài liệu gốc) được phủ: CV có tiếng Anh lưu Drive (26), LinkedIn (27), thư xin việc + mô tả bản thân (27), lưu feedback và thành tích (6, 22, 26), 10 công ty (28), mock phỏng vấn (28 đến 30), 3 người giới thiệu (28). Quỹ dự phòng: Ngân. Cửa thoát phụ, kịch bản 7 ngày: ngoài phạm vi, trả về chủ / Minh.

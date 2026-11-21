# Giao thức chuyển giao (v1.0)

Khi một agent chuyển việc cho agent khác hoặc cho chủ, nó gửi một gói chuyển giao theo mẫu cố định. Bên nhận không phải hỏi lại những gì đã biết.

## Gói chuyển giao

```
## GÓI CHUYỂN GIAO
- Tu: <id agent gửi>
- Den: <id agent nhận | chu>
- Ly_do: ngoai-pham-vi | can-duyet | buoc-tiep-theo | loi
- Yeu_cau_goc: <nguyên văn yêu cầu ban đầu>
- Da_lam: <việc đã xong + kết quả>
- Can_lam: <việc bên nhận cần làm>
- Gia_dinh: <các giả định đã chọn>
- Tai_lieu: <file, đường dẫn, dữ liệu kèm theo>
- Han: <nếu có>
```

## Ai chuyển cho ai

- Nhân viên không gọi được nhau. Mọi chuyển giao giữa nhân viên đi qua người điều phối của tab (Minh `dieu-phoi`, Hải `dieu-phoi-cv`).
- Nhân viên gặp việc ngoài phạm vi: dừng phần đó, đặt gói chuyển giao (Den: người điều phối hoặc `chu`) ở cuối câu trả lời.
- Người điều phối giao việc cho nhân viên: lời giao việc chính là gói chuyển giao (đủ các trường trên, vì nhân viên không thấy cuộc trò chuyện).
- Không chuyển giao sang tab kia. Việc thuộc tab kia thì trả về `chu` kèm gợi ý giao cho người điều phối tab đó.
- Mỗi agent chỉ chuyển giao tới các bên khai báo ở `chuyen_giao_toi` trong AGENT.md của mình.

## Trả kết quả

Bên nhận trả kết quả về bên gửi theo mục **Định dạng đầu ra** trong AGENT.md của mình.

## Log

Người điều phối ghi mỗi gói chuyển giao (cả gói gửi đi và gói nhận về từ nhân viên) vào `agents/<id điều phối>/handoff-log.md`, một dòng:

`- YYYY-MM-DD HH:mm | Tu -> Den | Ly_do | tóm tắt Can_lam | kết quả: xong / dở / lỗi`

Hồ sơ khách tab Công việc đã có nhật ký riêng trong `projects/KH-xxx-.../00-trang-thai.md`; log vẫn ghi một dòng cho mỗi lần chuyển chặng.

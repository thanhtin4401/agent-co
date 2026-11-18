# Công cụ Excel / Word cho agent

Agent không mở trực tiếp được .xlsx, .xls, .docx bằng Read. Dùng công cụ Bash, chạy **đúng** các lệnh dưới đây từ thư mục gốc (mọi lệnh khác bị chặn). Không ghép lệnh bằng `&&`, `;`, `|`.

## 1. Đọc file

```
python tools/office.py read agents/<id>/chat-files/<file>.xlsx
```

In ra từng sheet, địa chỉ ô (`B5: ...`), ô gộp, công thức; với Word in đoạn văn `P<số>`, ô bảng `T<bảng>R<dòng>C<cột>` và đánh dấu chỗ trống (`....`, `___`, `[...]`, `{{...}}`).
File dài: thêm `--max-rows 2000`.

## 2. Điền vào form gốc (giữ nguyên định dạng)

Bước 1: dùng Write tạo file spec, ví dụ `agents/<id>/outputs/spec-<ten>.json`.
Bước 2:

```
python tools/office.py fill <file_mau> agents/<id>/outputs/spec-<ten>.json agents/<id>/outputs/<ten-file-ra>.xlsx
```

**Spec cho Excel:**
```json
{
  "sheet": "Sheet1",
  "cells": { "B5": "Nguyễn Văn A", "B6": 1500000, "Sheet2!C3": "2026-11-18", "D20": "=SUM(D10:D19)" },
  "rows": [
    { "start": "A10", "values": [["1", "Cà phê", 45000], ["2", "Ăn trưa", 60000]],
      "copy_style_from_row": 10, "insert": false }
  ]
}
```
- Số để dạng số (không để trong ngoặc kép) thì Excel tính được. Ngày dạng `YYYY-MM-DD`. Chuỗi bắt đầu bằng `=` là công thức.
- Ô gộp: ghi vào ô bất kỳ trong vùng gộp đều được.
- `insert: true` chèn thêm dòng (đẩy phần dưới xuống) khi form không đủ dòng trống.
- File .xls gốc sẽ được lưu ra .xlsx.

**Spec cho Word:**
```json
{
  "replace":   { "{{ho_ten}}": "Nguyễn Văn A", "Ngày ....../....../......": "Ngày 18/11/2026" },
  "paragraphs": { "P12": "Nội dung mới thay cả đoạn 12" },
  "cells":     { "T0R1C2": "Giá trị ô bảng 0, dòng 1, cột 2" },
  "append_rows": [ { "table": 1, "copy_row": -1, "values": [["3", "Mục mới", "100.000"]] } ]
}
```
- `replace` tìm và thay chữ ở mọi nơi (đoạn văn, bảng, đầu/chân trang). Chép **đúng nguyên văn** chuỗi cần thay từ kết quả `read`.

## 3. Tạo file mới

```
python tools/office.py create agents/<id>/outputs/<nguon>.md  agents/<id>/outputs/<ten>.docx
python tools/office.py create agents/<id>/outputs/<nguon>.md  agents/<id>/outputs/<ten>.xlsx
python tools/office.py create agents/<id>/outputs/<nguon>.csv agents/<id>/outputs/<ten>.xlsx
python tools/office.py create agents/<id>/outputs/<spec>.json agents/<id>/outputs/<ten>.xlsx
```
- Từ .md sang Word: tiêu đề `#`, gạch đầu dòng, danh sách số, bảng `| a | b |`, **đậm**, *nghiêng*; `---` là ngắt trang.
- Từ .md sang Excel: mỗi bảng Markdown thành một sheet.
- Spec JSON nhiều sheet: `{"sheets": [{"name": "Tháng 11", "title": "Chi tiêu tháng 11", "rows": [["Ngày","Khoản","Số tiền"], ["2026-11-01","Ăn sáng",30000]]}]}`

## Quy tắc
- File ra luôn đặt trong `agents/<id>/outputs/`, tên không dấu, không trùng file gốc.
- Xong việc: ghi trong câu trả lời đường dẫn file, dạng `agents/<id>/outputs/<ten>.xlsx`, app sẽ biến nó thành nút tải xuống. Tóm tắt đã điền gì và chỗ nào còn để trống hoặc là giả định.
- Sau khi tạo, chạy `read` trên file ra để tự kiểm tra lại.
- File .doc (Word đời cũ): báo chủ mở bằng Word, Lưu thành .docx rồi gửi lại.
- Lỗi "không ghi được file": file đang mở trong Excel/Word, nhờ chủ đóng lại.

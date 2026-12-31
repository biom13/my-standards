---
name: sync-index
description: >-
  Quét toàn bộ các ngăn trong Workspace gốc (00_Standards, 01_..., 02_..., 03_...,
  99_Archive), đọc phiên bản thực tế (VERSION / plugin.json / package.json) của
  từng dự án, phát hiện thư mục nằm lẻ sai chỗ và đồng bộ lại file INDEX.md
  cho khớp 100%. Kích hoạt khi người dùng yêu cầu "cập nhật INDEX", "đồng bộ INDEX"
  hoặc "kiểm tra workspace".
---

# Quy Trình Đồng Bộ `INDEX.md` & Kiểm Tra Workspace

## 1. Xác định thư mục gốc Workspace
1. Tìm file `INDEX.md` ở thư mục làm việc hiện tại hoặc thư mục cha gần nhất (tối đa lên 2 cấp, ví dụ từ `03_Personal_and_Family\Toan_cho_Pi` đi lên gốc `AI_AntiGravity skill`).
2. Đọc `INDEX.md` và `AGENTS.md` (nếu có) tại thư mục gốc để nắm sơ đồ các ngăn đang áp dụng.

## 2. Quét thực tế toàn bộ Workspace
1. Liệt kê tất cả thư mục cấp 1 ngay tại gốc Workspace:
   - Ghi nhận các ngăn chuẩn theo quy ước đánh số 2 chữ số `00_*` → `99_*` (ví dụ `00_Standards`, `01_...`, `02_...`, `03_...`, `04_...`, `99_Archive`; loại trừ thư mục chỉ lưu trên USB như `00_Sources`, `003_sua_loi_win`).
   - **Phát hiện ngoại lệ:** Nếu có thư mục dự án nằm lẻ ngay tại gốc (không theo quy ước ngăn `NN_*` và không phải thư mục hệ thống ẩn như `.git`, `.tmp.*`), **báo rõ cho người dùng** để xác nhận di chuyển vào đúng ngăn (không tự ý xóa dữ liệu).
2. Trong từng ngăn chuẩn, liệt kê các thư mục dự án con (bỏ qua thư mục tạm/hệ thống như `.git`, `__pycache__`, `node_modules`, `.venv`).
3. Với mỗi dự án con, xác định **Version hiện tại** theo thứ tự ưu tiên:
   - File `VERSION` ở gốc dự án (hoặc bên trong thư mục plugin con nếu có).
   - Trường `version` trong `plugin.json`, `package.json`, hoặc `pyproject.toml`.
   - Nếu là kho chứa nhiều file `.bat` độc lập có gắn version (ví dụ `*_v1.2.bat`): ghi `Nhiều script (vX.Y–vA.B)`.
   - Nếu chưa có version: ghi `—`.

## 3. Đối chiếu & Cập nhật `INDEX.md`
1. So sánh danh sách thực tế với các bảng trong `INDEX.md`:
   - **Dự án mới chưa có trong `INDEX.md`:** Thêm dòng mới vào đúng ngăn, đọc nhanh `README.md` / `Documents/` / file chính để viết mô tả ngắn gọn 1 dòng.
   - **Dự án thay đổi Version:** Cập nhật cột `Version` khớp thực tế.
   - **Dự án đã di chuyển hoặc không còn tồn tại:** Chuyển sang bảng `99_Archive` (nếu đã chuyển vào đó) hoặc báo người dùng trước khi gỡ khỏi bảng nếu thư mục đã bị xóa.
2. Cập nhật dòng `> **Cập nhật lần cuối:** YYYY-MM-DD` theo ngày hiện tại.
3. Giữ nguyên định dạng bảng Markdown gọn gàng, sạch sẽ của `INDEX.md`.

## 4. Báo cáo kết quả ngắn gọn
Trả về cho người dùng bản tóm tắt 3 mục:
- **Đã thêm / cập nhật vào `INDEX.md`:** liệt kê tên dự án và thay đổi.
- **Cảnh báo cấu trúc (nếu có):** thư mục nằm lẻ ở gốc, dự án trùng tên ở 2 nơi, hoặc dự án chưa có `VERSION`.
- **Trạng thái cuối:** xác nhận `INDEX.md` đã đồng bộ khớp thực tế.

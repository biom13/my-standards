# Changelog

Tất cả các thay đổi đáng chú ý của plugin `my-standards` được ghi nhận tại đây theo chuẩn `vMAJOR.MINOR.PATCH`.

## [v1.2.1] - 2026-12-18
### Thêm mới (Added)
- Thêm file `install.bat` cho phép bấm đúp cài đặt hoặc cập nhật nhanh plugin trên máy Windows khác mà không cần cài Git hay nhớ lệnh dài.

## [v1.2.0] - 2026-12-18
### Thêm mới (Added)
- Bổ sung quy tắc **tạo bản backup cho version cũ** khi có thay đổi lớn (`MAJOR`, đổi cấu trúc/logic lõi) trong `rules/AGENTS.md` và `skills/versioning/SKILL.md`, lưu dạng file nén vào `Backups/<TenDuAn>_<VersionCu>_YYYY-MM-DD.zip`.

## [v1.1.0] - 2026-12-16
### Thêm mới (Added)
- Thêm **Mục 4** vào `rules/AGENTS.md`: bắt buộc kiểm tra danh sách model AI đang còn được hỗ trợ và hợp lý trước khi tích hợp API (tránh dùng model đã ngừng support như `gemini-2.5-flash`), đồng thời tách tên model ra biến cấu hình/env.

## [v1.0.2] - 2026-12-16
### Thay đổi (Changed)
- Tự động tạo và lưu toàn bộ 4 file tài liệu (`.md` & `.docx`) vào thư mục con `Documents/` bên trong thư mục làm việc chính.
- Bổ sung câu lệnh kích hoạt **"document dùm tôi"** trong cả `AGENTS.md` và skill `tao-document`.

## [v1.0.1] - 2026-12-16
### Thêm mới (Added)
- Thêm `requirements.txt` và `setup.ps1` để cài nhanh thư viện Python (`python-docx`, `openpyxl`) trên Windows chỉ với 1 lệnh.

## [v1.0.0] - 2026-12-12
### Thêm mới (Added)
- Khởi tạo plugin `my-standards` gồm `AGENTS.md`, `tao-document`, `versioning` và hệ thống 3 Style thống nhất (Word, Excel, Web).

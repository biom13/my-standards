# Changelog

Tất cả các thay đổi đáng chú ý của plugin `my-standards` được ghi nhận tại đây theo chuẩn `vMAJOR.MINOR.PATCH`.

## [v1.3.0] - 2026-12-22
- **Khôi phục về bản trước (`v1.2.0`):** `git checkout v1.2.0`
- **File bị ảnh hưởng:** `rules/AGENTS.md` (sửa), `skills/versioning/SKILL.md` (sửa), `install.bat` (thêm), `README.md` (sửa), `plugin.json` (sửa), `VERSION` (sửa), `CHANGELOG.md` (sửa)

### Thêm mới (Added)
- Nâng cấp mẫu `CHANGELOG.md` bắt buộc ghi rõ **Điểm khôi phục** (`git tag`/file backup), **File bị ảnh hưởng**, và **Lưu ý Rollback / Cấu hình**.
- Bổ sung **Mục 6 — Quy trình Rollback an toàn** vào `skills/versioning/SKILL.md` và nhắc trong `rules/AGENTS.md` (luôn backup trạng thái hiện tại trước khi hoàn tác).
- Tích hợp file `install.bat` cho phép bấm đúp cài đặt/cập nhật plugin trên máy Windows khác không cần Git.

### Lưu ý Rollback / Cấu hình (Breaking & Config)
- Không có thay đổi phá vỡ tương thích.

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

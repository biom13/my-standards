---
name: versioning
description: >-
  Quy trình quản lý phiên bản sản phẩm theo chuẩn Semantic Versioning
  (vMAJOR.MINOR.PATCH), duy trì file VERSION, CHANGELOG.md đủ thông tin rollback
  (điểm khôi phục, file bị ảnh hưởng, lưu ý cấu hình), backup khi thay đổi lớn
  và quy trình rollback an toàn. Kích hoạt khi khởi tạo dự án, nâng version,
  hoặc khi người dùng yêu cầu rollback.
---

# Quy Tắc Quản Lý Version (`vMAJOR.MINOR.PATCH`)

## 1. Quy ước đánh số phiên bản
Luôn dùng định dạng `vMAJOR.MINOR.PATCH` (ví dụ `v1.0.0`, `v1.2.3`):

| Thành phần | Khi nào tăng? | Ví dụ |
| :--- | :--- | :--- |
| **MAJOR** (`X.0.0`) | Thay đổi lớn về kiến trúc, phá vỡ tương thích ngược, đổi quy trình/format dữ liệu lõi | `v1.4.2` → `v2.0.0` |
| **MINOR** (`x.Y.0`) | Thêm tính năng mới, thêm màn hình/báo cáo mới, vẫn tương thích bản cũ | `v1.2.1` → `v1.3.0` |
| **PATCH** (`x.y.Z`) | Sửa lỗi (bugfix), chỉnh sửa câu chữ/UI nhỏ, tối ưu hiệu năng, cập nhật tài liệu | `v1.2.1` → `v1.2.2` |

- Giai đoạn dựng bản thử nghiệm ban đầu chưa chính thức: có thể dùng `v0.1.0`, `v0.2.0`... Khi chốt bản chạy chính thức đầu tiên thì lên `v1.0.0`.

## 2. Nguồn lưu Version trong dự án
1. Nếu dự án có manifest sẵn (`package.json`, `pyproject.toml`, `plugin.json`...): cập nhật trường `version` (không có chữ `v` ở đầu nếu chuẩn JSON/TOML yêu cầu, ví dụ `"1.0.0"`).
2. Luôn duy trì 1 file `VERSION` chứa đúng 1 dòng (ví dụ `v1.0.0`) và 1 file `CHANGELOG.md` để mọi script và tài liệu dễ đọc thống nhất:
   - Với dự án thông thường: đặt `VERSION` và `CHANGELOG.md` ở thư mục gốc dự án.
   - Với **file `.bat` độc lập** (`<TenScript>_vX.Y.Z.bat`): đặt `VERSION` và `CHANGELOG.md` **chung vào thư mục `Documents/<TenScript>_vX.Y.Z/`** của từng script để thư mục gốc gọn gàng, không bị trùng lặp giữa nhiều file `.bat`.

## 3. Mẫu chuẩn `CHANGELOG.md` (Đủ thông tin để Rollback)

Mỗi phiên bản trong `CHANGELOG.md` bắt buộc ghi rõ 3 thông tin phục vụ khôi phục: **Điểm khôi phục** (`git tag`/commit hoặc file `Backups/...zip`), **File bị ảnh hưởng**, và **Lưu ý Rollback / Cấu hình** (nếu có).

```markdown
# Changelog

Tất cả các thay đổi đáng chú ý của dự án được ghi nhận tại đây theo chuẩn `vMAJOR.MINOR.PATCH`.

## [v1.1.0] - YYYY-MM-DD
- **Khôi phục về bản trước (`v1.0.0`):** `git checkout v1.0.0` | Backup: `Backups/TenDuAn_v1.0.0_YYYY-MM-DD.zip` *(ghi "Không bắt buộc" nếu là bản PATCH nhỏ không đổi kiến trúc)*
- **File bị ảnh hưởng:** `app.py` (sửa), `config.py` (sửa), `export_excel.py` (thêm)

### Thêm mới (Added)
- Mô tả tính năng mới.

### Thay đổi (Changed)
- Mô tả điều chỉnh logic/giao diện.

### Sửa lỗi (Fixed)
- Mô tả lỗi đã khắc phục.

### Lưu ý Rollback / Cấu hình (Breaking & Config)
- Ghi rõ biến `.env`, cấu trúc cột Excel/DB, thư viện mới, hoặc bước cần hoàn tác nếu quay về bản cũ (ghi `Không có thay đổi phá vỡ tương thích.` nếu rollback thuần code là chạy được ngay).

## [v1.0.0] - YYYY-MM-DD
- **File bị ảnh hưởng:** Khởi tạo toàn bộ cấu trúc dự án ban đầu.

### Thêm mới (Added)
- Phát hành phiên bản đầu tiên.
```

## 4. Quy trình khi nâng Version (Bump)
1. Xác định mức tăng (`MAJOR` / `MINOR` / `PATCH`) dựa trên thay đổi thực tế (hỏi nhanh người dùng nếu ranh giới giữa `MINOR` và `MAJOR` chưa rõ).
2. **Nếu là thay đổi lớn (`MAJOR` hoặc refactor/đổi logic lõi):** Tạo bản backup của phiên bản cũ **trước khi** sửa mã nguồn/dữ liệu theo Mục 5 bên dưới.
3. Cập nhật file `VERSION` (và `package.json` / `pyproject.toml` nếu có).
4. Thêm mục mới lên đầu `CHANGELOG.md` kèm ngày hiện tại `YYYY-MM-DD` (ghi chú đường dẫn file backup nếu có).
5. Nếu dự án có bộ tài liệu (`Documents/01_Tai_lieu_Ky_thuat...`, `Documents/02_Yeu_cau_Tinh_gon...`), nhắc người dùng hoặc tự động đồng bộ số Version vào tài liệu. **Riêng với file `.bat` độc lập** (`<TenScript>_vX.Y.Z.bat`), tự động rename đồng bộ cả file `.bat` lẫn thư mục `Documents/<TenScript>_vX.Y.Z/` tương ứng (không hardcode đường dẫn cha).
6. Nếu dự án dùng Git và người dùng yêu cầu phát hành: gợi ý `git tag vX.Y.Z`.

## 5. Quy tắc Backup phiên bản cũ
- **Khi nào bắt buộc backup:**
  - Nâng cấp `MAJOR` (ví dụ `v1.x.x` → `v2.0.0`).
  - Thay đổi kiến trúc/thư mục lớn, viết lại logic xử lý lõi, đổi định dạng dữ liệu hoặc giao diện toàn diện.
  - Khi người dùng yêu cầu backup thủ công trước khi thử nghiệm.
- **Vị trí & định dạng lưu:**
  - Lưu vào thư mục con `Backups/` ngay trong thư mục gốc dự án (tự tạo nếu chưa có).
  - Tên file nén chuẩn: `Backups/<TenDuAn>_<VersionCu>_YYYY-MM-DD.zip` (ví dụ: `Backups/MyApp_v1.2.0_2026-12-18.zip`).
- **Loại trừ khi nén (tránh phình dung lượng):** `.git/`, `node_modules/`, `.venv/`, `venv/`, `__pycache__/`, `Backups/`, `dist/`, `build/`, `*.log`.
- **Với dự án có Git:** Nên thêm `Backups/` vào `.gitignore` để không đẩy file zip nặng lên GitHub (Git đã có sẵn `git tag vX.Y.Z` để lưu lịch sử).

## 6. Quy trình Rollback an toàn (Khi người dùng yêu cầu *"rollback về vX.Y.Z"*)
1. **Đọc `CHANGELOG.md`:** Kiểm tra các phiên bản từ hiện tại lùi về `vX.Y.Z` để nắm rõ **File bị ảnh hưởng**, **Điểm khôi phục** (`git tag` hoặc `Backups/...zip`), và các **Lưu ý Rollback / Cấu hình** (`.env`, schema, thư viện).
2. **Tạo backup an toàn cho trạng thái hiện tại trước khi hoàn tác:** Nén trạng thái hiện tại vào `Backups/<TenDuAn>_pre-rollback_YYYY-MM-DD_HHMM.zip` (để không bao giờ bị mất công sức nếu muốn quay lại sau).
3. **Khôi phục mã nguồn:**
   - Nếu có Git tag: khôi phục từ tag `vX.Y.Z` (ưu tiên tạo nhánh mới hoặc `git revert` / `git checkout vX.Y.Z -- .` để giữ nguyên lịch sử an toàn, không xóa lịch sử bằng `reset --hard` khi chưa được xác nhận).
   - Nếu khôi phục từ file `Backups/<TenDuAn>_vX.Y.Z_*.zip`: giải nén vào thư mục dự án (giữ nguyên thư mục `Backups/` và `.env` của người dùng, không ghi đè mất cấu hình cá nhân).
4. **Kiểm tra cấu hình & xác minh:** Áp dụng lại các lưu ý trong mục *Lưu ý Rollback / Cấu hình* (nếu có), cập nhật file `VERSION`, ghi thêm 1 mục vào `CHANGELOG.md` (ví dụ `Rollback từ vA.B.C về vX.Y.Z`) và chạy kiểm thử nhanh xác nhận sản phẩm hoạt động ổn định.

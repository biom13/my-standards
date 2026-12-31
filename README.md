# My Work Standards — Antigravity Plugin

Bộ quy tắc làm việc cá nhân dùng cho Antigravity trên Windows:
- **Quy tắc cốt lõi (`rules/AGENTS.md`):** luôn bật trong mọi cuộc hội thoại.
- **Tài liệu chuẩn (`skills/tao-document`):** tự động xuất 2 bộ tài liệu (Kỹ thuật & Logic, Yêu cầu tinh gọn) ở cả `.md` và `.docx`.
- **Versioning (`skills/versioning`):** chuẩn `vMAJOR.MINOR.PATCH` + `VERSION` + `CHANGELOG.md`.
- **Quản trị Workspace & `INDEX.md` (`skills/sync-index`):** tự động cập nhật mục lục `INDEX.md` khi tạo mới, nâng version hoặc archive dự án; quét kiểm tra toàn bộ workspace theo yêu cầu.
- **Hệ thống Style thống nhất (Modern Slate & Indigo):**
  - **Style 1 — Word (`skills/style-word`):** chuẩn trình bày `.docx` + `docx_helper.py`.
  - **Style 2 — Excel (`skills/style-excel`):** chuẩn trình bày `.xlsx` + `xlsx_helper.py`.
  - **Style 3 — Web (`skills/style-web`):** design tokens `tokens.css` (Light/Dark mode) & quy tắc UI.

---

## Cài đặt / Cập nhật trên máy Windows khác

### Cách nhanh nhất (KHÔNG cần Git — chỉ bấm đúp)
Lưu file **`install.bat`** (tải từ repo này) sang máy mới (qua USB / Drive / Zalo) rồi **bấm đúp chuột** để tự động tải bản mới nhất, cài plugin và cài thư viện Python (`python-docx`, `openpyxl`). Khi nào có bản mới, bấm đúp lại `install.bat` là tự cập nhật.

### Cách dùng Git (1 lệnh duy nhất)
Chạy trong PowerShell để vừa tải plugin vừa cài sẵn `python-docx` và `openpyxl`:

```powershell
git clone https://github.com/biom13/my-standards.git "$env:USERPROFILE\.gemini\config\plugins\my-standards"; & "$env:USERPROFILE\.gemini\config\plugins\my-standards\setup.ps1"
```

Antigravity sẽ tự động nhận diện và kích hoạt plugin ngay.

---

## Cập nhật đồng bộ giữa các máy

- **Đẩy thay đổi lên GitHub (máy A):**
  ```powershell
  cd "$env:USERPROFILE\.gemini\config\plugins\my-standards"
  git add -A; git commit -m "Update standards"; git push
  ```
- **Lấy bản mới nhất (máy B):**
  ```powershell
  cd "$env:USERPROFILE\.gemini\config\plugins\my-standards"
  git pull
  ```

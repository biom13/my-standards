# My Work Standards — Antigravity Plugin

Bộ quy tắc làm việc cá nhân dùng cho Antigravity, bao gồm:
- **Quy tắc cốt lõi (`rules/AGENTS.md`):** luôn bật trong mọi cuộc hội thoại.
- **Tài liệu chuẩn (`skills/tao-document`):** tự động xuất 2 bộ tài liệu (Kỹ thuật & Logic, Yêu cầu tinh gọn) ở cả `.md` và `.docx`.
- **Versioning (`skills/versioning`):** chuẩn `vMAJOR.MINOR.PATCH` + `VERSION` + `CHANGELOG.md`.
- **Hệ thống Style thống nhất (Modern Slate & Indigo):**
  - **Style 1 — Word (`skills/style-word`):** chuẩn trình bày `.docx` + module `docx_helper.py`.
  - **Style 2 — Excel (`skills/style-excel`):** chuẩn trình bày `.xlsx` + module `xlsx_helper.py`.
  - **Style 3 — Web (`skills/style-web`):** design tokens `tokens.css` (Light/Dark mode) & quy tắc UI.

---

## Đồng bộ sang máy khác qua GitHub

### Lần đầu đẩy lên GitHub (trên máy hiện tại)
1. Tạo 1 repository **Private** mới trên GitHub (ví dụ `my-agy-standards`, không tick tạo sẵn README).
2. Chạy lệnh trong PowerShell:
   ```powershell
   cd "$env:USERPROFILE\.gemini\config\plugins\my-standards"
   git remote add origin https://github.com/<username>/my-agy-standards.git
   git branch -M main
   git push -u origin main
   ```

### Cài đặt trên máy mới
Chỉ cần chạy 1 lệnh duy nhất:
```powershell
git clone https://github.com/<username>/my-agy-standards.git "$env:USERPROFILE\.gemini\config\plugins\my-standards"
```
Antigravity sẽ tự động nhận diện plugin ngay mà không cần cài đặt thêm.

### Cập nhật đồng bộ giữa các máy
- Sau khi chỉnh sửa quy tắc/style ở máy A:
  ```powershell
  cd "$env:USERPROFILE\.gemini\config\plugins\my-standards"
  git add -A; git commit -m "Update standards"; git push
  ```
- Trên máy B lấy bản mới nhất:
  ```powershell
  cd "$env:USERPROFILE\.gemini\config\plugins\my-standards"
  git pull
  ```

---
name: versioning
description: >-
  Quy trình quản lý phiên bản sản phẩm theo chuẩn Semantic Versioning
  (vMAJOR.MINOR.PATCH), duy trì file VERSION và CHANGELOG.md. Kích hoạt khi khởi
  tạo dự án mới, hoàn tất tính năng/bản sửa lỗi, hoặc khi người dùng yêu cầu
  nâng version / đóng gói bản phát hành.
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
2. Luôn duy trì 1 file `VERSION` ở thư mục gốc dự án chứa đúng 1 dòng (ví dụ `v1.0.0`) để mọi script và tài liệu dễ đọc thống nhất.
3. Luôn duy trì file `CHANGELOG.md` ở thư mục gốc dự án.

## 3. Mẫu chuẩn `CHANGELOG.md`

```markdown
# Changelog

Tất cả các thay đổi đáng chú ý của dự án được ghi nhận tại đây theo chuẩn `vMAJOR.MINOR.PATCH`.

## [v1.1.0] - YYYY-MM-DD
### Thêm mới (Added)
- Mô tả tính năng mới.

### Thay đổi (Changed)
- Mô tả điều chỉnh logic/giao diện.

### Sửa lỗi (Fixed)
- Mô tả lỗi đã khắc phục.

## [v1.0.0] - YYYY-MM-DD
### Thêm mới (Added)
- Phát hành phiên bản đầu tiên.
```

## 4. Quy trình khi nâng Version (Bump)
1. Xác định mức tăng (`MAJOR` / `MINOR` / `PATCH`) dựa trên thay đổi thực tế (hỏi nhanh người dùng nếu ranh giới giữa `MINOR` và `MAJOR` chưa rõ).
2. Cập nhật file `VERSION` (và `package.json` / `pyproject.toml` nếu có).
3. Thêm mục mới lên đầu `CHANGELOG.md` kèm ngày hiện tại `YYYY-MM-DD`.
4. Nếu dự án có bộ tài liệu (`01_Tai_lieu_Ky_thuat...`, `02_Yeu_cau_Tinh_gon...`), nhắc người dùng hoặc tự động đồng bộ số Version vào tài liệu.
5. Nếu dự án dùng Git và người dùng yêu cầu phát hành: gợi ý `git tag vX.Y.Z`.

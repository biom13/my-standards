# Quy Tắc Làm Việc Chuẩn (My Work Standards)

Mọi dự án, tính năng và đầu ra thực hiện cho người dùng phải tuân thủ bộ quy tắc dưới đây một cách nhất quán.

---

## 1. Quản lý Version sản phẩm (`vMAJOR.MINOR.PATCH`)
- Mọi sản phẩm/dự án đều sử dụng chuẩn **Semantic Versioning**: `vMAJOR.MINOR.PATCH` (ví dụ `v1.0.0`).
  - `MAJOR`: thay đổi cấu trúc/logic lớn hoặc không tương thích ngược.
  - `MINOR`: thêm tính năng mới, mở rộng chức năng nhưng tương thích ngược.
  - `PATCH`: sửa lỗi, tinh chỉnh nhỏ, tối ưu giao diện/tài liệu.
- Lưu phiên bản hiện tại trong file `VERSION` ở thư mục gốc dự án (nếu dự án chưa có `package.json`/`pyproject.toml`) và ghi lịch sử thay đổi trong `CHANGELOG.md`.
- Mọi tài liệu xuất ra (`.md`, `.docx`) và báo cáo phải hiển thị rõ **Version hiện tại** và **Ngày cập nhật**.
- Khi cần khởi tạo hoặc nâng cấp phiên bản, đọc và thực hiện theo skill `versioning`.

---

## 2. Tài liệu bắt buộc (Song song `.md` và `.docx`)
- Mỗi dự án hoặc phần việc chính phải có đầy đủ **2 bộ tài liệu chuẩn**, mỗi bộ lưu ở cả **2 định dạng `.md` và `.docx`** (tổng 4 file), đặt trong thư mục con **`Documents/`** của thư mục làm việc hiện tại:
  1. **Tài liệu Kỹ thuật & Logic:** `Documents/01_Tai_lieu_Ky_thuat_va_Logic_<TenDuAn>.md` & `.docx`
  2. **Tài liệu Yêu cầu tinh gọn:** `Documents/02_Yeu_cau_Tinh_gon_<TenDuAn>.md` & `.docx`
- Khi người dùng yêu cầu ***"document dùm tôi"***, ***"tạo document"***, ***"cập nhật tài liệu"*** (hoặc tương tự), hãy kích hoạt skill `tao-document`, tự động tạo thư mục `Documents/` nếu chưa có và áp dụng đúng **Style 1 (Word)** từ skill `style-word`.

---

## 3. Bộ Quy Tắc Style (Hiện đại — Rõ ràng — Sạch sẽ)
Áp dụng đúng bộ style tương ứng với loại sản phẩm đầu ra; **luôn đọc skill tương ứng trước khi sinh file/giao diện**:

| Loại đầu ra | Style áp dụng | Skill cần đọc |
| :--- | :--- | :--- |
| Tài liệu Word (`.docx`) | **Style 1 — Word** | `style-word` |
| Bảng tính / Báo cáo Excel (`.xlsx`) | **Style 2 — Excel** | `style-excel` |
| Giao diện Web / Dashboard / HTML-CSS | **Style 3 — Web** | `style-web` |

- Không tự ý pha trộn font chữ lỗi thời (như Times New Roman mặc định, Comic Sans) hay màu sắc chói gắt khi chưa được người dùng yêu cầu khác.
- Ưu tiên khoảng trắng hợp lý, phân cấp tiêu đề rõ ràng, bảng biểu dễ đọc và hỗ trợ hiển thị tiếng Việt có dấu chuẩn xác.

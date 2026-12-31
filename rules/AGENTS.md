# Quy Tắc Làm Việc Chuẩn (My Work Standards)

Mọi dự án, tính năng và đầu ra thực hiện cho người dùng phải tuân thủ bộ quy tắc dưới đây một cách nhất quán.

---

## 1. Quản lý Version sản phẩm (`vMAJOR.MINOR.PATCH`)
- Mọi sản phẩm/dự án đều sử dụng chuẩn **Semantic Versioning**: `vMAJOR.MINOR.PATCH` (ví dụ `v1.0.0`).
  - `MAJOR`: thay đổi cấu trúc/logic lớn hoặc không tương thích ngược.
  - `MINOR`: thêm tính năng mới, mở rộng chức năng nhưng tương thích ngược.
  - `PATCH`: sửa lỗi, tinh chỉnh nhỏ, tối ưu giao diện/tài liệu.
- Lưu phiên bản hiện tại trong file `VERSION` ở thư mục gốc dự án (nếu dự án chưa có `package.json`/`pyproject.toml`) và ghi lịch sử thay đổi đầy đủ trong `CHANGELOG.md` (bắt buộc có **Điểm khôi phục / Backup**, **File bị ảnh hưởng**, và **Lưu ý Rollback / Cấu hình** để có thể rollback bất cứ lúc nào).
- **Backup version cũ khi có thay đổi lớn:** Trước khi thực hiện thay đổi lớn (nâng `MAJOR`, đổi cấu trúc thư mục, viết lại logic lõi hoặc đổi định dạng dữ liệu đầu vào/đầu ra), **bắt buộc tạo bản backup cho version cũ** lưu vào thư mục con `Backups/` của dự án (dạng nén `Backups/<TenDuAn>_vX.Y.Z_YYYY-MM-DD.zip`, loại trừ thư mục nặng/tạm như `.git`, `node_modules`, `.venv`, `__pycache__`, `Backups`).
- **Rollback an toàn:** Khi người dùng yêu cầu *"rollback về vX.Y.Z"*, luôn backup trạng thái hiện tại trước rồi mới khôi phục theo quy trình trong skill `versioning`.
- Mọi tài liệu xuất ra (`.md`, `.docx`) và báo cáo phải hiển thị rõ **Version hiện tại** và **Ngày cập nhật**.
- Khi cần khởi tạo hoặc nâng cấp phiên bản, đọc và thực hiện theo skill `versioning`.

---

## 2. Tài liệu bắt buộc (Song song `.md` và `.docx`)
- Mỗi dự án hoặc phần việc chính phải có đầy đủ **2 bộ tài liệu chuẩn**, mỗi bộ lưu ở cả **2 định dạng `.md` và `.docx`** (tổng 4 file), đặt trong thư mục con **`Documents/`** của thư mục làm việc hiện tại:
  1. **Tài liệu Kỹ thuật & Logic:** `Documents/01_Tai_lieu_Ky_thuat_va_Logic_<TenDuAn>.md` & `.docx`
  2. **Tài liệu Yêu cầu tinh gọn:** `Documents/02_Yeu_cau_Tinh_gon_<TenDuAn>.md` & `.docx`
- **File `requirements.txt` (khi dự án cần thư viện ngoài):** Nếu phần việc/dự án có sử dụng thư viện Python cần cài đặt, **tự động tạo và lưu luôn `requirements.txt` vào thư mục `Documents/`** (`Documents/requirements.txt`) để quản lý tập trung cùng tài liệu, và ghi rõ lệnh cài `pip install -r Documents/requirements.txt` trong Tài liệu Kỹ thuật.
- **Quy tắc riêng cho file `.bat` độc lập (không cần thư viện ngoài, chỉ có file `.bat` + tài liệu):**
  - Mỗi file `<TenScript>_vX.Y.Z.bat` phải có thư mục con trùng tên (kèm version) trong `Documents/`: `Documents/<TenScript>_vX.Y.Z/` chứa gọn toàn bộ hồ sơ của script gồm **`VERSION`**, **`CHANGELOG.md`** và đủ **4 file tài liệu** (`.md` & `.docx`) — không để `VERSION` hay `CHANGELOG.md` rời ở thư mục gốc.
  - Khi nâng version file `.bat`, **tự động đổi tên đồng bộ thư mục** `Documents/<TenScript>_vX.Y.Z/` tương ứng (và cập nhật version bên trong tài liệu).
  - **Không dùng đường dẫn cứng** tới thư mục cha (dùng đường dẫn tương đối / `%~dp0` / thư mục làm việc hiện tại) để chép sang máy khác dùng ngay không cần khai báo lại.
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

---

## 4. Kiểm tra Model AI & API trước khi tích hợp
- Khi xây dựng sản phẩm/script/ứng dụng có sử dụng API AI (Gemini API, OpenAI, Claude...), **KHÔNG tự ý gắn cứng (hardcode) tên model cũ theo trí nhớ** (ví dụ `gemini-2.5-flash`, `gemini-1.5-*`...) có nguy cơ đã ngừng hỗ trợ (deprecated/sunset) gây lỗi khi chạy.
- **Bắt buộc kiểm tra trước** model nào hiện còn đang được hỗ trợ chính thức (tra cứu tài liệu mới nhất của nhà cung cấp qua web hoặc gọi API liệt kê model nếu đã có API key) rồi chọn model **còn active, ổn định và hợp lý nhất** về chi phí/tốc độ cho nhu cầu dự án.
- Tách tên model ra biến cấu hình / `.env` (ví dụ `GEMINI_MODEL=...`) thay vì ghi cứng rải rác trong mã nguồn để dễ nâng cấp khi nhà cung cấp ra model mới.

---

## 5. Quản trị Workspace & Tự động cập nhật `INDEX.md`
- Khi làm việc trong một Workspace có phân ngăn (ví dụ `00_Standards`, `01_...`, `02_...`, `03_...`, `99_Archive`) và có file **`INDEX.md`** ở thư mục gốc Workspace (kể cả khi đang mở riêng một dự án con bên trong):
  - **Tạo dự án / phần việc mới:** Đặt đúng ngăn phù hợp, không để dự án nằm lẻ ở thư mục gốc, và **tự động thêm 1 dòng vào đúng bảng trong `INDEX.md`**.
  - **Nâng Version / Đổi tên / Archive:** **Tự động cập nhật cột `Version`**, hoặc chuyển mục tương ứng sang bảng `99_Archive` trong `INDEX.md`, đồng thời cập nhật dòng `Cập nhật lần cuối: YYYY-MM-DD`.
- Khi người dùng yêu cầu ***"cập nhật INDEX"***, ***"đồng bộ INDEX"*** hoặc ***"kiểm tra workspace"***, kích hoạt skill `sync-index` để quét toàn bộ thư mục con, đọc `VERSION` thực tế, phát hiện thư mục đặt sai vị trí và đồng bộ lại `INDEX.md` khớp 100%.

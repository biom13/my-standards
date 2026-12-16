---
name: tao-document
description: >-
  Tạo hoặc cập nhật 2 bộ tài liệu chuẩn (Kỹ thuật & Logic và Yêu cầu tinh gọn)
  ở cả 2 định dạng .md và .docx (tổng 4 file), lưu vào thư mục con Documents/
  của thư mục làm việc, gắn kèm Version sản phẩm và áp dụng đúng Style 1 (Word).
  Kích hoạt khi người dùng nói "document dùm tôi", "tạo document", "cập nhật tài liệu".
---

# Tạo Document Chuẩn (Markdown + Word)

Khi người dùng yêu cầu **"document dùm tôi"**, **"tạo document"**, hoặc **"cập nhật tài liệu"** trong bất kỳ cuộc hội thoại nào, thực hiện đúng quy trình sau mà không cần hỏi lại quy cách:

## 1. Xác định thư mục lưu, tên dự án & Version
- Tạo thư mục con **`Documents/`** ngay bên trong **thư mục làm việc chính** của cuộc hội thoại/dự án hiện tại (nếu chưa tồn tại) và lưu toàn bộ 4 file tài liệu vào trong `Documents/`.
- Đặt `<TenDuAn>` ngắn gọn, không dấu (ví dụ: `FLT`, `BaoCao`, `ToolX`).
- Xác định **Version hiện tại** theo chuẩn `vMAJOR.MINOR.PATCH` (đọc từ `VERSION`, `package.json`, `pyproject.toml`, hoặc `CHANGELOG.md`; nếu dự án mới chưa có thì mặc định `v1.0.0` và tạo file `VERSION`).

## 2. Tạo đủ 2 bộ tài liệu ở cả `.md` và `.docx` (tổng 4 file)

Mỗi tài liệu bắt buộc có khối metadata đầu trang:
- **Dự án:** `<Tên dự án>`
- **Phiên bản:** `vX.Y.Z`
- **Ngày cập nhật:** `YYYY-MM-DD`

### Bộ 1: Tài liệu Kỹ thuật & Logic
- Tên file (lưu trong `Documents/`):
  - `Documents/01_Tai_lieu_Ky_thuat_va_Logic_<TenDuAn>.md`
  - `Documents/01_Tai_lieu_Ky_thuat_va_Logic_<TenDuAn>.docx`
- Cấu trúc chuẩn gồm:
  1. **Tổng quan & Kiến trúc thư mục** (bảng liệt kê file/thư mục, vai trò, yêu cầu môi trường/thư viện).
  2. **Quy tắc dữ liệu đầu vào & Chuẩn hóa** (nguồn dữ liệu, cấu trúc cột/trường, lọc dữ liệu rác/ngoại lệ).
  3. **Logic xử lý & Quy tắc nghiệp vụ** (toàn bộ quy tắc đã chốt đến phiên bản hiện tại, luồng xử lý, kèm ví dụ thực tế).
  4. **Định dạng đầu ra & Giao diện** (cấu trúc file/API/UI đầu ra).
  5. **Vận hành, Kiểm thử & Xử lý lỗi thường gặp**.
  6. **Lịch sử phiên bản** (tóm tắt ngắn các mốc version của tài liệu).

### Bộ 2: Tài liệu Yêu cầu Tinh gọn
- Tên file (lưu trong `Documents/`):
  - `Documents/02_Yeu_cau_Tinh_gon_<TenDuAn>.md`
  - `Documents/02_Yeu_cau_Tinh_gon_<TenDuAn>.docx`
- Nội dung tinh gọn toàn bộ các yêu cầu của người dùng qua các lần trao đổi thành **1 bảng tổng hợp rõ ràng** gồm các cột:
  `STT` | `Hạng mục` | `Yêu cầu đã chốt` | `Phiên bản` | `Trạng thái`
- Kèm mục ngắn **Phạm vi ngoài luồng / Ghi chú mở** (nếu có).

## 3. Xuất file `.docx` theo Style 1 (Word)
- Đọc skill `style-word` và dùng module `docx_helper.py` đi kèm (tại cùng thư mục skill `style-word`) để xuất file `.docx` đồng bộ 100% nội dung với `.md`, đúng bộ font `Segoe UI`, bảng màu Modern Slate & Indigo, bảng có header Navy + zebra row, có header/footer kèm số Version & số trang.
- Nếu môi trường thiếu `python-docx`, cài bằng `pip install python-docx` (hoặc báo rõ cho người dùng nếu không có quyền cài).

## 4. Kiểm tra & Phản hồi
- Xác nhận cả 4 file (`.md` và `.docx`) đã được tạo thành công.
- Trả lời ngắn gọn kèm link `file://` tới cả 4 file và nêu rõ Version hiện tại.

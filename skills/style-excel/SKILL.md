---
name: style-excel
description: >-
  Style 2 — Bộ quy chuẩn thiết kế file Excel (.xlsx) hiện đại, rõ ràng và sạch
  sẽ (Modern Slate & Indigo). Đọc skill này trước khi tạo hoặc định dạng bất kỳ
  bảng tính / báo cáo .xlsx nào.
---

# Style 2 — Quy Chuẩn Bảng Tính Excel (`.xlsx`)

Phong cách: **Hiện đại — Rõ ràng — Sạch sẽ (Modern Slate & Indigo)**.

## 1. Bảng màu chuẩn
| Vai trò | Mã HEX | Ứng dụng |
| :--- | :--- | :--- |
| **Header Fill** | `#1E3A8A` | Nền dòng tiêu đề bảng (chữ `#FFFFFF` in đậm) |
| **Sub-header / Summary Fill** | `#EFF6FF` | Dòng tổng cộng (Total/Summary) hoặc tiêu đề nhóm |
| **Zebra Row** | `#F8FAFC` | Nền dòng dữ liệu xen kẽ (dòng chẵn) |
| **Border Subtle** | `#CBD5E1` | Viền ngang mảnh giữa các dòng (không dùng khung đen dày) |
| **Text Primary** | `#0F172A` | Dữ liệu chính |
| **Text Muted** | `#475569` | Ghi chú, dòng phụ, metadata |
| **Status: Success** | Nền `#DCFCE7` / Chữ `#15803D` | Đạt / Hoàn thành / Tăng trưởng dương |
| **Status: Warning** | Nền `#FEF3C7` / Chữ `#B45309` | Cảnh báo / Đang xử lý / Chờ duyệt |
| **Status: Danger** | Nền `#FEE2E2` / Chữ `#B91C1C` | Lỗi / Quá hạn / Giảm mạnh |
| **Status: Info** | Nền `#DBEAFE` / Chữ `#1D4ED8` | Thông tin / Ghi chú |

## 2. Typography & Bố cục Sheet
- **Font mặc định:** `Segoe UI` (fallback `Calibri`).
- **Khối tiêu đề đầu sheet (tùy chọn cho sheet báo cáo):**
  - Dòng 1: Tên báo cáo — `15pt Bold` `#1E3A8A`, chiều cao `28pt`.
  - Dòng 2: `Phiên bản: vX.Y.Z  •  Cập nhật: YYYY-MM-DD` — `9.5pt Regular` `#475569`, chiều cao `18pt`.
  - Dòng 3: Trống (tạo khoảng thở).
  - Dòng 4: Bắt đầu tiêu đề bảng (Header Row).
- **Header bảng:** `10pt Bold` chữ trắng `#FFFFFF` trên nền `#1E3A8A`, chiều cao `28pt`, căn giữa dọc (`vertical="center"`), bật `wrap_text=True`.
- **Dòng dữ liệu:** `10pt Regular` `#0F172A`, chiều cao tối thiểu `22pt`, căn giữa dọc, bật `wrap_text=True` cho cột văn bản dài.
- **Dòng tổng cộng (Total Row):** `10pt Bold` `#1E3A8A`, nền `#EFF6FF`, viền trên mỏng `#1E3A8A`, viền dưới kép (`double`) `#1E3A8A`.

## 3. Quy tắc căn lề & Định dạng số
- **Văn bản (Text):** Căn trái.
- **Số nguyên / Tiền tệ / Phần trăm:** Căn phải; dùng định dạng rõ ràng:
  - Số nguyên: `#,##0`
  - Số thập phân: `#,##0.00`
  - Phần trăm: `0.0%`
  - Ngày tháng: `yyyy-mm-dd` (hoặc `dd/mm/yyyy` nếu báo cáo thuần Việt)
- **Mã định danh / Trạng thái / STT:** Căn giữa.

## 4. Trải nghiệm người dùng trên Excel
- **Freeze Panes:** Luôn cố định dòng tiêu đề bảng (ví dụ `ws.freeze_panes = "A5"` nếu header ở dòng 4, hoặc `"A2"` nếu không có banner).
- **AutoFilter:** Bật filter tự động trên toàn bộ dải bảng dữ liệu.
- **Auto-fit độ rộng cột:** Tính tự động theo độ dài nội dung + đệm (`+4` ký tự), giới hạn tối thiểu `10` và tối đa `48` để không bị cột quá dài.
- **Chế độ in (Page Setup):** Khổ A4, xoay ngang (`landscape`) nếu có trên 6 cột, bật `fitToWidth = 1`, `fitToHeight = 0`.

## 5. Sử dụng Module Python có sẵn
Khi sinh file `.xlsx` bằng `openpyxl`, import trực tiếp `xlsx_helper.py` nằm cùng thư mục với file `SKILL.md` này:
- `add_report_banner(ws, title, version, updated_date, col_count)`
- `write_styled_table(ws, headers, rows, start_row=4, col_formats=None, col_aligns=None, add_autofilter=True, freeze_header=True)`
- `style_total_row(ws, row_idx, col_count)`
- `apply_status_badge(cell, status_type)` (`"success"`, `"warning"`, `"danger"`, `"info"`)
- `autofit_columns(ws, min_width=10, max_width=48)`
- `configure_print_setup(ws, landscape=True)`

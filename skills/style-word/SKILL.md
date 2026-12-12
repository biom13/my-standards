---
name: style-word
description: >-
  Style 1 — Bộ quy chuẩn thiết kế tài liệu Word (.docx) hiện đại, rõ ràng và
  sạch sẽ (Modern Slate & Indigo). Đọc skill này trước khi tạo hoặc định dạng
  bất kỳ file .docx nào.
---

# Style 1 — Quy Chuẩn Tài Liệu Word (`.docx`)

Phong cách: **Hiện đại — Rõ ràng — Sạch sẽ (Modern Slate & Indigo)**.

## 1. Bảng màu chuẩn
| Vai trò | Mã HEX | Ứng dụng |
| :--- | :--- | :--- |
| **Primary (Navy)** | `#1E3A8A` | Tiêu đề chính (Title, H1), nền dòng tiêu đề bảng |
| **Accent (Royal Blue)** | `#2563EB` | Tiêu đề H2, viền trái khối Callout, liên kết |
| **Text Primary** | `#0F172A` | Nội dung văn bản chính (êm mắt hơn đen tuyệt đối) |
| **Text Secondary** | `#475569` | Metadata, chú thích, Header/Footer, nhãn phụ |
| **Surface Tint** | `#EFF6FF` | Nền khối Callout / Ghi chú quan trọng |
| **Zebra Row** | `#F8FAFC` | Nền dòng chẵn của bảng & nền khối Code |
| **Border Subtle** | `#CBD5E1` | Đường kẻ mảnh của bảng, đường kẻ chân H1 |
| **Success / Warn / Error** | `#15803D` / `#B45309` / `#B91C1C` | Nhãn trạng thái trong bảng |

## 2. Typography & Phân cấp
- **Font chính:** `Segoe UI` (hiển thị tiếng Việt có dấu sắc nét, hiện đại; fallback `Calibri`).
- **Font Code / Tham số:** `Consolas` `9.5pt`.

| Thành phần | Cỡ chữ | Kiểu | Màu | Khoảng cách đoạn (Before / After) |
| :--- | :--- | :--- | :--- | :--- |
| **Document Title** | `20pt` | Bold | `#1E3A8A` | `0pt` / `4pt` |
| **Subtitle / Metadata** | `9.5pt` | Regular | `#475569` | `0pt` / `12pt` |
| **Heading 1 (H1)** | `14pt` | Bold | `#1E3A8A` | `16pt` / `6pt` (+ gạch chân `#CBD5E1`) |
| **Heading 2 (H2)** | `11.5pt` | Bold | `#2563EB` | `12pt` / `4pt` |
| **Heading 3 (H3)** | `10.5pt` | Bold | `#0F172A` | `8pt` / `3pt` |
| **Body Text** | `10.5pt` | Regular | `#0F172A` | `0pt` / `5pt`, giãn dòng `1.15` |
| **Table Header** | `9.5pt` | Bold | `#FFFFFF` trên `#1E3A8A` | Căn trái/giữa, padding trên dưới `6pt` |
| **Table Cell** | `9.5pt` | Regular | `#0F172A` | Dòng xen kẽ `#FFFFFF` / `#F8FAFC` |

## 3. Bố cục trang & Thành phần
- **Khổ giấy:** A4 (`21.0 x 29.7 cm`), lề trên/dưới/trái/phải: **`2.0 cm`** đều nhau.
- **Header:** Tên tài liệu căn trái + `Version vX.Y.Z` căn phải, chữ `8.5pt` màu `#475569`, có đường kẻ mảnh bên dưới.
- **Footer:** Ngày cập nhật căn trái + `Trang X` căn phải, chữ `8.5pt` màu `#475569`.
- **Bảng (Table):**
  - Không dùng viền đen dày mặc định; dùng viền ngang mảnh `#CBD5E1` (0.5pt) và bỏ viền dọc ngoài để bảng thoáng, hiện đại.
  - Bật `tblHeader` để lặp lại dòng tiêu đề khi bảng ngắt sang trang mới.
  - Bật `cantSplit` trên từng dòng để không bị cắt đôi chữ giữa 2 trang.
- **Callout Box:** Bảng 1 ô nền `#EFF6FF`, viền trái dày `3pt` màu `#2563EB`, bỏ 3 viền còn lại, padding rộng rãi.

## 4. Sử dụng Module Python có sẵn
Khi sinh file `.docx`, import trực tiếp `docx_helper.py` nằm cùng thư mục với file `SKILL.md` này:
- `create_styled_doc(title, subtitle, version, updated_date)`
- `add_h1(doc, text)`, `add_h2(doc, text)`, `add_h3(doc, text)`
- `add_body(doc, text)`, `add_bullet(doc, text, bold_prefix=None)`
- `add_callout(doc, title, text)`
- `add_code_block(doc, code_text)`
- `add_styled_table(doc, headers, rows, col_widths_cm=None)`

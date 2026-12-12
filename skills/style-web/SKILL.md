---
name: style-web
description: >-
  Style 3 — Bộ quy chuẩn thiết kế giao diện Web / Dashboard / HTML-CSS hiện đại,
  rõ ràng và sạch sẽ (Modern Slate & Indigo). Đọc skill này trước khi xây dựng
  bất kỳ giao diện Web nào.
---

# Style 3 — Quy Chuẩn Giao Diện Web (UI / HTML-CSS)

Phong cách: **Hiện đại — Rõ ràng — Sạch sẽ (Modern Slate & Indigo)**, lấy cảm hứng từ các sản phẩm SaaS tối giản (Linear / Stripe / Vercel): nhiều khoảng trắng, phân cấp chữ rõ, tương phản chuẩn WCAG AA, không rối mắt.

## 1. Hệ thống màu sắc (Light & Dark Mode)

| Token CSS | Light Mode | Dark Mode | Ứng dụng |
| :--- | :--- | :--- | :--- |
| `--color-bg` | `#F8FAFC` | `#0B1120` | Nền tổng thể trang |
| `--color-surface` | `#FFFFFF` | `#111827` | Nền Card, Panel, Modal, Sidebar |
| `--color-surface-subtle` | `#F1F5F9` | `#1E293B` | Nền bảng xen kẽ, ô input phụ, hover |
| `--color-border` | `#E2E8F0` | `#1F2937` | Viền card, đường chia mảnh `1px` |
| `--color-text` | `#0F172A` | `#F8FAFC` | Chữ nội dung chính |
| `--color-text-muted` | `#475569` | `#94A3B8` | Nhãn phụ, mô tả, metadata |
| `--color-primary` | `#1E3A8A` | `#3B82F6` | Màu thương hiệu, tiêu đề nhấn |
| `--color-accent` | `#2563EB` | `#60A5FA` | Nút bấm chính (CTA), link, tab đang chọn |
| `--color-accent-hover` | `#1D4ED8` | `#3B82F6` | Trạng thái hover của nút chính |
| `--color-accent-soft` | `#EFF6FF` | `#1E3A8A33` | Nền badge / mục đang active |
| `--color-success` | `#15803D` | `#4ADE80` | Trạng thái thành công |
| `--color-warning` | `#B45309` | `#FBBF24` | Cảnh báo |
| `--color-danger` | `#B91C1C` | `#F87171` | Lỗi / hành động xóa |

## 2. Typography
- **Font giao diện:** `'Inter', system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif` (nhúng Google Fonts `Inter` weights `400, 500, 600, 700` với subset `vietnamese` khi làm web online).
- **Font Code / Số liệu kỹ thuật:** `'JetBrains Mono', 'Consolas', monospace`.
- **Dùng `font-variant-numeric: tabular-nums;`** cho mọi bảng số liệu, KPI, giá tiền để các chữ số thẳng hàng dọc.
- **Thang cỡ chữ:**
  - Page Title (`h1`): `1.75rem` (`28px`), `font-weight: 700`, `letter-spacing: -0.02em`
  - Section Title (`h2`): `1.25rem` (`20px`), `font-weight: 600`
  - Card Title (`h3`): `1rem` (`16px`), `font-weight: 600`
  - Body: `0.9375rem` (`15px`), `line-height: 1.6`
  - Caption / Label: `0.8125rem` (`13px`), `color: var(--color-text-muted)`

## 3. Bố cục, Khoảng cách & Bo góc
- **Hệ lưới khoảng cách:** Bội số của `4px` (`4, 8, 12, 16, 24, 32, 48px`).
- **Độ rộng nội dung tối đa:** `1200px` căn giữa cho dashboard/app, `760px` cho trang đọc tài liệu.
- **Bo góc (Radius):** Input & Button `8px` (`--radius-md`), Card & Modal `12px` (`--radius-lg`), Badge `9999px`.
- **Đổ bóng (Shadow):** Rất nhẹ (`0 1px 2px rgba(15, 23, 42, 0.05)`), kết hợp viền `1px solid var(--color-border)` thay vì đổ bóng đậm.

## 4. Nguyên tắc UI sạch sẽ
- **Hiển thị Version:** Đặt badge phiên bản nhỏ gọn (ví dụ `v1.0.0`) ở góc Sidebar hoặc Footer của ứng dụng.
- **Bảng dữ liệu Web:** Header nền `--color-surface-subtle` chữ in hoa cỡ nhỏ `12px` `font-weight: 600` màu `--color-text-muted`, dòng dữ liệu chỉ có viền ngang mảnh dưới cùng, hover highlight nhẹ.
- **Trạng thái tương tác:** Mọi button/input đều có `:hover`, `:focus-visible` (ring xanh `#2563EB`), `:disabled`, và `transition: 150ms ease`.
- **Responsive:** Hoạt động gọn gàng trên cả desktop lẫn màn hình nhỏ (dùng Flexbox / CSS Grid, không fix cứng pixel tràn ngang).

## 5. Sử dụng file CSS Tokens có sẵn
Copy hoặc import trực tiếp `tokens.css` nằm cùng thư mục với file `SKILL.md` này vào dự án Web (hỗ trợ sẵn Light mode mặc định và Dark mode qua `[data-theme="dark"]`).

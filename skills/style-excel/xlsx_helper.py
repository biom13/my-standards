"""Style 2 (Excel / XLSX) helper — Modern Slate & Indigo theme (openpyxl)."""

from __future__ import annotations

from datetime import date
from typing import Iterable, Mapping, Sequence

from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter

# --- Color Tokens ---
HEX_PRIMARY = "1E3A8A"
HEX_ACCENT = "2563EB"
HEX_TEXT = "0F172A"
HEX_MUTED = "475569"
HEX_TINT = "EFF6FF"
HEX_ZEBRA = "F8FAFC"
HEX_BORDER = "CBD5E1"
HEX_WHITE = "FFFFFF"

STATUS_STYLES = {
    "success": ("DCFCE7", "15803D"),
    "warning": ("FEF3C7", "B45309"),
    "danger": ("FEE2E2", "B91C1C"),
    "info": ("DBEAFE", "1D4ED8"),
}

FONT_MAIN = "Segoe UI"

THIN_BORDER_SIDE = Side(style="thin", color=HEX_BORDER)
PRIMARY_THIN_SIDE = Side(style="thin", color=HEX_PRIMARY)
PRIMARY_DOUBLE_SIDE = Side(style="double", color=HEX_PRIMARY)


def add_report_banner(
    ws,
    title: str,
    version: str = "v1.0.0",
    updated_date: str | None = None,
    col_count: int = 6,
) -> int:
    """Thêm tiêu đề báo cáo gọn sạch ở đầu sheet. Trả về dòng nên đặt header bảng (4)."""
    today = updated_date or date.today().isoformat()
    end_col = get_column_letter(max(col_count, 2))

    ws.merge_cells(f"A1:{end_col}1")
    c1 = ws["A1"]
    c1.value = title
    c1.font = Font(name=FONT_MAIN, size=15, bold=True, color=HEX_PRIMARY)
    c1.alignment = Alignment(horizontal="left", vertical="center")
    ws.row_dimensions[1].height = 28

    ws.merge_cells(f"A2:{end_col}2")
    c2 = ws["A2"]
    c2.value = f"Phiên bản: {version}   •   Cập nhật: {today}"
    c2.font = Font(name=FONT_MAIN, size=9.5, color=HEX_MUTED)
    c2.alignment = Alignment(horizontal="left", vertical="center")
    ws.row_dimensions[2].height = 18

    ws.row_dimensions[3].height = 10
    return 4


def write_styled_table(
    ws,
    headers: Sequence[str],
    rows: Iterable[Sequence],
    start_row: int = 4,
    col_formats: Mapping[int, str] | None = None,
    col_aligns: Mapping[int, str] | None = None,
    add_autofilter: bool = True,
    freeze_header: bool = True,
) -> int:
    """Ghi bảng dữ liệu chuẩn Style 2. Trả về chỉ số dòng cuối cùng đã ghi."""
    col_formats = col_formats or {}
    col_aligns = col_aligns or {}
    rows_list = list(rows)
    col_count = len(headers)

    header_fill = PatternFill("solid", fgColor=HEX_PRIMARY)
    header_font = Font(name=FONT_MAIN, size=10, bold=True, color=HEX_WHITE)
    header_border = Border(bottom=PRIMARY_THIN_SIDE)

    ws.row_dimensions[start_row].height = 28
    for idx, h in enumerate(headers, start=1):
        cell = ws.cell(row=start_row, column=idx, value=h)
        cell.fill = header_fill
        cell.font = header_font
        cell.border = header_border
        cell.alignment = Alignment(
            horizontal=col_aligns.get(idx, "left"),
            vertical="center",
            wrap_text=True,
        )

    zebra_fill = PatternFill("solid", fgColor=HEX_ZEBRA)
    white_fill = PatternFill("solid", fgColor=HEX_WHITE)
    data_font = Font(name=FONT_MAIN, size=10, color=HEX_TEXT)
    data_border = Border(bottom=THIN_BORDER_SIDE)

    last_row = start_row
    for r_offset, row_vals in enumerate(rows_list, start=1):
        r_idx = start_row + r_offset
        last_row = r_idx
        ws.row_dimensions[r_idx].height = 22
        fill = zebra_fill if r_offset % 2 == 0 else white_fill

        for c_idx, val in enumerate(row_vals, start=1):
            cell = ws.cell(row=r_idx, column=c_idx, value=val)
            cell.fill = fill
            cell.font = data_font
            cell.border = data_border
            default_align = "right" if isinstance(val, (int, float)) and not isinstance(val, bool) else "left"
            cell.alignment = Alignment(
                horizontal=col_aligns.get(c_idx, default_align),
                vertical="center",
                wrap_text=True,
            )
            if c_idx in col_formats:
                cell.number_format = col_formats[c_idx]

    if add_autofilter and col_count > 0:
        end_col = get_column_letter(col_count)
        ws.auto_filter.ref = f"A{start_row}:{end_col}{max(last_row, start_row)}"

    if freeze_header:
        ws.freeze_panes = f"A{start_row + 1}"

    return last_row


def style_total_row(ws, row_idx: int, col_count: int) -> None:
    """Định dạng dòng tổng cộng nổi bật nhưng sạch sẽ."""
    fill = PatternFill("solid", fgColor=HEX_TINT)
    font = Font(name=FONT_MAIN, size=10, bold=True, color=HEX_PRIMARY)
    border = Border(top=PRIMARY_THIN_SIDE, bottom=PRIMARY_DOUBLE_SIDE)
    ws.row_dimensions[row_idx].height = 25
    for c_idx in range(1, col_count + 1):
        cell = ws.cell(row=row_idx, column=c_idx)
        cell.fill = fill
        cell.font = font
        cell.border = border


def apply_status_badge(cell, status_type: str) -> None:
    """Tô màu nhãn trạng thái (success | warning | danger | info)."""
    bg, fg = STATUS_STYLES.get(status_type.lower(), STATUS_STYLES["info"])
    cell.fill = PatternFill("solid", fgColor=bg)
    cell.font = Font(name=FONT_MAIN, size=9.5, bold=True, color=fg)
    cell.alignment = Alignment(horizontal="center", vertical="center")


def autofit_columns(ws, min_width: int = 10, max_width: int = 48, skip_rows: Sequence[int] = (1, 2)) -> None:
    """Tự động căn độ rộng cột vừa vặn, bỏ qua dòng banner merge."""
    col_max: dict[int, int] = {}
    for row in ws.iter_rows():
        for cell in row:
            if cell.row in skip_rows or cell.value is None:
                continue
            text = str(cell.value)
            longest_line = max((len(line) for line in text.splitlines()), default=0)
            col_max[cell.column] = max(col_max.get(cell.column, 0), longest_line)

    for col_idx, length in col_max.items():
        width = max(min_width, min(max_width, length + 4))
        ws.column_dimensions[get_column_letter(col_idx)].width = width


def configure_print_setup(ws, landscape: bool = True) -> None:
    """Cấu hình in A4 vừa khít chiều ngang."""
    ws.page_setup.paperSize = ws.PAPERSIZE_A4
    ws.page_setup.orientation = ws.ORIENTATION_LANDSCAPE if landscape else ws.ORIENTATION_PORTRAIT
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    ws.page_setup.fitToWidth = 1
    ws.page_setup.fitToHeight = 0

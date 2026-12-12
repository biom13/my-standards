"""Style 1 (Word / DOCX) helper — Modern Slate & Indigo theme."""

from __future__ import annotations

from datetime import date
from typing import Iterable, Sequence

from docx import Document
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Pt, RGBColor

# --- Color Tokens ---
HEX_PRIMARY = "1E3A8A"
HEX_ACCENT = "2563EB"
HEX_TEXT = "0F172A"
HEX_MUTED = "475569"
HEX_TINT = "EFF6FF"
HEX_ZEBRA = "F8FAFC"
HEX_BORDER = "CBD5E1"
HEX_WHITE = "FFFFFF"

RGB_PRIMARY = RGBColor(0x1E, 0x3A, 0x8A)
RGB_ACCENT = RGBColor(0x25, 0x63, 0xEB)
RGB_TEXT = RGBColor(0x0F, 0x17, 0x2A)
RGB_MUTED = RGBColor(0x47, 0x55, 0x69)
RGB_WHITE = RGBColor(0xFF, 0xFF, 0xFF)

FONT_MAIN = "Segoe UI"
FONT_MONO = "Consolas"


def _set_cell_shading(cell, hex_color: str) -> None:
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    cell._tc.get_or_add_tcPr().append(shading)


def _set_cell_margins(cell, top=90, bottom=90, left=130, right=130) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for side, val in (("top", top), ("bottom", bottom), ("left", left), ("right", right)):
        node = OxmlElement(f"w:{side}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def _set_cell_borders(cell, top=None, bottom=None, left=None, right=None) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = OxmlElement("w:tcBorders")
    for side, spec in (("top", top), ("bottom", bottom), ("left", left), ("right", right)):
        if spec is None:
            continue
        el = OxmlElement(f"w:{side}")
        el.set(qn("w:val"), spec.get("val", "single"))
        if "sz" in spec:
            el.set(qn("w:sz"), str(spec["sz"]))
        if "color" in spec:
            el.set(qn("w:color"), spec["color"])
        tcBorders.append(el)
    tcPr.append(tcBorders)


def _add_paragraph_bottom_border(paragraph, color: str = HEX_BORDER, sz: int = 6) -> None:
    pPr = paragraph._p.get_or_add_pPr()
    pBdr = parse_xml(
        f'<w:pBdr {nsdecls("w")}>'
        f'<w:bottom w:val="single" w:sz="{sz}" w:space="4" w:color="{color}"/>'
        f"</w:pBdr>"
    )
    pPr.append(pBdr)


def _add_page_number_field(run) -> None:
    fldChar1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls("w"))
    instrText = parse_xml(r'<w:instrText %s xml:space="preserve"> PAGE </w:instrText>' % nsdecls("w"))
    fldChar2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls("w"))
    fldChar3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls("w"))
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)


def create_styled_doc(
    title: str,
    subtitle: str = "",
    version: str = "v1.0.0",
    updated_date: str | None = None,
) -> Document:
    """Khởi tạo Document A4 theo Style 1 (Modern Slate & Indigo)."""
    doc = Document()
    today = updated_date or date.today().isoformat()

    # Page setup: A4, margins 2.0 cm
    for section in doc.sections:
        section.page_width = Cm(21.0)
        section.page_height = Cm(29.7)
        section.top_margin = Cm(2.0)
        section.bottom_margin = Cm(2.0)
        section.left_margin = Cm(2.0)
        section.right_margin = Cm(2.0)
        section.different_first_page_header_footer = False

        # Header
        hdr = section.header
        hp = hdr.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.LEFT
        r1 = hp.add_run(f"{title}   |   {version}")
        r1.font.name = FONT_MAIN
        r1.font.size = Pt(8.5)
        r1.font.color.rgb = RGB_MUTED
        _add_paragraph_bottom_border(hp, HEX_BORDER, sz=4)

        # Footer
        ftr = section.footer
        fp = ftr.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        rf1 = fp.add_run(f"Cập nhật: {today}   •   Trang ")
        rf1.font.name = FONT_MAIN
        rf1.font.size = Pt(8.5)
        rf1.font.color.rgb = RGB_MUTED
        rf_pg = fp.add_run()
        rf_pg.font.name = FONT_MAIN
        rf_pg.font.size = Pt(8.5)
        rf_pg.font.color.rgb = RGB_MUTED
        _add_page_number_field(rf_pg)

    # Base Normal style
    normal = doc.styles["Normal"]
    normal.font.name = FONT_MAIN
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = RGB_TEXT
    normal.paragraph_format.line_spacing = 1.15
    normal.paragraph_format.space_after = Pt(5)

    # Document Title block
    p_title = doc.add_paragraph()
    p_title.paragraph_format.space_before = Pt(0)
    p_title.paragraph_format.space_after = Pt(4)
    rt = p_title.add_run(title)
    rt.font.name = FONT_MAIN
    rt.font.size = Pt(20)
    rt.font.bold = True
    rt.font.color.rgb = RGB_PRIMARY

    meta_parts = [f"Phiên bản: {version}", f"Ngày cập nhật: {today}"]
    if subtitle:
        meta_parts.insert(0, subtitle)
    p_meta = doc.add_paragraph()
    p_meta.paragraph_format.space_before = Pt(0)
    p_meta.paragraph_format.space_after = Pt(12)
    rm = p_meta.add_run("   •   ".join(meta_parts))
    rm.font.name = FONT_MAIN
    rm.font.size = Pt(9.5)
    rm.font.color.rgb = RGB_MUTED
    _add_paragraph_bottom_border(p_meta, HEX_ACCENT, sz=8)

    return doc


def add_h1(doc: Document, text: str):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(16)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.font.name = FONT_MAIN
    r.font.size = Pt(14)
    r.font.bold = True
    r.font.color.rgb = RGB_PRIMARY
    _add_paragraph_bottom_border(p, HEX_BORDER, sz=4)
    return p


def add_h2(doc: Document, text: str):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.font.name = FONT_MAIN
    r.font.size = Pt(11.5)
    r.font.bold = True
    r.font.color.rgb = RGB_ACCENT
    return p


def add_h3(doc: Document, text: str):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.font.name = FONT_MAIN
    r.font.size = Pt(10.5)
    r.font.bold = True
    r.font.color.rgb = RGB_TEXT
    return p


def add_body(doc: Document, text: str, bold_prefix: str | None = None):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(5)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        rb.font.name = FONT_MAIN
        rb.font.size = Pt(10.5)
        rb.font.bold = True
        rb.font.color.rgb = RGB_TEXT
    r = p.add_run(text)
    r.font.name = FONT_MAIN
    r.font.size = Pt(10.5)
    r.font.color.rgb = RGB_TEXT
    return p


def add_bullet(doc: Document, text: str, bold_prefix: str | None = None):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        rb.font.name = FONT_MAIN
        rb.font.size = Pt(10.5)
        rb.font.bold = True
        rb.font.color.rgb = RGB_TEXT
    r = p.add_run(text)
    r.font.name = FONT_MAIN
    r.font.size = Pt(10.5)
    r.font.color.rgb = RGB_TEXT
    return p


def add_callout(doc: Document, title: str, text: str):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    _set_cell_shading(cell, HEX_TINT)
    _set_cell_margins(cell, top=110, bottom=110, left=180, right=160)
    _set_cell_borders(
        cell,
        top={"val": "none"},
        bottom={"val": "none"},
        right={"val": "none"},
        left={"val": "single", "sz": 24, "color": HEX_ACCENT},
    )
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(2)
    rt = p.add_run(title)
    rt.font.name = FONT_MAIN
    rt.font.size = Pt(10)
    rt.font.bold = True
    rt.font.color.rgb = RGB_PRIMARY

    p2 = cell.add_paragraph()
    p2.paragraph_format.space_after = Pt(0)
    p2.paragraph_format.line_spacing = 1.15
    rb = p2.add_run(text)
    rb.font.name = FONT_MAIN
    rb.font.size = Pt(9.5)
    rb.font.color.rgb = RGB_TEXT

    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_after = Pt(4)
    return tbl


def add_code_block(doc: Document, code_text: str):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    _set_cell_shading(cell, HEX_ZEBRA)
    _set_cell_margins(cell, top=100, bottom=100, left=140, right=140)
    _set_cell_borders(
        cell,
        top={"val": "single", "sz": 4, "color": HEX_BORDER},
        bottom={"val": "single", "sz": 4, "color": HEX_BORDER},
        left={"val": "single", "sz": 4, "color": HEX_BORDER},
        right={"val": "single", "sz": 4, "color": HEX_BORDER},
    )
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.08
    r = p.add_run(code_text)
    r.font.name = FONT_MONO
    r.font.size = Pt(9)
    r.font.color.rgb = RGB_TEXT

    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_after = Pt(4)
    return tbl


def add_styled_table(
    doc: Document,
    headers: Sequence[str],
    rows: Iterable[Sequence[str]],
    col_widths_cm: Sequence[float] | None = None,
):
    rows_list = list(rows)
    tbl = doc.add_table(rows=1 + len(rows_list), cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = col_widths_cm is None

    # Repeat header row across pages
    trPr = tbl.rows[0]._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:tblHeader"))

    # Header row
    for j, h in enumerate(headers):
        cell = tbl.cell(0, j)
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        _set_cell_shading(cell, HEX_PRIMARY)
        _set_cell_margins(cell, top=100, bottom=100, left=120, right=120)
        _set_cell_borders(
            cell,
            top={"val": "single", "sz": 6, "color": HEX_PRIMARY},
            bottom={"val": "single", "sz": 8, "color": HEX_PRIMARY},
            left={"val": "none"},
            right={"val": "none"},
        )
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(str(h))
        r.font.name = FONT_MAIN
        r.font.size = Pt(9.5)
        r.font.bold = True
        r.font.color.rgb = RGB_WHITE
        if col_widths_cm:
            cell.width = Cm(col_widths_cm[j])

    # Data rows
    for i, row_vals in enumerate(rows_list):
        row = tbl.rows[i + 1]
        row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
        bg = HEX_ZEBRA if i % 2 == 1 else HEX_WHITE
        for j, val in enumerate(row_vals):
            cell = row.cells[j]
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            _set_cell_shading(cell, bg)
            _set_cell_margins(cell, top=80, bottom=80, left=120, right=120)
            _set_cell_borders(
                cell,
                top={"val": "none"},
                bottom={"val": "single", "sz": 4, "color": HEX_BORDER},
                left={"val": "none"},
                right={"val": "none"},
            )
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.12
            r = p.add_run("" if val is None else str(val))
            r.font.name = FONT_MAIN
            r.font.size = Pt(9.5)
            r.font.color.rgb = RGB_TEXT
            if col_widths_cm:
                cell.width = Cm(col_widths_cm[j])

    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_after = Pt(4)
    return tbl

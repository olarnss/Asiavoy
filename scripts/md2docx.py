# -*- coding: utf-8 -*-
"""แปลง PROPOSAL.md (subset ของ Markdown ที่ใช้ในรีโปนี้) เป็น .docx สำหรับผู้บริหาร
รองรับ: H1-H3, ตาราง, bullet (-), blockquote (>), **bold**, `code`, frontmatter (ข้าม), --- (ข้าม)
ฟอนต์ Tahoma ตั้งครบทั้ง ascii/hAnsi/cs เพื่อให้ภาษาไทย render ถูกต้อง
"""
import re
import sys
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

NAVY = RGBColor(0x1F, 0x38, 0x64)
GREY = RGBColor(0x59, 0x59, 0x59)
HEADER_FILL = "D9E2F3"
FONT = "Tahoma"


def set_run_font(run, size_pt, bold=False, italic=False, color=None):
    run.font.name = FONT
    run.font.size = Pt(size_pt)
    run.font.bold = bold
    run.font.italic = italic
    if color is not None:
        run.font.color.rgb = color
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.append(rFonts)
    rFonts.set(qn("w:ascii"), FONT)
    rFonts.set(qn("w:hAnsi"), FONT)
    rFonts.set(qn("w:cs"), FONT)
    szCs = rPr.find(qn("w:szCs"))
    if szCs is None:
        szCs = OxmlElement("w:szCs")
        rPr.append(szCs)
    szCs.set(qn("w:val"), str(int(size_pt * 2)))
    if bold:
        bCs = rPr.find(qn("w:bCs"))
        if bCs is None:
            bCs = OxmlElement("w:bCs")
            rPr.append(bCs)
        bCs.set(qn("w:val"), "1")


def add_rich_text(paragraph, text, size_pt, base_bold=False, italic=False, color=None):
    """แตก **bold** และ `code` เป็น runs"""
    text = text.replace("`", "")
    parts = text.split("**")
    for i, part in enumerate(parts):
        if not part:
            continue
        run = paragraph.add_run(part)
        set_run_font(run, size_pt, bold=base_bold or (i % 2 == 1), italic=italic, color=color)


def shade_cell(cell, fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:fill"), fill)
    tcPr.append(shd)


def cell_margins(table):
    tblPr = table._tbl.tblPr
    mar = OxmlElement("w:tblCellMar")
    for side, w in (("top", 60), ("left", 90), ("bottom", 60), ("right", 90)):
        el = OxmlElement(f"w:{side}")
        el.set(qn("w:w"), str(w))
        el.set(qn("w:type"), "dxa")
        mar.append(el)
    # ลำดับ schema: tblCellMar ต้องมาก่อน tblLook/tblCaption
    tblPr.insert_element_before(mar, "w:tblLook", "w:tblCaption", "w:tblDescription")


def add_page_number(footer_para):
    footer_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = footer_para.add_run("หน้า ")
    set_run_font(run, 8.5, color=GREY)
    r = footer_para.add_run()
    set_run_font(r, 8.5, color=GREY)
    fld_begin = OxmlElement("w:fldChar"); fld_begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText"); instr.set(qn("xml:space"), "preserve"); instr.text = " PAGE "
    fld_end = OxmlElement("w:fldChar"); fld_end.set(qn("w:fldCharType"), "end")
    r._element.append(fld_begin); r._element.append(instr); r._element.append(fld_end)


def parse_table(lines, i):
    rows = []
    while i < len(lines) and lines[i].strip().startswith("|"):
        line = lines[i].strip().strip("|")
        cells = [c.strip() for c in line.split("|")]
        if not all(re.fullmatch(r":?-{2,}:?", c) for c in cells):
            rows.append(cells)
        i += 1
    return rows, i


def main(src, dst):
    with open(src, encoding="utf-8") as f:
        lines = f.read().splitlines()

    # ข้าม frontmatter
    i = 0
    if lines and lines[0].strip() == "---":
        i = 1
        while i < len(lines) and lines[i].strip() != "---":
            i += 1
        i += 1

    doc = Document()
    zoom = doc.settings.element.find(qn("w:zoom"))
    if zoom is not None and zoom.get(qn("w:percent")) is None:
        zoom.set(qn("w:percent"), "100")
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)  # A4
    sec.top_margin = sec.bottom_margin = Cm(2.0)
    sec.left_margin = sec.right_margin = Cm(2.2)
    add_page_number(sec.footer.paragraphs[0])

    style = doc.styles["Normal"]
    style.font.name = FONT
    style.font.size = Pt(10.5)
    style.element.rPr.rFonts.set(qn("w:cs"), FONT)

    content_width = sec.page_width - sec.left_margin - sec.right_margin
    first_h1_done = False

    while i < len(lines):
        raw = lines[i]
        line = raw.strip()

        if not line or line == "---":
            i += 1
            continue

        if line.startswith("|"):
            rows, i = parse_table(lines, i)
            if not rows:
                continue
            ncols = max(len(r) for r in rows)
            table = doc.add_table(rows=0, cols=ncols)
            table.style = "Table Grid"
            table.alignment = WD_TABLE_ALIGNMENT.CENTER
            table.autofit = False
            cell_margins(table)
            if ncols == 2:
                widths = [content_width * 0.32, content_width * 0.68]
            elif ncols == 3:
                widths = [content_width * 0.22, content_width * 0.5, content_width * 0.28]
            else:
                widths = [content_width / ncols] * ncols
            for ri, row in enumerate(rows):
                cells = table.add_row().cells
                for ci in range(ncols):
                    text = row[ci] if ci < len(row) else ""
                    cell = cells[ci]
                    cell.width = widths[ci]
                    p = cell.paragraphs[0]
                    p.paragraph_format.space_before = Pt(1)
                    p.paragraph_format.space_after = Pt(1)
                    add_rich_text(p, text, 9.5, base_bold=(ri == 0))
                    if ri == 0:
                        shade_cell(cell, HEADER_FILL)
            doc.add_paragraph().paragraph_format.space_after = Pt(2)
            continue

        if line.startswith("### "):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(10)
            p.paragraph_format.space_after = Pt(4)
            add_rich_text(p, line[4:], 11.5, base_bold=True, color=NAVY)
        elif line.startswith("## "):
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(16)
            p.paragraph_format.space_after = Pt(6)
            add_rich_text(p, line[3:], 13.5, base_bold=True, color=NAVY)
            pPr = p._p.get_or_add_pPr()
            pBdr = OxmlElement("w:pBdr")
            bottom = OxmlElement("w:bottom")
            bottom.set(qn("w:val"), "single"); bottom.set(qn("w:sz"), "6")
            bottom.set(qn("w:space"), "2"); bottom.set(qn("w:color"), "1F3864")
            pBdr.append(bottom)
            # ลำดับ schema: pBdr ต้องมาก่อน shd/tabs/spacing/ind/jc
            pPr.insert_element_before(pBdr, "w:shd", "w:tabs", "w:spacing", "w:ind", "w:jc")
        elif line.startswith("# "):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if not first_h1_done else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_after = Pt(6)
            add_rich_text(p, line[2:], 18, base_bold=True, color=NAVY)
            first_h1_done = True
        elif line.startswith("> "):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.6)
            p.paragraph_format.space_after = Pt(6)
            add_rich_text(p, line[2:], 9.5, italic=True, color=GREY)
        elif line.startswith("- "):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.7)
            p.paragraph_format.first_line_indent = Cm(-0.35)
            p.paragraph_format.space_after = Pt(3)
            run = p.add_run("•  ")
            set_run_font(run, 10.5)
            add_rich_text(p, line[2:], 10.5)
        else:
            p = doc.add_paragraph()
            p.paragraph_format.space_after = Pt(6)
            if line.startswith("**เอกสารเสนอผู้บริหาร"):
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            add_rich_text(p, line, 10.5)
        i += 1

    doc.save(dst)
    print(f"OK: {dst}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

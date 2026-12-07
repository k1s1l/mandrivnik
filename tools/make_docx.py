"""Генерує docs/прайс-лист.docx (Word) з тих самих даних, що й сторінка «Наші ціни»."""
import os
from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, Cm, RGBColor

from data import COMPANY, SLOGAN, PRICE_DATE, SALES, rows, money

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEAL = RGBColor(0x0B, 0x7F, 0x78)
ORANGE = RGBColor(0xE8, 0x59, 0x0C)
INK = RGBColor(0x12, 0x30, 0x3A)
GREY = RGBColor(0x5B, 0x72, 0x79)


def shade(cell, hex_):
    tcPr = cell._tc.get_or_add_tcPr()
    sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear")
    sh.set(qn("w:color"), "auto")
    sh.set(qn("w:fill"), hex_)
    tcPr.append(sh)


def borders(table, color="D5E3E4"):
    tblPr = table._tbl.tblPr
    b = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), "4")
        el.set(qn("w:color"), color)
        b.append(el)
    tblPr.append(b)


def no_borders(table):
    tblPr = table._tbl.tblPr
    b = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "nil")
        b.append(el)
    tblPr.append(b)


def run(p, text, size=10, bold=False, color=INK, italic=False):
    r = p.add_run(text)
    r.font.size = Pt(size)
    r.bold = bold
    r.italic = italic
    r.font.color.rgb = color
    return r


def build_docx():
    doc = Document()
    sec = doc.sections[0]
    sec.orientation = WD_ORIENT.LANDSCAPE
    sec.page_width, sec.page_height = Cm(29.7), Cm(21)
    for m in ("left_margin", "right_margin"):
        setattr(sec, m, Cm(1.8))
    sec.top_margin = Cm(1.4)
    sec.bottom_margin = Cm(1.4)

    st = doc.styles["Normal"]
    st.font.name = "Calibri"
    st.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
    st.font.size = Pt(10)

    # ---- Шапка: логотип + назва + контакти відділу продажу + дата ----
    head = doc.add_table(rows=1, cols=2)
    no_borders(head)
    head.alignment = WD_TABLE_ALIGNMENT.CENTER
    c0, c1 = head.rows[0].cells
    c0.width, c1.width = Cm(6), Cm(20)
    c0.paragraphs[0].add_run().add_picture(os.path.join(ROOT, "assets/img/logo.png"), width=Cm(5.2))
    c1.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
    p = c1.paragraphs[0]
    run(p, COMPANY, 24, True, TEAL)
    p = c1.add_paragraph()
    run(p, SLOGAN, 12, True, ORANGE, italic=True)
    p = c1.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    run(p, SALES["dept"] + ": ", 10, True)
    run(p, f'{SALES["phone"]}, {SALES["phone2"]}', 10)
    p = c1.add_paragraph()
    run(p, "E-mail: ", 10, True)
    run(p, SALES["email"], 10)
    run(p, "   Адреса: ", 10, True)
    run(p, SALES["address"], 10)

    # лінія-розділювач
    p = doc.add_paragraph()
    pPr = p._p.get_or_add_pPr()
    bdr = OxmlElement("w:pBdr")
    bot = OxmlElement("w:bottom")
    bot.set(qn("w:val"), "single")
    bot.set(qn("w:sz"), "18")
    bot.set(qn("w:color"), "FF7A1A")
    bdr.append(bot)
    pPr.append(bdr)

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(8)
    run(p, "ПРАЙС-ЛИСТ", 18, True, INK)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run(p, f"на тури та послуги станом на {PRICE_DATE}", 11, False, GREY)

    cap = doc.add_paragraph()
    run(cap, "Таблиця 1 — Перелік товарів і послуг з цінами", 10, False, TEAL, italic=True)

    # ---- Таблиця ----
    hdr = ["№ з/п", "Артикул", "Найменування товару або послуги", "Од. виміру",
           "Ціна без ПДВ, грн", "Ціна з ПДВ, грн", "Наявність / Примітка"]
    widths = [Cm(1.3), Cm(2.0), Cm(9.6), Cm(2.6), Cm(3.0), Cm(3.0), Cm(4.4)]
    t = doc.add_table(rows=1, cols=len(hdr))
    borders(t)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(hdr):
        c = t.rows[0].cells[i]
        c.width = widths[i]
        shade(c, "14B8A6")
        c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        pp = c.paragraphs[0]
        pp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run(pp, h, 9.5, True, RGBColor(0xFF, 0xFF, 0xFF))
    # повтор заголовка на кожній сторінці
    trPr = t.rows[0]._tr.get_or_add_trPr()
    th = OxmlElement("w:tblHeader")
    th.set(qn("w:val"), "true")
    trPr.append(th)

    status_col = {"ok": TEAL, "order": ORANGE, "few": RGBColor(0x8A, 0x5A, 0x00)}
    zebra = False
    for kind, val in rows():
        r = t.add_row()
        cells = r.cells
        for i, c in enumerate(cells):
            c.width = widths[i]
            c.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
        if kind == "group":
            m = cells[0].merge(cells[-1])
            shade(m, "FFF4E8")
            run(m.paragraphs[0], val, 10, True, ORANGE)
            zebra = False
            continue
        n, code, name, unit, price, avail, cls = val
        vals = [str(n), code, name, unit, money(price), money(price * 1.2), avail]
        for i, v in enumerate(vals):
            pp = cells[i].paragraphs[0]
            if i in (4, 5):
                pp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            elif i in (0, 3):
                pp.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run(pp, v, 9.5, bold=(i == 5), color=status_col[cls] if i == 6 else INK, italic=(i == 2 and False))
            if zebra:
                shade(cells[i], "F6FAFA")
        zebra = not zebra

    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    run(p, "Примітки: ", 9, True, GREY)
    run(p, "ціни вказано в гривнях; ставка ПДВ — 20%. Вартість турів — за одну особу при двомісному розміщенні; "
        "авіапереліт для закордонних турів розраховується окремо. Пропозиція не є публічною офертою.", 9, False, GREY)
    p = doc.add_paragraph()
    run(p, f"{COMPANY} · {SLOGAN} · hello@mandrivnyk.ua", 9, True, TEAL)

    out = os.path.join(ROOT, "docs", "прайс-лист.docx")
    doc.save(out)
    print("→ docs/прайс-лист.docx")

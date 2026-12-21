"""Output the same ordered content as Word and Markdown. No network or shell calls."""
from io import BytesIO
from pathlib import Path
import re


def plain(s):
    return s.replace("\r\n", "\n").replace("\r", "\n")


def escape(s):
    s = plain(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return re.sub(r"([\\`*_\[\]|#~])", r"\\\1", s).replace("\n", "<br>")


def spans(text):
    return re.split(r"(?<!\*)\*([^\n*]{1,90})\*(?!\*)", plain(text))


def rich(text):
    return "".join("*" + escape(part) + "*" if i % 2 else escape(part)
                   for i, part in enumerate(spans(text)))


def markdown(blocks):
    levels = {"title": "#", "section": "##", "flow": "##", "h2": "###", "h3": "####", "check": "###"}
    lines = []
    for kind, content, label in blocks:
        if kind == "table":
            rows = ["| " + " | ".join(escape(s) for s in r) + " |" for r in content]
            rows.insert(1, "| " + " | ".join(["---"] * len(content[0])) + " |")
            lines.append("\n".join(rows))
        elif kind == "links":
            lines.append(" · ".join("[" + escape(a["label"]) + "](<" + a["url"] + ">)" for a in content))
        elif kind in levels:
            lines.append(levels[kind] + " " + escape(content))
        else:
            prefix = "> " if kind == "quote" else ""
            lines.append(prefix + ("**" + escape(label) + "**　" if label else "") + rich(content))
    return "\n\n".join(lines) + "\n"


def word(blocks, language, mode):
    try:
        from docx import Document
        from docx.shared import Cm, Pt, RGBColor
        from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
        from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
        from docx.oxml import OxmlElement
        from docx.oxml.ns import qn
        from docx.opc.constants import RELATIONSHIP_TYPE as RT
    except ImportError as exc:
        raise ImportError("Use the Codex Python runtime with python-docx, or --md-only for Markdown.") from exc

    def node(tag, **kw):
        e = OxmlElement("w:" + tag)
        for k, v in kw.items():
            e.set(qn("w:" + k), str(v))
        return e

    ink, teal, grey = "192A34", "145F65", "465E69"

    def font(run, size=11.5, bold=False, color=ink, sans=False):
        run.font.name = "Calibri" if sans else "Times New Roman"
        run.font.size = Pt(size)
        run.font.bold = bold
        run.font.color.rgb = RGBColor.from_string(color)
        rf = run._element.get_or_add_rPr().find(qn("w:rFonts"))
        for key in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"):
            rf.attrib.pop(qn("w:" + key), None)
        rf.set(qn("w:eastAsia"), "微软雅黑" if sans else "宋体")
        return run

    def spacing(p, before, after, line, keep=False):
        fmt = p.paragraph_format
        fmt.space_before = Pt(before)
        fmt.space_after = Pt(after)
        fmt.line_spacing = Pt(line)
        fmt.keep_with_next = keep
        fmt.widow_control = True
        return fmt

    doc = Document()
    doc.core_properties.title = blocks[0][1]
    doc.core_properties.subject = mode
    doc.core_properties.author = "Nature Review Pro"
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Cm(21), Cm(29.7)
    sec.left_margin = sec.right_margin = Cm(2.35)
    sec.top_margin = sec.bottom_margin = Cm(2.25)
    sec.header_distance = sec.footer_distance = Cm(1.16)
    for grid in sec._sectPr.xpath("./w:docGrid"):
        sec._sectPr.remove(grid)
    font(doc.styles["Normal"])
    for name in ("Title", "Heading 1", "Heading 2", "Heading 3", "Header"):
        for e in doc.styles[name].element.xpath("./w:pPr/w:pBdr|./w:pPr/w:tabs"):
            e.getparent().remove(e)
    head = sec.header.paragraphs[0]
    head.paragraph_format.tab_stops.add_tab_stop(Cm(16.25), WD_TAB_ALIGNMENT.RIGHT)
    font(head.add_run("Nature Review Pro"), 9.5, True, teal, True)
    font(head.add_run("\t" + mode), 9.5, False, grey, True)
    bdr = node("pBdr")
    bdr.append(node("bottom", val="single", sz=5, space=4, color="9DBEC0"))
    head._p.get_or_add_pPr().append(bdr)
    foot = sec.footer.paragraphs[0]
    foot.alignment = WD_ALIGN_PARAGRAPH.CENTER
    foot._p.append(node("fldSimple", instr="PAGE"))

    def matrix(rows):
        widths = [3.22, 6.58, 4.52, 1.96] if language == "zh" else [3.22, 6.1, 4.42, 2.54]
        table = doc.add_table(rows=len(rows), cols=4)
        table.autofit = False
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        for col, w in zip(table.columns, widths):
            col.width = Cm(w)
        props = table._tbl.tblPr
        borders = node("tblBorders")
        for k in ["top","left","bottom","right","insideV","insideH"]:
            borders.append(node(k, val="single", sz=4, color="CDDBDF"))
        props.append(borders)
        margins = node("tblCellMar")
        for k in ["top","left","bottom","right"]:
            margins.append(node(k, w=42 if k in ("top", "bottom") else 65, type="dxa"))
        props.append(margins)
        for i, row in enumerate(table.rows):
            rp = row._tr.get_or_add_trPr()
            if not i:
                rp.append(node("tblHeader"))
            if max(map(len, rows[i])) < 420:
                rp.append(node("cantSplit"))
            shade = "D9EAEB" if i == 0 else ("F2F7F8" if i % 2 == 0 else "FFFFFF")
            for j, cell in enumerate(row.cells):
                cell.width = Cm(widths[j])
                cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
                cell._tc.get_or_add_tcPr().append(node("shd", fill=shade))
                p = cell.paragraphs[0]
                spacing(p, 0, 0, 13.25, not i)
                for n, segment in enumerate(plain(rows[i][j]).split("\n")):
                    bold = (not i) or (j == 0 and not n)
                    font(p.add_run(("\n" if n else "") + segment), 9.5 if j == 0 and n else 10,
                         bold, teal if bold else ink, bold)

    headings = {"title": ("Title", 18), "section": ("Heading 1", 16), "flow": ("Heading 1", 16),
                "h2": ("Heading 2", 13.5), "h3": ("Heading 3", 12), "check": ("Heading 2", 11.5)}
    grouped = set()
    for i, (kind, text, _) in enumerate(blocks):
        if kind == "h3" and i+1 < len(blocks) and blocks[i+1][0] == "anchor":
            end = i + 2
            while end < len(blocks) and blocks[end][0] in ("text", "quote"):
                end += 1
            length = sum(len(b[1]) for b in blocks[i:end])
            if length <= (1350 if language == "en" else 580):
                grouped.update(range(i+1, end-1))
    for idx, (kind, text, label) in enumerate(blocks):
        if kind == "table":
            matrix(text)
            continue
        if kind in headings:
            style, size = headings[kind]
            p = doc.add_paragraph(style=style)
            fmt = spacing(p, 0 if kind in ("title", "section") else 7, 6 if size > 14 else 4, size * 1.4, True)
            if kind == "check":
                fmt = spacing(p, 5, 2, 15.5, True)
            fmt.keep_together = True
            if kind == "section":
                fmt.page_break_before = True
            font(p.add_run(text), size, True, ink, True)
            continue
        p = doc.add_paragraph()
        if kind == "links":
            spacing(p, 0, 2, 14)
            for num, a in enumerate(text):
                if num:
                    font(p.add_run("   ·   "), 10, False, grey)
                link = OxmlElement("w:hyperlink")
                link.set(qn("r:id"), p.part.relate_to(a["url"], RT.HYPERLINK, is_external=True))
                r = font(p.add_run(a["label"]), 10.5, False, teal)
                r.font.underline = True
                link.append(r._r)
                p._p.append(link)
            continue
        small = kind in ("meta","anchor")
        nxt = blocks[idx+1][0] if idx+1 < len(blocks) else ""
        keep = idx in grouped or kind in ("lead", "anchor") or nxt in ("links", "table")
        fmt = spacing(p, 0, 4, 14.5 if small else 16.5, keep)
        if kind == "detail":
            fmt = spacing(p, 0, 2, 15.5, keep)
        fmt.keep_together = len(text) <= 300
        if kind == "quote":
            fmt.left_indent = Pt(10)
            fmt.right_indent = Pt(4)
            edge = node("pBdr")
            edge.append(node("left", val="single", sz=12, space=5, color="75A9AB"))
            p._p.get_or_add_pPr().append(edge)
        if label:
            font(p.add_run(label + ("  " if language == "en" else "　")), 10 if small else 10.5, True, teal, True)
        for i, part in enumerate(spans(text)):
            run = font(p.add_run(part), 10.5 if small else (12 if kind == "lead" else 11 if kind == "detail" else 11.5),
                       kind == "lead", grey if small else ink, kind == "lead")
            if i % 2:
                run.italic = True
    buf = BytesIO()
    doc.save(buf)
    buf.seek(0)
    Document(buf)
    return buf.getvalue()


def publish(blocks, dest, md_only, language, mode):
    dest = Path(dest).absolute()
    if dest.suffix.lower() != (".md" if md_only else ".docx"):
        raise ValueError("Expected .docx or .md with --md-only")
    data = {dest.with_suffix(".md"): markdown(blocks).encode("utf-8")}
    if not md_only:
        data[dest] = word(blocks, language, mode)
    for path in data:
        if path.exists():
            raise FileExistsError(f"Choose a fresh output name. Already exists: {path}")
    dest.parent.mkdir(parents=True, exist_ok=True)
    created = []
    try:
        for path, payload in data.items():
            with path.open("xb") as handle:
                created.append(path)
                handle.write(payload)
    except OSError:
        for path in created:
            path.unlink(missing_ok=True)
        raise
    for path in created:
        print(path)

"""Agent Co. office tool: doc, dien va tao file Excel/Word cho agent.

Agent chi duoc chay dung script nay (quyen Bash bi gioi han o server).

  python tools/office.py read   <file> [--max-rows N]
  python tools/office.py fill   <template.xlsx|.xls|.docx> <spec.json> <out.xlsx|.docx>
  python tools/office.py create <spec.json|input.md|input.csv> <out.xlsx|.docx>

File ra chi duoc ghi trong agents/<id>/outputs/ (hoac agents/<id>/), khong ghi de file goc.
Xem tools/OFFICE.md de biet dinh dang spec.json.
"""
import csv
import io
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AGENTS_DIR = os.path.join(ROOT, "agents")

try:
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
except Exception:
    pass


def die(msg, code=1):
    print("LOI: " + msg, file=sys.stderr)
    sys.exit(code)


def inside(path, base):
    p, b = os.path.realpath(path), os.path.realpath(base)
    return p == b or p.startswith(b + os.sep)


def src_path(p):
    full = os.path.abspath(os.path.join(ROOT, p) if not os.path.isabs(p) else p)
    if not inside(full, ROOT):
        die("chi doc file trong thu muc Agentcompany: " + p)
    if not os.path.isfile(full):
        die("khong tim thay file: " + p)
    return full


def out_path(p, exts, src=None):
    full = os.path.abspath(os.path.join(ROOT, p) if not os.path.isabs(p) else p)
    if not inside(full, AGENTS_DIR):
        die("file ra phai nam trong agents/<id>/outputs/: " + p)
    if os.path.splitext(full)[1].lower() not in exts:
        die("duoi file ra phai la " + " hoac ".join(exts))
    if src and os.path.realpath(full) == os.path.realpath(src):
        die("khong ghi de file goc, hay dat ten file ra khac")
    os.makedirs(os.path.dirname(full), exist_ok=True)
    return full


def rel(p):
    return os.path.relpath(p, ROOT).replace("\\", "/")


def show(v):
    if v is None:
        return ""
    if isinstance(v, float) and v.is_integer():
        v = int(v)
    s = str(v).replace("\r", "").replace("\n", "\\n")
    return s if len(s) <= 300 else s[:300] + "..."


# ---------------------------------------------------------------- read
def read_xlsx(path, max_rows):
    import openpyxl
    from openpyxl.utils import get_column_letter
    wb_f = openpyxl.load_workbook(path, data_only=False)
    try:
        wb_v = openpyxl.load_workbook(path, data_only=True)
    except Exception:
        wb_v = None
    print(f"# {os.path.basename(path)} (Excel, {len(wb_f.sheetnames)} sheet)")
    for ws in wb_f.worksheets:
        wv = wb_v[ws.title] if wb_v else None
        print(f"\n## Sheet \"{ws.title}\"  vung dung: {ws.dimensions}  ({ws.max_row} dong x {ws.max_column} cot)")
        if ws.merged_cells.ranges:
            print("O gop: " + ", ".join(str(r) for r in list(ws.merged_cells.ranges)[:80]))
        dv = getattr(ws, "data_validations", None)
        if dv and dv.dataValidation:
            for d in dv.dataValidation[:30]:
                if d.formula1:
                    kind = "Danh sach chon" if d.type == "list" else f"Rang buoc {d.type} {d.operator or ''}".strip()
                    print(f"{kind} {d.sqref}: {d.formula1}" + (f" .. {d.formula2}" if d.formula2 else ""))
        shown, empty_formula_rows = 0, []
        for row in ws.iter_rows():
            vals = [c for c in row if c.value not in (None, "")]
            if vals and all(isinstance(c.value, str) and c.value.startswith("=") and (wv is None or wv[c.coordinate].value in (None, "")) for c in vals):
                empty_formula_rows.append(row[0].row)
                continue
            cells = []
            for c in row:
                if c.value is None or c.value == "":
                    continue
                v = c.value
                if isinstance(v, str) and v.startswith("="):
                    calc = wv[c.coordinate].value if wv else None
                    cells.append(f"{c.coordinate}={v} (= {show(calc)})")
                else:
                    cells.append(f"{c.coordinate}: {show(v)}")
            if cells:
                print(" | ".join(cells))
                shown += 1
                if shown >= max_rows:
                    print(f"... (con nua, chay lai voi --max-rows lon hon)")
                    break
        if empty_formula_rows:
            print(f"Dong {empty_formula_rows[0]} den {empty_formula_rows[-1]} ({len(empty_formula_rows)} dong): chi co cong thuc, chua co du lieu (dong trong cho dien)")
        if not shown:
            print("(sheet trong)")
    print("\nGoi y: o trong canh nhan (vd \"Ho ten:\" o A5 thi dien vao B5) la cho can dien. Dien bang lenh fill.")


def read_xls(path, max_rows):
    import xlrd
    wb = xlrd.open_workbook(path)
    print(f"# {os.path.basename(path)} (Excel 97-2003 .xls, {wb.nsheets} sheet). Khi fill se luu ra .xlsx.")
    for sh in wb.sheets():
        print(f"\n## Sheet \"{sh.name}\"  ({sh.nrows} dong x {sh.ncols} cot)")
        shown = 0
        for r in range(sh.nrows):
            cells = []
            for c in range(sh.ncols):
                v = sh.cell_value(r, c)
                if v in ("", None):
                    continue
                if sh.cell_type(r, c) == xlrd.XL_CELL_DATE:
                    try:
                        v = xlrd.xldate.xldate_as_datetime(v, wb.datemode).strftime("%Y-%m-%d")
                    except Exception:
                        pass
                cells.append(f"{xl_addr(r, c)}: {show(v)}")
            if cells:
                print(" | ".join(cells))
                shown += 1
                if shown >= max_rows:
                    print("... (con nua)")
                    break


def xl_addr(r, c):
    s, c1 = "", c + 1
    while c1:
        c1, m = divmod(c1 - 1, 26)
        s = chr(65 + m) + s
    return f"{s}{r + 1}"


BLANK_RE = re.compile(r"(\{\{[^}]+\}\}|\[[^\]]{0,40}\]|_{3,}|\.{4,}|…{2,})")


def read_docx(path, max_rows):
    import docx
    d = docx.Document(path)
    print(f"# {os.path.basename(path)} (Word)")
    print("\n## Doan van (P<so>)")
    for i, p in enumerate(d.paragraphs):
        t = p.text
        if not t.strip():
            continue
        style = p.style.name if p.style is not None else ""
        mark = "  <- co cho trong" if BLANK_RE.search(t) else ""
        print(f"P{i} [{style}]: {show(t)}{mark}")
    for ti, tb in enumerate(d.tables):
        print(f"\n## Bang T{ti} ({len(tb.rows)} dong x {len(tb.columns)} cot)")
        for ri, row in enumerate(tb.rows):
            if ri >= max_rows:
                print("... (con nua)")
                break
            seen, cells = set(), []
            for ci, cell in enumerate(row.cells):
                if id(cell._tc) in seen:
                    continue
                seen.add(id(cell._tc))
                cells.append(f"T{ti}R{ri}C{ci}: {show(cell.text)}")
            print(" | ".join(cells))
    for si, s in enumerate(d.sections):
        for kind, part in (("Dau trang", s.header), ("Chan trang", s.footer)):
            txt = " / ".join(p.text for p in part.paragraphs if p.text.strip())
            if txt:
                print(f"\n{kind} (section {si}): {show(txt)}")
    print("\nGoi y: dien bang lenh fill voi \"replace\" (thay chu/cho trong), \"paragraphs\" hoac \"cells\" (o bang T<b>R<d>C<c>).")


def cmd_read(args):
    if not args:
        die("thieu ten file")
    max_rows = 400
    if "--max-rows" in args:
        i = args.index("--max-rows")
        max_rows = int(args[i + 1])
        args = args[:i] + args[i + 2:]
    path = src_path(args[0])
    ext = os.path.splitext(path)[1].lower()
    if ext in (".xlsx", ".xlsm"):
        read_xlsx(path, max_rows)
    elif ext == ".xls":
        read_xls(path, max_rows)
    elif ext == ".docx":
        read_docx(path, max_rows)
    elif ext == ".doc":
        die("file .doc (Word doi cu) chua doc duoc. Nho chu mo bang Word roi Luu thanh .docx.")
    elif ext in (".csv", ".txt", ".md", ".json"):
        raw = open(path, "rb").read()
        for enc in ("utf-8-sig", "utf-16", "cp1258", "cp1252"):
            try:
                print(raw.decode(enc))
                return
            except Exception:
                continue
        die("khong doan duoc bang ma cua file")
    else:
        die("chua ho tro dinh dang " + ext)


# ---------------------------------------------------------------- fill
def load_spec(p):
    path = src_path(p)
    try:
        with open(path, encoding="utf-8-sig") as f:
            return json.load(f)
    except Exception as e:
        die("spec.json khong hop le: " + str(e))


def split_ref(ref, default):
    if "!" in ref:
        s, c = ref.rsplit("!", 1)
        return s.strip("'"), c
    return default, ref


def xls_to_openpyxl(path):
    import openpyxl
    import xlrd
    src = xlrd.open_workbook(path)
    wb = openpyxl.Workbook()
    wb.remove(wb.active)
    for sh in src.sheets():
        ws = wb.create_sheet(sh.name[:31])
        for r in range(sh.nrows):
            for c in range(sh.ncols):
                v = sh.cell_value(r, c)
                if v in ("", None):
                    continue
                if sh.cell_type(r, c) == xlrd.XL_CELL_DATE:
                    try:
                        v = xlrd.xldate.xldate_as_datetime(v, src.datemode)
                    except Exception:
                        pass
                ws.cell(row=r + 1, column=c + 1, value=v)
        for (r0, r1, c0, c1) in getattr(sh, "merged_cells", []):
            ws.merge_cells(start_row=r0 + 1, end_row=r1, start_column=c0 + 1, end_column=c1)
    return wb


def coerce(v):
    if isinstance(v, str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}", v):
        import datetime
        return datetime.datetime.strptime(v, "%Y-%m-%d")
    return v


def set_cell(ws, coord, value):
    from openpyxl.cell.cell import MergedCell
    c = ws[coord]
    if isinstance(c, MergedCell):
        for rng in ws.merged_cells.ranges:
            if coord in rng:
                c = ws.cell(row=rng.min_row, column=rng.min_col)
                break
    c.value = coerce(value)
    return c.coordinate


def fill_xlsx(src, spec, out):
    import copy
    import openpyxl
    from openpyxl.utils.cell import coordinate_from_string, column_index_from_string
    ext = os.path.splitext(src)[1].lower()
    if ext == ".xls":
        wb = xls_to_openpyxl(src)
        print("Luu y: file .xls goc duoc chuyen sang .xlsx, mot phan dinh dang (mau, vien) co the mat.")
    else:
        wb = openpyxl.load_workbook(src, keep_vba=False)
    default = spec.get("sheet") or wb.active.title
    n = 0
    for ref, val in (spec.get("cells") or {}).items():
        sname, coord = split_ref(ref, default)
        if sname not in wb.sheetnames:
            die(f"khong co sheet \"{sname}\"")
        set_cell(wb[sname], coord.upper(), val)
        n += 1
    for block in spec.get("rows") or []:
        ws = wb[block.get("sheet") or default]
        col_l, row0 = coordinate_from_string(block["start"].upper())
        col0 = column_index_from_string(col_l)
        style_row = block.get("copy_style_from_row")
        for i, values in enumerate(block.get("values") or []):
            r = row0 + i
            if block.get("insert") and i > 0:
                ws.insert_rows(r)
            for j, v in enumerate(values):
                cell = ws.cell(row=r, column=col0 + j)
                if style_row:
                    s = ws.cell(row=int(style_row), column=col0 + j)
                    if s.has_style:
                        cell._style = copy.copy(s._style)
                cell.value = coerce(v)
                n += 1
    wb.save(out)
    print(f"Da dien {n} o. File: {rel(out)}")


def set_par_text(p, text):
    runs = p.runs
    if not runs:
        p.add_run(text)
        return
    runs[0].text = text
    for r in runs[1:]:
        r.text = ""


def replace_in_par(p, old, new):
    if old not in p.text:
        return 0
    cnt = 0
    for r in p.runs:
        if old in r.text:
            cnt += r.text.count(old)
            r.text = r.text.replace(old, new)
    if old in p.text:  # cho trong bi chia qua nhieu run: gop lai, giu dinh dang run dau
        cnt += p.text.count(old)
        set_par_text(p, p.text.replace(old, new))
    return cnt


def all_pars(d):
    for p in d.paragraphs:
        yield p
    for t in d.tables:
        for row in t.rows:
            for cell in row.cells:
                for p in cell.paragraphs:
                    yield p
    for s in d.sections:
        for part in (s.header, s.footer):
            for p in part.paragraphs:
                yield p
            for t in part.tables:
                for row in t.rows:
                    for cell in row.cells:
                        for p in cell.paragraphs:
                            yield p


def set_cell_text(cell, text):
    lines = str(text).split("\n")
    pars = cell.paragraphs
    set_par_text(pars[0], lines[0])
    for p in pars[1:]:
        set_par_text(p, "")
    for line in lines[1:]:
        np = cell.add_paragraph(line)
        if pars[0].style is not None:
            np.style = pars[0].style


def fill_docx(src, spec, out):
    import copy
    import docx
    d = docx.Document(src)
    n = 0
    for old, new in (spec.get("replace") or {}).items():
        c = sum(replace_in_par(p, old, str(new)) for p in all_pars(d))
        if not c:
            print(f"Canh bao: khong thay \"{old}\" trong file")
        n += c
    for key, text in (spec.get("paragraphs") or {}).items():
        i = int(str(key).lstrip("Pp"))
        set_par_text(d.paragraphs[i], str(text))
        n += 1
    for key, text in (spec.get("cells") or {}).items():
        m = re.fullmatch(r"T(\d+)R(\d+)C(\d+)", key.upper())
        if not m:
            die("ten o bang phai dang T0R1C2: " + key)
        t, r, c = map(int, m.groups())
        set_cell_text(d.tables[t].cell(r, c), text)
        n += 1
    for block in spec.get("append_rows") or []:
        tb = d.tables[int(block.get("table", 0))]
        tpl = tb.rows[int(block.get("copy_row", -1))]
        for values in block.get("values") or []:
            new_tr = copy.deepcopy(tpl._tr)
            tb._tbl.append(new_tr)
            row = tb.rows[-1]
            for j, v in enumerate(values):
                if j < len(row.cells):
                    set_cell_text(row.cells[j], v)
            n += 1
    d.save(out)
    print(f"Da dien {n} cho. File: {rel(out)}")


def cmd_fill(args):
    if len(args) != 3:
        die("cach dung: fill <file_mau> <spec.json> <file_ra>")
    src = src_path(args[0])
    spec = load_spec(args[1])
    ext = os.path.splitext(src)[1].lower()
    if ext in (".xlsx", ".xlsm", ".xls"):
        fill_xlsx(src, spec, out_path(args[2], [".xlsx"], src))
    elif ext == ".docx":
        fill_docx(src, spec, out_path(args[2], [".docx"], src))
    elif ext == ".doc":
        die("file .doc (Word doi cu) chua dien duoc. Nho chu mo bang Word roi Luu thanh .docx.")
    else:
        die("fill chi ho tro .xlsx, .xls, .docx")


# ---------------------------------------------------------------- create
def md_tables(text):
    """Tach cac bang Markdown | a | b | thanh list cac bang (list dong)."""
    tables, cur = [], []
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("|") and s.endswith("|"):
            cells = [c.strip() for c in s.strip("|").split("|")]
            if all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
                continue
            cur.append(cells)
        elif cur:
            tables.append(cur)
            cur = []
    if cur:
        tables.append(cur)
    return tables


def num(v):
    if not isinstance(v, str):
        return v
    s = v.strip().replace("**", "")
    if re.fullmatch(r"-?\d{1,3}([.,]\d{3})+", s):
        return int(re.sub(r"[.,]", "", s))
    if re.fullmatch(r"-?\d+", s):
        return int(s) if len(s) < 16 else s
    if re.fullmatch(r"-?\d+\.\d+", s):
        return float(s)
    return coerce(s)


def spec_from_input(path):
    ext = os.path.splitext(path)[1].lower()
    raw = open(path, "rb").read().decode("utf-8-sig")
    if ext == ".json":
        return json.loads(raw)
    if ext == ".csv":
        return {"sheets": [{"name": "Sheet1", "rows": list(csv.reader(io.StringIO(raw))), "header": True}], "markdown": None}
    return {"markdown": raw}


def create_xlsx(spec, out):
    import openpyxl
    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
    from openpyxl.utils import get_column_letter
    sheets = spec.get("sheets")
    if not sheets and spec.get("markdown"):
        sheets = [{"name": f"Bang {i + 1}", "rows": t, "header": True} for i, t in enumerate(md_tables(spec["markdown"]))]
    if not sheets:
        die("khong co du lieu: can \"sheets\" trong spec, hoac bang Markdown | a | b |")
    wb = openpyxl.Workbook()
    wb.remove(wb.active)
    thin = Side(style="thin", color="BFBFBF")
    for sh in sheets:
        ws = wb.create_sheet(str(sh.get("name") or "Sheet")[:31])
        r0 = 1
        if sh.get("title"):
            ws.cell(row=1, column=1, value=sh["title"]).font = Font(bold=True, size=14)
            r0 = 3
        rows = sh.get("rows") or []
        for i, row in enumerate(rows):
            for j, v in enumerate(row):
                c = ws.cell(row=r0 + i, column=j + 1, value=num(v))
                c.border = Border(top=thin, bottom=thin, left=thin, right=thin)
                if isinstance(c.value, (int, float)) and abs(c.value) >= 1000:
                    c.number_format = "#,##0"
                if sh.get("header", True) and i == 0:
                    c.font = Font(bold=True, color="FFFFFF")
                    c.fill = PatternFill("solid", fgColor="4472C4")
                    c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        for j in range(max((len(r) for r in rows), default=0)):
            w = max((len(str(r[j])) for r in rows if j < len(r)), default=8)
            ws.column_dimensions[get_column_letter(j + 1)].width = min(60, max(8, w + 2))
        if sh.get("header", True) and rows:
            ws.freeze_panes = ws.cell(row=r0 + 1, column=1)
        for ref, val in (sh.get("cells") or {}).items():
            ws[ref] = num(val)
    wb.save(out)
    print(f"Da tao {len(sheets)} sheet. File: {rel(out)}")


def add_inline(p, text):
    for part in re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*)", text):
        if not part:
            continue
        if part.startswith("**") and part.endswith("**"):
            p.add_run(part[2:-2]).bold = True
        elif part.startswith("*") and part.endswith("*") and len(part) > 2:
            p.add_run(part[1:-1]).italic = True
        else:
            p.add_run(part)


def create_docx(spec, out):
    import docx
    from docx.shared import Pt
    d = docx.Document()
    st = d.styles["Normal"]
    st.font.name = "Times New Roman"
    st.font.size = Pt(12)
    md = spec.get("markdown") or ""
    if spec.get("title"):
        d.add_heading(spec["title"], 0)
    lines = md.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        s = line.strip()
        if s.startswith("|") and s.endswith("|"):
            block = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                block.append(lines[i])
                i += 1
            rows = md_tables("\n".join(block))[0]
            ncol = max(len(r) for r in rows)
            t = d.add_table(rows=len(rows), cols=ncol)
            t.style = "Table Grid"
            for ri, row in enumerate(rows):
                for ci, v in enumerate(row):
                    p = t.cell(ri, ci).paragraphs[0]
                    add_inline(p, v.replace("**", "") if ri == 0 else v)
                    if ri == 0:
                        for r in p.runs:
                            r.bold = True
            continue
        m = re.match(r"^(#{1,4})\s+(.*)", s)
        if m:
            d.add_heading(m.group(2).replace("**", ""), len(m.group(1)))
        elif re.match(r"^[-*+]\s+", s):
            add_inline(d.add_paragraph(style="List Bullet"), re.sub(r"^[-*+]\s+(\[[ xX]\]\s*)?", "", s))
        elif re.match(r"^\d+[.)]\s+", s):
            add_inline(d.add_paragraph(style="List Number"), re.sub(r"^\d+[.)]\s+", "", s))
        elif s in ("---", "***"):
            d.add_page_break()
        elif s:
            add_inline(d.add_paragraph(), s)
        i += 1
    d.save(out)
    print(f"Da tao file Word. File: {rel(out)}")


def cmd_create(args):
    if len(args) != 2:
        die("cach dung: create <spec.json|input.md|input.csv> <file_ra.xlsx|.docx>")
    spec = spec_from_input(src_path(args[0]))
    out = out_path(args[1], [".xlsx", ".docx"])
    if out.lower().endswith(".xlsx"):
        create_xlsx(spec, out)
    else:
        create_docx(spec, out)


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help", "help"):
        print(__doc__)
        return
    cmd, args = sys.argv[1], sys.argv[2:]
    try:
        {"read": cmd_read, "fill": cmd_fill, "create": cmd_create}.get(cmd, lambda a: die("lenh khong hop le: " + cmd))(args)
    except SystemExit:
        raise
    except PermissionError:
        die("khong ghi duoc file (co the file dang mo trong Excel/Word, hay dong lai)")
    except Exception as e:
        die(f"{type(e).__name__}: {e}")


if __name__ == "__main__":
    main()

# -*- coding: utf-8 -*-
"""Widgets and helpers of the datapath videos (D01..D07). Class prefix dp-. Everything numeric is computed here and
checked against the course's own level files (the control table of C04, the stage table of C01).

strip(pfx)            the five stages as boxes. ids: {pfx}-s-<k> box, {pfx}-on-<k> "used" glow (hidden),
                      {pfx}-no-<k> "not used" mark (hidden), {pfx}-d-<k> the one-line job of the stage (hidden),
                      {pfx}-ins the instruction line above (hidden)
dpath(pfx, tags)      the single-cycle datapath as an SVG. Blocks b: pc add4 imem ctl regs sext sl2 badd regdst alusrc alu
                      dmem wb pcsrc and. ids: {pfx}-hb-<b> block glow (hidden), {pfx}-hw-<w> wire glow (hidden),
                      {pfx}-t-<tag> a control-signal tag with its value (hidden)
ctl_table(pfx, rows)  the control-signal table: row k {pfx}-row-<k>, cell {pfx}-c-<k>-<j>, glow {pfx}-hl-<k>-<j>
pipe(pfx, ...)        a pipeline diagram: cell {pfx}-c-<i>-<n> (instruction i, n-th cell of its path), row {pfx}-row-<i>
jbits(pfx, ...)       the 32-bit jump target put together from three pieces: {pfx}-a / -b / -c / -r
addr_list(pfx, ...)   a column of instruction addresses with markers {pfx}-m-<k>
"""
import pathlib, re
import w_mips_enc as mx

_ROOT = pathlib.Path(__file__).resolve().parents[2]
STAGES = ["Fetch", "Decode", "ALU", "Memory", "Write-Back"]
JOBS = ["קוראים את הפקודה", "מפענחים וקוראים אוגרים", "מחשבים או משווים", "זיכרון הנתונים", "כותבים לאוגר"]


def hx(v, n=8):
    return f"0x{v & 0xFFFFFFFF:0{n}X}"


def hs(v):
    """a 32-bit address as speech: digit by digit, leading zero pairs kept (the voice must say what is on screen)"""
    names = {"0": "אפס", "1": "אחת", "2": "שתיים", "3": "שלוש", "4": "ארבע", "5": "חמש", "6": "שש", "7": "שבע", "8": "שמונה",
             "9": "תשע", "A": "אֵיי", "B": "בִּי", "C": "סִי", "D": "דִּי", "E": "אִי", "F": "אֶף"}
    return "הֶקְסָה " + " ".join(names[c] for c in f"{v & 0xFFFFFFFF:08X}")


def hv(v, n=8):
    """a hex value inline (monospace, left to right)"""
    return f'<span class="dp-hex" dir="ltr">{hx(v, n)}</span>'


# ---------------------------------------------------------------- the stage rules (C01 / C02)
def stages_of(alu, mem, wb):
    """Fetch and Decode always; ALU if something is computed or compared; Memory if the data memory is accessed;
    Write-Back if a general register is written. A write to the PC is NOT Write-Back."""
    return ["Fetch", "Decode"] + ["ALU"] * bool(alu) + ["Memory"] * bool(mem) + ["Write-Back"] * bool(wb)


def stages_text(lst):
    return ", ".join(lst)


def _lesson_table():
    t = (_ROOT / "courses/datapath/C01.js").read_text(encoding="utf-8")
    rows = re.findall(r"<tr><td>([^<]+)</td><td>([^<]+)</td></tr>", t)
    return {a: b for a, b in rows}


LESSON = _lesson_table()
assert LESSON["lw"] == stages_text(stages_of(1, 1, 1)) and LESSON["sw"] == stages_text(stages_of(1, 1, 0))
assert LESSON["beq, bne"] == stages_text(stages_of(1, 0, 0)) and LESSON["j"] == stages_text(stages_of(0, 0, 0))
assert LESSON["R-type (add, sub, slt...)"] == stages_text(stages_of(1, 0, 1))
assert LESSON["addi, ori, slti"] == stages_text(stages_of(1, 0, 1))

# ---------------------------------------------------------------- the control table (C04), parsed from the level file
SIGNALS = ["RegDst", "ALUSrc", "MemtoReg", "RegWrite", "MemRead", "MemWrite", "Branch", "Jump", "ALUOp"]


def _ctl_table():
    t = (_ROOT / "courses/datapath/C04.js").read_text(encoding="utf-8")
    head = re.findall(r"<th>([^<]+)</th>", t.split("<tbody>")[0])
    assert head[1:] == SIGNALS, head
    out = {}
    for row in re.findall(r"<tr><td>([^<]+)</td>((?:<td>[^<]*</td>)+)</tr>", t.split("<tbody>")[1]):
        out[row[0]] = dict(zip(SIGNALS, re.findall(r"<td>([^<]*)</td>", row[1])))
    return out


CTRL = _ctl_table()
assert set(CTRL) == {"R-type", "lw", "sw", "beq"}
assert CTRL["lw"]["MemtoReg"] == "1" and CTRL["sw"]["RegDst"] == "X" and CTRL["beq"]["ALUOp"] == "01"


# ---------------------------------------------------------------- stage strip
def strip(pfx, ins=None):
    o = [f'<div class="dp-strip" id="{pfx}" dir="ltr">']
    if ins is not None:
        o.append(f'<div class="dp-ins h" id="{pfx}-ins">{ins}</div>')
    o.append('<div class="dp-row">')
    for k, (n, j) in enumerate(zip(STAGES, JOBS)):
        if k:
            o.append('<i class="dp-ar">&#8594;</i>')
        o.append(f'<div class="dp-stw"><div class="dp-st" id="{pfx}-s-{k}"><b>{n}</b>'
                 f'<i class="dp-on h" id="{pfx}-on-{k}"></i><i class="dp-no h" id="{pfx}-no-{k}"></i></div>'
                 f'<div class="dp-job h" id="{pfx}-d-{k}">{j}</div></div>')
    o.append("</div></div>")
    return "".join(o)


def show_stages(pfx, lst):
    """the ids that mark a set of stages as used / not used (for show())"""
    on = [f"{pfx}-on-{k}" for k, n in enumerate(STAGES) if n in lst]
    off = [f"{pfx}-no-{k}" for k, n in enumerate(STAGES) if n not in lst]
    return on, off


# ---------------------------------------------------------------- the datapath picture
BLK = {  # name: (x, y, w, h, label)
    "pc": (20, 250, 60, 70, "PC"), "add4": (110, 50, 70, 70, "Add"), "imem": (130, 235, 110, 110, "Instruction\nmemory"),
    "ctl": (350, 150, 110, 50, "Control"), "regs": (350, 230, 120, 150, "Registers"), "sext": (350, 490, 80, 45, "Sign\nextend"),
    "sl2": (505, 95, 70, 40, "&lt;&lt; 2"), "badd": (610, 70, 80, 80, "Add"), "alu": (600, 250, 90, 140, "ALU"),
    "dmem": (760, 250, 110, 150, "Data\nmemory"), "and": (780, 170, 50, 45, "AND"),
    "regdst": (300, 395, 26, 70, ""), "alusrc": (522, 310, 28, 90, ""), "wb": (930, 300, 28, 100, ""),
    "pcsrc": (880, 40, 28, 100, ""),
}
WIRE = {
    "pc_imem": [(80, 285), (130, 285)], "pc_add4": [(100, 285), (100, 100), (110, 100)],
    "add4_out": [(180, 85), (200, 85)], "pc4_mux": [(200, 85), (200, 58), (880, 58)], "pc4_badd": [(200, 85), (610, 85)],
    "imem_bus": [(240, 285), (270, 285)], "bus": [(270, 175), (270, 512)],
    "bus_ctl": [(270, 175), (350, 175)], "bus_regs": [(270, 285), (350, 285)],
    "bus_rt": [(270, 415), (300, 415)], "bus_rd": [(270, 445), (300, 445)], "bus_sext": [(270, 512), (350, 512)],
    "regdst_regs": [(326, 430), (380, 430), (380, 380)],
    "rd1": [(470, 270), (600, 270)], "rd2": [(470, 345), (522, 345)],
    "sext_alusrc": [(430, 512), (495, 512), (495, 380), (522, 380)], "sext_sl2": [(495, 380), (495, 115), (505, 115)],
    "sl2_badd": [(575, 115), (595, 115), (595, 135), (610, 135)], "badd_mux": [(690, 110), (880, 110)],
    "alusrc_alu": [(550, 355), (600, 355)],
    "rd2_dmem": [(510, 345), (510, 440), (735, 440), (735, 345), (760, 345)],
    "alu_dmem": [(690, 330), (725, 330), (725, 295), (760, 295)],
    "alu_wb": [(725, 330), (725, 415), (905, 415), (905, 328), (930, 328)], "dmem_wb": [(870, 375), (930, 375)],
    "wb_regs": [(958, 350), (985, 350), (985, 570), (455, 570), (455, 380)],
    "zero": [(690, 270), (745, 270), (745, 203), (780, 203)], "branch": [(460, 175), (760, 175), (760, 182), (780, 182)],
    "and_mux": [(830, 192), (894, 192), (894, 140)], "pcsrc_pc": [(908, 90), (930, 90), (930, 20), (50, 20), (50, 250)],
}
TAGPOS = {  # tag name: (x, y, anchor)
    "RegDst": (285, 484, "start"), "ALUSrc": (536, 300, "middle"), "MemtoReg": (944, 292, "middle"),
    "RegWrite": (410, 222, "middle"), "MemRead": (815, 242, "middle"), "MemWrite": (815, 462, "middle"),
    "ALUOp": (645, 410, "middle"), "Branch": (805, 164, "middle"), "PCSrc": (918, 160, "start"), "Zero": (745, 244, "middle"),
}


def _poly(pts):
    return " ".join(f"{x},{y}" for x, y in pts)


def dpath(pfx, tags=None):
    """tags: {tag name: text shown when revealed}, e.g. {"RegDst": "RegDst = 0"}"""
    tags = tags or {}
    o = [f'<svg class="dp-svg" id="{pfx}" viewBox="0 0 1010 590" width="1010" height="590" xmlns="http://www.w3.org/2000/svg">']
    for n, pts in WIRE.items():
        o.append(f'<polyline class="dp-w" id="{pfx}-w-{n}" points="{_poly(pts)}"/>')
    for n, pts in WIRE.items():
        o.append(f'<polyline class="dp-hw h" id="{pfx}-hw-{n}" points="{_poly(pts)}"/>')
    for n, (x, y, w, h, lab) in BLK.items():
        rx = 10 if w > 40 else 6
        o.append(f'<rect class="dp-b{" dp-mx" if not lab and n not in ("pc",) else ""}" id="{pfx}-b-{n}" x="{x}" y="{y}" '
                 f'width="{w}" height="{h}" rx="{rx}"/>')
        o.append(f'<rect class="dp-hb h" id="{pfx}-hb-{n}" x="{x - 4}" y="{y - 4}" width="{w + 8}" height="{h + 8}" rx="{rx + 3}"/>')
        for i, line in enumerate(lab.split("\n") if lab else []):
            ly = y + h / 2 + (i - (len(lab.split("\n")) - 1) / 2) * 24 + 8
            o.append(f'<text class="dp-bl" x="{x + w / 2}" y="{ly}" text-anchor="middle">{line}</text>')
    for n, txt in (("regdst", "RegDst"), ("alusrc", "ALUSrc"), ("wb", "MemtoReg"), ("pcsrc", "PCSrc")):
        x, y, w, h, _ = BLK[n]
        o.append(f'<text class="dp-mn" x="{x + w / 2}" y="{y + 20}" text-anchor="middle">0</text>'
                 f'<text class="dp-mn" x="{x + w / 2}" y="{y + h - 8}" text-anchor="middle">1</text>')
    for name, txt in tags.items():
        x, y, a = TAGPOS[name]
        wd = 12.5 * len(txt) + 14
        rx = x - wd / 2 if a == "middle" else x - 6
        o.append(f'<g class="dp-t h" id="{pfx}-t-{name}"><rect x="{rx}" y="{y - 20}" width="{wd}" height="28" rx="8"/>'
                 f'<text x="{x}" y="{y}" text-anchor="{a}">{txt}</text></g>')
    o.append("</svg>")
    return "".join(o)


# ---------------------------------------------------------------- control table
def ctl_table(pfx, rows, hidden=False, ths=None):
    """rows: list of instruction names (keys of CTRL) or (label, dict)"""
    head = "".join(f"<th>{s}</th>" for s in SIGNALS)
    body = []
    for k, row in enumerate(rows):
        label, vals = (row, CTRL[row]) if isinstance(row, str) else row
        tds = []
        for j, s in enumerate(SIGNALS):
            v = vals[s]
            tds.append(f'<td class="{"dp-x" if v == "X" else ""}"><span id="{pfx}-v-{k}-{j}">{v}</span>'
                       f'<i class="dp-hl h" id="{pfx}-hl-{k}-{j}"></i></td>')
        hid = (k in hidden) if isinstance(hidden, (set, frozenset, tuple, list)) else bool(hidden)
        body.append(f'<tr id="{pfx}-row-{k}" class="{"h" if hid else ""}"><th class="dp-rn" dir="ltr">{label}</th>{"".join(tds)}</tr>')
    return (f'<table class="dp-ct" id="{pfx}" dir="ltr"><thead><tr><th></th>{head}</tr></thead><tbody>{"".join(body)}</tbody></table>')


# ---------------------------------------------------------------- pipeline
PSTAGES = ["IF", "ID", "EX", "MEM", "WB"]


def schedule(n, stall_before=None):
    """in-order 5-stage pipeline. stall_before = {i: k}: instruction i waits k extra cycles in ID (and i+1 in IF).
    returns per instruction a list of (stage, cycle, is_bubble) and the total number of cycles."""
    stall_before = stall_before or {}
    out, start = [], 1
    for i in range(n):
        k_prev = stall_before.get(i - 1, 0)
        k = stall_before.get(i, 0)
        cells, c = [], start
        for rep in range(1 + k_prev):
            cells.append(("IF", c, rep > 0))
            c += 1
        id_c = c
        for rep in range(1 + k):
            cells.append(("ID", c, rep > 0))
            c += 1
        for s in ("EX", "MEM", "WB"):
            cells.append((s, c, False))
            c += 1
        out.append(cells)
        start = start + 1 + k_prev                   # the next instruction enters IF when this one leaves IF
    total = max(cl[1] for cells in out for cl in cells)
    return out, total


def pipe(pfx, labels, stall_before=None, cw=62, fs=22):
    sch, total = schedule(len(labels), stall_before)
    o = [f'<div class="dp-pipe" id="{pfx}" dir="ltr" style="--cw:{cw}px;font-size:{fs}px">']
    o.append('<div class="dp-prow dp-phead"><span class="dp-plab"></span>' +
             "".join(f'<span class="dp-pc">{c}</span>' for c in range(1, total + 1)) + "</div>")
    for i, (lab, cells) in enumerate(zip(labels, sch)):
        row = [f'<span class="dp-plab" dir="ltr">{lab}</span>']
        by = {c: (s, bub) for s, c, bub in cells}
        for c in range(1, total + 1):
            if c in by:
                s, bub = by[c]
                n = [k for k, (ss, cc, bb) in enumerate(cells) if cc == c][0]
                row.append(f'<span class="dp-pc dp-cell dp-s-{s}{" dp-bub" if bub else ""} h" id="{pfx}-c-{i}-{n}">'
                           f'{"stall" if bub else s}</span>')
            else:
                row.append('<span class="dp-pc"></span>')
        o.append(f'<div class="dp-prow" id="{pfx}-row-{i}">{"".join(row)}</div>')
    o.append("</div>")
    return "".join(o), sch, total


# ---------------------------------------------------------------- jump target
def jtarget(pc, field):
    """the MIPS j target: top 4 bits of PC+4, the 26-bit field, then 00"""
    return ((pc + 4) & 0xF0000000) | ((field & 0x3FFFFFF) << 2)


def jbits(pfx, pc, field):
    p4 = (pc + 4) & 0xFFFFFFFF
    top = f"{p4 >> 28:04b}"
    mid = f"{field & 0x3FFFFFF:026b}"
    t = jtarget(pc, field)
    assert f"{t:032b}" == top + mid + "00"
    mid_g = " ".join(mid[i:i + 4] if i + 4 <= 26 else mid[i:] for i in range(0, 26, 4))
    return (f'<div class="dp-jb" id="{pfx}" dir="ltr">'
            f'<div class="dp-jr"><span class="dp-jn">PC+4</span><span class="dp-jv">{hx(p4)}</span></div>'
            f'<div class="dp-jr"><span class="dp-jp dp-ja h" id="{pfx}-a"><i>4 bits</i><b>{top}</b></span>'
            f'<span class="dp-jp dp-jb2 h" id="{pfx}-b"><i>26 bits</i><b>{mid_g}</b></span>'
            f'<span class="dp-jp dp-jc h" id="{pfx}-c"><i>2 bits</i><b>00</b></span></div>'
            f'<div class="dp-jr h" id="{pfx}-r"><span class="dp-jn">target</span><span class="dp-jv">{hx(t)}</span></div></div>')


# ---------------------------------------------------------------- address list
def addr_list(pfx, base, n, rows=None, marks=None):
    """n consecutive instruction addresses from base; rows = {k: text of the instruction}.
    markers {pfx}-m-<k> (hidden): put any html in with marks={k: html} via addr_marks()"""
    o = [f'<div class="dp-al" id="{pfx}" dir="ltr">']
    for k in range(n):
        txt = (rows or {}).get(k, "&hellip;")
        o.append(f'<div class="dp-ar2" id="{pfx}-r-{k}"><span class="dp-aa">{hx(base + 4 * k)}</span>'
                 f'<span class="dp-ai">{txt}</span><span class="dp-am h" id="{pfx}-m-{k}">{(marks or {}).get(k, "")}</span></div>')
    o.append("</div>")
    return "".join(o)


def check_says(video):
    """no Latin letter may reach the voice"""
    for S in video.scenes:
        for p in S.phrases:
            assert not re.search(r"[A-Za-z]|&#", p.say), f"[{S.key}] Latin in speech: {p.say}"


# ---------------------------------------------------------------- script helpers

_SAY = {"rs": "אָר אֶס", "rt": "אָר טִי", "rd": "אָר דִּי", "imm": "אִימִידְיֵאט", "sext": "סַיין אֶקְסְטֶנְד",
        "lui": "אֵל יוּ אַיי", "ori": "אוֹרִי", "andi": "אֶנְדִי", "nor": "נוֹר", "or": "אוֹר", "and": "אֶנְד",
        "j": "גֶ'יי", "jr": "גֶ'יי אָר", "bltz": "בִּי אֶל טִי זִי", "bgtz": "בִּי גִי טִי זִי", "ldpc": "אֶל דִּי פִּי סִי",
        "R": "אָר", "I": "אַיי", "J": "גֶ'יי", "push": "פּוּשׁ", "st0": "אֶס טִי אפס", "clr": "קְלִיר", "x": "אִקְס", "X": "אִקְס"}
_TOK = re.compile(r"(?<![\w&#;])(" + "|".join(sorted(map(re.escape, _SAY), key=len, reverse=True)) + r")(?![\w])")


def spoken(sub):
    """a subtitle -> speech text: the field names and the few instruction names that the lexicon leaves out"""
    return _TOK.sub(lambda m: _SAY[m.group(1)], sub)


def Q(sub, say=None, do=(), hold=0.0):
    from vid import P
    return P(sub, say=spoken(sub if say is None else say), do=do, hold=hold)


def ltr(t):
    return f'<span dir="ltr" style="unicode-bidi:isolate">{t}</span>'


def stage_opts(lists, letters=None):
    """[(oid, [stage names])] -> options html pairs"""
    return [(oid, ltr(stages_text(l))) for oid, l in lists]

# -*- coding: utf-8 -*-
"""MIPS instruction-word widgets for the mips_enc videos (M01..M08), plus the helpers every script asserts with.
Class prefix me-. The assembler/disassembler is the course checker (tools/verify/needhelp/mips_enc/mips.py),
loaded by path so it never clashes with the videos/mips_enc folder.

word(pfx, w, fmt, values=None) ids (all hidden at start):
  {pfx}-h-<k>       hex digit k (0 = leftmost) over its nibble
  {pfx}-n-<k>       the 4 bits of nibble k            (decoding: hex -> bits)
  {pfx}-fb-<name>   the bits of field <name>          (encoding: field -> bits). Never show both kinds at once.
  {pfx}-ns          thin separators between the nibbles
  {pfx}-f-<name>    colour band of the field behind its bits
  {pfx}-l-<name>    bracket + field name under the bits
  {pfx}-v-<name>    the field's value under its name (html from values=)
  {pfx}-r-<name>    a ring around the field
formats(pfx): the three formats as rows of boxes; ids {pfx}-R / -I / -J, {pfx}-ix (bit numbers).
asm(pfx, text, tags): an assembly line, token k = {pfx}-a<k>, its role tag under it = {pfx}-g<k>.
"""
import importlib.util, json, pathlib, re

_ROOT = pathlib.Path(__file__).resolve().parents[2]
_spec = importlib.util.spec_from_file_location("me_mips_checker", _ROOT / "tools/verify/needhelp/mips_enc/mips.py")
mips = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(mips)
assemble, disassemble, NAMES, REG, RFUNCT, IOP, s16 = (mips.assemble, mips.disassemble, mips.NAMES, mips.REG,
                                                        mips.RFUNCT, mips.IOP, mips.s16)
M32 = 0xFFFFFFFF

FMT = {"R": [("op", 6), ("rs", 5), ("rt", 5), ("rd", 5), ("shamt", 5), ("funct", 6)],
       "I": [("op", 6), ("rs", 5), ("rt", 5), ("imm", 16)],
       "J": [("op", 6), ("target", 26)]}
COL = {"op": "op", "rs": "rs", "rt": "rt", "rd": "rd", "shamt": "sh", "funct": "fn", "imm": "im", "target": "tg"}


def fmt_of(w):
    op = w >> 26
    return "R" if op == 0 else ("J" if op in (2, 3) else "I")


def fields(w, fmt=None):
    """{name: (value, bitstring)} in order"""
    fmt = fmt or fmt_of(w)
    b, i, out = f"{w:032b}", 0, {}
    for n, k in FMT[fmt]:
        out[n] = (int(b[i:i + k], 2), b[i:i + k])
        i += k
    return out


def pack(fmt, **v):
    w, sh = 0, 32
    for n, k in FMT[fmt]:
        sh -= k
        assert 0 <= v.get(n, 0) < 2 ** k, (n, v.get(n))
        w |= v.get(n, 0) << sh
    return w


def hx(w, n=8):
    return f"0x{w:0{n}X}"


def bits(w):
    return f"{w:032b}"


def nib(b):
    """'0000001000110010' -> '0000 0010 0011 0010'"""
    return " ".join(b[i:i + 4] for i in range(0, len(b), 4))


def regnum(name):
    return REG[name.lstrip("$")] if not name.lstrip("$").isdigit() else int(name.lstrip("$"))


# ---------------------------------------------------------------- html bits
def esc(s):
    return s.replace("$", "&#36;")


def r(name):
    """a register name inline: $t3 (the $ as an entity, so it never opens TeX)"""
    return f'<span class="me-tok" dir="ltr">&#36;{name.lstrip("$")}</span>'


def R(name):
    """a register name inside a SUBTITLE (no html: tags count toward the subtitle length): LRM keeps the $ on the left"""
    return "‎&#36;" + name.lstrip("$")


def code(text):
    """an assembly fragment inline, e.g. code('sub $t1, $s2, $t0')"""
    return f'<span class="me-tok" dir="ltr">{esc(text)}</span>'


def bank_opt(value):
    """a bank option value like '`and $t8, $gp $t3`' or '0x22D8FEB3' as inline code html (shown as the exam wrote it)"""
    v = value.strip().strip("`").replace("\\", "")
    return f'<span class="me-tok" dir="ltr">{esc(v)}</span>'


def asm(pfx, text, tags=None):
    """a big assembly line. tags: {k: label} role shown under token k (0 = mnemonic)"""
    op, _, rest = text.partition(" ")
    toks = [op] + [t.strip() for t in rest.split(",")] if rest else [op]
    o = [f'<div class="me-asm" id="{pfx}" dir="ltr">']
    for k, t in enumerate(toks):
        sep = "" if k == 0 else ("," if k > 1 else "")
        tag = (f'<i class="me-gtag h" id="{pfx}-g{k}">{(tags or {})[k]}</i>' if k in (tags or {}) else "")
        o.append(f'{sep}<span class="me-at" id="{pfx}-a{k}">{esc(t)}{tag}</span>')
    o.append("</div>")
    return "".join(o)


PITCH, CELL = 30, 26


def _x(i):
    return i * PITCH


WIDTH = _x(31) + CELL


def word(pfx, w, fmt=None, values=None, names=None):
    fmt = fmt or fmt_of(w)
    b, h = bits(w), f"{w:08X}"
    values, names = values or {}, names or {}
    o = [f'<div class="me-word" id="{pfx}" style="width:{WIDTH}px" dir="ltr">']
    for k in range(8):
        x = _x(4 * k)
        o.append(f'<span class="me-hex h" id="{pfx}-h-{k}" style="left:{x}px;width:{_x(4 * k + 3) + CELL - x}px">{h[k]}</span>')
    o.append(f'<span class="me-ns h" id="{pfx}-ns">' + "".join(
        f'<i style="left:{_x(4 * k) - 3}px"></i>' for k in range(1, 8)) + "</span>")
    i = 0
    spans = []
    for n, k in FMT[fmt]:
        spans.append((n, i, i + k - 1))
        i += k
    for n, a, z in spans:
        o.append(f'<span class="me-band me-c-{COL[n]} h" id="{pfx}-f-{n}" style="left:{_x(a) - 2}px;width:{_x(z) + CELL - _x(a) + 4}px"></span>')
    for k in range(8):
        cells = "".join(f'<span class="me-bit" style="left:{_x(4 * k + j)}px">{b[4 * k + j]}</span>' for j in range(4))
        o.append(f'<span class="me-bits h" id="{pfx}-n-{k}">{cells}</span>')
    for n, a, z in spans:
        cells = "".join(f'<span class="me-bit" style="left:{_x(j)}px">{b[j]}</span>' for j in range(a, z + 1))
        o.append(f'<span class="me-bits h" id="{pfx}-fb-{n}">{cells}</span>')
    for n, a, z in spans:
        x0, x1 = _x(a), _x(z) + CELL
        st = f'left:{x0}px;width:{x1 - x0}px'
        o.append(f'<span class="me-ring h" id="{pfx}-r-{n}" style="left:{x0 - 6}px;width:{x1 - x0 + 12}px"></span>')
        o.append(f'<span class="me-lab me-c-{COL[n]} h" id="{pfx}-l-{n}" style="{st}"><i></i><b>{names.get(n, n)}</b></span>')
        if n in values:
            o.append(f'<span class="me-val h" id="{pfx}-v-{n}" style="{st}">{values[n]}</span>')
    o.append("</div>")
    return "".join(o)


def formats(pfx, hidden=True):
    """R / I / J as rows of field boxes, widths to scale (bit pitch 30 px)"""
    hc = " h" if hidden else ""
    o = [f'<div class="me-fmts" dir="ltr">']
    ix = "".join(f'<span style="left:{_x(31 - n) + (0 if n in (31,) else 0)}px">{n}</span>'
                 for n in (31, 26, 25, 21, 20, 16, 15, 11, 10, 6, 5, 0))
    o.append(f'<div class="me-fix{hc}" id="{pfx}-ix" style="width:{WIDTH}px">{ix}</div>')
    for f in "RIJ":
        o.append(f'<div class="me-frow{hc}" id="{pfx}-{f}"><b class="me-fname">{f}</b><div class="me-fbox" style="width:{WIDTH}px">')
        i = 0
        for n, k in FMT[f]:
            o.append(f'<span class="me-fld me-c-{COL[n]}" style="left:{_x(i)}px;width:{_x(i + k - 1) + CELL - _x(i)}px">'
                     f'<b>{n}</b><i>{k}</i></span>')
            i += k
        o.append("</div></div>")
    o.append("</div>")
    return "".join(o)


def table(pfx, head, rows, cls="", hidden=True):
    """a simple table; row k has id {pfx}-row-<k> (hidden unless hidden=False), head is always shown"""
    th = "".join(f"<th>{c}</th>" for c in head)
    tr = "".join(f'<tr id="{pfx}-row-{k}" class="{'h' if hidden else ''}">' + "".join(f"<td>{c}</td>" for c in row) + "</tr>"
                 for k, row in enumerate(rows))
    return f'<table class="me-tbl {cls}" id="{pfx}"><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>'


# ---------------------------------------------------------------- freshness: never show a quiz item's word/instruction
_ASM = re.compile(r"\b(add|sub|and|or|xor|slt|addi|ori|lw|sw|lui)\s+\\?\$[^`\"\n]*")


def quiz_material():
    """(hex words, encoded instructions) that appear anywhere in the mips_enc level files or in a quiz bank item"""
    import sys
    sys.path.insert(0, str(_ROOT / "videos"))
    import app_config
    texts = [f.read_text(encoding="utf-8") for f in sorted((_ROOT / "courses/mips_enc").glob("C*.js"))]
    bank = json.loads((_ROOT / "questions.json").read_text(encoding="utf-8"))
    bank = {q["id"]: q for q in (bank["questions"] if isinstance(bank, dict) else bank)}
    for i in app_config.quiz_ids():
        q = bank[i]
        texts.append(q["question"] + "\n" + "\n".join(o["value"] for o in q["options"]))
    words, ins = set(), set()
    for t in texts:
        t = t.replace("\\\\$", "$").replace("\\$", "$")
        words |= {int(m, 16) for m in re.findall(r"0[xX]([0-9A-Fa-f]{8})\b", t)}
        for m in _ASM.finditer(t):
            line = re.sub(r"\s+", " ", m.group(0)).strip()
            line = re.sub(r"\$(\w+) \$", r"$\1, $", line)
            try:
                ins.add(assemble(line))
            except Exception:
                pass
    return words, ins


_QM = None


def assert_fresh(*items):
    """items: 32-bit words or assembly lines (no branches) the video shows as worked examples / results"""
    global _QM
    if _QM is None:
        _QM = quiz_material()
    words, ins = _QM
    for it in items:
        w = assemble(it) if isinstance(it, str) else it
        assert w not in words and w not in ins, f"quiz material shown: {it} = {hx(w)}"


def check_says(video):
    """no Latin letter may reach the voice"""
    for S in video.scenes:
        for p in S.phrases:
            assert not re.search(r"[A-Za-z]|&#", p.say), f"[{S.key}] Latin in speech: {p.say}"

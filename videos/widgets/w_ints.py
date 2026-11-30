# -*- coding: utf-8 -*-
"""Widgets and exact helpers for the ints videos (N01..N08): positional notation, base conversion, grouping digits,
fixed point, two's complement and the adder. Class prefix ints-. Every number drawn is computed here.

place(pfx, digits, wl, prods, total)   digits over their weights: ids {pfx}-d-i digit (visible), {pfx}-w-i weight,
                                       {pfx}-p-i product (hidden), {pfx}-r-i ring (hidden), {pfx}-sum the total (hidden)
divs(pfx, n, b)                        repeated division by b: {pfx}-r-k line k, {pfx}-o-k remainder k in the result
mults(pfx, x, b, k)                    repeated multiplication of a fraction: {pfx}-r-k line k, {pfx}-o-k digit k
ruler(pfx, units, top=, bottom=, ub=)  one row of unit digits, groups of them over (top) and under (bottom) as digits
                                       of a bigger base: {pfx}-T-j / {pfx}-B-j group j, {pfx}-pl-i / {pfx}-pr-i padding
adder(pfx, a, b, cin)                  column addition: {pfx}-c-p carry into bit p (p = n: carry out), {pfx}-s-p result bit,
                                       {pfx}-sg a ring on the three sign bits, {pfx}-k a ring on the two carries at the MSB
nline(pfx, lsb, x, ...)                a number line with ticks every LSB: truncation / rounding of x
hexmap(), codes(pfx, strs)             the 16 hex digits with their bits; a row of bit strings
"""
import itertools
import math
import pathlib
import re
import sys
from fractions import Fraction as Fr

_ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(_ROOT / "videos"))
import lexicon  # noqa: E402

DIG = "0123456789ABCDEF"
SUBS = str.maketrans("0123456789", "₀₁₂₃₄₅₆₇₈₉")


# ---------------------------------------------------------------- exact arithmetic
def val(s, b):
    """value of a digit string in base b, optional point: val('11.01', 2) == 13/4"""
    i, _, f = s.partition(".")
    v = Fr(int(i, b) if i else 0)
    for k, d in enumerate(f, 1):
        v += Fr(int(d, b), b ** k)
    return v


def to_base(n, b):
    assert n >= 0
    s = ""
    while n:
        s = DIG[n % b] + s
        n //= b
    return s or "0"


def frac_digits(x, b, k):
    """first k digits of the fraction x (0 <= x < 1) in base b, by repeated multiplication"""
    out = ""
    for _ in range(k):
        x *= b
        d = int(x)
        out += DIG[d]
        x -= d
    return out, x


def rep(p, b):
    """value of [0.(p)(p)...]_b right after the point"""
    return Fr(int(p, b), b ** len(p) - 1)


def rep_after(pre, p, b):
    """[0.<pre>(p)(p)...]_b"""
    return val("0." + pre, b) + rep(p, b) / b ** len(pre)


def tc(bits):
    """two's complement value of a bit string, optional point"""
    i, _, f = bits.partition(".")
    n = len(i)
    v = Fr(int(i + f, 2), 2 ** len(f))
    return v - (2 ** n if i[0] == "1" else 0)


def tc_bits(x, n, m):
    """x (exactly representable) as [n.m] two's complement"""
    x = Fr(x)
    assert (x * 2 ** m).denominator == 1 and -2 ** (n - 1) <= x <= 2 ** (n - 1) - Fr(1, 2 ** m)
    u = int(x * 2 ** m) % 2 ** (n + m)
    s = format(u, f"0{n + m}b")
    return s[:n] + ("." + s[n:] if m else "")


def flip(bits):
    return "".join("1" if c == "0" else "0" if c == "1" else c for c in bits)


def fmt(x):
    """a Fraction as a short decimal when it terminates, else a/b"""
    x = Fr(x)
    d = x.denominator
    while d % 2 == 0:
        d //= 2
    while d % 5 == 0:
        d //= 5
    if d != 1:
        return f"{x.numerator}/{x.denominator}"
    s = f"{float(x):.10f}".rstrip("0").rstrip(".")
    return s


def ovf(a, b, op="+", n=8):
    r = tc(a) + tc(b) if op == "+" else tc(a) - tc(b)
    return not (-2 ** (n - 1) <= r <= 2 ** (n - 1) - 1)


# ---------------------------------------------------------------- speech helpers (no Latin letters may reach the voice)
HEXN = {"A": "אֵיי", "B": "בִּי", "C": "סִי", "D": "דִּי", "E": "אִי", "F": "אֶף"}


def sp(s):
    """a digit string spoken digit by digit: '1011' -> 'אחת אפס אחת אחת', '3A.5' -> 'שלוש אֵיי נקודה חמש'"""
    out = []
    for c in s:
        if c == ".":
            out.append("נקודה")
        elif c in lexicon.DIGIT:
            out.append(lexicon.DIGIT[c])
        elif c.upper() in HEXN:
            out.append(HEXN[c.upper()])
        elif c == "-":
            out.append("מינוס")
    return " ".join(out)


def check_says(video):
    for S in video.scenes:
        for p in S.phrases:
            assert not re.search(r"[A-Za-z]|&#", p.say), f"[{S.key}] Latin in speech: {p.say}"


# ---------------------------------------------------------------- freshness: never show a quiz item's numbers
def _corpus():
    import json
    import app_config
    texts = [f.read_text(encoding="utf-8") for f in sorted((_ROOT / "courses/ints").glob("C*.js"))]
    bank = json.loads((_ROOT / "questions.json").read_text(encoding="utf-8"))
    bank = {q["id"]: q for q in (bank["questions"] if isinstance(bank, dict) else bank)}
    for i in app_config.quiz_ids():
        q = bank[i]
        texts.append(q["question"] + "\n" + "\n".join(o["value"] for o in q["options"]))
    t = "\n".join(texts)
    t = t.replace("\\,", "").replace("\\ ", "").replace("\\!", "")
    return re.sub(r"[ \t]+", "", t)


_C = None


def assert_fresh(*tokens):
    """tokens: digit strings (numerals, bit strings, 'A3.5' …) shown as worked examples: none may occur in a level
    file of the course or in a quiz/boss bank item"""
    global _C
    if _C is None:
        _C = _corpus()
    for t in tokens:
        t = t.replace(" ", "")
        assert not re.search(r"(?<![0-9A-Fa-f])" + re.escape(t) + r"(?![0-9A-Fa-f])", _C), f"quiz material shown: {t}"


# ---------------------------------------------------------------- html bits
def tex_num(s, b):
    """[1222]_{4} as TeX"""
    return f"[{s}]_{{{b}}}"


def mono(s, cls=""):
    return f'<span class="ints-mono {cls}" dir="ltr">{s}</span>'


def codes(pfx, strs, hidden=False):
    """bit strings in boxes, one per row: ids {pfx}-s-k"""
    h = " h" if hidden else ""
    return ('<div class="ints-codes" dir="ltr">'
            + "".join(f'<div class="ints-code{h}" id="{pfx}-s-{k}">{s}</div>' for k, s in enumerate(strs)) + "</div>")


def place(pfx, digits, wl, prods, total=None, point=None, tag=None, cp=False):
    """digits: list of str. wl: weight as TeX (list). prods: product as TeX (list). point: draw a '.' after column i."""
    cols = []
    for i, d in enumerate(digits):
        cols.append(f'<div class="ints-pc"><i class="ints-ring h" id="{pfx}-r-{i}"></i>'
                    f'<span class="ints-dg" id="{pfx}-d-{i}">{d}</span>'
                    f'<span class="ints-wt h" id="{pfx}-w-{i}">${wl[i]}$</span>'
                    f'<span class="ints-pr h" id="{pfx}-p-{i}">${prods[i]}$</span></div>')
        if point is not None and i == point:
            cols.append('<div class="ints-pt">.</div>')
    t = f'<div class="ints-sum h" id="{pfx}-sum">${total}$</div>' if total else ""
    tg = f'<span class="ints-tag">{tag}</span>' if tag else ""
    return f'<div class="ints-pl{" ints-cp" if cp else ""}" id="{pfx}" dir="ltr"><div class="ints-prow">{"".join(cols)}{tg}</div>{t}</div>'


def divs(pfx, n, b):
    """repeated division of n by b: lines '347 = 6 · 57 + 5' and the result with each remainder in its place"""
    rows, rems, q = [], [], n
    while q:
        qq, r = divmod(q, b)
        rows.append(f'<div class="ints-dv h" id="{pfx}-r-{len(rems)}">{q} = {b} · {qq} + <b>{DIG[r]}</b></div>')
        rems.append(DIG[r])
        q = qq
    k = len(rems)
    out = "".join(f'<span class="ints-od h" id="{pfx}-o-{i}">{rems[i]}</span>' for i in range(k - 1, -1, -1))
    return (f'<div class="ints-dvs" dir="ltr">{"".join(rows)}'
            f'<div class="ints-out" id="{pfx}-out">[{out}]<sub>{b}</sub></div></div>'), "".join(reversed(rems))


def mults(pfx, x, b, k):
    """repeated multiplication of the fraction x by b: '0.6875 × 2 = 1.375', the integer part is the digit"""
    rows, ds, cur = [], "", Fr(x)
    for i in range(k):
        p = cur * b
        d = int(p)
        rows.append(f'<div class="ints-dv h" id="{pfx}-r-{i}">{fmt(cur)} × {b} = <b>{d}</b>{fmt(p - d)[1:] if p != d else ""}'
                    f'{"" if p != d else ""}</div>')
        ds += DIG[d]
        cur = p - d
        if cur == 0:
            break
    k = len(ds)
    out = "".join(f'<span class="ints-od h" id="{pfx}-o-{i}">{ds[i]}</span>' for i in range(k))
    return (f'<div class="ints-dvs" dir="ltr">{"".join(rows)}'
            f'<div class="ints-out" id="{pfx}-out">[0.{out}]<sub>{b}</sub></div></div>'), ds


PITCH, CW = 50, 44


def ruler(pfx, units, top=None, bottom=None, ub=2, pad_hidden=True, units_hidden=False):
    """units: digits of base ub with an optional point. top/bottom = (k, label_base) groups of k units, aligned from
    the point outwards; the label is the group's value as one digit of base ub**k. Returns html."""
    ip, _, fp_ = units.partition(".")
    ks = [r[0] for r in (top, bottom) if r]
    PL = max([(-len(ip)) % k for k in ks] + [0]) if ip else 0
    PR = max([(-len(fp_)) % k for k in ks] + [0]) if fp_ else 0
    cells = [("p", "0", f"pl-{i}") for i in range(PL)] + [("u", c, f"u-{i}") for i, c in enumerate(ip)]
    if fp_:
        cells.append(("pt", ".", "pt"))
    cells += [("u", c, f"u-{len(ip) + i}") for i, c in enumerate(fp_)] + [("p", "0", f"pr-{i}") for i in range(PR)]
    xs, x = [], 0
    for kind, _, _ in cells:
        xs.append(x)
        x += (22 if kind == "pt" else PITCH)
    width = x - (PITCH - CW)
    o = [f'<div class="ints-rl" id="{pfx}" dir="ltr" style="width:{width}px">']
    for (kind, c, cid), xx in zip(cells, xs):
        if kind == "pt":
            o.append(f'<span class="ints-rpt" style="left:{xx}px">.</span>')
        else:
            hid = " h" if ((kind == "p" and pad_hidden) or units_hidden) else ""
            o.append(f'<span class="ints-ru{" ints-pad" if kind == "p" else ""}{hid}" id="{pfx}-{cid}" '
                     f'style="left:{xx}px;width:{CW}px">{c}</span>')

    def groups(k, tag, hid, y):
        res = []
        iL = PL + len(ip)                       # integer cells: indices [0, iL)
        start0 = PL - ((-len(ip)) % k if ip else 0)
        gi = []                                 # (start, end) cell indices, groups of k from the right
        e = iL
        while e > start0:
            gi.append((e - k, e))
            e -= k
        gi = gi[::-1]
        base = iL + (1 if fp_ else 0)           # first fraction cell index
        gf = [(base + j, base + j + k) for j in range(0, len(fp_) + ((-len(fp_)) % k if fp_ else 0), k)]
        for j, (s, e) in enumerate(gi + gf):
            vals = [cells[t][1] for t in range(s, e)]
            v = sum(int(c, ub) * ub ** (len(vals) - 1 - t) for t, c in enumerate(vals))
            x0, x1 = xs[s], xs[e - 1] + CW
            res.append(f'<span class="ints-gr ints-g{j % 2}{hid}" id="{pfx}-{tag}-{j}" style="left:{x0}px;top:{y}px;'
                       f'width:{x1 - x0}px"><b>{DIG[v]}</b></span>')
        return res
    if top:
        o += groups(top[0], "T", "", 0)
    if bottom:
        o += groups(bottom[0], "B", " h", 138)
    o.append("</div>")
    return "".join(o)


def groups_of(units, k, ub=2):
    """the digits of base ub**k that grouping `units` by k gives (from the point outwards, zero padded)"""
    ip, _, fp_ = units.partition(".")
    ip = ip.zfill(-(-len(ip) // k) * k) if ip else ""
    fp_ = fp_.ljust(-(-len(fp_) // k) * k, "0")
    g = lambda s: "".join(DIG[int(s[i:i + k], ub)] for i in range(0, len(s), k))
    return g(ip) + ("." + g(fp_) if fp_ else "")


AC, AR = 58, 58


def adder(pfx, a, b, cin=0, op="+"):
    """a + b (+ cin) column by column. bit p counted from the right; carry row cell p = the carry INTO bit p
    (p = 0 is cin, p = n is the carry out). ids as in the module doc."""
    n = len(a)
    assert len(b) == n
    carry, cs, ss = cin, [cin], []
    for p in range(n):
        t = int(a[n - 1 - p]) + int(b[n - 1 - p]) + carry
        ss.append(t % 2)
        carry = t // 2
        cs.append(carry)
    res = "".join(str(s) for s in ss[::-1])
    X = lambda p: (n - p) * AC                      # left edge of bit p (one extra column at the left for the carry out)
    o = [f'<div class="ints-ad" id="{pfx}" dir="ltr" style="width:{(n + 1) * AC}px">']
    for p in range(n + 1):
        o.append(f'<span class="ints-ac h" id="{pfx}-c-{p}" style="left:{X(p) if p < n else 0}px;top:0">{cs[p]}</span>')
    for p in range(n):
        o.append(f'<span class="ints-ab" style="left:{X(p)}px;top:{AR}px">{a[n - 1 - p]}</span>')
        o.append(f'<span class="ints-ab" style="left:{X(p)}px;top:{2 * AR}px">{b[n - 1 - p]}</span>')
        o.append(f'<span class="ints-ab h" id="{pfx}-s-{p}" style="left:{X(p)}px;top:{3 * AR + 10}px">{res[n - 1 - p]}</span>')
    o.append(f'<span class="ints-op" style="left:0;top:{2 * AR}px">{op}</span>')
    o.append(f'<i class="ints-line" style="top:{3 * AR + 6}px;width:{(n + 1) * AC}px"></i>')
    o.append(f'<i class="ints-sg h" id="{pfx}-sg" style="left:{X(n - 1) - 3}px;top:{AR - 4}px;height:{3 * AR + 14}px"></i>')
    o.append(f'<i class="ints-sg ints-kc h" id="{pfx}-k" style="left:{X(n - 1) - AC - 3}px;top:-4px;width:{2 * AC + 6}px;height:{AR}px"></i>')
    o.append("</div>")
    return "".join(o), res, cs


def nline(pfx, lsb, x, kmin, kmax, W=980):
    """number line with a tick every lsb from kmin*lsb to kmax*lsb, the point x, and where truncation / rounding put it
    (ids, hidden: {pfx}-x point, {pfx}-m the half-LSB mark after the lower tick, {pfx}-tr / {pfx}-ro rings at the
    truncated / rounded tick, {pfx}-et / {pfx}-er the error segments)"""
    lsb, x = Fr(lsb), Fr(x)
    px = lambda v: 50 + float((v - kmin * lsb) / ((kmax - kmin) * lsb)) * (W - 100)
    kf = math.floor(x / lsb)
    kt, kr = kf, math.floor(x / lsb + Fr(1, 2))
    o = [f'<svg class="ints-nl" id="{pfx}" viewBox="0 0 {W} 170" width="{W}" height="170" direction="ltr">',
         f'<line x1="20" y1="80" x2="{W - 20}" y2="80" class="ints-axis"/>']
    for k in range(kmin, kmax + 1):
        v = k * lsb
        o.append(f'<line x1="{px(v):.1f}" y1="64" x2="{px(v):.1f}" y2="96" class="ints-tick"/>'
                 f'<text x="{px(v):.1f}" y="130" class="ints-tl">{fmt(v)}</text>')
    mid = (kf + Fr(1, 2)) * lsb
    o.append(f'<line id="{pfx}-m" x1="{px(mid):.1f}" y1="68" x2="{px(mid):.1f}" y2="92" class="ints-mid h"/>')
    ax, kx = px(kt * lsb), px(x)
    rx = px(kr * lsb)
    o.append(f'<line id="{pfx}-et" x1="{ax:.1f}" y1="52" x2="{kx:.1f}" y2="52" class="ints-err h"/>')
    o.append(f'<line id="{pfx}-er" x1="{rx:.1f}" y1="38" x2="{kx:.1f}" y2="38" class="ints-err ints-err2 h"/>')
    o.append(f'<circle id="{pfx}-tr" cx="{ax:.1f}" cy="80" r="16" class="ints-rg h"/>')
    o.append(f'<circle id="{pfx}-ro" cx="{rx:.1f}" cy="80" r="16" class="ints-rg ints-rg2 h"/>')
    o.append(f'<circle id="{pfx}-x" cx="{kx:.1f}" cy="80" r="9" class="ints-dot h"/>')
    o.append("</svg>")
    return "".join(o), (kt * lsb, kr * lsb)


def hexmap():
    rows = []
    for r in range(2):
        cells = "".join(f'<div class="ints-hx"><b>{DIG[i]}</b><span>{i:04b}</span></div>' for i in range(8 * r, 8 * r + 8))
        rows.append(f'<div class="ints-hxr" dir="ltr">{cells}</div>')
    return '<div class="ints-hxm">' + "".join(rows) + "</div>"


def stack(*parts, gap=24):
    return f'<div class="ints-stack" style="gap:{gap}px">' + "".join(parts) + "</div>"

# -*- coding: utf-8 -*-
"""MIPS trace widgets for the mips_trace videos (T01..T09): a code listing with a PC highlight, a register file and a
word memory whose values change step by step, plus a simulator every script asserts with. Class prefix mt-.

Text helpers: "§" stands for a literal "$" (a bare "$" would open TeX): P(sub, say=...) and h(html) turn it into
"&#36;", which the lexicon (videos/lex_mips_trace.py) reads as "דולר ארבע".

sim(src, regs, mem) runs the course's instruction set (add sub addi and or slt beq bne j lw sw) and records every
step. It refuses to read a register that was never given or written, and a word that is not in memory. Every run is
cross-checked against the app's checker simulator (tools/verify/needhelp/mips_trace/core.py, loaded by path: the
folder videos/mips_trace shadows the package name).

Board(pfx, src, regs, mem, show=…) ids:
  {pfx}-l-<i>    code line i (label-only lines count)   {pfx}-pc-<i>  PC highlight on line i   {pfx}-d-<i> line dimmed
  {pfx}-n-<i>    a note at the end of line i (notes=)   {pfx}-hole    the @@@@@@@ box (fill=)
  {pfx}-v<r>-<k> version k of register r's value      {pfx}-f<r>    ring on register r (written in this step)
  {pfx}-m<a>-<k> version k of the word at address a   {pfx}-fm<a>   ring on that word
board.go(k) -> show/hide actions: the state after step k (k = -1: the start), PC on the line of step k.
"""
import html as _html
import importlib.util
import pathlib
import re

from vid import P as _P

M32 = 0xFFFFFFFF
_ROOT = pathlib.Path(__file__).resolve().parents[2]
_spec = importlib.util.spec_from_file_location("mt_core", _ROOT / "tools/verify/needhelp/mips_trace/core.py")
core = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(core)


def s32(v):
    v &= M32
    return v - (1 << 32) if v & 0x80000000 else v


# ---------------------------------------------------------------------------------------------------- text
def h(s):
    """'§' -> '&#36;' (a literal dollar sign in stage/panel HTML and subtitles)"""
    return s.replace("§", "&#36;")


def P(sub, say=None, do=(), hold=0.0):
    return _P(h(sub), say=None if say is None else h(say), do=do, hold=hold)


def e(s):
    return _html.escape(s, quote=False).replace("$", "&#36;")


def rg(n):
    return f'<span class="mt-rg">&#36;{n}</span>'


def lt(s):
    """an LTR run inside Hebrew text (equations with registers: '§6 = 5 − 7')"""
    return f'<span dir="ltr" class="mt-lt">{h(_html.escape(s, quote=False))}</span>'


def ic(s):
    """inline code inside Hebrew text"""
    return f'<code class="mt-ic" dir="ltr">{e(s)}</code>'


# ---------------------------------------------------------------------------------------------------- parse + sim
class Line:
    def __init__(self, raw):
        self.raw = raw
        body, _, cm = raw.partition("#")
        self.comment = cm.strip()
        body = body.strip()
        m = re.match(r"^(\w+):\s*(.*)$", body)
        self.label, body = (m.group(1), m.group(2)) if m else (None, body)
        self.hole = body == "@@@@@@@"
        self.op, self.args = None, []
        if body and not self.hole:
            op, _, rest = body.partition(" ")
            self.op = op
            self.args = [a.strip() for a in rest.split(",")] if rest.strip() else []

    def text(self):
        """normalized instruction text: 'addi $4,$0,7'"""
        return f"{self.op:<4} " + ",".join(self.args) if self.op else ""


def parse(src):
    return [Line(l) for l in src.strip("\n").split("\n")]


def _r(x):
    x = x.strip().lstrip("$")
    assert x.isdigit() and 0 <= int(x) < 32, x
    return int(x)


class Run:
    pass


def sim(src, regs=None, mem=None, maxsteps=5000, check=True):
    """-> Run: .steps [(line, R after, M after, dest)], .R (signed), .M, .n (instructions executed)"""
    L = parse(src)
    labels = {l.label: i for i, l in enumerate(L) if l.label}
    R = [0] * 32
    known = {0}
    for k, v in (regs or {}).items():
        R[k] = v & M32
        known.add(k)
    M = {a: v & M32 for a, v in (mem or {}).items()}
    pc, steps = 0, []

    def rd(x):
        n = _r(x)
        assert n in known, f"reads ${n} before it is set"
        return R[n]

    def addr(a):
        m = re.fullmatch(r"(-?\w+)\((.+)\)", a)
        ad = (rd(m.group(2)) + int(m.group(1), 0)) & M32
        assert ad % 4 == 0, f"unaligned address {ad}"
        return ad

    while pc < len(L):
        l = L[pc]
        assert not l.hole, "fill the hole first"
        if not l.op:
            pc += 1
            continue
        assert len(steps) < maxsteps, "does not stop"
        a, op, nxt, dest = l.args, l.op, pc + 1, None
        if op in ("add", "sub", "and", "or", "slt", "addi"):
            x = rd(a[1])
            y = int(a[2], 0) & M32 if op == "addi" else rd(a[2])
            v = {"add": x + y, "addi": x + y, "sub": x - y, "and": x & y, "or": x | y,
                 "slt": int(s32(x) < s32(y))}[op]
            dest = ("r", _r(a[0]))
            if dest[1]:
                R[dest[1]] = v & M32
            known.add(dest[1])
        elif op == "lw":
            ad = addr(a[1])
            assert ad in M, f"lw from {ad}: not in memory"
            dest = ("r", _r(a[0]))
            if dest[1]:
                R[dest[1]] = M[ad]
            known.add(dest[1])
        elif op == "sw":
            ad = addr(a[1])
            M[ad] = rd(a[0])
            dest = ("m", ad)
        elif op in ("beq", "bne"):
            eq = rd(a[0]) == rd(a[1])
            if eq == (op == "beq"):
                nxt = labels[a[2]]
        elif op == "j":
            nxt = labels[a[0]]
        else:
            raise ValueError(op)
        steps.append((pc, list(R), dict(M), dest))
        pc = nxt
    run = Run()
    run.lines, run.steps, run.R, run.M, run.n = L, steps, [s32(x) for x in R], {k: s32(v) for k, v in M.items()}, len(steps)
    run.R0, run.M0 = [s32(x) for x in ([0] * 32 if not regs else [regs.get(i, 0) for i in range(32)])], dict(mem or {})
    run.executed = [s[0] for s in steps]
    if check:
        cR, cM, cn = core.run("\n".join(l.raw for l in L), {k: v & M32 for k, v in (regs or {}).items()},
                              {k: v & M32 for k, v in (mem or {}).items()})
        assert cn == run.n and cR == run.R and {k: s32(v) for k, v in cM.items()} == run.M, "checker sim disagrees"
    return run


# ---------------------------------------------------------------------------------------------------- figures
def fmtv(v, how="d"):
    if how == "x":
        return f"0x{v & M32:08X}"
    if how == "b8":
        return f"{v & 0xFF:08b}"
    return str(s32(v))


def code_html(pfx, src, notes=None, fill=None, fs=30, dim_all=False, hidden=()):
    """a listing. fill=(i, n): lines i..i+n-1 start hidden under a dashed @@@@@@@ box ({pfx}-hole).
    hidden: line numbers that start hidden ({pfx}-l-<i>)."""
    L = parse(src)
    notes = notes or {}
    anylab = any(l.label for l in L)
    rows = []
    for i, l in enumerate(L):
        hid = " h" if (fill and fill[0] <= i < fill[0] + fill[1]) or i in hidden else ""
        lab = f"{l.label}:" if l.label else ""
        if l.hole:
            ins = '<span class="mt-holet">@@@@@@@</span>'
        elif l.op:
            ins = f'<span class="mt-op">{e(l.op)}</span><span class="mt-ar">{e(",".join(l.args))}</span>'
        else:
            ins = ""
        cm = f'<span class="mt-cm"># {e(l.comment)}</span>' if l.comment else ""
        nt = f'<span class="mt-nt h" id="{pfx}-n-{i}">{h(notes[i])}</span>' if i in notes else ""
        rows.append(f'<div class="mt-ln{hid}" id="{pfx}-l-{i}"><i class="mt-pc h" id="{pfx}-pc-{i}"></i>'
                    f'<i class="mt-dim{"" if dim_all else " h"}" id="{pfx}-d-{i}"></i>'
                    + (f'<span class="mt-lab">{e(lab)}</span>' if anylab else "") + f'{ins}{cm}{nt}</div>')
    hole = ""
    if fill:
        hole = (f'<div class="mt-hole" id="{pfx}-hole" style="left:{"calc(3.6em + 14px)" if anylab else "14px"};top:calc({fill[0]} * 1.42em + 6px);'
                f'height:calc({fill[1]} * 1.42em - 4px)">@@@@@@@</div>')
    return f'<div class="mt-code" id="{pfx}" dir="ltr" style="font-size:{fs}px">{"".join(rows)}{hole}</div>'


class Board:
    """a program, its run, and the figures that replay it. show: registers to draw (default: every register the
    program writes or reads, $0 left out). fmt: {reg: 'd'|'x'}. mem_show: addresses to draw (default: all)."""

    def __init__(self, pfx, src, regs=None, mem=None, show=None, fmt=None, mem_show=None, notes=None, names=None,
                 fs=30):
        self.pfx, self.src, self.notes, self.fs = pfx, src, notes or {}, fs
        self.run = sim(src, regs, mem)
        self.names = names or {}
        used = sorted({_r(x) for l in self.run.lines if l.op for x in l.args if x.startswith("$")}
                      | {_r(m) for l in self.run.lines if l.op in ("lw", "sw")
                         for m in re.findall(r"\((\$\d+)\)", l.args[1])})
        self.show = list(show) if show is not None else [r for r in used if r]
        self.fmt = fmt or {}
        given = set(regs or {})
        states = [(self.run.R0, dict(mem or {}))] + [(s[1], s[2]) for s in self.run.steps]
        self.unset = {r for r in self.show if r not in given}     # drawn as "?" until first written
        first_w = {r: next((j for j, s in enumerate(self.run.steps) if s[3] == ("r", r)), None) for r in self.unset}
        self.rver, self.rat = {}, {}               # reg -> [values]; reg -> [version index at state j]
        for r in self.show:
            vals, at = [], []
            for j, (R, _) in enumerate(states):
                fw = first_w.get(r, -1)
                v = None if r in self.unset and (fw is None or j <= fw) else s32(R[r])
                if not vals or vals[-1] != v:
                    vals.append(v)
                at.append(len(vals) - 1)
            self.rver[r], self.rat[r] = vals, at
        self.mem_show = list(mem_show) if mem_show is not None else sorted(mem or {})
        self.mver, self.mat = {}, {}
        for a in self.mem_show:
            vals, at = [], []
            for _, M in states:
                v = s32(M.get(a, 0))
                if not vals or vals[-1] != v:
                    vals.append(v)
                at.append(len(vals) - 1)
            self.mver[a], self.mat[a] = vals, at
        self.cur, self.pcl, self.fl = 0, None, []         # state index shown, PC line shown, rings shown

    # ---- html
    def code(self, **kw):
        return code_html(self.pfx, self.src, notes=self.notes, fs=kw.pop("fs", self.fs), **kw)

    def _ver_id(self, r, k):
        return f"{self.pfx}-v{r}-{k}"

    def regs(self, cols=1, title="אוגרים"):
        cells = []
        for r in self.show:
            vs = []
            for k, v in enumerate(self.rver[r]):
                vis = "" if k == 0 else " h"
                txt = "?" if v is None else fmtv(v, self.fmt.get(r, "d"))
                vs.append(f'<span class="mt-v{vis}" id="{self._ver_id(r, k)}">{txt}</span>')
            nm = self.names.get(r, "")
            nm = f'<span class="mt-nm">{h(nm)}</span>' if self.names else ""
            cells.append(f'<div class="mt-reg"><span class="mt-rn">&#36;{r}</span>{nm}<span class="mt-val">{"".join(vs)}'
                         f'<i class="mt-ring h" id="{self.pfx}-f{r}"></i></span></div>')
        tt = f'<div class="mt-ttl">{title}</div>' if title else ""
        return (f'<div class="mt-regs" id="{self.pfx}-regs" style="grid-template-columns:repeat({cols},auto)">'
                f'{tt}{"".join(cells)}</div>')

    def mem(self, labels=None, title="זיכרון"):
        labels = labels or {}
        rows = []
        for a in self.mem_show:
            vs = "".join(f'<span class="mt-v{"" if k == 0 else " h"}" id="{self.pfx}-m{a}-{k}">{v}</span>'
                         for k, v in enumerate(self.mver[a]))
            lb = f'<span class="mt-ml">{h(labels[a])}</span>' if a in labels else '<span class="mt-ml"></span>'
            rows.append(f'<div class="mt-mrow"><span class="mt-ma">{a}</span><span class="mt-val">{vs}'
                        f'<i class="mt-ring h" id="{self.pfx}-fm{a}"></i></span>{lb}</div>')
        tt = f'<div class="mt-ttl">{title}</div>' if title else ""
        return f'<div class="mt-mem" id="{self.pfx}-mem">{tt}{"".join(rows)}</div>'

    # ---- actions
    def _set_state(self, j):
        """actions that move every drawn value from state self.cur to state j"""
        out = []
        for r in self.show:
            a, b = self.rat[r][self.cur], self.rat[r][j]
            if a != b:
                out += [("hide", self._ver_id(r, a)), ("show", self._ver_id(r, b))]
        for ad in self.mem_show:
            a, b = self.mat[ad][self.cur], self.mat[ad][j]
            if a != b:
                out += [("hide", f"{self.pfx}-m{ad}-{a}"), ("show", f"{self.pfx}-m{ad}-{b}")]
        self.cur = j
        return out

    def go(self, k, ring=True):
        """state after step k (k = -1: before the first step); PC on the line of step k; ring on what it wrote"""
        out = self._set_state(k + 1)
        out += [("hide", x) for x in self.fl]
        self.fl = []
        if self.pcl is not None:
            out.append(("hide", f"{self.pfx}-pc-{self.pcl}"))
            self.pcl = None
        if k >= 0:
            line, _, _, dest = self.run.steps[k]
            out.append(("show", f"{self.pfx}-pc-{line}"))
            self.pcl = line
            if ring and dest:
                rid = f"{self.pfx}-f{dest[1]}" if dest[0] == "r" else f"{self.pfx}-fm{dest[1]}"
                if dest[0] == "m" or dest[1] in self.show:
                    out.append(("show", rid))
                    self.fl.append(rid)
        return out

    def pc(self, line):
        """PC highlight on a line, values untouched"""
        out = [("hide", x) for x in self.fl]
        self.fl = []
        if self.pcl is not None:
            out.append(("hide", f"{self.pfx}-pc-{self.pcl}"))
        out.append(("show", f"{self.pfx}-pc-{line}"))
        self.pcl = line
        return out

    def off(self):
        out = [("hide", x) for x in self.fl]
        self.fl = []
        if self.pcl is not None:
            out.append(("hide", f"{self.pfx}-pc-{self.pcl}"))
            self.pcl = None
        return out

    def end(self):
        return self.go(self.run.n - 1)

    def value(self, r, k):
        """signed value of register r after step k"""
        return s32(self.run.steps[k][1][r]) if k >= 0 else self.run.R0[r]

    def skipped(self):
        """instruction lines never executed"""
        ex = set(self.run.executed)
        return [i for i, l in enumerate(self.run.lines) if l.op and i not in ex]

    def dim(self, lines):
        return [("show", f"{self.pfx}-d-{i}") for i in lines]


def lines_of(src):
    return [l.text() for l in parse(src)]


# ---------------------------------------------------------------------------------------------------- other blocks
def cbox(pfx, text, fs=30, title=None):
    """C code, LTR, Consolas"""
    tt = f'<div class="mt-ttl">{title}</div>' if title else ""
    rows = "".join(f'<div class="mt-cl">{e(l) or "&nbsp;"}</div>' for l in text.strip("\n").split("\n"))
    return f'<div class="mt-cbox" id="{pfx}" dir="ltr" style="font-size:{fs}px">{tt}{rows}</div>'


def table(pfx, head, rows, fs=28, hidden=True, cls=""):
    """rows revealed one by one: {pfx}-r-<i>; cells may carry ids via (html, id) tuples (start hidden)"""
    th = "".join(f"<th>{h(x)}</th>" for x in head)
    body = []
    for i, row in enumerate(rows):
        tds = []
        for c in row:
            if isinstance(c, tuple):
                tds.append(f'<td><span class="h" id="{c[1]}">{h(str(c[0]))}</span></td>')
            else:
                tds.append(f"<td>{h(str(c))}</td>")
        hc = ' class="h"' if hidden else ""
        body.append(f'<tr id="{pfx}-r-{i}"{hc}>{"".join(tds)}</tr>')
    return (f'<table class="mt-tbl {cls}" id="{pfx}" dir="ltr" style="font-size:{fs}px"><thead><tr>{th}</tr></thead>'
            f'<tbody>{"".join(body)}</tbody></table>')


def ogrid(pfx, opts, cols=2, fs=24, notes=None):
    """options whose text is code: [(oid, src or html)], drawn as cards. Ids {pfx}-o-<oid>, {pfx}-x-<oid> crossed,
    {pfx}-ok-<oid> marked right, {pfx}-n-<oid> a short note, {pfx}-hl-<oid> a highlight ring."""
    notes = notes or {}
    cards = []
    for oid, body in opts:
        if "<" not in body:
            body = code_html(f"{pfx}-c-{oid}", body, fs=fs)
        n = f'<div class="mt-onote h" id="{pfx}-n-{oid}">{h(notes[oid])}</div>' if oid in notes else ""
        cards.append(f'<div class="mt-opt" id="{pfx}-o-{oid}">{body}{n}<i class="mt-ox h" id="{pfx}-x-{oid}"></i>'
                     f'<i class="mt-ohl h" id="{pfx}-hl-{oid}"></i><b class="mt-ook h" id="{pfx}-ok-{oid}">✓</b></div>')
    return (f'<div class="mt-ogrid" id="{pfx}" style="grid-template-columns:repeat({cols},auto)">'
            f'{"".join(cards)}</div>')


# ---------------------------------------------------------------------------------------------------- symbolic
def lin(src, var, fixed=None):
    """var = {reg: name}: registers holding the unknowns. Runs the program on unit vectors and returns, after every
    step, {reg: {name: coefficient}} for every register (a linear program only: checked on a third, random run).
    Also returns the final forms as forms[-1]."""
    names = list(var.values())
    runs = []
    for k in range(len(names)):
        regs = dict(fixed or {})
        regs.update({r: (1 if i == k else 0) for i, r in enumerate(var)})
        runs.append(sim(src, regs))
    test = dict(fixed or {})
    vals = {r: 7 + 13 * i for i, r in enumerate(var)}
    test.update(vals)
    t = sim(src, test)
    n = runs[0].n
    assert all(r.n == n for r in runs) and t.n == n, "branches depend on the unknowns"
    out = []
    for j in range(-1, n):
        st_ = {}
        for reg in range(32):
            c = {names[k]: (s32(runs[k].steps[j][1][reg]) if j >= 0 else runs[k].R0[reg]) for k in range(len(names))}
            st_[reg] = c
        out.append(st_)
    for reg in range(1, 32):
        if reg in (fixed or {}):
            continue
        guess = sum(out[-1][reg][names[i]] * vals[r] for i, r in enumerate(var))
        assert guess == t.R[reg] or out[-1][reg] == {nm: 0 for nm in names}, f"${reg} is not linear"
    return out


def form(c, order=None):
    """{'a': 4, 'b': -3} -> '4a − 3b'"""
    parts = []
    for nm in (order or list(c)):
        k = c.get(nm, 0)
        if not k:
            continue
        mag = "" if abs(k) == 1 else str(abs(k))
        sign = "−" if k < 0 else "+"
        parts.append((sign, mag + nm))
    if not parts:
        return "0"
    s = ("−" if parts[0][0] == "−" else "") + parts[0][1]
    for sign, t in parts[1:]:
        s += f" {sign} {t}"
    return s

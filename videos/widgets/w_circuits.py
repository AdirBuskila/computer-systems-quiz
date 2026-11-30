# -*- coding: utf-8 -*-
"""Widgets of the circuits videos (G01..G08). Class prefix circ-. Boolean tables / step lines / bit rows come from
w_boolean (bl.tt, bl.steps, bl.terms, bl.bitrow); this file adds the circuit pieces. All numbers are computed here.

mt(i, names)                  TeX minterm i over the variable names ("ABC", 5 -> A\\bar BC)
dec(pfx, n, names)            decoder rows: {pfx}-o-<i> row, {pfx}-lit-<i> glow (hidden), {pfx}-on-<i> the "1" (hidden)
mux(pfx, names, ins)          mux rows (select code, I_i, value): {pfx}-sel-<i> glow (hidden), {pfx}-m-<i> row
mplan(n, K) / mcols(pfx, n, K)  constant multiplier column plan (checked against the course's mult.py) and its grid:
                              {pfx}-cd-<j> carry dots into column j, {pfx}-op-<j> component chips, {pfx}-ou-<j> output chip
addg(pfx, a, b, cin)          ripple adder grid: {pfx}-c-<j> carry into bit j, {pfx}-s-<j> sum bit j, {pfx}-h-<j> column glow
seq(pfx, states, names)       shift-register states as rows: {pfx}-r-<k> row (hidden), {pfx}-hl-<k> glow (hidden)
step(state, fb) / run / back  the shift-register simulator (feedback from the state BEFORE the clock edge)
wave(pfx, ...)                latch vs flip-flop timing diagram (SVG): {pfx}-d, {pfx}-latch, {pfx}-ff (hidden groups),
                              {pfx}-e-<k> rising-edge markers (hidden)
"""
import itertools
import pathlib
import sys

_ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(_ROOT / "tools" / "verify" / "needhelp" / "circuits"))
import w_boolean as bl  # noqa: E402
from mult import mult  # noqa: E402


def mt(i, names):
    bits = format(i, f"0{len(names)}b")
    return "".join(("" if b == "1" else r"\bar ") + v for b, v in zip(bits, names))


# ------------------------------------------------------------------ decoder / mux
def dec(pfx, n, names, show_expr=True):
    rows = []
    for i in range(2 ** n):
        ex = f'<span class="circ-mt">${mt(i, names)}$</span>' if show_expr else '<span class="circ-mt"></span>'
        rows.append(f'<div class="circ-o" id="{pfx}-o-{i}"><i id="{pfx}-lit-{i}" class="circ-lit h"></i>'
                    f'<span class="circ-dn">$D_{{{i}}}$</span>{ex}<b class="circ-z">0</b>'
                    f'<b id="{pfx}-on-{i}" class="circ-one h">1</b></div>')
    return (f'<div class="circ-dec" id="{pfx}" dir="ltr"><div class="circ-hd">{n}&#8594;{2 ** n}</div>'
            f'<div class="circ-col">{"".join(rows)}</div></div>')


def mux(pfx, names, ins):
    k = len(names)
    rows = []
    for i, v in enumerate(ins):
        rows.append(f'<div class="circ-m" id="{pfx}-m-{i}"><i id="{pfx}-sel-{i}" class="circ-lit h"></i>'
                    f'<span class="circ-code">{i:0{k}b}</span><span class="circ-in">$I_{{{i}}}$</span>'
                    f'<span class="circ-eq">=</span><span class="circ-val">{v}</span></div>')
    return (f'<div class="circ-mux" id="{pfx}" dir="ltr"><div class="circ-hd">{len(ins)}:1 &#8226; ${names}$</div>'
            f'<div class="circ-col">{"".join(rows)}</div></div>')


# ------------------------------------------------------------------ constant multiplier
def mplan(n, K):
    shifts = [i for i in range(K.bit_length()) if K >> i & 1]
    base = {}
    for s in shifts:
        for j in range(s, s + n):
            base[j] = base.get(j, 0) + 1
    out, carry, j, ha, fa = [], 0, 0, 0, 0
    while j in base or carry:
        b = base.get(j, 0)
        h = b + carry
        ops, c = [], 0
        while h >= 3:
            ops.append("FA")
            h -= 2
            c += 1
        if h == 2:
            ops.append("HA")
            h = 1
            c += 1
        out.append(dict(j=j, base=b, cin=carry, ops=ops, cout=c))
        ha += ops.count("HA")
        fa += ops.count("FA")
        carry = c
        j += 1
    assert (ha, fa, len(out)) == mult(n, K), (n, K)
    return out, ha, fa, len(out)


def mcols(pfx, n, K):
    plan, ha, fa, outs = mplan(n, K)
    cols = []
    for c in reversed(plan):
        j = c["j"]
        dots = ('<i class="circ-dot"></i>' * c["base"] + f'<span id="{pfx}-cd-{j}" class="h">'
                + '<i class="circ-dot cy"></i>' * c["cin"] + "</span>")
        ops = (f'<span id="{pfx}-op-{j}" class="circ-ops h">'
               + "".join(f'<b class="circ-{o.lower()}">{o}</b>' for o in c["ops"]) + "</span>")
        cols.append(f'<div class="circ-mc"><span class="circ-jl">{j}</span><div class="circ-dots">{dots}</div>{ops}'
                    f'<b id="{pfx}-ou-{j}" class="circ-ou h">y{j}</b></div>')
    return f'<div class="circ-mcols" id="{pfx}" dir="ltr">{"".join(cols)}</div>'


# ------------------------------------------------------------------ ripple adder
def _cell(t, i="", cls=""):
    ident = f' id="{i}"' if i else ""
    return f'<span class="circ-ac {cls}"{ident}>{t}</span>'


def addg(pfx, a, b, cin=0):
    n = len(a)
    A, B = [int(c) for c in reversed(a)], [int(c) for c in reversed(b)]
    carries, S, c = [], [], cin
    for j in range(n):
        carries.append(c)
        s = A[j] + B[j] + c
        S.append(s % 2)
        c = s // 2
    cout = c
    assert int("".join(map(str, reversed(S))), 2) + cout * 2 ** n == int(a, 2) + int(b, 2) + cin
    rc = [_cell("")] + [_cell(carries[j], f"{pfx}-c-{j}", "h cy") for j in reversed(range(n))]
    ra = [_cell("")] + [_cell(A[j]) for j in reversed(range(n))]
    rb = [_cell("+")] + [_cell(B[j]) for j in reversed(range(n))]
    rs = [_cell(cout, f"{pfx}-s-{n}", "h ok")] + [_cell(S[j], f"{pfx}-s-{j}", "h ok") for j in reversed(range(n))]
    hl = "".join(f'<i id="{pfx}-h-{j}" class="circ-hl h" style="left:{(n - 1 - j) * 78 + 78}px"></i>' for j in range(n))
    body = "".join(f'<div class="circ-ar">{"".join(r)}</div>' for r in (rc, ra, rb))
    body += '<div class="circ-rule"></div>' + f'<div class="circ-ar">{"".join(rs)}</div>'
    return f'<div class="circ-add" id="{pfx}" dir="ltr">{hl}{body}</div>', carries, S, cout


# ------------------------------------------------------------------ shift register
def step(state, fb):
    """state [Q_{n-1},...,Q_0]; fb(state) is the new left bit, computed from the state before the edge"""
    return [fb(state)] + list(state[:-1])


def run(state, fb, k):
    state = list(state)
    for _ in range(k):
        state = step(state, fb)
    return state


def back(state, fb):
    c = [list(s) for s in itertools.product((0, 1), repeat=len(state)) if step(list(s), fb) == list(state)]
    assert len(c) == 1, c
    return c[0]


def seq(pfx, states, names, tags=None):
    head = ('<div class="circ-sr circ-sh"><span class="circ-st"></span>'
            + "".join(f'<b class="circ-sb">${q}$</b>' for q in names) + "</div>")
    rows = []
    for k, s in enumerate(states):
        tag = tags[k] if tags else str(k)
        bits = "".join(f'<b class="circ-sb{" circ-new" if (i == 0 and k) else ""}">{v}</b>' for i, v in enumerate(s))
        rows.append(f'<div class="circ-sr h" id="{pfx}-r-{k}"><i id="{pfx}-hl-{k}" class="circ-rowhl h"></i>'
                    f'<span class="circ-st">{tag}</span>{bits}</div>')
    return f'<div class="circ-seq" id="{pfx}" dir="ltr">{head}{"".join(rows)}</div>'


# ------------------------------------------------------------------ latch vs flip-flop waveform
def _path(vals, x0, w, ylo, yhi):
    d = ""
    for t, v in enumerate(vals):
        y = yhi if v else ylo
        x = x0 + t * w
        d += (f"M{x},{y}" if t == 0 else f"L{x},{y}") + f"L{x + w},{y}"
    return d


def wave(pfx, d_changes, T=24, period=6):
    """CK low for period/2 then high; D given as {t: value} change points. Returns (html, latch, ff, ck, D)."""
    ck = [1 if (t % period) >= period // 2 else 0 for t in range(T)]
    D, cur = [], 0
    for t in range(T):
        cur = d_changes.get(t, cur)
        D.append(cur)
    latch, q = [], 0
    for t in range(T):
        if ck[t]:
            q = D[t]
        latch.append(q)
    ff, q = [], 0
    for t in range(T):
        if ck[t] and t > 0 and not ck[t - 1]:
            q = D[t - 1]
        ff.append(q)
    w, x0 = 36, 150
    rows = [("CK", ck, 20, "ck", "#9aa0cf"), ("D", D, 130, "d", "#fbbf24"),
            ("Q latch", latch, 240, "latch", "#38bdf8"), ("Q flip-flop", ff, 350, "ff", "#2dd4bf")]
    svg = [f'<svg class="circ-wave" id="{pfx}" viewBox="0 0 1040 450" width="1000" height="433">']
    for name, vals, y, key, col in rows:
        hid = "" if key in ("ck", "d") else "h"
        svg.append(f'<g id="{pfx}-{key}" class="{hid}"><text x="6" y="{y + 40}" class="circ-wl">{name}</text>'
                   f'<path d="{_path(vals, x0, w, y + 60, y)}" stroke="{col}" class="circ-wp"/></g>')
    edges = [t for t in range(1, T) if ck[t] and not ck[t - 1]]
    for k, t in enumerate(edges):
        x = x0 + t * w
        svg.append(f'<path id="{pfx}-e-{k}" class="h circ-we" d="M{x},0 L{x},430"/>')
    svg.append("</svg>")
    return "".join(svg), latch, ff, ck, D


# ------------------------------------------------------------------ helpers shared by the scripts
import re  # noqa: E402


def check_says(video):
    """no Latin letter may reach the voice"""
    for S in video.scenes:
        for p in S.phrases:
            assert not re.search(r"[A-Za-z]|&#", p.say), f"[{S.key}] Latin in speech: {p.say}"


def lit(pfx, new, old=None, kind="lit"):
    """actions that move the glow of a decoder / mux from row `old` to row `new`"""
    from vid import show, hide
    acts = []
    if old is not None:
        acts += hide(f"{pfx}-lit-{old}" if kind == "lit" else f"{pfx}-sel-{old}")
        if kind == "lit":
            acts += hide(f"{pfx}-on-{old}")
    acts += show(f"{pfx}-lit-{new}" if kind == "lit" else f"{pfx}-sel-{new}")
    if kind == "lit":
        acts += show(f"{pfx}-on-{new}")
    return acts


def chain(pfx, labels):
    """a row of component boxes (MSB on the left): {pfx}-b-<i> glow (hidden), {pfx}-t-<i> the label"""
    boxes = "".join(f'<div class="circ-cb"><i id="{pfx}-b-{i}" class="circ-lit h"></i><b id="{pfx}-t-{i}">{t}</b>'
                    f'<span>bit {len(labels) - 1 - i}</span></div>' for i, t in enumerate(labels))
    return f'<div class="circ-chain" id="{pfx}" dir="ltr">{boxes}</div>'

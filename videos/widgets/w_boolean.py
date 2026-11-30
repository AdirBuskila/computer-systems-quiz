# -*- coding: utf-8 -*-
"""Boolean-algebra widgets for the boolean videos (B01..B08). Class prefix bl-.

Every value drawn is computed here with the course checker's parser (tools/verify/needhelp/boolean/bexpr.py), so a
truth table on screen is exactly the brute force the scripts assert with.

tt(pfx, vs, cols, idx=False)       truth table, LTR, one row per assignment (first variable = high digit)
  cols: [(key, header_html, values, hidden)]  values: list of str/int, one per row; use col() to compute them
  ids: {pfx}-hd-<key> header of a hidden column, {pfx}-v-<key>-<i> value of row i (hidden when the column is),
       {pfx}-r-<i> row highlight, {pfx}-m-<key>-<i> ring on one cell, {pfx}-ix the index column (if idx)
steps(pfx, lines, cls="")          a column of lines (HTML/$TeX$), each hidden: {pfx}-<k>
terms(pfx, items, op)              a row of terms joined by op ($\\oplus$ by default): {pfx}-t-<i> term,
                                   {pfx}-k-<i> strike over it (hidden), {pfx}-p-<i> highlight behind it (hidden)
bitrow(pfx, bits)                  bits in boxes: {pfx}-b-<i> highlight (hidden), {pfx}-k-<i> strike (hidden)
"""
import itertools
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools" / "verify" / "needhelp" / "boolean"))
import bexpr  # noqa: E402

parse, table, eq_tex, minterms = bexpr.parse, bexpr.table, bexpr.eq_tex, bexpr.minterms


def rows(vs):
    return list(itertools.product((0, 1), repeat=len(vs)))


def val(tex, **env):
    """value of a TeX expression at one assignment: val('A+BC', A=1, B=0, C=0)"""
    return bexpr.ev(parse(tex), env)


def col(tex, vs):
    return list(table(tex, list(vs)))


def equal(l, r, vs=None):
    """same truth table over vs (default: the variables of both sides)"""
    if vs is None:
        return bexpr.equal(l, r)
    return table(l, list(vs)) == table(r, list(vs))


def diff_rows(l, r, vs):
    """assignments (tuples) where the two sides differ"""
    return [x for x, a, b in zip(rows(vs), table(l, list(vs)), table(r, list(vs))) if a != b]


def tt(pfx, vs, cols, idx=False, wi=64, wo=None):
    """wo: width of each output column (px); a list or one number (default 190)"""
    n = len(cols)
    wo = wo if isinstance(wo, list) else [wo or 190] * n
    width = wi * len(vs) + sum(wo) + (wi if idx else 0)
    head = ""
    if idx:
        head += f'<th style="width:{wi}px"><span id="{pfx}-ixh" class="bl-ix h">#</span></th>'
    head += "".join(f'<th style="width:{wi}px">${v}$</th>' for v in vs)
    for (key, hdr, vals, hidden), w in zip(cols, wo):
        h = f' id="{pfx}-hd-{key}" class="bl-o h"' if hidden else ' class="bl-o"'
        head += f'<th style="width:{w}px"><span{h}>{hdr}</span></th>'
    body = []
    for i, r in enumerate(rows(vs)):
        cells = f'<i id="{pfx}-r-{i}" class="bl-row h" style="width:{width}px"></i>'
        first = True
        tds = []
        if idx:
            tds.append(f'<td>{cells}<span id="{pfx}-ix-{i}" class="bl-ix h">{i}</span></td>')
            first = False
        for b in r:
            tds.append(f'<td>{cells if first else ""}<span>{b}</span></td>')
            first = False
        for key, hdr, vals, hidden in cols:
            v = vals[i]
            cls = "bl-v h" if hidden else "bl-v"
            tds.append(f'<td class="bl-oc"><i id="{pfx}-m-{key}-{i}" class="bl-ring h"></i>'
                       f'<span id="{pfx}-v-{key}-{i}" class="{cls} bl-{v if v in (0, 1) else "x"}">{v}</span></td>')
        body.append(f"<tr>{''.join(tds)}</tr>")
    return (f'<table class="bl-tt" id="{pfx}" dir="ltr" style="width:{width}px"><thead><tr>{head}</tr></thead>'
            f'<tbody>{"".join(body)}</tbody></table>')


def steps(pfx, lines, cls=""):
    return (f'<div class="bl-steps {cls}" id="{pfx}">' +
            "".join(f'<div id="{pfx}-{k}" class="bl-step h">{ln}</div>' for k, ln in enumerate(lines)) + "</div>")


def terms(pfx, items, op="$\\oplus$", cls=""):
    o = [f'<div class="bl-terms {cls}" id="{pfx}" dir="ltr">']
    for i, t in enumerate(items):
        if i:
            o.append(f'<span class="bl-op">{op}</span>')
        o.append(f'<span class="bl-t" id="{pfx}-t-{i}"><i id="{pfx}-p-{i}" class="bl-pair h"></i>'
                 f'<span class="bl-tx">{t}</span><i id="{pfx}-k-{i}" class="bl-strike h"></i></span>')
    o.append("</div>")
    return "".join(o)


def bitrow(pfx, bits):
    return (f'<div class="bl-bits" id="{pfx}" dir="ltr">' + "".join(
        f'<span class="bl-bit"><i id="{pfx}-b-{i}" class="bl-pair h"></i><b>{c}</b>'
        f'<i id="{pfx}-k-{i}" class="bl-strike h"></i></span>' for i, c in enumerate(bits)) + "</div>")

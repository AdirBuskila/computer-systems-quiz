# -*- coding: utf-8 -*-
"""IEEE-754 single-precision widgets for the ieee754 videos (I01..I08): a 32-bit word drawn as 8 hex digits over
their 4-bit nibbles, with the S | E | F fields coloured and labelled, plus the exact helpers every script asserts with.

word(pfx, w) ids (hidden at start unless noted):
  {pfx}-h-<k>     hex digit k (0 = leftmost), VISIBLE at start
  {pfx}-n-<k>     the 4 bits of hex digit k
  {pfx}-s / -e / -f   colour band of the field S (bit 31), E (bits 30..23), F (bits 22..0) behind the bits
  {pfx}-ls / -le / -lf  the field's bracket + label under the bits (text from labels=, default S / E / F)
  {pfx}-ix        bit numbers 31, 30, 23, 22, 0 under the bits
  {pfx}-b-<i>     a ring on bit i (i = 31..0, bit 31 is the sign), for pointing at one bit
fields(w) -> (S, E, F) and value(w) -> exact Fraction are checked against the hardware (struct) at import.
"""
import struct
from fractions import Fraction as Fr

CW, GI, GN = 24, 3, 16          # bit cell width, gap inside a nibble, gap between nibbles (px)


def fields(w):
    return w >> 31, (w >> 23) & 0xFF, w & 0x7FFFFF


def value(w):
    """exact value of a finite word (normal or denormal) as a Fraction"""
    S, E, F = fields(w)
    assert E != 255, "inf/NaN"
    v = (1 + Fr(F, 2 ** 23)) * Fr(2) ** (E - 127) if E else Fr(F, 2 ** 23) * Fr(2) ** -126
    return -v if S else v


def hw(w):
    """the hardware's float32 value of the word"""
    return struct.unpack(">f", struct.pack(">I", w))[0]


def encode(x):
    """the hardware's float32 word of a Python float (round to nearest even)"""
    return struct.unpack(">I", struct.pack(">f", x))[0]


for _w in (0x3F800000, 0xC0000000, 0x00000001, 0x007FFFFF, 0x7F7FFFFF, 0x12345678, 0x9ABCDEF0):
    assert float(value(_w)) == hw(_w), hex(_w)


def bits(w):
    return f"{w:032b}"


def hexs(w):
    return f"{w:08X}"


def _x(i):
    """left edge of bit cell i, i counted from the left (0 = bit 31)"""
    return i * CW + (i // 4) * (GN - GI) + i * GI


WIDTH = _x(31) + CW


def word(pfx, w, labels=None):
    labels = {"s": "S", "e": "E", "f": "F", **(labels or {})}
    b, h = bits(w), hexs(w)
    o = [f'<div class="fp-word" id="{pfx}" style="width:{WIDTH}px" dir="ltr">']
    for k in range(8):                                   # hex digits, centred over their nibble
        x = _x(4 * k)
        wn = _x(4 * k + 3) + CW - x
        o.append(f'<span class="fp-hex" id="{pfx}-h-{k}" style="left:{x}px;width:{wn}px">{h[k]}</span>')
    for name, a, z in (("s", 0, 0), ("e", 1, 8), ("f", 9, 31)):   # field bands, one rect per nibble piece
        segs = []
        i = a
        while i <= z:
            j = min(z, (i // 4) * 4 + 3)
            segs.append(f'<i style="left:{_x(i) - 2}px;width:{_x(j) + CW - _x(i) + 4}px"></i>')
            i = j + 1
        o.append(f'<span class="fp-band fp-{name} h" id="{pfx}-{name}">{"".join(segs)}</span>')
    for k in range(8):
        cells = "".join(f'<span class="fp-bit" style="left:{_x(4 * k + j)}px">{b[4 * k + j]}</span>' for j in range(4))
        o.append(f'<span class="fp-nib h" id="{pfx}-n-{k}">{cells}</span>')
    for i in range(32):
        o.append(f'<i class="fp-ring h" id="{pfx}-b-{31 - i}" style="left:{_x(i) - 4}px"></i>')
    for name, a, z in (("s", 0, 0), ("e", 1, 8), ("f", 9, 31)):
        x0, x1 = _x(a), _x(z) + CW
        o.append(f'<span class="fp-lab fp-{name} h" id="{pfx}-l{name}" style="left:{x0}px;width:{x1 - x0}px">'
                 f'<i></i><b>{labels[name]}</b></span>')
    ix = "".join(f'<span style="left:{_x(31 - n)}px">{n}</span>' for n in (31, 30, 23, 22, 0))
    o.append(f'<span class="fp-ix h" id="{pfx}-ix">{ix}</span>')
    o.append("</div>")
    return "".join(o)


def split(pfx, w):
    """the regrouped word: S | E | F as three boxes of bits; ids {pfx}-gs / -ge / -gf"""
    b = bits(w)
    parts = (("s", b[0]), ("e", b[1:9]), ("f", b[9:]))
    return ('<div class="fp-split" dir="ltr">' + "".join(
        f'<span class="fp-g fp-{n} h" id="{pfx}-g{n}">{v}</span>' for n, v in parts) + "</div>")

# -*- coding: utf-8 -*-
"""Pronunciation lexicon for the מבוא למערכות מחשב videos: the shared machinery (tools/video/lexicon_base.py) plus the
subject's own terms. TeX is spoken token by token (TEX_TOKENS, longest first); a span with any token outside the
table is refused, and the script must give P(..., say=...).
Per-course additions go in videos/lex_<course>.py (WORDS, HOMOPHONES, TEX_TOKENS), merged below.
Latin letters in say= text are misread by the voice: write them in Hebrew letters (אֶס, אִי, אֶף, הֶקְסָה).

Number shapes this app speaks by itself (anything else: say=):
  $\\mathtt{0x41A00000}$ or $0x41A00000$ -> "הֶקְסָה ארבע אחת אֵיי אפס ..." (hex digit by digit; A..F as letter names)
  $10000011_2$, $\\mathtt{0110}$ and any bare 0/1 string of 3+ digits -> digit by digit ("אחת אפס אפס ...")
  a bare "10" or "11" is read as a NUMBER (ten, eleven): write a two-bit binary as $10_2$
  a bare 0/1 string of 3+ digits is ALWAYS binary: the decimals 100, 101, 1000, … need say=
  other numbers (129, 0.75) are read by the voice as numbers; $2^{-126}$ -> "שתיים בחזקת מינוס 126"
"""
import re
from lexicon_base import *          # noqa: F401,F403
from lexicon_base import WORDS, SYMBOL, base_tex_say

WORDS.update({
    "IEEE-754": "אַי טְרִיפֶּל אִי שבע חמש ארבע",
    "MIPS": "מִיפְּס",
    "הקסה": "הֶקְסָה",
    "בהקסה": "בְּהֶקְסָה",
    "ההקסה": "הַהֶקְסָה",
    "ניבל": "נִיבֵּל",
    "ניבלים": "נִיבֵּלִים",
})

# meaning-flipping mishearings to flag in the STT report: {what the recognizer wrote: what was said}
HOMOPHONES = {"שלא": "שלו", "לו": "לא"}

HEX = {**DIGIT, "A": "אֵיי", "B": "בִּי", "C": "סִי", "D": "דִּי", "E": "אִי", "F": "אֶף"}   # noqa: F405

TEX_TOKENS = {
    r"\infty": "אינסוף", r"\to": "שואף ל", r"\Rightarrow": "גורר", r"\ne": "שונה מ", r"\neq": "שונה מ",
    r"=": "שווה", r"<": "קטן מ", r">": "גדול מ", r"\le": "קטן או שווה ל", r"\leq": "קטן או שווה ל",
    r"\ge": "גדול או שווה ל", r"\geq": "גדול או שווה ל", r"\cdot": "כפול", r"\times": "כפול", r"+": "ועוד", r"-": "פחות",
    r",": ",", r"|": ",", r"^2": "בריבוע",
    # the three IEEE-754 fields and the usual one-letter names
    "S": "אֶס", "E": "אִי", "F": "אֶף", "x": "אִקְס", "y": "וַואי", "n": "אֶן", "k": "קֵיי",
}
import importlib, pathlib
for _f in sorted(pathlib.Path(__file__).parent.glob("lex_*.py")):   # per-course additions: lex_ieee754.py, …
    _m = importlib.import_module(_f.stem)
    WORDS.update(getattr(_m, "WORDS", {}))
    HOMOPHONES.update(getattr(_m, "HOMOPHONES", {}))
    TEX_TOKENS.update(getattr(_m, "TEX_TOKENS", {}))
for d, s in DIGIT.items():                       # noqa: F405
    TEX_TOKENS[d] = s
_TOK = sorted(TEX_TOKENS, key=len, reverse=True)


def hex_say(h):
    """'0x41A0' / '41A0' -> 'הֶקְסָה ארבע אחת אֵיי אפס'"""
    h = re.sub(r"^0[xX]", "", h)
    return "הֶקְסָה " + " ".join(HEX[c] for c in h.upper())


def bits_say(b):
    """'10000011' -> digit by digit; spaces/thin spaces between groups are ignored"""
    return " ".join(DIGIT[c] for c in b if c in "01")   # noqa: F405


_HEXRE = re.compile(r"0[xX][0-9A-Fa-f]+")
_BINRE = re.compile(r"(?:[01]+(?:\\[ ,]|\s)*)+_\{?2\}?|[01]{3,}")


def _spell(t):
    """speak a TeX span token by token; None if a token is unknown"""
    t = re.sub(r"\\(?:mathtt|texttt|mathrm|text)\{([^{}]*)\}", r"\1", t)
    t = t.replace(r"\,", " ").replace(r"\ ", " ").replace(r"\;", " ")
    out, i = [], 0
    while i < len(t):
        c = t[i]
        if c in " {}":
            i += 1
            continue
        m = _HEXRE.match(t, i)
        if m:
            out.append(hex_say(m.group(0)))
            i = m.end()
            continue
        m = _BINRE.match(t, i)
        if m:
            out.append(bits_say(re.sub(r"_\{?2\}?$", "", m.group(0))))
            i = m.end()
            continue
        m = re.match(r"\^\{?(-?)(\d+)\}?", t[i:])
        if m:                                    # 2^{-126}: "בחזקת מינוס 126"
            out.append("בחזקת " + ("מינוס " if m.group(1) else "") + m.group(2))
            i += m.end()
            continue
        m = re.match(r"_\{?(\d+)\}?", t[i:])
        if m:                                    # b_7, E_1: the index as a number
            out.append(m.group(1))
            i += m.end()
            continue
        m = re.match(r"\d+(?:\.\d+)?", t[i:])
        if m and len(m.group(0)) > 1:            # 129, 0.75: as a number (the voice reads numerals well)
            out.append(m.group(0))
            i += m.end()
            continue
        hit = next((k for k in _TOK if t.startswith(k, i)), None)
        if hit is None:
            return None
        out.append(TEX_TOKENS[hit])
        i += len(hit)
    s = " ".join(out).replace(" ,", ",")
    s = re.sub(r"(^|\s)([לבמ])\s+", r"\1\2", s)      # "קטן מ" + "אֶס": one word, not the letter's name
    return re.sub(r"\s+", " ", s).strip() or None


def tex_say(tex):
    return _spell(tex.strip())

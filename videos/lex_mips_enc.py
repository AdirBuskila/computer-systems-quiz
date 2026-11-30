# -*- coding: utf-8 -*-
"""mips_enc lexicon additions: MIPS register names as the mips_enc scripts write them in subtitles, i.e. with the
dollar sign as the HTML entity &#36; (w_mips_enc.r('t3') -> '&#36;t3'), so these keys never touch other courses' text.
Read the way the course reads them: "טִי שלוש", "אֶס פִּי"; a numbered register $5 -> "דּוֹלָר חמש"."""

_N = ["אפס", "אחת", "שתיים", "שלוש", "ארבע", "חמש", "שש", "שבע", "שמונה", "תשע", "עשר", "אחת עשרה", "שתים עשרה",
      "שלוש עשרה", "ארבע עשרה", "חמש עשרה", "שש עשרה", "שבע עשרה", "שמונה עשרה", "תשע עשרה", "עשרים"]
_N += ["עשרים ו" + x for x in _N[1:10]] + ["שלושים", "שלושים ואחת"]
_L = {"t": "טִי", "s": "אֶס", "a": "אֵיי", "v": "וִי", "k": "קֵיי"}
_SPECIAL = {"zero": "זִירוֹ", "at": "אֵיי טִי", "gp": "גִ'י פִּי", "sp": "אֶס פִּי", "fp": "אֶף פִּי", "ra": "אָר אֵיי"}
_NAMES = ['zero', 'at', 'v0', 'v1', 'a0', 'a1', 'a2', 'a3', 't0', 't1', 't2', 't3', 't4', 't5', 't6', 't7',
          's0', 's1', 's2', 's3', 's4', 's5', 's6', 's7', 't8', 't9', 'k0', 'k1', 'gp', 'sp', 'fp', 'ra']

WORDS = {}
for _n in _NAMES:
    WORDS["&#36;" + _n] = _SPECIAL.get(_n) or (_L[_n[0]] + " " + _N[int(_n[1:])])
for _i in range(32):
    WORDS[f"&#36;{_i}"] = "דּוֹלָר " + _N[_i]

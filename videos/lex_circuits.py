# -*- coding: utf-8 -*-
"""Pronunciation additions for the circuits videos (G01..G08), merged by lexicon.py into every video of the app.
Subscripted names (D_3, I_2, Q_0, S_1, C_{in}) are spoken as one token; anything with parentheses or \\overline
still needs an explicit say=."""

WORDS = {
    "Enable": "אֶנֵייבֶּל",
    "MUX": "מַקְס",
    "MSB": "אֶם אֶס בִּי",
    "FA": "אֶף אֵיי",
    "HA": "אֵיי אֵייץ'",
    "D-flip-flop": "דִּי פְלִיפְּ פְלוֹפּ",
}

_N = {"0": "אפס", "1": "אחת", "2": "שתיים", "3": "שלוש", "4": "ארבע", "5": "חמש", "6": "שש", "7": "שבע"}
TEX_TOKENS = {
    "X": "אִקְס", "Y": "וַואי", "E": "אִי",
    r"C_{in}": "סִי אִין", r"C_{out}": "סִי אָאוּט",
}
for _i in range(8):
    TEX_TOKENS[f"D_{_i}"] = f"דִּי {_N[str(_i)]}"
    TEX_TOKENS[f"I_{_i}"] = f"אַיי {_N[str(_i)]}"
    TEX_TOKENS[f"D_{{{_i}}}"] = f"דִּי {_N[str(_i)]}"
    TEX_TOKENS[f"I_{{{_i}}}"] = f"אַיי {_N[str(_i)]}"
for _i in range(4):
    TEX_TOKENS[f"Q_{_i}"] = f"קְיוּ {_N[str(_i)]}"
for _i in range(2):
    TEX_TOKENS[f"S_{_i}"] = f"אֶס {_N[str(_i)]}"

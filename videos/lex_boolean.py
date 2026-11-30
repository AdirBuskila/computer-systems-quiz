# -*- coding: utf-8 -*-
"""Pronunciation additions for the boolean videos (B01..B08), merged by lexicon.py into every video of the app.
Gate / operator names in Hebrew letters; TeX: \\oplus, the variables A..D and their complements ("אֵיי בָּר").
Anything with parentheses or \\overline still needs an explicit say= (on purpose: grouping must be spoken)."""

WORDS = {
    "XNOR": "אֶקְס נוֹר",
    "XOR": "קְסוֹר",
    "AND": "אֶנְד",
    "NOT": "נוֹט",
    "OR": "אוֹר",
}

TEX_TOKENS = {
    r"\oplus": "קְסוֹר",
    r"\bar A": "אֵיי בָּר", r"\bar B": "בִּי בָּר", r"\bar C": "סִי בָּר", r"\bar D": "דִּי בָּר",
    "A": "אֵיי", "B": "בִּי", "C": "סִי", "D": "דִּי",
}

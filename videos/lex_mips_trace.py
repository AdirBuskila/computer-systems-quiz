# -*- coding: utf-8 -*-
"""Spoken forms for the mips_trace videos (T01..T09), merged into the app lexicon.

Registers: a subtitle writes a register as the HTML entity "&#36;4" (a bare "$" would open TeX). The w_mips_trace
helpers P()/h() turn "§4" into that entity, and the voice reads it as "דולר ארבע". Longest keys win, so "&#36;10"
is replaced before "&#36;1".
Opcodes: the MIPS instruction names, read the way they are said in class.
"""
_NUM = ["אפס", "אחת", "שתיים", "שלוש", "ארבע", "חמש", "שש", "שבע", "שמונה", "תשע", "עשר", "אחת עשרה", "שתים עשרה",
        "שלוש עשרה", "ארבע עשרה", "חמש עשרה", "שש עשרה", "שבע עשרה", "שמונה עשרה", "תשע עשרה", "עשרים",
        "עשרים ואחת", "עשרים ושתיים", "עשרים ושלוש", "עשרים וארבע", "עשרים וחמש", "עשרים ושש", "עשרים ושבע",
        "עשרים ושמונה", "עשרים ותשע", "שלושים", "שלושים ואחת"]

WORDS = {f"&#36;{n}": f"דולר {w}" for n, w in enumerate(_NUM)}
WORDS.update({
    "addi": "אַדִּי",
    "add": "אַד",
    "sub": "סַאבּ",
    "slt": "אֶס אֶל טִי",
    "beq": "בִּי אִי קְיוּ",
    "bne": "בִּי אֶן אִי",
    "lw": "לוֹד וֶורְד",
    "sw": "סְטוֹר וֶורְד",
})
# not here on purpose (too generic for an app-wide table, e.g. the boolean course): and, if, else, j -> say=

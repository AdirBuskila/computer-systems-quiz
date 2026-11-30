# -*- coding: utf-8 -*-
"""M06 · הסתעפויות וקפיצות — video script (build: tools/video/vid.py M06).

Source: courses/mips_enc/C06.js (lesson + goal: the offset of beq/bne, encoding and decoding j).
Exam anchor: 22B-A-Q17 (bne $t7, $sp, cont at 0x10000100, cont = 0x10000180 -> 0x15FD001F), no guided quiz uses
it; not a twin of the quiz items 23A-B-Q17 (bne $gp,$s5 backward, C06) or 25B-A-Q17 (beq, boss).
Worked examples (addresses chosen apart from every C06 quiz/lesson address, words checked fresh):
  forward  beq $s1, $t2, L  at 0x00400A08, L = 0x00400A2C -> imm 8  -> 0x122A0008
  backward bne $t4, $zero, L at 0x00400A40, L = 0x00400A18 -> imm -11 = 0xFFF5 -> 0x1580FFF5 (decoded back too)
  jump     j L at 0x00400A50, L = 0x00400B80 -> target 0x01002E0 -> 0x081002E0
All words come from the course checker's assembler (relative to PC+4) and are asserted.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_mips_enc as mx

r, R, code = mx.r, mx.R, mx.code

# ---------------------------------------------------------------- numbers (verified)
PC1, L1 = 0x00400A08, 0x00400A2C
W1 = mx.assemble(f"beq $s1, $t2, {L1}", PC1)
assert (L1 - (PC1 + 4)) == 0x20 == 32 and 32 // 4 == 8
assert {k: v[0] for k, v in mx.fields(W1).items()} == dict(op=4, rs=17, rt=10, imm=8) and W1 == 0x122A0008
assert mx.nib(mx.bits(W1)) == "0001 0010 0010 1010 0000 0000 0000 1000"

PC2, L2 = 0x00400A40, 0x00400A18
W2 = mx.assemble(f"bne $t4, $zero, {L2}", PC2)
assert L2 - (PC2 + 4) == -0x2C == -44 and -44 // 4 == -11 and (-11) & 0xFFFF == 0xFFF5 == (0xFFFF - 0x000B) + 1
assert {k: v[0] for k, v in mx.fields(W2).items()} == dict(op=5, rs=12, rt=0, imm=0xFFF5) and W2 == 0x1580FFF5
assert mx.disassemble(W2, PC2)[1]["target"] == L2 == PC2 + 4 + 4 * (-11)

PC3, L3 = 0x00400A50, 0x00400B80
W3 = mx.assemble(f"j {L3}", PC3)
assert L3 // 4 == 0x001002E0 and 0x400000 // 4 == 0x100000 and 0xB80 // 4 == 0x2E0
assert W3 == 0x08000000 + 0x001002E0 == 0x081002E0 and 2 << 26 == 0x08000000
assert mx.disassemble(W3, PC3)[1]["target"] == L3 and (PC3 + 4) >> 28 == 0
mx.assert_fresh(W1, W2, W3)
QUIZ_ADDR = {0x00400100, 0x00400140, 0x00400200, 0x00400180, 0x00400400, 0x00400410, 0x00400050, 0x00400020,
             0x00400040, 0x00400000, 0x10000200}
assert not QUIZ_ADDR & {PC1, L1, PC2, L2, PC3, L3}

Q = BANK["22B-A-Q17"]
PCX, LX = 0x10000100, 0x10000180
WX = mx.assemble(f"bne $t7, $sp, {LX}", PCX)
assert Q["correctId"] == "a" and "0x10000100" in Q["question"] and "0x10000180" in Q["question"]
OV = {o["id"]: int(o["value"], 16) for o in Q["options"]}
assert OV["a"] == WX == 0x15FD001F
assert LX - (PCX + 4) == 0x7C == 124 and 124 // 4 == 31 == 0x1F
assert OV["b"] & 0xFFFF == (LX - PCX) // 4 == 0x20                                   # measured from PC
assert all(OV[k] >> 16 == 0x17AF for k in "def") and mx.pack("I", op=5, rs=29, rt=15) >> 16 == 0x17AF   # rs/rt swap
assert mx.nib(mx.bits(WX))[:19] == "0001 0101 1111 1101"
OPTS = [(o["id"], mx.bank_opt(o["value"])) for o in Q["options"]]

# ---------------------------------------------------------------- figures
NAMES = list(dict(mx.FMT["I"]))
LAB = lambda p, f="I": [f"{p}-f-{n}" for n in dict(mx.FMT[f])] + [f"{p}-l-{n}" for n in dict(mx.FMT[f])]
FB = lambda p, f="I": [f"{p}-fb-{n}" for n in dict(mx.FMT[f])]
HEX = lambda p: [f"{p}-h-{k}" for k in range(8)] + [f"{p}-ns"]
mono = lambda s: f'<span class="mono">{s}</span>'
LIST1 = mx.table("l1", ["כתובת", "פקודה"],
                 [[mono("0x00400A08"), code("beq $s1, $t2, L")], [mono("0x00400A0C"), code("…")],
                  [mono("…"), code("…")], [mono("0x00400A2C"), code("L: …")]])

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נקודד הסתעפויות וקפיצות."),
    P("נראה למה שדה הקבוע של beq ו-bne הוא לא כתובת, ואיך j שומרת כתובת שלמה.",
      say="נראה למה שדה הקבוע של בִּי אִי קְיוּ ובִּי אֶן אִי הוא לא כתובת, ואיך גֵ'יי שומרת כתובת שלמה."),
    P("ובסוף נפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">M06 · קידוד פקודות MIPS</div><h1>הסתעפויות וקפיצות</h1>'
         '<p>לחשב offset של beq/bne ולקודד ולפענח j.</p>', layout="title")

idea = Scene("idea", "מרחק במילים, מ-PC+4", [
    P("beq ו-bne הן פקודות I. הן משוות שני אוגרים, ואם צריך, קופצות לתווית.",
      say="בִּי אִי קְיוּ ובִּי אֶן אִי הן פקודות אַיי. הן משוות שני אוגרים, ואם צריך, קופצות לתווית.", do=show("i-1")),
    P("לכתובת של התווית אין מקום: יש רק שישה עשר ביטים. לכן שומרים מרחק, לא כתובת."),
    P("המרחק נמדד מהפקודה שאחרי ההסתעפות, כלומר מ-PC ועוד ארבע.",
      say="המרחק נמדד מהפקודה שאחרי ההסתעפות, כלומר מפִּי סִי ועוד ארבע.", do=show("i-2")),
    P("וכל פקודה היא ארבעה בתים, אז את המרחק סופרים במילים: מחלקים בארבע.", do=show("i-3")),
    P("אם התווית מאחור, המרחק שלילי, ונכתב במשלים לשתיים.", do=show("i-4")),
    P("op של beq הוא ארבע, ושל bne חמש. כאן rs הוא האוגר הראשון בכתיבה, ו-rt השני.",
      say="האוֹפְּקוֹד של בִּי אִי קְיוּ הוא ארבע, ושל בִּי אֶן אִי חמש. כאן אָר אֶס הוא האוגר הראשון בכתיבה, ואָר טִי השני.",
      do=show("i-5"), hold=0.4),
], stage='<div class="me-stack">' + st.card("i-f", "rule",
         "$\\text{imm} = \\dfrac{\\text{target} - (PC+4)}{4}$").replace(' h"', '"') + "</div>",
   panel=st.card("i-1", "plain", f"{code('beq rs, rt, L')}: פורמט I")
         + st.card("i-2", "trap", "⚠️ מודדים מ-PC+4, לא מ-PC")
         + st.card("i-3", "plain", "בתים ← מילים: חלקי 4")
         + st.card("i-4", "plain", "אחורה: שלילי, משלים ל-2")
         + st.card("i-5", "plain", "beq: ‏op = 4 · bne: ‏op = 5 · rs, rt לפי הסדר"))

ex1 = Scene("ex1", "קדימה ואחורה", [
    P("ההסתעפות beq s אחת, t שתיים, L, יושבת בכתובת $\\mathtt{0x00400A08}$.",
      say="ההסתעפות בִּי אִי קְיוּ אֶס אחת, טִי שתיים, אֶל, יושבת בכתובת הֶקְסָה אפס אפס ארבע אפס אפס אֵיי אפס שמונה.",
      do=show("l1-row-0")),
    P("הפקודה הבאה, PC ועוד ארבע, היא $\\mathtt{0x00400A0C}$.",
      say="הפקודה הבאה, פִּי סִי ועוד ארבע, היא הֶקְסָה אפס אפס ארבע אפס אפס אֵיי אפס סִי.", do=show("l1-row-1", "l1-row-2")),
    P("והתווית L בכתובת $\\mathtt{0x00400A2C}$.", say="והתווית אֶל בכתובת הֶקְסָה אפס אפס ארבע אפס אפס אֵיי שתיים סִי.",
      do=show("l1-row-3")),
    P("ההפרש: $\\mathtt{0x2C}$ פחות $\\mathtt{0x0C}$, כלומר $\\mathtt{0x20}$, שלושים ושניים בתים.",
      say="ההפרש: הֶקְסָה שתיים סִי פחות הֶקְסָה אפס סִי, כלומר הֶקְסָה שתיים אפס, שלושים ושניים בתים.", do=show("a-1")),
    P("חלקי ארבע: שמונה מילים. זה ה-immediate.", say="חלקי ארבע: שמונה מילים. זה האִימִידְיֵאט.", do=show("a-2")),
    P("op ארבע, rs s אחת שבע עשרה, rt t שתיים עשר. המילה: $\\mathtt{0x122A0008}$.",
      say="אוֹפְּקוֹד ארבע, אָר אֶס אֶס אחת שבע עשרה, אָר טִי טִי שתיים עשר. המילה: הֶקְסָה אחת שתיים שתיים אֵיי אפס אפס אפס שמונה.",
      do=show("a-w"), hold=0.4),
    P("עכשיו אחורה: bne t ארבע, zero, L, בכתובת $\\mathtt{0x00400A40}$, ו-L ב-$\\mathtt{0x00400A18}$.",
      say="עכשיו אחורה: בִּי אֶן אִי טִי ארבע, זִירוֹ, אֶל, בכתובת שמסתיימת באֵיי ארבע אפס, ואֶל בכתובת שמסתיימת באֵיי אחת שמונה.",
      do=show("b-0")),
    P("PC ועוד ארבע הוא $\\mathtt{0xA44}$. ההפרש: $\\mathtt{0xA18}$ פחות $\\mathtt{0xA44}$, מינוס ארבעים וארבעה בתים.",
      say="פִּי סִי ועוד ארבע מסתיים באֵיי ארבע ארבע. ההפרש: אֵיי אחת שמונה פחות אֵיי ארבע ארבע, מינוס ארבעים וארבעה בתים.",
      do=show("b-1")),
    P("חלקי ארבע: מינוס אחת עשרה. אחת עשרה זה $\\mathtt{0x000B}$. $\\mathtt{F}$ פחות כל ספרה ועוד אחת: $\\mathtt{0xFFF5}$.",
      say="חלקי ארבע: מינוס אחת עשרה. אחת עשרה זה הֶקְסָה אפס אפס אפס בִּי. אֶף פחות כל ספרה ועוד אחת: אֶף אֶף אֶף חמש.",
      do=show("b-2")),
    P("המילה: $\\mathtt{0x1580FFF5}$. ובדיקה הפוכה: ארבע ועוד ארבע כפול מינוס אחת עשרה מחזיר בדיוק ל-L.",
      say="המילה: הֶקְסָה אחת חמש שמונה אפס אֶף אֶף אֶף חמש. ובדיקה הפוכה: ארבע ועוד ארבע כפול מינוס אחת עשרה מחזיר בדיוק לאֶל.",
      do=show("b-w"), hold=0.5),
], stage='<div class="me-stack">' + LIST1 + "</div>",
   panel=st.card("a-1", "plain", "$\\mathtt{0x2C} - \\mathtt{0x0C} = \\mathtt{0x20} = 32$")
         + st.card("a-2", "plain", "$32 / 4 = 8$")
         + st.card("a-w", "ex", "$\\mathtt{0x122A0008}$")
         + st.card("b-0", "plain", f"{code('bne $t4, $zero, L')}: ‏A40 ← A18")
         + st.card("b-1", "plain", "$\\mathtt{0xA18} - \\mathtt{0xA44} = -44$")
         + st.card("b-2", "plain", "$-44/4 = -11 \\to \\mathtt{0xFFF5}$")
         + st.card("b-w", "ex", "$\\mathtt{0x1580FFF5}$"))

ex2 = Scene("ex2", "קפיצה j", [
    P("קפיצה j היא פורמט J: op שתיים, ואחריו target של עשרים ושישה ביטים.",
      say="קפיצת גֵ'יי היא פורמט גֵ'יי: אוֹפְּקוֹד שתיים, ואחריו טַרְגֶט של עשרים ושישה ביטים.",
      do=show(*LAB("w3", "J"))),
    P("כאן אין מרחק. target הוא הכתובת עצמה, חלקי ארבע.",
      say="כאן אין מרחק. הטַרְגֶט הוא הכתובת עצמה, חלקי ארבע.", do=show("c-1")),
    P("למשל, j L בכתובת $\\mathtt{0x00400A50}$, כש-L היא $\\mathtt{0x00400B80}$.",
      say="למשל, גֵ'יי אֶל בכתובת שמסתיימת באֵיי חמש אפס, כשאֶל היא הֶקְסָה אפס אפס ארבע אפס אפס בִּי שמונה אפס.",
      do=show("c-2")),
    P("הכתובת של הקפיצה עצמה לא משנה כאן. מחלקים את היעד בארבע.", do=show("c-3")),
    P("$\\mathtt{0x400000}$ חלקי ארבע זה $\\mathtt{0x100000}$, ו-$\\mathtt{0xB80}$ חלקי ארבע זה $\\mathtt{0x2E0}$.",
      say="הֶקְסָה ארבע ואחריו חמישה אפסים, חלקי ארבע, זה הֶקְסָה אחת ואחריו חמישה אפסים. והֶקְסָה בִּי שמונה אפס חלקי ארבע זה הֶקְסָה שתיים אִי אפס.",
      do=show("c-4", "w3-v-target")),
    P("op שתיים בשישה ביטים הוא $000010$, ובראש המילה הוא שווה $\\mathtt{0x08000000}$.",
      say="אוֹפְּקוֹד שתיים בשישה ביטים הוא אפס אפס אפס אפס אחת אפס, ובראש המילה הוא שווה הֶקְסָה אפס שמונה ואחריו שישה אפסים.",
      do=show("w3-v-op", *FB("w3", "J"))),
    P("מחברים: $\\mathtt{0x081002E0}$.", do=show(*HEX("w3"), "c-w")),
    P("והמלכודת: לא מחשבים כאן הפרש מ-PC ועוד ארבע. j היא כתובת מוחלטת.",
      say="והמלכודת: לא מחשבים כאן הפרש מפִּי סִי ועוד ארבע. גֵ'יי היא כתובת מוחלטת.", do=show("c-t"), hold=0.5),
], stage='<div class="me-stack">' + mx.word("w3", W3, "J", {"op": "2", "target": "0x00400B80 / 4 = 0x01002E0"}) + "</div>",
   panel=st.card("c-1", "rule", "🔑 j: ‏target = כתובת / 4")
         + st.card("c-2", "plain", f"{code('j L')}, ‏L = $\\mathtt{{0x00400B80}}$")
         + st.card("c-3", "plain", "כתובת הקפיצה לא נכנסת לחישוב")
         + st.card("c-4", "plain", "$\\mathtt{0x00400B80} / 4 = \\mathtt{0x001002E0}$")
         + st.card("c-w", "ex", "$\\mathtt{0x08000000} + \\mathtt{0x001002E0}$<br>$= \\mathtt{0x081002E0}$")
         + st.card("c-t", "trap", "⚠️ j: כתובת מוחלטת, לא הפרש"))

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>התרגום של {code("bne $t7, $sp, cont")} לשפת מכונה '
        '(הכתובות משמאל):</div>')
exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: bne t שבע, sp, cont, בכתובת $\\mathtt{0x10000100}$, ו-cont בכתובת $\\mathtt{0x10000180}$.",
      say="שאלה ממבחן: בִּי אֶן אִי טִי שבע, אֶס פִּי, קוֹנְט, בכתובת שמסתיימת באחת אפס אפס, וקוֹנְט בכתובת שמסתיימת באחת שמונה אפס.",
      do=show("q-opts")),
    P("שני דברים מפרידים בין האפשרויות: ארבע הספרות הראשונות, והמרחק."),
    P("op של bne חמש. rs הוא t שבע, חמש עשרה, ו-rt הוא sp, עשרים ותשע.",
      say="האוֹפְּקוֹד של בִּי אֶן אִי חמש. אָר אֶס הוא טִי שבע, חמש עשרה, ואָר טִי הוא אֶס פִּי, עשרים ותשע.",
      do=show(*LAB("wx"), "wx-v-op", "wx-v-rs", "wx-v-rt", *[f"wx-fb-{n}" for n in ("op", "rs", "rt")])),
    P("מקבצים: $\\mathtt{15FD}$. מי שהחליף בין האוגרים קיבל $\\mathtt{17AF}$.",
      say="מקבצים: אחת חמש אֶף דִּי. מי שהחליף בין האוגרים קיבל אחת שבע אֵיי אֶף.",
      do=show("wx-ns", *[f"wx-h-{k}" for k in range(4)], "q-x-d", "q-x-e", "q-x-f")),
    P("עכשיו המרחק. PC ועוד ארבע זה $\\mathtt{0x10000104}$.",
      say="עכשיו המרחק. פִּי סִי ועוד ארבע מסתיים באחת אפס ארבע.", do=show("x-1")),
    P("$\\mathtt{0x180}$ פחות $\\mathtt{0x104}$ זה $\\mathtt{0x7C}$, מאה עשרים וארבעה בתים. חלקי ארבע: שלושים ואחת.",
      say="אחת שמונה אפס פחות אחת אפס ארבע זה הֶקְסָה שבע סִי, מאה עשרים וארבעה בתים. חלקי ארבע: שלושים ואחת.",
      do=show("x-2")),
    P("שלושים ואחת בהקסה זה $\\mathtt{0x1F}$. התשובה: $\\mathtt{0x15FD001F}$.",
      say="שלושים ואחת בהקסה זה הֶקְסָה אחת אֶף. התשובה: הֶקְסָה אחת חמש אֶף דִּי אפס אפס אחת אֶף.",
      do=show("wx-v-imm", "wx-fb-imm", *[f"wx-h-{k}" for k in range(4, 8)], "q-ok-a")),
    P("והמלכודת: מי שמדד מ-PC עצמו קיבל $\\mathtt{0x80}$ חלקי ארבע, $\\mathtt{0x20}$. מילה אחת יותר מדי.",
      say="והמלכודת: מי שמדד מפִּי סִי עצמו קיבל הֶקְסָה שמונה אפס חלקי ארבע, הֶקְסָה שתיים אפס. מילה אחת יותר מדי.",
      do=show("q-x-b", "q-x-c"), hold=0.5),
], stage='<div class="me-stack">'
         + st.card("x-0", "ex", "$PC = \\mathtt{0x10000100}$ · ‏cont = $\\mathtt{0x10000180}$").replace(' h"', '"')
         + mx.word("wx", WX, "I", {"op": "5", "rs": "15", "rt": "29", "imm": "31 = 0x1F"})
         + st.card("x-1", "plain", "$PC+4 = \\mathtt{0x10000104}$")
         + st.card("x-2", "ex", "$(\\mathtt{0x180} - \\mathtt{0x104})/4 = 124/4 = 31$") + "</div>",
   panel=STEM + st.options("q", OPTS))

recap = Scene("recap", "סיכום", [
    P("לסיכום: בהסתעפות, ה-immediate הוא מרחק במילים, מ-PC ועוד ארבע.",
      say="לסיכום: בהסתעפות, האִימִידְיֵאט הוא מרחק במילים, מפִּי סִי ועוד ארבע.", do=show("r-1")),
    P("אחורה זה שלילי, במשלים לשתיים. ובפענוח הולכים הפוך: PC ועוד ארבע, ועוד ארבע כפול ה-immediate.",
      say="אחורה זה שלילי, במשלים לשתיים. ובפענוח הולכים הפוך: פִּי סִי ועוד ארבע, ועוד ארבע כפול האִימִידְיֵאט.",
      do=show("r-2")),
    P("וב-j אין מרחק: הכתובת חלקי ארבע, אחרי op שתיים. נתראה בשלב הבא.",
      say="ובגֵ'יי אין מרחק: הכתובת חלקי ארבע, אחרי אוֹפְּקוֹד שתיים. נתראה בשלב הבא.", do=show("r-3"), hold=0.6),
], stage='<div class="me-stack">' + st.card("r-f", "rule",
         "$\\text{imm} = \\dfrac{\\text{target} - (PC+4)}{4}$").replace(' h"', '"') + "</div>",
   panel=st.card("r-1", "rule", "🔑 imm = מרחק במילים מ-PC+4")
         + st.card("r-2", "plain", "פענוח: יעד = PC + 4 + 4 · imm")
         + st.card("r-3", "rule", "🔑 j: ‏target = כתובת / 4, ‏op = 2"))

VIDEO = Video("M06", "mips_enc", "הסתעפויות וקפיצות", [title, idea, ex1, ex2, exam, recap], bank={"22B-A-Q17": "a"})
mx.check_says(VIDEO)

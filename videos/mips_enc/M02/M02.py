# -*- coding: utf-8 -*-
"""M02 · קידוד פקודות R — video script (build: tools/video/vid.py M02).

Source: courses/mips_enc/C02.js (lesson + goal: encode add/sub/and/or/xor/slt to hex).
Exam part: an original question in exam style (bank={}). VIDEO_PLAN.md proposed 23B-B-Q17 (slt $v1,$t8,$s4), but its
answer 0x0314182A is exactly the word of the C03 quiz item mips_enc-C03-Q3, so solving it here would answer a quiz
question of this course; its twin 24A-A-Q17 is the same item. The other free R-encoding items are quiz items.
The original: add $s4, $t9, $a2 with the three classic wrong options (writing order, rs/rt swapped, wrong funct).
Worked examples: sub $t1, $s2, $t0 and or $v0, $a1, $s7 (both checked fresh against every quiz word/instruction).
Every field and word below is computed by the course checker (tools/verify/needhelp/mips_enc/mips.py) and asserted.
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_mips_enc as mx

r, R, code = mx.r, mx.R, mx.code

# ---------------------------------------------------------------- numbers (verified)
A1 = "sub $t1, $s2, $t0"
W1 = mx.assemble(A1)
F1 = mx.fields(W1)
assert {k: v[0] for k, v in F1.items()} == dict(op=0, rs=18, rt=8, rd=9, shamt=0, funct=34)
assert [v[1] for v in F1.values()] == ["000000", "10010", "01000", "01001", "00000", "100010"]
assert mx.nib(mx.bits(W1)) == "0000 0010 0100 1000 0100 1000 0010 0010" and W1 == 0x02484822
assert mx.disassemble(W1)[2] == A1

A2 = "or $v0, $a1, $s7"
W2 = mx.assemble(A2)
F2 = mx.fields(W2)
assert {k: v[0] for k, v in F2.items()} == dict(op=0, rs=5, rt=23, rd=2, shamt=0, funct=37)
assert [v[1] for v in F2.values()] == ["000000", "00101", "10111", "00010", "00000", "100101"]
assert mx.nib(mx.bits(W2)) == "0000 0000 1011 0111 0001 0000 0010 0101" and W2 == 0x00B71025
assert 37 == 32 + 4 + 1 and 23 == 16 + 4 + 2 + 1

FUNCT = [("add", 32), ("sub", 34), ("and", 36), ("or", 37), ("xor", 38), ("slt", 42)]
assert all(mx.RFUNCT[k] == v for k, v in FUNCT)

# the exam-style part
AX = "add $s4, $t9, $a2"
WX = mx.assemble(AX)
FX = mx.fields(WX)
assert {k: v[0] for k, v in FX.items()} == dict(op=0, rs=25, rt=6, rd=20, shamt=0, funct=32)
assert mx.nib(mx.bits(WX)) == "0000 0011 0010 0110 1010 0000 0010 0000" and WX == 0x0326A020
OX = {"a": WX,
      "b": mx.pack("R", rs=20, rt=25, rd=6, funct=32),     # fields filled in writing order rd, rs, rt
      "c": mx.pack("R", rs=6, rt=25, rd=20, funct=32),     # rs and rt swapped
      "d": mx.pack("R", rs=25, rt=6, rd=20, funct=34)}     # funct of sub
assert len(set(OX.values())) == 4
assert [mx.hx(OX[k]) for k in "bcd"] == ["0x02993020", "0x00D9A020", "0x0326A022"]
mx.assert_fresh(A1, A2, AX, *OX.values())
OPTS = [(k, f'<span class="me-tok">{mx.hx(w)}</span>') for k, w in OX.items()]

# ---------------------------------------------------------------- figures
TAGS = {1: "rd", 2: "rs", 3: "rt"}
V1 = {"op": "0", "rs": "18", "rt": "8", "rd": "9", "shamt": "0", "funct": "34"}
V2 = {"op": "0", "rs": "5", "rt": "23", "rd": "2", "shamt": "0", "funct": "37"}
VX = {"op": "0", "rs": "25", "rt": "6", "rd": "20", "shamt": "0", "funct": "32"}
NAMES = list(dict(mx.FMT["R"]))
LAB = lambda p: [f"{p}-l-{n}" for n in NAMES]
FB = lambda p: [f"{p}-fb-{n}" for n in NAMES]
HEX = lambda p: [f"{p}-h-{k}" for k in range(8)] + [f"{p}-ns"]
FT = mx.table("ft", ["פקודה", "funct", "בהקסה", "בבינארי"],
              [[code(k), str(v), f'<span class="mono">{mx.hx(v, 2)}</span>', f'<span class="mono">{v:06b}</span>']
               for k, v in FUNCT], hidden=False)

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נקודד פקודות R: מפקודת אסמבלי למילה בהקסה.",
      say="בסרטון הזה נקודד פקודות אָר: מפקודת אסמבלי למילה בהקסה."),
    P("נראה את ארבעת השלבים, ואת המלכודת הגדולה: הסדר של האוגרים."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">M02 · קידוד פקודות MIPS</div><h1>קידוד פקודות R</h1>'
         '<p>לקודד פקודת add, sub, and, or, xor או slt להקסה.</p>', layout="title")

idea = Scene("idea", "ארבעה שלבים", [
    P("פקודת R בנויה משישה שדות: op, rs, rt, rd, shamt ו-funct.",
      say="פקודת אָר בנויה משישה שדות: אוֹפְּקוֹד, אָר אֶס, אָר טִי, אָר דִּי, שַׁמְט ופַאנְקְט.", do=show("i-1")),
    P("כדי לקודד אותה ממלאים את ששת השדות, ואז ממירים להקסה. ארבעה שלבים.", do=show("i-2")),
    P("אחת: op הוא אפס, וגם shamt אפס בכל הפקודות של השלב הזה.",
      say="אחת: האוֹפְּקוֹד הוא אפס, וגם השַׁמְט אפס בכל הפקודות של השלב הזה.", do=show("i-3")),
    P("שתיים: כל שם של אוגר הופך למספר שלו.", do=show("i-4")),
    P("שלוש: funct לפי הפעולה. הטבלה כאן: add שלושים ושתיים, sub שלושים וארבע, and שלושים ושש.",
      say="שלוש: הפַאנְקְט לפי הפעולה. הטבלה כאן: אַד שלושים ושתיים, סַאבּ שלושים וארבע, אֶנְד שלושים ושש.",
      do=show("i-5")),
    P("or שלושים ושבע, xor שלושים ושמונה, ו-slt ארבעים ושתיים.",
      say="אוֹר שלושים ושבע, אֶקְס אוֹר שלושים ושמונה, ואֶס אֶל טִי ארבעים ושתיים."),
    P("וארבע: כותבים את שלושים ושניים הביטים, ומקבצים אותם לרביעיות. כל רביעייה היא ספרת הקסה.", do=show("i-6"),
      hold=0.4),
], stage=FT,
   panel=st.card("i-1", "plain", "R: ‏op · rs · rt · rd · shamt · funct")
         + st.card("i-2", "rule", "🔑 ממלאים שדות, ואז הקסה")
         + st.card("i-3", "plain", "1. ‏op = 0, ‏shamt = 0")
         + st.card("i-4", "plain", "2. אוגרים ← מספרים")
         + st.card("i-5", "plain", "3. ‏funct לפי הטבלה")
         + st.card("i-6", "plain", "4. 32 ביטים ← רביעיות ← הקסה"))

ex1 = Scene("ex1", "sub: הסדר של האוגרים", [
    P(f"נקודד את sub {R('t1')}, {R('s2')}, {R('t0')}.",
      say="נקודד את סַאבּ טִי אחת, אֶס שתיים, טִי אפס.", do=show("w1a")),
    P("הפקודה מחשבת: t אחת שווה s שתיים פחות t אפס. היעד, t אחת, כתוב ראשון.",
      say="הפקודה מחשבת: טִי אחת שווה אֶס שתיים פחות טִי אפס. היעד, טִי אחת, כתוב ראשון.", do=show("w1a-g1")),
    P("היעד הוא rd. שני המקורות, לפי הסדר, הם rs ו-rt.",
      say="היעד הוא אָר דִּי. שני המקורות, לפי הסדר, הם אָר אֶס ואָר טִי.", do=show("w1a-g2", "w1a-g3", "a-t")),
    P("אבל בתוך המילה הסדר הוא rs, rt, rd. היעד, שנכתב ראשון, יושב בקידוד שלישי.",
      say="אבל בתוך המילה הסדר הוא אָר אֶס, אָר טִי, אָר דִּי. היעד, שנכתב ראשון, יושב בקידוד שלישי.",
      do=show(*LAB("w1"))),
    P("עכשיו ממלאים. op אפס.", say="עכשיו ממלאים. אוֹפְּקוֹד אפס.", do=show("w1-v-op")),
    P("rs הוא s שתיים, שש עשרה ועוד שתיים, שמונה עשרה.",
      say="אָר אֶס הוא אֶס שתיים, שש עשרה ועוד שתיים, שמונה עשרה.", do=show("w1-v-rs")),
    P("rt הוא t אפס, שמונה. ו-rd הוא t אחת, תשע.",
      say="אָר טִי הוא טִי אפס, שמונה. ואָר דִּי הוא טִי אחת, תשע.", do=show("w1-v-rt", "w1-v-rd")),
    P("shamt אפס, ו-funct של sub הוא שלושים וארבע.",
      say="שַׁמְט אפס, והפַאנְקְט של סַאבּ הוא שלושים וארבע.", do=show("w1-v-shamt", "w1-v-funct"), hold=0.3),
    P("כל מספר הופך לבינארי ברוחב השדה שלו. שמונה עשרה בחמישה ביטים: $10010$.",
      do=show("w1-fb-op", "w1-fb-rs")),
    P("שמונה: $01000$. תשע: $01001$.", do=show("w1-fb-rt", "w1-fb-rd")),
    P("ושלושים וארבע בשישה ביטים: שלושים ושתיים ועוד שתיים, $100010$.", do=show("w1-fb-shamt", "w1-fb-funct"),
      hold=0.3),
    P("עכשיו שוכחים מהשדות, ומקבצים לרביעיות משמאל.", do=show("w1-ns")),
    P("אפס אפס אפס אפס זה אפס. אפס אפס אחת אפס זה שתיים. אפס אחת אפס אפס זה ארבע.",
      do=show("w1-h-0", "w1-h-1", "w1-h-2")),
    P("ואז שמונה, ארבע, שמונה, שתיים, שתיים.", do=show(*[f"w1-h-{k}" for k in range(3, 8)])),
    P("המילה היא $\\mathtt{0x02484822}$.", do=show("a-w"), hold=0.5),
], stage='<div class="me-stack">' + mx.asm("w1a", A1, TAGS).replace('class="me-asm"', 'class="me-asm h"')
         + mx.word("w1", W1, "R", V1) + "</div>",
   panel=st.card("a-t", "trap", "⚠️ כתיבה: rd, rs, rt<br>קידוד: rs, rt, rd")
         + st.card("a-w", "ex", "$\\mathtt{0x02484822}$"))

ex2 = Scene("ex2", "or: עוד אחת, מהר יותר", [
    P(f"עוד אחת: or {R('v0')}, {R('a1')}, {R('s7')}.", say="עוד אחת: אוֹר וִי אפס, אֵיי אחת, אֶס שבע.",
      do=show("w2a", "w2a-g1", "w2a-g2", "w2a-g3")),
    P("rd הוא v אפס, שתיים. rs הוא a אחת, חמש. rt הוא s שבע, עשרים ושלוש.",
      say="אָר דִּי הוא וִי אפס, שתיים. אָר אֶס הוא אֵיי אחת, חמש. אָר טִי הוא אֶס שבע, עשרים ושלוש.",
      do=show(*LAB("w2"), *[f"w2-v-{n}" for n in ("rs", "rt", "rd")])),
    P("ו-funct של or הוא שלושים ושבע.", say="והפַאנְקְט של אוֹר הוא שלושים ושבע.",
      do=show("w2-v-op", "w2-v-shamt", "w2-v-funct")),
    P("בבינארי, לפי הסדר rs, rt, rd: $00101$, $10111$, $00010$.",
      say="בבינארי, לפי הסדר אָר אֶס, אָר טִי, אָר דִּי: אפס אפס אחת אפס אחת, אחת אפס אחת אחת אחת, אפס אפס אפס אחת אפס.",
      do=show("w2-fb-op", "w2-fb-rs", "w2-fb-rt", "w2-fb-rd")),
    P("ושלושים ושבע זה שלושים ושתיים ועוד ארבע ועוד אחת: $100101$.", do=show("w2-fb-shamt", "w2-fb-funct")),
    P("מקבצים לרביעיות: אפס, אפס, ואז אחת אפס אחת אחת, כלומר אחת עשרה, הספרה $\\mathtt{B}$.",
      say="מקבצים לרביעיות: אפס, אפס, ואז אחת אפס אחת אחת, כלומר אחת עשרה, הספרה בִּי.",
      do=show("w2-ns", "w2-h-0", "w2-h-1", "w2-h-2")),
    P("שימו לב שהרביעייה הזאת חוצה את הגבול בין rs ל-rt. זה בסדר: בשלב הזה כבר לא מסתכלים על השדות.",
      say="שימו לב שהרביעייה הזאת חוצה את הגבול בין אָר אֶס לאָר טִי. זה בסדר: בשלב הזה כבר לא מסתכלים על השדות.",
      do=show("b-t")),
    P("ואחריה שבע, אחת, אפס, שתיים, חמש. המילה: $\\mathtt{0x00B71025}$.",
      do=show(*[f"w2-h-{k}" for k in range(3, 8)], "b-w"), hold=0.5),
], stage='<div class="me-stack">' + mx.asm("w2a", A2, TAGS).replace('class="me-asm"', 'class="me-asm h"')
         + mx.word("w2", W2, "R", V2) + "</div>",
   panel=st.card("b-t", "rule", "🔑 בהמרה להקסה מתעלמים מגבולות השדות")
         + st.card("b-w", "ex", "$\\mathtt{0x00B71025}$"))

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>'
        f'מהו הקידוד בשפת מכונה של הפקודה {code(AX)}?</div>')
exam = Scene("exam", "שאלה בסגנון מבחן", [
    P(f"שאלה בסגנון מבחן: מהו הקידוד של add {R('s4')}, {R('t9')}, {R('a2')}?",
      say="שאלה בסגנון מבחן: מהו הקידוד של אַד אֶס ארבע, טִי תשע, אֵיי שתיים?", do=show("q-opts")),
    P("כל האפשרויות מתחילות באפס, כמו שצריך לפקודת R. אז נקודד בעצמנו.",
      say="כל האפשרויות מתחילות באפס, כמו שצריך לפקודת אָר. אז נקודד בעצמנו."),
    P("היעד s ארבע הוא rd, עשרים. rs הוא t תשע, עשרים וחמש. rt הוא a שתיים, שש.",
      say="היעד אֶס ארבע הוא אָר דִּי, עשרים. אָר אֶס הוא טִי תשע, עשרים וחמש. אָר טִי הוא אֵיי שתיים, שש.",
      do=show(*LAB("wx"), *[f"wx-v-{n}" for n in NAMES])),
    P("funct של add הוא שלושים ושתיים, $100000$.", say="הפַאנְקְט של אַד הוא שלושים ושתיים, אחת ואחריה חמישה אפסים.",
      do=show(*FB("wx"))),
    P("מקבצים: אפס, שלוש, שתיים, שש, ואז אחת אפס אחת אפס, כלומר $\\mathtt{A}$.",
      say="מקבצים: אפס, שלוש, שתיים, שש, ואז אחת אפס אחת אפס, כלומר אֵיי.", do=show(*HEX("wx"))),
    P("יוצא $\\mathtt{0x0326A020}$.", do=show("q-ok-a"), hold=0.3),
    P("ועכשיו המלכודות. מי שמילא את השדות לפי סדר הכתיבה קיבל $\\mathtt{0x02993020}$.", do=show("q-x-b", "q-n-b")),
    P("מי שהחליף בין rs ל-rt קיבל $\\mathtt{0x00D9A020}$.",
      say="מי שהחליף בין אָר אֶס לאָר טִי קיבל הֶקְסָה אפס אפס דִּי תשע אֵיי אפס שתיים אפס.", do=show("q-x-c", "q-n-c")),
    P("ומי שלקח את ה-funct של sub קיבל ספרה אחרונה שתיים במקום אפס.",
      say="ומי שלקח את הפַאנְקְט של סַאבּ קיבל ספרה אחרונה שתיים במקום אפס.", do=show("q-x-d", "q-n-d"), hold=0.5),
], stage='<div class="me-stack">' + mx.word("wx", WX, "R", VX) + "</div>",
   panel=STEM + st.options("q", OPTS, notes={"b": "סדר הכתיבה", "c": "rs ↔ rt", "d": "funct של sub"}))

recap = Scene("recap", "סיכום", [
    P("לסיכום, קידוד R בארבעה שלבים.", say="לסיכום, קידוד אָר בארבעה שלבים.", do=show("r-1")),
    P("op אפס ו-shamt אפס. האוגרים הופכים למספרים. funct לפי הפעולה.",
      say="אוֹפְּקוֹד אפס ושַׁמְט אפס. האוגרים הופכים למספרים. פַאנְקְט לפי הפעולה.", do=show("r-2")),
    P("והמלכודת: כותבים rd, rs, rt, אבל מקודדים rs, rt, rd.",
      say="והמלכודת: כותבים אָר דִּי, אָר אֶס, אָר טִי, אבל מקודדים אָר אֶס, אָר טִי, אָר דִּי.", do=show("r-3")),
    P("בסוף כותבים שלושים ושניים ביטים, ומקבצים לרביעיות בלי להסתכל על השדות. נתראה בשלב הבא.", do=show("r-4"),
      hold=0.6),
], stage=FT.replace('id="ft"', 'id="ft2"'),
   panel=st.card("r-1", "rule", "🔑 op = 0, ‏shamt = 0")
         + st.card("r-2", "plain", "אוגרים ← מספרים, ‏funct מהטבלה")
         + st.card("r-3", "trap", "⚠️ כתיבה rd, rs, rt · קידוד rs, rt, rd")
         + st.card("r-4", "rule", "🔑 32 ביטים ← רביעיות ← הקסה"))

VIDEO = Video("M02", "mips_enc", "קידוד פקודות R", [title, idea, ex1, ex2, exam, recap], bank={})
mx.check_says(VIDEO)

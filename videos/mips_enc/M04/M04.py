# -*- coding: utf-8 -*-
"""M04 · קידוד פקודות I — video script (build: tools/video/vid.py M04).

Source: courses/mips_enc/C04.js (lesson + goal: encode addi, ori, lw, sw, including a negative immediate).
Exam anchor: 22A-A-Q17 (addi $t8, $s6, -333 -> 0x22D8FEB3), no guided quiz uses it; it is not a twin of the quiz
items 23B-A-Q17 (addi -400, C04) or 24B-A-Q17 (addi -4120, boss): other registers, other immediate.
Worked examples: addi $t2, $s1, -20 and lw $t0, 12($sp) (fresh against every quiz word/instruction; the quiz has
sw $t3, 12($sp), a different instruction). The two's complement is shown as 0x10000 - |imm| and as
"F minus every digit, plus 1", both asserted. Every word is computed by the course checker.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_mips_enc as mx

r, R, code = mx.r, mx.R, mx.code

# ---------------------------------------------------------------- numbers (verified)
A1 = "addi $t2, $s1, -20"
W1 = mx.assemble(A1)
F1 = mx.fields(W1)
assert {k: v[0] for k, v in F1.items()} == dict(op=8, rs=17, rt=10, imm=0xFFEC)
assert 0x10000 - 20 == 65516 == 0xFFEC and (0xFFFF - 0x0014) + 1 == 0xFFEC
assert mx.nib(mx.bits(W1)) == "0010 0010 0010 1010 1111 1111 1110 1100" and W1 == 0x222AFFEC

A2 = "lw $t0, 12($sp)"
W2 = mx.assemble(A2)
F2 = mx.fields(W2)
assert {k: v[0] for k, v in F2.items()} == dict(op=35, rs=29, rt=8, imm=12)
assert [v[1] for v in F2.values()] == ["100011", "11101", "01000", "0000000000001100"]
assert mx.nib(mx.bits(W2)) == "1000 1111 1010 1000 0000 0000 0000 1100" and W2 == 0x8FA8000C
mx.assert_fresh(A1, A2)
OPS = [("addi", 8), ("ori", 13), ("lw", 35), ("sw", 43)]
assert all(mx.IOP[k] == v for k, v in OPS)

Q = BANK["22A-A-Q17"]
AX = "addi $t8, $s6, -333"
WX = mx.assemble(AX)
assert Q["correctId"] == "a" and "-333" in Q["question"]
OV = {o["id"]: int(o["value"], 16) for o in Q["options"]}
assert OV["a"] == WX == 0x22D8FEB3
assert 333 == 0x14D and 0x10000 - 0x14D == 0xFEB3 and (0xFFFF - 0x014D) + 1 == 0xFEB3
FX = mx.fields(WX)
assert {k: v[0] for k, v in FX.items()} == dict(op=8, rs=22, rt=24, imm=0xFEB3)
assert OV["c"] == mx.pack("I", op=8, rs=24, rt=22, imm=0xFEB3)                        # rs and rt swapped
assert OV["b"] & 0xFFFF == 0xF333 and OV["b"] >> 16 == WX >> 16 and OV["d"] >> 16 == OV["c"] >> 16
assert mx.nib(mx.bits(WX)) == "0010 0010 1101 1000 1111 1110 1011 0011"
OPTS = [(o["id"], mx.bank_opt(o["value"])) for o in Q["options"]]

# ---------------------------------------------------------------- figures
NAMES = list(dict(mx.FMT["I"]))
LAB = lambda p: [f"{p}-f-{n}" for n in NAMES] + [f"{p}-l-{n}" for n in NAMES]
FB = lambda p: [f"{p}-fb-{n}" for n in NAMES]
HEX = lambda p: [f"{p}-h-{k}" for k in range(8)] + [f"{p}-ns"]
OT = mx.table("ot", ["פקודה", "op", "כתיבה"],
              [[code(k), str(v), code({"lw": "lw rt, imm(rs)", "sw": "sw rt, imm(rs)"}.get(k, f"{k} rt, rs, imm"))]
               for k, v in OPS], hidden=False)

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נקודד פקודות I: פקודות עם מספר קבוע.", say="בסרטון הזה נקודד פקודות אַיי: פקודות עם מספר קבוע."),
    P("נראה איך מקודדים מספר שלילי בשישה עשר ביטים, ואיך קוראים פקודת זיכרון."),
    P("ובסוף נפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">M04 · קידוד פקודות MIPS</div><h1>קידוד פקודות I</h1>'
         '<p>לקודד addi, ori, lw ו-sw, כולל immediate שלילי.</p>', layout="title")

idea = Scene("idea", "ארבעה שדות", [
    P("פקודת I בנויה מארבעה שדות: op, rs, rt, ושישה עשר ביטים של immediate.",
      say="פקודת אַיי בנויה מארבעה שדות: אוֹפְּקוֹד, אָר אֶס, אָר טִי, ושישה עשר ביטים של אִימִידְיֵאט.", do=show("i-1")),
    P("כאן op כבר לא אפס. הוא עצמו אומר איזו פקודה: addi שמונה, ori שלוש עשרה, lw שלושים וחמש, sw ארבעים ושלוש.",
      say="כאן האוֹפְּקוֹד כבר לא אפס. הוא עצמו אומר איזו פקודה: אַדִּי שמונה, אוֹר אַיי שלוש עשרה, לוֹד וֶורְד שלושים וחמש, סְטוֹר וֶורְד ארבעים ושלוש.",
      do=show("i-2")),
    P("ושוב, הסדר. בכתיבה rt בא ראשון, ובקידוד rs בא קודם.",
      say="ושוב, הסדר. בכתיבה אָר טִי בא ראשון, ובקידוד אָר אֶס בא קודם.", do=show("i-3")),
    P("בפקודות זיכרון, האוגר שבסוגריים הוא הבסיס, והוא rs.",
      say="בפקודות זיכרון, האוגר שבסוגריים הוא הבסיס, והוא אָר אֶס.", do=show("i-4")),
    P("וה-immediate נכנס כמו שהוא, בבתים. לא מחלקים ולא מכפילים בארבע.",
      say="והאִימִידְיֵאט נכנס כמו שהוא, בבתים. לא מחלקים ולא מכפילים בארבע.", do=show("i-5")),
    P("ומספר שלילי? כותבים אותו במשלים לשתיים, בשישה עשר ביטים. נראה עכשיו איך.", do=show("i-6"), hold=0.4),
], stage=OT,
   panel=st.card("i-1", "plain", "I: ‏op · rs · rt · imm (16)")
         + st.card("i-2", "rule", "🔑 op קובע את הפקודה")
         + st.card("i-3", "trap", "⚠️ כתיבה rt, rs · קידוד rs, rt")
         + st.card("i-4", "plain", f"{code('lw rt, imm(rs)')}: הבסיס בסוגריים הוא rs")
         + st.card("i-5", "plain", "imm בבתים, כמו שהוא")
         + st.card("i-6", "plain", "שלילי: משלים ל-2 ב-16 ביט"))

ex1 = Scene("ex1", "addi עם מספר שלילי", [
    P(f"נקודד את addi {R('t2')}, {R('s1')}, מינוס עשרים.", say="נקודד את אַדִּי טִי שתיים, אֶס אחת, מינוס עשרים.",
      do=show("w1a", "w1a-g1", "w1a-g2", "w1a-g3")),
    P("op של addi הוא שמונה. היעד t שתיים הוא rt, עשר. המקור s אחת הוא rs, שבע עשרה.",
      say="האוֹפְּקוֹד של אַדִּי הוא שמונה. היעד טִי שתיים הוא אָר טִי, עשר. המקור אֶס אחת הוא אָר אֶס, שבע עשרה.",
      do=show(*LAB("w1"), "w1-v-op", "w1-v-rs", "w1-v-rt")),
    P("עכשיו מינוס עשרים. דרך אחת: שתיים בחזקת שש עשרה, כלומר שישים וחמש אלף חמש מאות שלושים ושש, פחות עשרים.",
      do=show("a-1")),
    P("יוצא שישים וחמש אלף חמש מאות ושש עשרה, שזה $\\mathtt{0xFFEC}$.", do=show("a-2")),
    P("דרך מהירה יותר בהקסה: עשרים זה $\\mathtt{0x0014}$. מחסרים כל ספרה מ-$\\mathtt{F}$, ומוסיפים אחת.",
      say="דרך מהירה יותר בהקסה: עשרים זה הֶקְסָה אפס אפס אחת ארבע. מחסרים כל ספרה מאֶף, ומוסיפים אחת.", do=show("a-3")),
    P("$\\mathtt{0x0014}$ הופך ל-$\\mathtt{0xFFEB}$, ועוד אחת זה $\\mathtt{0xFFEC}$. אותה תוצאה.",
      say="אפס אפס אחת ארבע הופך לאֶף אֶף אִי בִּי, ועוד אחת זה אֶף אֶף אִי סִי. אותה תוצאה.",
      do=show("a-4", "w1-v-imm"), hold=0.3),
    P("עכשיו הביטים: $001000$, $10001$, $01010$, ואחריהם $\\mathtt{FFEC}$ בבינארי.",
      say="עכשיו הביטים: אפס אפס אחת אפס אפס אפס, אחת אפס אפס אפס אחת, אפס אחת אפס אחת אפס, ואחריהם אֶף אֶף אִי סִי בבינארי.",
      do=show(*FB("w1"))),
    P("מקבצים לרביעיות: שתיים, שתיים, שתיים, ואז אחת אפס אחת אפס, $\\mathtt{A}$.",
      say="מקבצים לרביעיות: שתיים, שתיים, שתיים, ואז אחת אפס אחת אפס, אֵיי.", do=show(*HEX("w1"))),
    P("וה-immediate פשוט מועתק לארבע הספרות האחרונות. המילה: $\\mathtt{0x222AFFEC}$.",
      say="והאִימִידְיֵאט פשוט מועתק לארבע הספרות האחרונות. המילה: הֶקְסָה שתיים שתיים שתיים אֵיי אֶף אֶף אִי סִי.",
      do=show("a-w"), hold=0.5),
], stage='<div class="me-stack">' + mx.asm("w1a", A1, {1: "rt", 2: "rs", 3: "imm"}).replace('class="me-asm"', 'class="me-asm h"')
         + mx.word("w1", W1, "I", {"op": "8", "rs": "17", "rt": "10", "imm": "-20 = 0xFFEC"}) + "</div>",
   panel=st.card("a-1", "plain", "$65536 - 20$")
         + st.card("a-2", "plain", "$= 65516 = \\mathtt{0xFFEC}$")
         + st.card("a-3", "rule", "🔑 בהקסה: F פחות כל ספרה, ועוד 1")
         + st.card("a-4", "plain", "$\\mathtt{0x0014} \\to \\mathtt{0xFFEB} \\to \\mathtt{0xFFEC}$")
         + st.card("a-w", "ex", "$\\mathtt{0x222AFFEC}$"))

ex2 = Scene("ex2", "lw: הבסיס בסוגריים", [
    P(f"פקודת זיכרון: lw {R('t0')}, שתים עשרה בסוגריים {R('sp')}.",
      say="פקודת זיכרון: לוֹד וֶורְד טִי אפס, שתים עשרה בסוגריים אֶס פִּי.", do=show("w2a", "w2a-g1", "w2a-g2")),
    P("היא טוענת לתוך t אפס את המילה שבכתובת sp ועוד שתים עשרה.",
      say="היא טוענת לתוך טִי אפס את המילה שבכתובת אֶס פִּי ועוד שתים עשרה.", do=show("b-1")),
    P("האוגר שבסוגריים, sp, הוא rs: עשרים ותשע. האוגר שטוענים אליו, t אפס, הוא rt: שמונה.",
      say="האוגר שבסוגריים, אֶס פִּי, הוא אָר אֶס: עשרים ותשע. האוגר שטוענים אליו, טִי אפס, הוא אָר טִי: שמונה.",
      do=show(*LAB("w2"), "w2-v-rs", "w2-v-rt")),
    P("op של lw שלושים וחמש, ו-immediate שתים עשרה, בדיוק כמו שכתוב.",
      say="האוֹפְּקוֹד של לוֹד וֶורְד שלושים וחמש, והאִימִידְיֵאט שתים עשרה, בדיוק כמו שכתוב.",
      do=show("w2-v-op", "w2-v-imm", "b-2")),
    P("שלושים וחמש בשישה ביטים: שלושים ושתיים ועוד שתיים ועוד אחת, $100011$.", do=show(*FB("w2"))),
    P("מקבצים: אחת אפס אפס אפס זה שמונה. אחת אחת אחת אחת זה $\\mathtt{F}$.",
      say="מקבצים: אחת אפס אפס אפס זה שמונה. אחת אחת אחת אחת זה אֶף.", do=show("w2-ns", "w2-h-0", "w2-h-1")),
    P("אחר כך $\\mathtt{A}$ ושמונה, ואז שתים עשרה בהקסה, $\\mathtt{000C}$. המילה: $\\mathtt{0x8FA8000C}$.",
      say="אחר כך אֵיי ושמונה, ואז שתים עשרה בהקסה, אפס אפס אפס סִי. המילה: הֶקְסָה שמונה אֶף אֵיי שמונה אפס אפס אפס סִי.",
      do=show(*[f"w2-h-{k}" for k in range(2, 8)], "b-w"), hold=0.5),
], stage='<div class="me-stack">' + mx.asm("w2a", "lw $t0, 12($sp)", {1: "rt", 2: "imm(rs)"}).replace('class="me-asm"', 'class="me-asm h"')
         + mx.word("w2", W2, "I", {"op": "35", "rs": "29", "rt": "8", "imm": "12"}) + "</div>",
   panel=st.card("b-1", "plain", f"{r('t0')} ← זיכרון[{r('sp')} + 12]")
         + st.card("b-2", "trap", "⚠️ שתים עשרה נשאר 12: לא מחלקים ב-4")
         + st.card("b-w", "ex", "$\\mathtt{0x8FA8000C}$"))

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>'
        f'התרגום של הפקודה {code(AX)} לשפת מכונה הוא:</div>')
exam = Scene("exam", "שאלה ממבחן", [
    P(f"שאלה ממבחן: מהו הקידוד של addi {R('t8')}, {R('s6')}, מינוס שלוש מאות שלושים ושלוש?",
      say="שאלה ממבחן: מהו הקידוד של אַדִּי טִי שמונה, אֶס שש, מינוס שלוש מאות שלושים ושלוש?", do=show("q-opts")),
    P("יש שני הבדלים בין האפשרויות: הסדר של האוגרים, וה-immediate. נבדוק כל אחד בנפרד.",
      say="יש שני הבדלים בין האפשרויות: הסדר של האוגרים, והאִימִידְיֵאט. נבדוק כל אחד בנפרד."),
    P("rs הוא המקור, s שש, עשרים ושתיים. rt הוא היעד, t שמונה, עשרים וארבע.",
      say="אָר אֶס הוא המקור, אֶס שש, עשרים ושתיים. אָר טִי הוא היעד, טִי שמונה, עשרים וארבע.",
      do=show(*LAB("wx"), "wx-v-op", "wx-v-rs", "wx-v-rt", "wx-fb-op", "wx-fb-rs", "wx-fb-rt")),
    P("ארבע הספרות הראשונות יוצאות $\\mathtt{22D8}$. מי שהחליף בין rs ל-rt קיבל $\\mathtt{2316}$.",
      say="ארבע הספרות הראשונות יוצאות שתיים שתיים דִּי שמונה. מי שהחליף בין אָר אֶס לאָר טִי קיבל שתיים שלוש אחת שש.",
      do=show("wx-ns", *[f"wx-h-{k}" for k in range(4)], "q-x-c", "q-x-d")),
    P("עכשיו מינוס שלוש מאות שלושים ושלוש. קודם שלוש מאות שלושים ושלוש בהקסה: $\\mathtt{0x014D}$.",
      say="עכשיו מינוס שלוש מאות שלושים ושלוש. קודם שלוש מאות שלושים ושלוש בהקסה: הֶקְסָה אפס אחת ארבע דִּי.",
      do=show("x-1")),
    P("כי מאתיים חמישים ושש ועוד ארבע כפול שש עשרה ועוד שלוש עשרה זה שלוש מאות שלושים ושלוש.", do=show("x-2")),
    P("$\\mathtt{F}$ פחות כל ספרה: $\\mathtt{FEB2}$. ועוד אחת: $\\mathtt{FEB3}$.",
      say="אֶף פחות כל ספרה: אֶף אִי בִּי שתיים. ועוד אחת: אֶף אִי בִּי שלוש.",
      do=show("x-3", "wx-v-imm", "wx-fb-imm", *[f"wx-h-{k}" for k in range(4, 8)])),
    P("התשובה: $\\mathtt{0x22D8FEB3}$.", do=show("q-ok-a")),
    P("והמלכודת: $\\mathtt{F333}$ נראה כמו מינוס שלוש מאות שלושים ושלוש, אבל זה לא משלים לשתיים.",
      say="והמלכודת: אֶף שלוש שלוש שלוש נראה כמו מינוס שלוש מאות שלושים ושלוש, אבל זה לא משלים לשתיים.",
      do=show("q-x-b"), hold=0.5),
], stage='<div class="me-stack">' + mx.word("wx", WX, "I", {"op": "8", "rs": "22", "rt": "24", "imm": "-333 = 0xFEB3"})
         + st.card("x-1", "plain", "$333 = \\mathtt{0x014D}$")
         + st.card("x-2", "plain", "$256 + 4 \\cdot 16 + 13 = 333$")
         + st.card("x-3", "ex", "$\\mathtt{0x014D} \\to \\mathtt{0xFEB2} \\to \\mathtt{0xFEB3}$") + "</div>",
   panel=STEM + st.options("q", OPTS))

recap = Scene("recap", "סיכום", [
    P("לסיכום: I זה op, rs, rt, ושישה עשר ביטים של immediate.",
      say="לסיכום: אַיי זה אוֹפְּקוֹד, אָר אֶס, אָר טִי, ושישה עשר ביטים של אִימִידְיֵאט.", do=show("r-1")),
    P("בכתיבה rt ראשון, בקידוד rs ראשון. ובפקודות זיכרון, הבסיס שבסוגריים הוא rs.",
      say="בכתיבה אָר טִי ראשון, בקידוד אָר אֶס ראשון. ובפקודות זיכרון, הבסיס שבסוגריים הוא אָר אֶס.", do=show("r-2")),
    P("ומספר שלילי: $\\mathtt{F}$ פחות כל ספרה, ועוד אחת. נתראה בשלב הבא.",
      say="ומספר שלילי: אֶף פחות כל ספרה, ועוד אחת. נתראה בשלב הבא.", do=show("r-3"), hold=0.6),
], stage=OT.replace('id="ot"', 'id="ot2"'),
   panel=st.card("r-1", "rule", "🔑 I: ‏op · rs · rt · imm16")
         + st.card("r-2", "trap", "⚠️ כתיבה rt, rs · קידוד rs, rt")
         + st.card("r-3", "rule", "🔑 שלילי: F פחות כל ספרה, ועוד 1"))

VIDEO = Video("M04", "mips_enc", "קידוד פקודות I", [title, idea, ex1, ex2, exam, recap], bank={"22A-A-Q17": "a"})
mx.check_says(VIDEO)

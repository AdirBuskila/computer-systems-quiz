# -*- coding: utf-8 -*-
"""M03 · פענוח פקודות R — video script (build: tools/video/vid.py M03).

Source: courses/mips_enc/C03.js (lesson + goal: decode an R word in hex to an assembly instruction).
Exam anchor: 22B-B-Q19 (0x038BC024 -> and $t8, $gp, $t3), which no guided quiz uses and which has no content twin
among the quiz items (22B-A-Q19, the C03 quiz item, is 0x03DD0822, other registers and funct; 25B-A-Q19 is avoided).
Note: the bank writes the right option without its second comma (`and $t8, $gp $t3`); shown as the exam wrote it.
Worked examples: 0x02C93820 (add $a3, $s6, $t1) and 0x01E28824 (and $s1, $t7, $v0), funct 0x20 and 0x24 as the plan
asks; both checked fresh against every quiz word/instruction. Every field is decoded by the course checker.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_mips_enc as mx

r, R, code = mx.r, mx.R, mx.code

# ---------------------------------------------------------------- numbers (verified)
W1 = 0x02C93820
F1 = mx.fields(W1)
assert mx.nib(mx.bits(W1)) == "0000 0010 1100 1001 0011 1000 0010 0000"
assert [v[1] for v in F1.values()] == ["000000", "10110", "01001", "00111", "00000", "100000"]
assert {k: v[0] for k, v in F1.items()} == dict(op=0, rs=22, rt=9, rd=7, shamt=0, funct=32)
assert mx.disassemble(W1)[2] == "add $a3, $s6, $t1"
assert (mx.NAMES[22], mx.NAMES[9], mx.NAMES[7]) == ("s6", "t1", "a3")

W2 = 0x01E28824
F2 = mx.fields(W2)
assert mx.nib(mx.bits(W2)) == "0000 0001 1110 0010 1000 1000 0010 0100"
assert {k: v[0] for k, v in F2.items()} == dict(op=0, rs=15, rt=2, rd=17, shamt=0, funct=36)
assert mx.disassemble(W2)[2] == "and $s1, $t7, $v0"
assert W2 & 0x3F == 0x24 and (W2 >> 6) & 0x1F == 0
assert mx.bits(W2)[20:24] == "1000" and mx.bits(W2)[20] == F2["rd"][1][-1] and mx.bits(W2)[21:24] == F2["shamt"][1][:3]
mx.assert_fresh(W1, W2)

Q = BANK["22B-B-Q19"]
WX = 0x038BC024
assert Q["correctId"] == "a" and "0x038BC024" in Q["question"]
FX = mx.fields(WX)
assert mx.nib(mx.bits(WX)) == "0000 0011 1000 1011 1100 0000 0010 0100"
assert {k: v[0] for k, v in FX.items()} == dict(op=0, rs=28, rt=11, rd=24, shamt=0, funct=36)
assert mx.disassemble(WX)[2] == "and $t8, $gp, $t3"
OV = {o["id"]: o["value"].strip("`") for o in Q["options"]}
assert OV["a"].replace(" ", "") == "and$t8,$gp$t3" and OV["f"].startswith("xor")
assert OV["b"] == "sub $gp, $t3, $t8" and OV["e"] == "add $gp, $t3, $t8" and OV["c"].startswith("addi")
OPTS = [(o["id"], mx.bank_opt(o["value"])) for o in Q["options"]]

# ---------------------------------------------------------------- figures
NAMES = list(dict(mx.FMT["R"]))
NIB = lambda p: [f"{p}-n-{k}" for k in range(8)]
HEXD = lambda p: [f"{p}-h-{k}" for k in range(8)]
BAND = lambda p: [f"{p}-f-{n}" for n in NAMES] + [f"{p}-l-{n}" for n in NAMES]
V1 = {"op": "0", "rs": "22", "rt": "9", "rd": "7", "shamt": "0", "funct": "32"}
V2 = {"op": "0", "rs": "15", "rt": "2", "rd": "17", "shamt": "0", "funct": "36"}
VX = {"op": "0", "rs": "28", "rt": "11", "rd": "24", "shamt": "0", "funct": "36"}
FT = mx.table("ft", ["funct בהקסה", "פקודה"],
              [[f'<span class="mono">{mx.hx(v, 2)}</span>', code(k)] for k, v in
               [("add", 32), ("sub", 34), ("and", 36), ("or", 37), ("xor", 38), ("slt", 42)]], hidden=False)

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלך בכיוון ההפוך: ממילה בהקסה בחזרה לפקודת אסמבלי."),
    P("נראה איך מזהים פקודת R, איך קוראים את ה-funct, ובאיזה סדר כותבים את האוגרים.",
      say="נראה איך מזהים פקודת אָר, איך קוראים את הפַאנְקְט, ובאיזה סדר כותבים את האוגרים."),
    P("ובסוף נפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">M03 · קידוד פקודות MIPS</div><h1>פענוח פקודות R</h1>'
         '<p>לפענח מילת R בהקסה לפקודת אסמבלי.</p>', layout="title")

idea = Scene("idea", "ארבעה שלבים הפוכים", [
    P("פענוח הוא אותם ארבעה שלבים, בסדר הפוך.", do=show("i-1")),
    P("אחת: כל ספרת הקסה הופכת לארבעה ביטים.", do=show("i-2")),
    P("שתיים: מחלקים את שלושים ושניים הביטים לשדות של שש, חמש, חמש, חמש, חמש, שש.", do=show("i-3")),
    P("שלוש: אם ששת הביטים הראשונים אפסים, זו פקודת R, והשדה funct בסוף קובע מה היא.",
      say="שלוש: אם ששת הביטים הראשונים אפסים, זו פקודת אָר, והשדה פַאנְקְט בסוף קובע מה היא.", do=show("i-4")),
    P("וארבע: ממירים את שלושת מספרי האוגרים לשמות, וכותבים בסדר rd, rs, rt.",
      say="וארבע: ממירים את שלושת מספרי האוגרים לשמות, וכותבים בסדר אָר דִּי, אָר אֶס, אָר טִי.", do=show("i-5")),
    P("הטבלה של funct היא אותה טבלה מהשלב הקודם, רק שעכשיו קוראים אותה מימין לשמאל.",
      say="הטבלה של הפַאנְקְט היא אותה טבלה מהשלב הקודם, רק שעכשיו קוראים אותה מהמספר לפקודה.", hold=0.4),
], stage=FT,
   panel=st.card("i-1", "rule", "🔑 הקסה ← ביטים ← שדות ← אסמבלי")
         + st.card("i-2", "plain", "1. ספרה ← 4 ביטים")
         + st.card("i-3", "plain", "2. חלוקה 6/5/5/5/5/6")
         + st.card("i-4", "plain", "3. ‏op = 0 ← R, ‏funct קובע")
         + st.card("i-5", "trap", "⚠️ 4. כותבים rd, rs, rt"))

ex1 = Scene("ex1", "פענוח צעד אחרי צעד", [
    P("נפענח את $\\mathtt{0x02C93820}$.", do=show(*HEXD("w1"))),
    P("אפס: ארבעה אפסים. שתיים: אפס אפס אחת אפס.", do=show("w1-n-0", "w1-n-1")),
    P("$\\mathtt{C}$ זה שתים עשרה: אחת אחת אפס אפס. ותשע: אחת אפס אפס אחת.",
      say="סִי זה שתים עשרה: אחת אחת אפס אפס. ותשע: אחת אפס אפס אחת.", do=show("w1-n-2", "w1-n-3")),
    P("שלוש, שמונה, שתיים, אפס.", do=show(*[f"w1-n-{k}" for k in range(4, 8)]), hold=0.3),
    P("עכשיו חותכים לשדות, בלי קשר לגבולות של הספרות.", do=show(*BAND("w1"))),
    P("ששת הביטים הראשונים אפסים. לכן זו פקודת R, ומסתכלים קודם על funct.",
      say="ששת הביטים הראשונים אפסים. לכן זו פקודת אָר, ומסתכלים קודם על הפַאנְקְט.", do=show("w1-v-op")),
    P("funct הוא אחת ואחריו חמישה אפסים: שלושים ושתיים, כלומר add.",
      say="הפַאנְקְט הוא אחת ואחריו חמישה אפסים: שלושים ושתיים, כלומר אַד.", do=show("w1-v-funct", "a-1")),
    P("rs הוא אחת אפס אחת אחת אפס: עשרים ושתיים. זה s שש.",
      say="אָר אֶס הוא אחת אפס אחת אחת אפס: עשרים ושתיים. זה אֶס שש.", do=show("w1-v-rs", "a-2")),
    P("rt הוא תשע, t אחת. ו-rd הוא שבע, a שלוש.",
      say="אָר טִי הוא תשע, טִי אחת. ואָר דִּי הוא שבע, אֵיי שלוש.", do=show("w1-v-rt", "w1-v-rd", "w1-v-shamt", "a-3")),
    P("עכשיו הסדר. היעד, rd, נכתב ראשון. אחריו rs ואז rt.",
      say="עכשיו הסדר. היעד, אָר דִּי, נכתב ראשון. אחריו אָר אֶס ואז אָר טִי.", do=show("a-t")),
    P(f"התוצאה: add {R('a3')}, {R('s6')}, {R('t1')}.", say="התוצאה: אַד אֵיי שלוש, אֶס שש, טִי אחת.",
      do=show("a-w"), hold=0.5),
], stage='<div class="me-stack">' + mx.word("w1", W1, "R", V1) + "</div>",
   panel=st.card("a-1", "plain", "funct = 32 ← <b>add</b>")
         + st.card("a-2", "plain", f'<span dir="ltr" style="unicode-bidi:isolate">' + f"rs = 22 → {r('s6')}" + "</span>")
         + st.card("a-3", "plain", f'<span dir="ltr" style="unicode-bidi:isolate">' + f"rt = 9 → {r('t1')} · rd = 7 → {r('a3')}" + "</span>")
         + st.card("a-t", "trap", "⚠️ כותבים rd, rs, rt")
         + st.card("a-w", "ex", code("add $a3, $s6, $t1")))

ex2 = Scene("ex2", "קיצור דרך ל-funct", [
    P("עוד מילה: $\\mathtt{0x01E28824}$.", do=show(*HEXD("w2"))),
    P("שתי הספרות האחרונות הן שתיים וארבע. ששת הביטים האחרונים הם $100100$: שלושים ושש, and.",
      say="שתי הספרות האחרונות הן שתיים וארבע. ששת הביטים האחרונים הם אחת אפס אפס אחת אפס אפס: שלושים ושש, אֶנְד.",
      do=show("w2-n-6", "w2-n-7", "w2-f-funct", "w2-l-funct", "w2-v-funct", "b-1")),
    P("כאן זה עובד, כי בפקודות שלנו shamt אפס, ולכן שתי הספרות האחרונות הן בדיוק funct.",
      say="כאן זה עובד, כי בפקודות שלנו השַׁמְט אפס, ולכן שתי הספרות האחרונות הן בדיוק הפַאנְקְט.", do=show("b-r")),
    P("אבל את האוגרים אי אפשר לקרוא מהספרות. צריך את כל הביטים.",
      do=show(*[f"w2-n-{k}" for k in range(6)])),
    P("אחרי ששת האפסים: $01111$, חמש עשרה. זה rs, t שבע.",
      say="אחרי ששת האפסים: אפס אחת אחת אחת אחת, חמש עשרה. זה אָר אֶס, טִי שבע.",
      do=show(*BAND("w2"), "w2-v-op", "w2-v-rs")),
    P("rt הוא $00010$, שתיים: v אפס. ו-rd הוא $10001$, שבע עשרה: s אחת.",
      say="אָר טִי הוא אפס אפס אפס אחת אפס, שתיים: וִי אפס. ואָר דִּי הוא אחת אפס אפס אפס אחת, שבע עשרה: אֶס אחת.",
      do=show("w2-v-rt", "w2-v-rd", "w2-v-shamt")),
    P("שימו לב לספרה השישית, שמונה. הביט הראשון שלה הוא הביט האחרון של rd, ושלושת האחרים שייכים ל-shamt.",
      say="שימו לב לספרה השישית, שמונה. הביט הראשון שלה הוא הביט האחרון של אָר דִּי, ושלושת האחרים שייכים לשַׁמְט.",
      do=show("w2-r-rd")),
    P(f"התשובה: and {R('s1')}, {R('t7')}, {R('v0')}.", say="התשובה: אֶנְד אֶס אחת, טִי שבע, וִי אפס.",
      do=hide("w2-r-rd") + show("b-w"), hold=0.5),
], stage='<div class="me-stack">' + mx.word("w2", W2, "R", V2) + "</div>",
   panel=st.card("b-1", "plain", "$\\mathtt{0x24}$ = 36 ← <b>and</b>")
         + st.card("b-r", "rule", "🔑 כש-shamt = 0, שתי הספרות האחרונות הן funct")
         + st.card("b-w", "ex", code("and $s1, $t7, $v0")))

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>'
        f'הפקודה {code("0x038BC024")} בשפת מכונה היא בעצם פקודת האסמבלי:</div>')
exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: איזו פקודת אסמבלי היא המילה $\\mathtt{0x038BC024}$?", do=show("q-opts", *HEXD("wx"))),
    P("שתי הספרות הראשונות, אפס ושלוש, נותנות שישה אפסים בהתחלה. זו פקודת R.",
      say="שתי הספרות הראשונות, אפס ושלוש, נותנות שישה אפסים בהתחלה. זו פקודת אָר.",
      do=show(*NIB("wx"), *BAND("wx"), "wx-v-op")),
    P("אז שתי האפשרויות של addi נופלות מיד: addi לא מתחילה באפס.",
      say="אז שתי האפשרויות של אַדִּי נופלות מיד: אַדִּי לא מתחילה באפס.", do=show("q-x-c", "q-x-d")),
    P("funct: שתיים וארבע בסוף, כלומר שלושים ושש, and.",
      say="הפַאנְקְט: שתיים וארבע בסוף, כלומר שלושים ושש, אֶנְד.", do=show("wx-v-funct", "q-x-b", "q-x-e", "q-x-f")),
    P("זה פוסל גם את sub, את add ואת xor. נשארה אחת, אבל נבדוק את האוגרים.",
      say="זה פוסל גם את סַאבּ, את אַד ואת אֶקְס אוֹר. נשארה אחת, אבל נבדוק את האוגרים."),
    P("rs הוא $11100$, עשרים ושמונה, gp. rt הוא $01011$, אחת עשרה, t שלוש.",
      say="אָר אֶס הוא אחת אחת אחת אפס אפס, עשרים ושמונה, גִ'י פִּי. אָר טִי הוא אפס אחת אפס אחת אחת, אחת עשרה, טִי שלוש.",
      do=show("wx-v-rs", "wx-v-rt")),
    P("ו-rd הוא $11000$, עשרים וארבע, t שמונה.",
      say="ואָר דִּי הוא אחת אחת אפס אפס אפס, עשרים וארבע, טִי שמונה.", do=show("wx-v-rd", "wx-v-shamt")),
    P(f"כותבים rd, rs, rt: and {R('t8')}, {R('gp')}, {R('t3')}.",
      say="כותבים אָר דִּי, אָר אֶס, אָר טִי: אֶנְד טִי שמונה, גִ'י פִּי, טִי שלוש.", do=show("q-ok-a")),
    P("ושימו לב למלכודת: sub ו-add כתובות עם gp ראשון, כאילו קראו את השדות משמאל לימין.",
      say="ושימו לב למלכודת: סַאבּ ואַד כתובות עם גִ'י פִּי ראשון, כאילו קראו את השדות לפי הסדר במילה.", hold=0.5),
], stage='<div class="me-stack">' + mx.word("wx", WX, "R", VX) + "</div>",
   panel=STEM + st.options("q", OPTS))

recap = Scene("recap", "סיכום", [
    P("לסיכום: הקסה לביטים, ואז חיתוך לשש, חמש, חמש, חמש, חמש, שש.", do=show("r-1")),
    P("op אפס אומר R, ו-funct בסוף אומר איזו פקודה.",
      say="אוֹפְּקוֹד אפס אומר אָר, והפַאנְקְט בסוף אומר איזו פקודה.", do=show("r-2")),
    P("ואת האוגרים כותבים בסדר rd, rs, rt: השדה השלישי נכתב ראשון. נתראה בשלב הבא.",
      say="ואת האוגרים כותבים בסדר אָר דִּי, אָר אֶס, אָר טִי: השדה השלישי נכתב ראשון. נתראה בשלב הבא.",
      do=show("r-3"), hold=0.6),
], stage=FT.replace('id="ft"', 'id="ft2"'),
   panel=st.card("r-1", "rule", "🔑 הקסה ← ביטים ← 6/5/5/5/5/6")
         + st.card("r-2", "plain", "op = 0 ← R · ‏funct קובע")
         + st.card("r-3", "trap", "⚠️ כותבים rd, rs, rt"))

VIDEO = Video("M03", "mips_enc", "פענוח פקודות R", [title, idea, ex1, ex2, exam, recap], bank={"22B-B-Q19": "a"})
mx.check_says(VIDEO)

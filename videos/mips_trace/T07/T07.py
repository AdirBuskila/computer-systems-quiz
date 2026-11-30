# -*- coding: utf-8 -*-
"""T07 · מסכות וביטים — video script (build: tools/video/vid.py T07).

Source: courses/mips_trace/C07.js (goal: read a mask loop, know what it counts, and find a starting value from the
result).
Exam part: an original question "בסגנון מבחן" (bank={}), as VIDEO_PLAN.md says (both bank mask loops, 25B-A-Q10 and
25A-A-Q10, are quiz/boss items): a loop that counts the ONE bits ends with $8 = 5; which starting $3? Every option is
run through the loop: exactly one gives 5. Distractors: 2 and 3 ones, 6 ones, and 27 ones (the zeros/ones mix-up).
Avoided on purpose: the C07 quiz items (13 and 6, the mask 8 and 10, 32 doublings, 0x00FF00F0 -> 20 zeros,
30 zeros -> 0x80000001) and the lesson's 0xFF. Worked examples: 0x2C and the masks 4 and 2; the ones-count loop on
0x2C (3 ones, 32 rounds), and its zeros twin (29 = 32 - 3).
"""
from vid import Scene, Video, show, hide
import stage as st
import w_mips_trace as mt
from w_mips_trace import P, h, ic, lt

# ---------------------------------------------------------------- example 1: and with a one-bit mask
A = """addi $3,$0,0x2C
addi $7,$0,4
and $10,$3,$7
addi $7,$0,2
and $11,$3,$7"""
BA = mt.Board("a", A, show=(3, 7, 10, 11), fmt={3: "b8", 7: "b8", 10: "b8", 11: "b8"})
assert BA.run.R[10] == 4 and BA.run.R[11] == 0 and f"{0x2C:08b}" == "00101100"

# ---------------------------------------------------------------- example 2: the ones-count loop
L1 = """addi $7,$0,1
addi $8,$0,0
lp: beq $7,$0,end
and $10,$7,$3
beq $10,$0,skip
addi $8,$8,1
skip: add $7,$7,$7
j lp
end:"""
R1 = mt.sim(L1, {3: 0x2C})
assert R1.R[8] == 3 == bin(0x2C).count("1") and R1.R[7] == 0
assert sum(1 for s in R1.steps if s[0] == 6) == 32                 # the mask doubles 32 times, then it is 0
for v in (0, 1, 0x2C, 0x80000000, 0xFFFFFFFF, 0x12345678):
    assert mt.sim(L1, {3: v}).R[8] == bin(v).count("1")
L0 = L1.replace("beq $10,$0,skip", "bne $10,$0,skip")             # the zeros twin
assert mt.sim(L0, {3: 0x2C}).R[8] == 29 == 32 - 3
rows = []
mask, cnt = 1, 0
for k in range(1, 9):
    on = (0x2C & mask) != 0
    cnt += on
    rows.append([k, f"{mask:08b}", "≠ 0" if on else "0", cnt])
    mask <<= 1
assert rows[-1][3] == 3 and [r[2] for r in rows].count("≠ 0") == 3
rows.append(["9–32", "…", "0", 3])
TA = mt.table("t", ["סיבוב", h("§7 (מסכה)"), h("and"), h("§8")], rows, fs=26)
B = mt.Board("b", L1, regs={3: 0x2C}, show=(3, 7, 10, 8), fmt={3: "x", 7: "b8"})

# ---------------------------------------------------------------- exam-style: which $3 gives $8 = 5?
OPT = {"a": 0x00000005, "b": 0x07FFFFFF, "c": 0x00310C00, "d": 0x00000031, "e": 0x0000003F}
res = {k: mt.sim(L1, {3: v}).R[8] for k, v in OPT.items()}
assert res == {"a": 2, "b": 27, "c": 5, "d": 3, "e": 6}
assert [k for k, v in res.items() if v == 5] == ["c"] and 32 - 5 == 27
assert [bin(int(d, 16)).count("1") for d in "00310C00"] == [0, 0, 2, 1, 0, 2, 0, 0]
OPTS = [(k, f'<span dir="ltr" style="font-family:Consolas">0x{v:08X}</span>') for k, v in OPT.items()]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נעבוד עם ביטים בודדים: פקודת and ומסכות.", say="בסרטון הזה נעבוד עם ביטים בודדים: פקודת אֶנְד ומסכות."),
    P("נקרא לולאה שעוברת על כל שלושים ושניים הביטים, ונבין מה היא סופרת."),
    P("ובסוף נעבוד לאחור: מהתוצאה אל הערך ההתחלתי.", hold=0.4),
], stage='<div class="kicker">T07 · מעקב MIPS ואסמבלי↔C</div><h1>מסכות וביטים</h1>'
         '<p>לולאת מסכה: מה היא סופרת, ואיזה ערך התחלתי נותן תוצאה נתונה.</p>', layout="title")

ex1 = Scene("ex1", "and ומסכה", [
    P("הפקודה and עובדת ביט ביט: ביט בתוצאה דלוק רק אם הוא דלוק בשני האוגרים.", do=show("a-1"),
      say="הפקודה אֶנְד עובדת ביט ביט: ביט בתוצאה דלוק רק אם הוא דלוק בשני האוגרים."),
    P("§3 מקבל $\\mathtt{0x2C}$. בבינארי: $\\mathtt{00101100}$.", do=BA.go(0)),
    P("מסכה היא ערך עם ביט אחד דלוק. ארבע היא $\\mathtt{00000100}$.", do=BA.go(1)),
    P("and של §3 עם המסכה משאיר רק את הביט הזה. הוא דלוק ב-§3, ולכן התוצאה שונה מאפס.", do=BA.go(2),
      say="אֶנְד של דולר שלוש עם המסכה משאיר רק את הביט הזה. הוא דלוק בדולר שלוש, ולכן התוצאה שונה מאפס."),
    P("מסכה שתיים בודקת את הביט שלידו. הוא כבוי, והתוצאה אפס.", do=BA.go(4)),
    P("אז and עם מסכה עונה על שאלה אחת: האם הביט הזה דלוק? אפס פירושו כבוי, כל דבר אחר פירושו דלוק.",
      do=BA.off() + show("a-r"), hold=0.3,
      say="אז אֶנְד עם מסכה עונה על שאלה אחת: האם הביט הזה דלוק? אפס פירושו כבוי, כל דבר אחר פירושו דלוק."),
], stage=f'<div class="mt-row">{BA.code()}{BA.regs(title="")}</div>',
   panel=st.card("a-1", "plain", ic("and") + ": ביט 1 רק אם הוא 1 בשניהם")
         + st.card("a-r", "rule", "🔑 תוצאה 0: הביט כבוי. אחרת: דלוק"))

ex2 = Scene("ex2", "לולאת מסכה", [
    P("עכשיו לולאה. המסכה, §7, מתחילה באחת: הביט הימני ביותר.", do=B.pc(0)),
    P("בכל סיבוב בודקים ביט אחד, ואז add של §7 לעצמו מזיז את הביט הדלוק מקום אחד שמאלה.", do=B.pc(6),
      say="בכל סיבוב בודקים ביט אחד, ואז אַד של דולר שבע לעצמו מזיז את הביט הדלוק מקום אחד שמאלה."),
    P("המונה §8 עולה רק כשה-and שונה מאפס, כלומר כשהביט דלוק. הלולאה סופרת אחדות.", do=B.pc(5),
      say="המונה דולר שמונה עולה רק כשהאֶנְד שונה מאפס, כלומר כשהביט דלוק. הלולאה סופרת אחדות."),
    P("נריץ על $\\mathtt{0x2C}$. סיבוב ראשון: ביט אפס כבוי. שני: גם כבוי.", do=B.off() + show("t-r-0", "t-r-1")),
    P("שלישי, רביעי, שישי: דלוקים. המונה מגיע לשלוש.", do=show("t-r-2", "t-r-3", "t-r-4", "t-r-5", "t-r-6", "t-r-7")),
    P("ואז עוד עשרים וארבעה סיבובים על ביטים כבויים. הלולאה לא עוצרת בביט הדלוק האחרון.", do=show("t-r-8")),
    P("ומתי היא עוצרת? אחרי שלושים ושתיים הכפלות הביט נופל מהקצה, §7 הופך לאפס, ו-beq יוצאת.", do=B.pc(2) + show("b-1")),
    P("ואם נהפוך את ההסתעפות, ונספור כשהתוצאה אפס? נקבל את מספר האפסים: שלושים ושתיים פחות שלוש, עשרים ותשע.",
      do=B.off() + show("b-2"), hold=0.4),
], stage=f'<div class="mt-row">{B.code(fs=27)}{TA}</div>',
   panel=st.card("b-1", "plain", "32 סיבובים, ואז " + lt("§7 = 0"))
         + st.card("b-2", "rule", "🔑 אפסים = 32 − אחדות: " + lt("32 − 3 = 29")))

STEM = ('<div class="qstem" style="margin-top:56px"><span class="qid">בסגנון מבחן</span>'
        + h("בסוף הלולאה הזו §8 = 5. מה היה הערך ההתחלתי של §3?") + '</div>')
exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: אותה לולאה, ובסוף §8 שווה חמש. מה היה הערך ההתחלתי של §3?", do=show("q-opts")),
    P("עובדים לאחור. הלולאה סופרת אחדות, אז ב-§3 היו בדיוק חמישה ביטים דלוקים."),
    P("לא צריך להריץ שלושים ושניים סיבובים. סופרים ביטים בכל ספרת הקסה: כל ספרה היא ארבעה ביטים.", do=show("e-1")),
    P("בחמש יש שני ביטים, ובשלוש אחת: שלושה. שתי האפשרויות האלה נפסלות.", do=show("q-x-a", "q-n-a", "q-x-d", "q-n-d")),
    P("ב-$\mathtt{3F}$ יש שני ביטים ועוד ארבעה: שישה. אחד יותר מדי.", do=show("q-x-e", "q-n-e")),
    P("ובאפשרות שמתחילה בשבע יש עשרים ושבעה ביטים. זו המלכודת: עשרים ושבעה הם האפסים, אם הלולאה הייתה סופרת אפסים.",
      do=show("q-x-b", "q-n-b")),
    P("$\mathtt{3}$, $\mathtt{1}$ ו-$\mathtt{C}$: שניים ועוד אחד ועוד שניים, חמישה ביטים. זו התשובה.", do=show("q-ok-c", "e-2"), hold=0.6),
], stage=f'<div class="mt-col" style="gap:14px">{mt.code_html("xc", L1, fs=26)}'
         + st.card("e-1", "rule", "🔑 סופרים ביטים בכל ספרת הקסה")
         + st.card("e-2", "ex", lt("3 → 2, 1 → 1, C → 2: 5")) + '</div>',
   panel=STEM + st.options("q", OPTS, notes={"a": "2 ביטים", "d": "3 ביטים", "e": "6 ביטים", "b": "27: אפסים"}))

recap = Scene("recap", "סיכום", [
    P("לסיכום: and עם מסכה של ביט אחד בודקת אם הביט דלוק. אפס פירושו כבוי.", do=show("r-1"),
      say="לסיכום: אֶנְד עם מסכה של ביט אחד בודקת אם הביט דלוק. אפס פירושו כבוי."),
    P("הכפלה עצמית של המסכה מזיזה אותה שמאלה. אחרי שלושים ושתיים הכפלות היא אפס, והלולאה נגמרת.", do=show("r-2")),
    P("בודקים מתי המונה עולה: על תוצאה אפס הוא סופר אפסים, ועל תוצאה שונה מאפס, אחדות.", do=show("r-3")),
    P("ומהתוצאה לערך: סופרים ביטים בספרות ההקסה, וזוכרים ששלושים ושתיים פחות אחדות זה אפסים. נתראה בשלב הבא.",
      do=show("r-4"), hold=0.6),
], stage=f'<div class="mt-row">{mt.code_html("rc", L1, fs=32)}</div>',
   panel=st.card("r-1", "rule", "🔑 " + ic("and") + " עם מסכה: 0 = כבוי")
         + st.card("r-2", "plain", "המסכה מוכפלת: 32 סיבובים")
         + st.card("r-3", "rule", "🔑 מתי המונה עולה? זה מה שנספר")
         + st.card("r-4", "trap", "⚠️ אפסים = 32 − אחדות"))

VIDEO = Video("T07", "mips_trace", "מסכות וביטים", [title, ex1, ex2, exam, recap], bank={})

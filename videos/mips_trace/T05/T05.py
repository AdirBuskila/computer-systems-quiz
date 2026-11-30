# -*- coding: utf-8 -*-
"""T05 · לולאות: מעקב וספירה — video script (build: tools/video/vid.py T05).

Source: courses/mips_trace/C05.js (goal: follow a loop, know how many times the body runs and how many instructions
execute).
Exam anchor: 23A-B-Q10 (the doubling loop on 0x156), not a quiz id, no twin among the C05 quiz items (sum 1..5,
2^n, do-while, count by 3 from 20) or 23A-A-Q10 (quiz). Key d = 512, as the bank says; the bank also notes that the
official key was 0x100 = 256, which stops one doubling too early: the simulator confirms 512.
Avoided on purpose: the C05 quiz programs and the lesson's 4 x 3 loop. Worked example: a count-down sum on n = 3
(n..1, executed step by step), its instruction count 1 + 4n + 1 checked for n = 0..12, and n = 0.
"""
from vid import Scene, Video, show, hide, BANK
import stage as st
import w_mips_trace as mt
from w_mips_trace import P, h, ic, lt

# ---------------------------------------------------------------- example: count-down sum
A = """addi $4,$0,0
lp: beq $5,$0,end
add $4,$4,$5
addi $5,$5,-1
j lp
end:"""
BA = mt.Board("a", A, regs={5: 3}, show=(5, 4))
assert BA.run.R[4] == 6 and BA.run.n == 14
for n in range(13):
    r = mt.sim(A, {5: n})
    assert r.R[4] == n * (n + 1) // 2 and r.n == 1 + 4 * n + 1
assert mt.sim(A, {5: 0}).n == 2 and mt.sim(A, {5: 10}).n == 42
IT = []                                                     # (iteration, $5 at the check, $4 after the body)
k = 0
for j, (line, R, M, d) in enumerate(BA.run.steps):
    if line == 1:
        k += 1
        IT.append([k, mt.s32(R[5]), None])
    if line == 2:
        IT[-1][2] = mt.s32(R[4])
assert [tuple(x) for x in IT] == [(1, 3, 3), (2, 2, 5), (3, 1, 6), (4, 0, None)]
FIRST_ITER = [j for j, s in enumerate(BA.run.steps) if j <= 4]
assert [BA.run.steps[j][0] for j in FIRST_ITER] == [0, 1, 2, 3, 4]
TA = mt.table("t", ["סיבוב", "§5 בבדיקה", "§4 אחרי הגוף"],
              [[x[0], x[1], x[2] if x[2] is not None else "יציאה"] for x in IT], fs=28)

# ---------------------------------------------------------------- exam 23A-B-Q10
Q = BANK["23A-B-Q10"]
assert Q["correctId"] == "d"
X = """addi $7,$0,-1
addi $8,$0,0x156
addi $9,$0,0x1
lp: slt $1,$8,$9
bne $1,$0,end
add $9,$9,$9
addi $7,$7,1
j lp
end:"""
assert "0x156" in Q["question"] and "slt  $1, $8, $9" in Q["question"]
BX = mt.Board("x", X, show=(8, 9, 7, 1), fs=27)
assert BX.run.R[8] == 0x156 == 342 and BX.run.R[9] == 512 and BX.run.R[7] == 8
rows = []
for j, (line, R, M, d) in enumerate(BX.run.steps):
    if line == 4:
        rows.append((mt.s32(R[9]), "כן" if R[1] else "לא"))
assert [r[0] for r in rows] == [2 ** k for k in range(10)] and [r[1] for r in rows] == ["לא"] * 9 + ["כן"]
TX = mt.table("u", [h("§9"), h("342 < §9 ?")], [list(r) for r in rows], fs=26)
OV = {o["id"]: o["value"] for o in Q["options"]}
assert OV == {"a": "0x100", "b": "7", "c": "342", "d": "512", "e": "0x80"}
assert int(OV["a"], 16) == 256 == rows[-2][0] and int(OV["c"]) == BX.run.R[8]
OPTS = [(k, f'<span dir="ltr" style="font-family:Consolas">{v}</span>') for k, v in OV.items()]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה הקוד חוזר על עצמו: לולאות."),
    P("נלמד לעקוב אחרי לולאה בטבלה, לדעת כמה פעמים הגוף רץ, ולספור כמה פקודות מתבצעות."),
    P("ובסוף שאלה ממבחן, שגם המפתח הרשמי שלה טעה בה.", hold=0.4),
], stage='<div class="kicker">T05 · מעקב MIPS ואסמבלי↔C</div><h1>לולאות: מעקב וספירה</h1>'
         '<p>כמה פעמים הגוף רץ, כמה פקודות מתבצעות, ומה הלולאה מחשבת.</p>', layout="title")

idea = Scene("idea", "המבנה של לולאה", [
    P("לולאה באסמבלי בנויה מארבעה חלקים: תווית בראש, בדיקת יציאה, גוף, וקפיצה חזרה לתווית.", do=show("i-1")),
    P("בדיקת היציאה היא הסתעפות אל תווית שאחרי הלולאה. כל עוד היא לא קופצת, הגוף רץ.", do=show("i-2")),
    P("כשהבדיקה בראש, כמו ב-while או for של סִי, ייתכן שהגוף לא ירוץ אפילו פעם אחת.", do=show("i-3"),
      say="כשהבדיקה בראש, כמו בוַויְל או פוֹר של סִי, ייתכן שהגוף לא ירוץ אפילו פעם אחת."),
    P("ומעקב עושים בטבלה: שורה לכל סיבוב, ועמודה לכל אוגר שמשתנה.", do=show("i-4"), hold=0.3),
], stage=mt.code_html("i", A, fs=36, notes={1: "בדיקת יציאה", 2: "גוף", 3: "גוף", 4: "חזרה"}).replace("mt-nt h", "mt-nt"),
   panel=st.card("i-1", "plain", "תווית · בדיקה · גוף · קפיצה חזרה")
         + st.card("i-2", "rule", "🔑 הבדיקה קופצת החוצה, ה-" + ic("j") + " חוזר לראש")
         + st.card("i-3", "trap", "⚠️ בדיקה בראש: הגוף עשוי לא לרוץ בכלל")
         + st.card("i-4", "plain", "טבלה: שורה לכל סיבוב"))

ex1 = Scene("ex1", "מעקב אחרי לולאה", [
    P("הלולאה הזו מתחילה עם §5 שווה שלוש. §4 מתאפס.", do=BA.go(0) + show("a-0")),
    P("בדיקה: האם §5 שווה אפס? לא, שלוש. לא יוצאים.", do=BA.go(1)),
    P("הגוף: §4 מקבל אפס ועוד שלוש, ו-§5 יורד לשתיים.", do=BA.go(3) + show("t-r-0")),
    P("ו-j מחזירה לבדיקה. זה היה סיבוב אחד.", do=BA.go(4), say="וגֵ'יי מחזירה לבדיקה. זה היה סיבוב אחד."),
    P("סיבוב שני: שתיים לא אפס. §4 מקבל חמש, ו-§5 יורד לאחת.", do=BA.go(8) + show("t-r-1")),
    P("סיבוב שלישי: §4 מקבל שש, ו-§5 יורד לאפס.", do=BA.go(12) + show("t-r-2")),
    P("ובבדיקה הבאה §5 אפס, וקופצים החוצה. הגוף רץ שלוש פעמים, והלולאה חישבה שלוש ועוד שתיים ועוד אחת.",
      do=BA.end() + show("t-r-3")),
], stage=f'<div class="mt-row">{BA.code(fs=28)}<div class="mt-col">{BA.regs(cols=2, title="")}{TA}</div></div>',
   panel=st.card("a-0", "ex", "בהתחלה " + lt("§5 = 3")))

count = Scene("count", "כמה פקודות?", [
    P("וכמה פקודות התבצעו? סופרים לפי חלקים, לא שורה שורה.", do=show("c-1")),
    P("לפני הלולאה: פקודה אחת, האיפוס.", do=show("c-2")),
    P("בכל סיבוב: הבדיקה, שתי פקודות הגוף, והקפיצה חזרה. ארבע פקודות, כפול שלושה סיבובים: שתים עשרה.",
      do=show("c-3")),
    P("ועוד הבדיקה האחרונה, זו שיוצאת. אחת.", do=show("c-4")),
    P("בסך הכול: אחת ועוד שתים עשרה ועוד אחת, ארבע עשרה. בדיוק מה שהסימולציה ספרה.", do=show("c-5")),
    P("את הבדיקה האחרונה שוכחים הכי הרבה. היא מתבצעת גם כשהגוף כבר לא רץ.", do=show("c-t")),
    P("ואם §5 מתחיל באפס? הבדיקה יוצאת מיד. רק שתי פקודות, ו-§4 נשאר אפס.", do=show("c-6"), hold=0.4),
], stage=f'<div class="mt-row">{mt.code_html("cc", A, fs=34)}</div>',
   panel=st.card("c-1", "plain", "סופרים לפי חלקים")
         + st.card("c-2", "plain", "אתחול: 1")
         + st.card("c-3", "plain", "סיבוב: 4 פקודות, " + lt("4 · 3 = 12"))
         + st.card("c-4", "plain", "בדיקה אחרונה שיוצאת: 1")
         + st.card("c-5", "rule", "🔑 " + lt("1 + 4·3 + 1 = 14"))
         + st.card("c-t", "trap", "⚠️ לא לשכוח את הבדיקה האחרונה")
         + st.card("c-6", "ex", lt("§5 = 0") + ": שתי פקודות בלבד"))

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>' + h("מה יהיה ערך §9 כשנגיע ל-end?") + '</div>')
exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: מה יהיה ערך §9 בסוף הלולאה?", do=show("q-opts")),
    P("§8 מקבל $\\mathtt{0x156}$. זה שלוש מאות ארבעים ושתיים בעשרוני. ו-§9 מתחיל באחת.", do=BX.go(2),
      say="דולר שמונה מקבל הֶקְסָה אחת חמש שש. זה שלוש מאות ארבעים ושתיים בעשרוני. ודולר תשע מתחיל באחת."),
    P("הבדיקה: slt שואל אם §8 קטן מ-§9, ו-bne יוצאת כשהתשובה כן.", do=BX.pc(4),
      say="הבדיקה: אֶס אֶל טִי שואל אם דולר שמונה קטן מדולר תשע, ובִּי אֶן אִי יוצאת כשהתשובה כן."),
    P("כלומר נשארים בלולאה כל עוד §9 קטן או שווה לשלוש מאות ארבעים ושתיים. והגוף מכפיל את §9.",
      do=BX.off() + show("u-r-0")),
    P("נמלא טבלה: אחת, שתיים, ארבע, שמונה, ועד מאתיים חמישים ושש. בכולם התשובה לא, וממשיכים.",
      do=show(*[f"u-r-{k}" for k in range(1, 9)])),
    P("כאן המלכודת. מאתיים חמישים ושש עדיין קטן משלוש מאות ארבעים ושתיים, אז הגוף רץ שוב.", do=show("q-x-a", "q-n-a"),
      hold=0.2),
    P("§9 מוכפל לחמש מאות ושתים עשרה, ורק בבדיקה הבאה יוצאים.", do=show("u-r-9") + BX.end()),
    P("התשובה $\\mathtt{0x100}$ היא מאתיים חמישים ושש, ערך אחד מוקדם מדי. אפילו המפתח הרשמי טעה בה.",
      say="התשובה הֶקְסָה אחת אפס אפס היא מאתיים חמישים ושש, ערך אחד מוקדם מדי. אפילו המפתח הרשמי טעה בה."),
    P("ושלוש מאות ארבעים ושתיים הוא בכלל §8, שלא משתנה.", do=show("q-x-c", "q-n-c")),
    P("התשובה: חמש מאות ושתים עשרה. הלולאה מחשבת את החזקה הראשונה של שתיים שגדולה מ-§8.",
      do=BX.off() + show("q-ok-d"), hold=0.6),
], stage=f'<div class="mt-row"><div class="mt-col">{BX.code()}{BX.regs(cols=2, title="")}</div>{TX}</div>',
   panel=STEM + st.options("q", OPTS, notes={"a": "256: עצירה מוקדמת", "c": h("זה §8")}))

recap = Scene("recap", "סיכום", [
    P("לסיכום: לולאה היא תווית, בדיקת יציאה, גוף, וקפיצה חזרה.", do=show("r-1")),
    P("עוקבים בטבלה, שורה לכל סיבוב, ובודקים בדיוק מתי הבדיקה יוצאת.", do=show("r-2")),
    P("מספר הפקודות: אתחול, ועוד סיבובים כפול פקודות לסיבוב, ועוד הבדיקה האחרונה.", do=show("r-3")),
    P("והמלכודת הקבועה: הסיבוב האחרון. מבצעים אותו עד הסוף, ולא עוצרים מוקדם. נתראה בשלב הבא.", do=show("r-4"),
      hold=0.6),
], stage=f'<div class="mt-row">{mt.code_html("rc", A, fs=34)}</div>',
   panel=st.card("r-1", "plain", "תווית · בדיקה · גוף · קפיצה חזרה")
         + st.card("r-2", "rule", "🔑 טבלה: שורה לכל סיבוב")
         + st.card("r-3", "rule", "🔑 אתחול + סיבובים × פקודות + בדיקה אחרונה")
         + st.card("r-4", "trap", "⚠️ הסיבוב האחרון: לא עוצרים מוקדם"))

VIDEO = Video("T05", "mips_trace", "לולאות: מעקב וספירה", [title, idea, ex1, count, exam, recap], bank={"23A-B-Q10": "d"})

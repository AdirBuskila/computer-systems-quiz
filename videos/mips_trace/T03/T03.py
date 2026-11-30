# -*- coding: utf-8 -*-
"""T03 · השוואה והסתעפות: slt, beq, bne, j — video script (build: tools/video/vid.py T03).

Source: courses/mips_trace/C03.js (goal: follow a block with jumps and know which lines execute).
Exam part: an original question "בסגנון מבחן" (bank={}), as VIDEO_PLAN.md says: an if/else block on two equal
negative numbers, asked for a register and the number of executed instructions. Distractors are computed by running
mutated programs: the branch taken by mistake, and "count every line".
Avoided on purpose: every C03 quiz program (slt of -2 and 3, beq on 5 = 5, the 3/8 yes/no block, the 3-instruction
skip, slt on equal 5s) and the lesson example. Worked examples: one skip block run on two inputs (taken and not
taken), and an if/else |a-b| block run on equal values (slt gives 0).
"""
from vid import Scene, Video, show, hide
import stage as st
import w_mips_trace as mt
from w_mips_trace import P, h, ic, lt

# ---------------------------------------------------------------- example 1: one block, two inputs
A = """addi $6,$0,1
slt $1,$5,$4
beq $1,$0,skip
addi $6,$6,4
skip: add $6,$6,$6"""
BA = mt.Board("a", A, regs={4: 7, 5: -1}, show=(4, 5, 1, 6))
assert BA.run.R[1] == 1 and BA.run.R[6] == 10 and BA.run.n == 5 and BA.skipped() == []
BB = mt.Board("b", A, regs={4: 7, 5: 9}, show=(4, 5, 1, 6))
assert BB.run.R[1] == 0 and BB.run.R[6] == 2 and BB.run.n == 4 and BB.skipped() == [3]

# ---------------------------------------------------------------- example 2: if/else with j, equal values
C = """slt $1,$4,$5
bne $1,$0,less
sub $6,$4,$5
j done
less: sub $6,$5,$4
done:"""
BC = mt.Board("c", C, regs={4: 6, 5: 6}, show=(4, 5, 1, 6))
assert BC.run.R[1] == 0 and BC.run.R[6] == 0 and BC.run.n == 4 and BC.skipped() == [4]
assert BC.run.executed == [0, 1, 2, 3]
for a, b in ((4, 9), (9, 4), (-3, 5), (6, 6)):
    assert mt.sim(C, {4: a, 5: b}).R[6] == abs(a - b)

# ---------------------------------------------------------------- exam-style
X = """addi $4,$0,-6
addi $5,$0,-6
slt $1,$5,$4
bne $1,$0,big
addi $7,$0,3
beq $0,$0,out
big: addi $7,$0,8
out: add $7,$7,$7"""
BX = mt.Board("x", X, show=(4, 5, 1, 7))
R7, N = BX.run.R[7], BX.run.n
assert (R7, N) == (6, 7) and BX.skipped() == [6]
TK = mt.sim(X.replace("bne $1,$0,big", "beq $0,$0,big"), {})                     # branch taken by mistake
NB = mt.sim(X.replace("bne $1,$0,big", "add $0,$0,$0").replace("beq $0,$0,out", "add $0,$0,$0"), {})   # no jumps
assert (TK.R[7], TK.n) == (16, 6) and (NB.R[7], NB.n) == (16, 8)
OPT = {"a": (16, 6), "b": (6, 8), "c": (6, 7), "d": (16, 8)}
assert OPT["c"] == (R7, N) and len(set(OPT.values())) == 4
OPTS = [(k, h(f"§7 = {v[0]}, {v[1]} פקודות")) for k, v in OPT.items()]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("עד עכשיו כל שורה התבצעה פעם אחת, לפי הסדר. בסרטון הזה הקוד מתחיל לקפוץ."),
    P("נכיר את slt, שמשווה, ואת beq, bne ו-j, שקופצות.", say="נכיר את אֶס אֶל טִי, שמשווה, ואת בִּי אִי קְיוּ, בִּי אֶן אִי וגֵ'יי, שקופצות."),
    P("ונלמד לדעת בדיוק אילו שורות מתבצעות, וכמה.", hold=0.4),
], stage='<div class="kicker">T03 · מעקב MIPS ואסמבלי↔C</div><h1>השוואה והסתעפות</h1>'
         '<p>slt, beq, bne, j: אילו שורות מתבצעות, ומה יש באוגרים בסוף.</p>', layout="title")

idea = Scene("idea", "ארבע פקודות", [
    P("הפקודה slt משווה: היעד מקבל אחת אם האוגר השני קטן מהשלישי, ואחרת אפס.", do=show("i-slt")),
    P("ההשוואה היא עם סימן: מינוס אחת קטן משבע. ושימו לב: כששני הערכים שווים, התוצאה אפס.", do=show("i-t")),
    P("הפקודה beq קופצת לתווית אם שני האוגרים שווים. bne קופצת אם הם שונים.", do=show("i-beq", "i-bne")),
    P("אם התנאי לא מתקיים, פשוט ממשיכים לשורה הבאה.", do=show("i-n")),
    P("והפקודה j קופצת תמיד. תווית היא רק שם של שורה, לא פקודה.", do=show("i-j", "i-l"),
      say="והפקודה גֵ'יי קופצת תמיד. תווית היא רק שם של שורה, לא פקודה."),
    P("ככה בודקים קטן מ: slt לאוגר עזר, ואז הסתעפות לפי האם הוא אפס.", do=show("i-r"), hold=0.3,
      say="ככה בודקים קטן מ: אֶס אֶל טִי לאוגר עזר, ואז הסתעפות לפי האם הוא אפס."),
], stage=('<div class="mt-col">'
          + st.card("i-slt", "plain", ic("slt $d,$s,$t") + " &nbsp;⟵&nbsp; " + lt("§d = (§s < §t) ? 1 : 0"))
          + st.card("i-beq", "plain", ic("beq $s,$t,L") + " &nbsp;⟵&nbsp; " + lt("§s == §t") + " ⇒ קופצים ל-L")
          + st.card("i-bne", "plain", ic("bne $s,$t,L") + " &nbsp;⟵&nbsp; " + lt("§s != §t") + " ⇒ קופצים ל-L")
          + st.card("i-j", "plain", ic("j L") + " &nbsp;⟵&nbsp; קופצים תמיד")
          + '</div>'),
   panel=st.card("i-t", "trap", "⚠️ ערכים שווים: " + ic("slt") + " נותן 0")
         + st.card("i-n", "plain", "תנאי שלא מתקיים: ממשיכים לשורה הבאה")
         + st.card("i-l", "plain", "תווית (" + ic("L:") + ") היא שם של שורה")
         + st.card("i-r", "rule", "🔑 " + ic("slt") + " לאוגר עזר, ואז " + ic("beq") + " או " + ic("bne") + " מול " + h("§0")))

ex1 = Scene("ex1", "דילוג שלא קורה", [
    P("נתחיל בקטע קצר. בהתחלה §4 שווה שבע ו-§5 שווה מינוס אחת.", do=show("a-0")),
    P("שורה ראשונה: §6 מקבל אחת.", do=BA.go(0)),
    P("שורה שנייה: האם §5 קטן מ-§4? מינוס אחת קטן משבע, אז §1 מקבל אחת.", do=BA.go(1)),
    P("שורה שלישית: beq קופצת רק אם §1 שווה ל-§0. אחת לא שווה לאפס, אז לא קופצים.", do=BA.go(2) + show("a-n")),
    P("ממשיכים לשורה הבאה: §6 מקבל אחת ועוד ארבע, חמש.", do=BA.go(3)),
    P("ואז השורה עם התווית מתבצעת כרגיל: §6 מוכפל, עשר. בסך הכול התבצעו חמש פקודות.", do=BA.go(4) + show("a-c"),
      hold=0.4),
], stage=f'<div class="mt-row">{BA.code()}{BA.regs()}</div>',
   panel=st.card("a-0", "ex", "בהתחלה " + lt("§4 = 7, §5 = −1"))
         + st.card("a-n", "plain", lt("§1 = 1 ≠ 0") + ": אין קפיצה")
         + st.card("a-c", "rule", "🔑 " + lt("§6 = 10") + ", חמש פקודות"))

ex1b = Scene("ex1b", "אותו קוד, דילוג שקורה", [
    P("אותו קוד בדיוק, אבל עכשיו §5 שווה תשע.", do=show("b-0")),
    P("§6 מקבל אחת. ואז: האם תשע קטן משבע? לא. אז §1 מקבל אפס.", do=BB.go(1)),
    P("עכשיו §1 שווה ל-§0, ו-beq קופצת אל התווית.", do=BB.go(2)),
    P("השורה שמוסיפה ארבע מדולגת. היא לא מתבצעת בכלל.", do=BB.dim([3]) + show("b-s")),
    P("ממשיכים מהתווית: §6 מוכפל, שתיים. והפעם התבצעו רק ארבע פקודות.", do=BB.go(3) + show("b-c")),
    P("אותו קוד, קלט אחר, מסלול אחר. ולכן בשאלות כאלה תמיד מבצעים, ולא מנחשים מהמבנה.", do=BB.off(), hold=0.4),
], stage=f'<div class="mt-row">{BB.code()}{BB.regs()}</div>',
   panel=st.card("b-0", "ex", "בהתחלה " + lt("§4 = 7, §5 = 9"))
         + st.card("b-s", "trap", "⚠️ שורה מדולגת לא נספרת")
         + st.card("b-c", "rule", "🔑 " + lt("§6 = 2") + ", ארבע פקודות"))

ex2 = Scene("ex2", "if ו-else עם j", [
    P("עכשיו מבנה עם שני ענפים. הקטע שם ב-§6 את ההפרש בין §4 ל-§5, תמיד חיובי.", do=show("c-0")),
    P("נריץ אותו על ערכים שווים: §4 ו-§5 שניהם שש.", do=show("c-1")),
    P("slt: האם שש קטן משש? לא. §1 מקבל אפס.", do=BC.go(0),
      say="אֶס אֶל טִי: האם שש קטן משש? לא. דולר אחת מקבל אפס."),
    P("bne קופצת אם §1 שונה מאפס. הוא אפס, אז לא קופצים.", do=BC.go(1)),
    P("§6 מקבל שש פחות שש, אפס.", do=BC.go(2)),
    P("ועכשיו j. בלעדיה היינו ממשיכים גם לענף השני. היא קופצת מעליו, אל הסוף.", do=BC.go(3) + show("c-j"),
      say="ועכשיו גֵ'יי. בלעדיה היינו ממשיכים גם לענף השני. היא קופצת מעליו, אל הסוף."),
    P("הענף השני מדולג. התבצעו ארבע פקודות, ו-§6 שווה אפס.", do=BC.dim([4]) + show("c-c")),
    P("במקרה של שוויון slt נותן אפס, ולכן הולכים לענף של גדול או שווה. את מקרה השוויון תמיד בודקים.",
      do=BC.off() + show("c-t"), hold=0.4,
      say="במקרה של שוויון אֶס אֶל טִי נותן אפס, ולכן הולכים לענף של גדול או שווה. את מקרה השוויון תמיד בודקים."),
], stage=f'<div class="mt-row">{BC.code()}{BC.regs()}</div>',
   panel=st.card("c-0", "ex", lt("§6 = |§4 − §5|"))
         + st.card("c-1", "plain", "בהתחלה " + lt("§4 = §5 = 6"))
         + st.card("c-j", "rule", "🔑 " + ic("j") + " בסוף ענף אחד מדלגת על השני")
         + st.card("c-c", "plain", lt("§6 = 0") + ", ארבע פקודות")
         + st.card("c-t", "trap", "⚠️ שוויון: " + ic("slt") + " = 0"))

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>'
        + h("מה ערך §7 בסוף הקטע, וכמה פקודות מתבצעות?") + '</div>')
exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: מה ערך §7 בסוף, וכמה פקודות מתבצעות?", do=show("q-opts")),
    P("שתי השורות הראשונות טוענות מינוס שש ל-§4 ול-§5.", do=BX.go(1)),
    P("השוואה: האם §5 קטן מ-§4? מינוס שש לא קטן ממינוס שש. §1 מקבל אפס.", do=BX.go(2)),
    P("bne לא קופצת, כי §1 אפס. מי שקפץ כאן הגיע לשמונה, ובסוף לשש עשרה.", do=BX.go(3) + show("q-x-a", "q-n-a")),
    P("ממשיכים: §7 מקבל שלוש.", do=BX.go(4)),
    P("beq בין §0 לעצמו תמיד קופצת. היא מדלגת מעל השורה של שמונה.", do=BX.go(5) + BX.dim([6])),
    P("מי שלא שם לב לקפיצה מבצע גם את השמונה, ומגיע לשש עשרה.", do=show("q-x-d", "q-n-d")),
    P("השורה האחרונה: §7 מוכפל, שש.", do=BX.go(6)),
    P("וכמה פקודות? שמונה שורות, אבל אחת מדולגת: שבע. לא שמונה.", do=show("q-x-b", "q-n-b")),
    P("התשובה: §7 שווה שש, ושבע פקודות.", do=BX.off() + show("q-ok-c"), hold=0.6),
], stage=f'<div class="mt-row">{BX.code()}{BX.regs()}</div>',
   panel=STEM + st.options("q", OPTS, notes={"a": "קפיצה בטעות", "b": "ספירת כל השורות", "d": "בלי קפיצות"}))

recap = Scene("recap", "סיכום", [
    P("לסיכום: slt נותן אחת רק כשהשני קטן ממש מהשלישי. בשוויון, אפס.", do=show("r-1"),
      say="לסיכום: אֶס אֶל טִי נותן אחת רק כשהשני קטן ממש מהשלישי. בשוויון, אפס."),
    P("beq קופצת בשוויון, bne בשוני, ו-j תמיד.", do=show("r-2"), say="בִּי אִי קְיוּ קופצת בשוויון, בִּי אֶן אִי בשוני, וגֵ'יי תמיד."),
    P("הסתעפות שלא מתקיימת ממשיכה לשורה הבאה, ושורה עם תווית מתבצעת כרגיל.", do=show("r-3")),
    P("וסופרים רק שורות שבאמת התבצעו. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage=f'<div class="mt-row">{mt.code_html("rc", C, fs=34)}</div>',
   panel=st.card("r-1", "rule", "🔑 " + ic("slt") + ": קטן ממש. שוויון = 0")
         + st.card("r-2", "plain", ic("beq") + " שווים, " + ic("bne") + " שונים, " + ic("j") + " תמיד")
         + st.card("r-3", "plain", "תנאי שלא מתקיים: השורה הבאה")
         + st.card("r-4", "trap", "⚠️ שורה מדולגת לא נספרת"))

VIDEO = Video("T03", "mips_trace", "השוואה והסתעפות", [title, idea, ex1, ex1b, ex2, exam, recap], bank={})

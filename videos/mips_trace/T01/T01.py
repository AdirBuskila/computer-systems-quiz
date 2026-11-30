# -*- coding: utf-8 -*-
"""T01 · קוראים פקודות ועוקבים אחרי אוגרים — video script (build: tools/video/vid.py T01).

Source: courses/mips_trace/C01.js (goal: run a block of add, sub and addi and write the registers at its end).
Exam part: an original question "בסגנון מבחן" (bank={}), as VIDEO_PLAN.md says: a four-line trace with given
starting values, asked for one register. Its distractors are the three usual slips, each one computed by running a
mutated program (a stale register, sub with its sources swapped, stopping one line early).
Avoided on purpose: every C01 quiz program (9/4 doubling, the write to $0, the add/sub swap of $4 and $5, the copy
of 10, the -3 block) and the lesson's 6/2 example. Worked examples: my own blocks (7, -2) and ($4=3, $5=10).
Every value below comes from the simulator (w_mips_trace.sim, cross-checked against the app's checker).
"""
from vid import Scene, Video, show, hide
import stage as st
import w_mips_trace as mt
from w_mips_trace import P, h, rg, ic, lt

# ---------------------------------------------------------------- programs (simulated)
A = """addi $4,$0,7
addi $5,$4,-2
sub $6,$5,$4
add $4,$4,$6"""
BA = mt.Board("a", A)
assert [BA.value(r, 3) for r in (4, 5, 6)] == [5, 5, -2]
assert [BA.value(4, 0), BA.value(5, 1), BA.value(6, 2)] == [7, 5, -2]

B = """sub $6,$4,$5
add $4,$6,$6
addi $6,$4,20
sub $5,$6,$5"""
BB = mt.Board("b", B, regs={4: 3, 5: 10})
assert [BB.value(6, 0), BB.value(4, 1), BB.value(6, 2), BB.value(5, 3)] == [-7, -14, 6, -4]
assert mt.sim(B.replace("sub $6,$4,$5", "sub $6,$5,$4"), {4: 3, 5: 10}).R[6] == 34   # swapped sources: 7, 14, 34

X = """sub $6,$5,$4
add $4,$4,$6
addi $6,$6,10
add $6,$6,$4"""
XI = {4: 8, 5: 3}
BX = mt.Board("x", X, regs=XI)
ANS = BX.run.R[6]
assert [BX.value(6, 0), BX.value(4, 1), BX.value(6, 2), BX.value(6, 3)] == [-5, 3, 5, 8] and ANS == 8
STALE = mt.sim(X.replace("add $6,$6,$4", "addi $6,$6,8"), XI).R[6]               # last line with the old $4 = 8
SWAP = mt.sim(X.replace("sub $6,$5,$4", "sub $6,$4,$5"), XI).R[6]                 # sub read right to left
EARLY = BX.value(6, 2)                                                            # stopped before the last line
assert (STALE, SWAP, EARLY) == (13, 28, 5) and len({ANS, STALE, SWAP, EARLY}) == 4
OPTS = [("a", "13"), ("b", "8"), ("c", "28"), ("d", "5")]
assert dict(OPTS)["b"] == str(ANS)

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד לקרוא פקודות של מעבד מִיפְּס, ולעקוב אחרי האוגרים שלו שורה אחרי שורה."),
    P("נכיר שלוש פקודות: add, sub ו-addi, ונבנה טבלת מעקב."),
    P("ובסוף נפתור שאלה בסגנון מבחן, עם המלכודות שלה.", hold=0.4),
], stage='<div class="kicker">T01 · מעקב MIPS ואסמבלי↔C</div><h1>קוראים פקודות ועוקבים אחרי אוגרים</h1>'
         '<p>לבצע קטע של add, sub ו-addi, ולכתוב את ערכי האוגרים בסופו.</p>', layout="title")

idea = Scene("idea", "אוגרים ושלוש פקודות", [
    P("למעבד מִיפְּס יש שלושים ושניים אוגרים, בשמות §0 עד §31.", do=show("i-1")),
    P("כל אוגר מחזיק מספר שלם אחד. ו-§0 מיוחד: הוא תמיד אפס, וכתיבה אליו פשוט נזרקת.", do=show("i-0")),
    P("הפקודה add מחברת שני אוגרים, ושמה את הסכום באוגר הראשון.", do=show("i-add")),
    P("הפקודה sub מחסרת: האוגר השני פחות האוגר השלישי. הסדר חשוב.", do=show("i-sub")),
    P("והפקודה addi מוסיפה לאוגר מספר קבוע, שכתוב בתוך הפקודה. הוא יכול להיות גם שלילי.", do=show("i-addi")),
    P("הכלל החשוב: האוגר הראשון הוא היעד, ורק הוא משתנה. שני האחרים רק נקראים.", do=show("i-r"), hold=0.3),
    P("שני שימושים נפוצים: addi מ-§0 טוען קבוע, ו-add עם §0 מעתיק אוגר.", do=show("i-u")),
], stage=('<div class="mt-col">'
          + st.card("i-add", "plain", f'{ic("add  $d,$s,$t")}&nbsp; ⟵ &nbsp;{ic("$d = $s + $t")}')
          + st.card("i-sub", "plain", f'{ic("sub  $d,$s,$t")}&nbsp; ⟵ &nbsp;{ic("$d = $s - $t")}')
          + st.card("i-addi", "plain", f'{ic("addi $d,$s,k")}&nbsp; ⟵ &nbsp;{ic("$d = $s + k")}')
          + '</div>'),
   panel=st.card("i-1", "plain", h("32 אוגרים: §0 עד §31"))
         + st.card("i-0", "plain", h("§0 תמיד שווה 0"))
         + st.card("i-r", "rule", "🔑 האוגר הראשון הוא היעד. רק הוא משתנה")
         + st.card("i-u", "ex", f'{ic("addi $4,$0,7")}: טעינת 7<br>{ic("add $6,$4,$0")}: העתקה'))

ex1 = Scene("ex1", "מעקב ראשון", [
    P("נעקוב אחרי ארבע שורות. ליד הקוד, לוח של האוגרים. סימן שאלה פירושו שעוד לא ידוע מה יש שם."),
    P("שורה ראשונה: addi מ-§0 עם שבע. §4 מקבל אפס ועוד שבע, כלומר שבע.", do=BA.go(0)),
    P("שורה שנייה: §5 מקבל את §4 ועוד מינוס שתיים. שבע פחות שתיים, חמש.", do=BA.go(1)),
    P("שורה שלישית: sub. §6 מקבל את §5 פחות §4, כלומר חמש פחות שבע: מינוס שתיים.", do=BA.go(2) + show("a-c1")),
    P("שורה רביעית: §4 מופיע גם כיעד וגם כמקור.", do=BA.go(3) + hide(f"a-v4-2") + show(f"a-v4-1")),
    P("קודם קוראים את הערך הישן, שבע, מוסיפים את §6, מינוס שתיים, ורק אז כותבים: חמש.",
      do=hide("a-v4-1") + show("a-v4-2", "a-c2")),
    P("בסוף: §4 שווה חמש, §5 שווה חמש, ו-§6 שווה מינוס שתיים.", do=BA.off() + show("a-c3"), hold=0.4),
], stage=f'<div class="mt-row">{BA.code()}{BA.regs()}</div>',
   panel=st.card("a-c1", "plain", f'{ic("sub $6,$5,$4")}: {lt("§6 = 5 − 7 = −2")}')
         + st.card("a-c2", "rule", "🔑 קוראים את המקורות, מחשבים, ורק אז כותבים ליעד")
         + st.card("a-c3", "ex", lt("§4 = 5 &nbsp; §5 = 5 &nbsp; §6 = −2")))

ex2 = Scene("ex2", "ערכים התחלתיים וסדר החיסור", [
    P("עכשיו קטע שמתחיל מערכים נתונים: §4 שווה שלוש, ו-§5 שווה עשר.", do=show("b-c0")),
    P("שורה ראשונה: sub. §6 מקבל את §4 פחות §5. שלוש פחות עשר, מינוס שבע.", do=BB.go(0)),
    P("שימו לב לסדר: תמיד האוגר השני פחות השלישי. מי שהופך אותו מקבל שבע, ולא מינוס שבע.", do=show("b-t")),
    P("שורה שנייה: §4 מקבל את §6 ועוד §6, כלומר פעמיים מינוס שבע: מינוס ארבע עשרה.", do=BB.go(1)),
    P("הערך ההתחלתי של §4, שלוש, נמחק. מעכשיו כל שורה שקוראת את §4 רואה מינוס ארבע עשרה.", do=show("b-c1")),
    P("שורה שלישית: §6 מקבל מינוס ארבע עשרה ועוד עשרים: שש.", do=BB.go(2)),
    P("ושורה אחרונה: §5 מקבל שש פחות עשר, כלומר מינוס ארבע.", do=BB.go(3)),
    P("בכל שורה השתנה רק אוגר אחד, היעד. וכל שורה ראתה את מה שהשורות שלפניה כתבו.", do=BB.off() + show("b-r"),
      hold=0.4),
], stage=f'<div class="mt-row">{BB.code()}{BB.regs()}</div>',
   panel=st.card("b-c0", "ex", "בהתחלה: " + lt("§4 = 3, §5 = 10"))
         + st.card("b-t", "trap", f'⚠️ {ic("sub $6,$4,$5")} הוא {lt("§4 − §5")}, לא {lt("§5 − §4")}')
         + st.card("b-c1", "plain", h("§4 נדרס: ") + lt("3 → −14"))
         + st.card("b-r", "rule", "🔑 שורה אחת, יעד אחד, לפי הסדר"))

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>'
        + "בהתחלה " + lt("§4 = 8") + " ו-" + lt("§5 = 3") + h(". מה ערך §6 בסוף הקטע?") + '</div>')
exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן. בהתחלה §4 שווה שמונה ו-§5 שווה שלוש. מה ערך §6 בסוף הקטע?", do=show("q-opts")),
    P("לא מנחשים. בונים טבלה ומבצעים שורה אחרי שורה."),
    P("שורה ראשונה: sub. §6 מקבל את §5 פחות §4, כלומר שלוש פחות שמונה: מינוס חמש.", do=BX.go(0)),
    P("מי שמחסר הפוך מקבל כאן חמש, ובסוף עשרים ושמונה. זו מלכודת.", do=show("q-x-c", "q-n-c")),
    P("שורה שנייה: §4 מקבל שמונה ועוד מינוס חמש, כלומר שלוש. §4 השתנה!", do=BX.go(1)),
    P("שורה שלישית: §6 מקבל מינוס חמש ועוד עשר: חמש.", do=BX.go(2)),
    P("מי שעוצר כאן עונה חמש. אבל יש עוד שורה.", do=show("q-x-d", "q-n-d")),
    P("שורה רביעית: §6 מקבל חמש ועוד §4. ו-§4 עכשיו שלוש, לא שמונה.", do=BX.go(3)),
    P("מי שלוקח את שמונה הישן מקבל שלוש עשרה. התשובה הנכונה: חמש ועוד שלוש, שמונה.",
      do=show("q-x-a", "q-n-a", "q-ok-b"), hold=0.6),
], stage=f'<div class="mt-row">{BX.code()}{BX.regs()}</div>',
   panel=STEM + st.options("q", OPTS, notes={"a": h("§4 הישן"), "c": "חיסור הפוך", "d": "עצירה מוקדמת"}))

recap = Scene("recap", "סיכום", [
    P("לסיכום: האוגר הראשון בפקודה הוא היעד, ורק הוא משתנה.", do=show("r-1")),
    P("ב-sub מחסרים את האוגר השלישי מהשני, לפי הסדר שכתוב.", do=show("r-2")),
    P("§0 תמיד אפס. addi ממנו טוען קבוע, ו-add איתו מעתיק.", do=show("r-3")),
    P("ועוקבים בטבלה, שורה אחרי שורה, עם הערכים העדכניים. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage=f'<div class="mt-row">{mt.code_html("rc", X, fs=34)}</div>',
   panel=st.card("r-1", "rule", "🔑 היעד הוא האוגר הראשון")
         + st.card("r-2", "rule", f'🔑 {ic("sub $d,$s,$t")}: {lt("§s − §t")}')
         + st.card("r-3", "plain", lt("§0 = 0") + " תמיד")
         + st.card("r-4", "trap", "⚠️ כל שורה רואה את מה שהשורות שלפניה כתבו"))

VIDEO = Video("T01", "mips_trace", "קוראים פקודות ועוקבים אחרי אוגרים", [title, idea, ex1, ex2, exam, recap], bank={})

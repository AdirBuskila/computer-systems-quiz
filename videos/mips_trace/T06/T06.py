# -*- coding: utf-8 -*-
"""T06 · מערכים ומצביעים: lw, sw וכתובות — video script (build: tools/video/vid.py T06).

Source: courses/mips_trace/C06.js (goal: compute the address of an element of a word array, read and write it, and
advance a pointer).
Exam part: an original question "בסגנון מבחן" (bank={}), as VIDEO_PLAN.md says: an index address, a read at an
offset, a pointer moved by 8 and a read at an offset from it. The three distractors are computed by running mutated
programs (pointer not moved, the offset of lw ignored, the pointer moved by one word instead of two).
Avoided on purpose: the C06 quiz programs (10..50 at 1000, array[i] = array[i] + 1, the pointer sum of 3,1,4,1,5 and
its count, x = *ptr; ptr++; y = *ptr) and 25B-A-Q13 (array[4*i], quiz). Worked examples: array[5] and array[4] at base
2400, and a pointer block on 7, -2, 9, 4 that reads a word after writing it.
"""
from vid import Scene, Video, show, hide
import stage as st
import w_mips_trace as mt
from w_mips_trace import P, h, ic, lt

# ---------------------------------------------------------------- example 1: address of array[5]
ARR1 = [12, 40, -3, 7, 25, 16, 9, 30]
M1 = mt.core.words(2400, ARR1)
A = """add $8,$6,$6
add $8,$8,$8
add $8,$8,$4
lw $9,0($8)
lw $10,-4($8)"""
BA = mt.Board("a", A, regs={4: 2400, 6: 5}, mem=M1, show=(4, 6, 8, 9, 10))
assert [BA.value(8, k) for k in range(3)] == [10, 20, 2420] and BA.run.R[9] == ARR1[5] == 16 and BA.run.R[10] == ARR1[4]
LAB1 = {2400 + 4 * i: f"[{i}]" for i in range(8)}

# ---------------------------------------------------------------- example 2: pointer, write then read
ARR2 = [7, -2, 9, 4]
M2 = mt.core.words(600, ARR2)
B = """lw $5,0($4)
lw $6,12($4)
add $5,$5,$6
sw $5,8($4)
addi $4,$4,4
lw $7,4($4)"""
BB = mt.Board("b", B, regs={4: 600}, mem=M2, show=(4, 5, 6, 7))
assert BB.run.R[5] == 11 and BB.run.M[608] == 11 and BB.run.R[4] == 604 and BB.run.R[7] == 11
LAB2 = {600 + 4 * i: f"[{i}]" for i in range(4)}

# ---------------------------------------------------------------- exam-style
ARR3 = [6, 2, 8, 5, 1]
M3 = mt.core.words(3000, ARR3)
XI = {4: 3000, 6: 1}
X = """add $8,$6,$6
add $8,$8,$8
add $8,$8,$4
lw $9,4($8)
addi $4,$4,8
lw $10,4($4)
add $10,$10,$9"""
BX = mt.Board("x", X, regs=XI, mem=M3, show=(4, 6, 8, 9, 10), fs=28)
ANS = BX.run.R[10]
assert BX.value(8, 2) == 3004 and BX.run.R[9] == ARR3[2] and BX.run.R[4] == 3008 and ANS == ARR3[3] + ARR3[2] == 13
NOMOVE = mt.sim(X.replace("addi $4,$4,8", "addi $4,$4,0"), XI, M3).R[10]
NOOFF = mt.sim(X.replace("lw $9,4($8)", "lw $9,0($8)"), XI, M3).R[10]
ONEW = mt.sim(X.replace("addi $4,$4,8", "addi $4,$4,4"), XI, M3).R[10]
assert (NOMOVE, NOOFF, ONEW) == (10, 7, 16) and len({ANS, NOMOVE, NOOFF, ONEW}) == 4
OPTS = [("a", "10"), ("b", "16"), ("c", "13"), ("d", "7")]
assert dict(OPTS)["c"] == str(ANS)
LAB3 = {3000 + 4 * i: f"[{i}]" for i in range(5)}

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה ניגש לזיכרון: מערכים ומצביעים."),
    P("נחשב כתובת של איבר, נקרא ונכתוב בעזרת lw ו-sw, ונקדם מצביע."),
    P("ובסוף שאלה בסגנון מבחן, עם שלוש טעויות נפוצות.", hold=0.4),
], stage='<div class="kicker">T06 · מעקב MIPS ואסמבלי↔C</div><h1>מערכים ומצביעים</h1>'
         '<p>כתובת של איבר, lw ו-sw, וקידום מצביע.</p>', layout="title")

idea = Scene("idea", "מילים וכתובות", [
    P("הזיכרון בנוי ממילים. כל מילה היא ארבעה בתים, ולכן הכתובות שלהן קופצות בארבע.", do=show("i-1")),
    P("lw טוענת מילה מהזיכרון לאוגר. הכתובת היא אוגר בסיס ועוד היסט קבוע.", do=show("i-lw")),
    P("sw עושה את ההפך: כותבת את האוגר לזיכרון, באותה צורת כתובת.", do=show("i-sw")),
    P("ולכן איבר מספר i במערך מילים נמצא בכתובת הבסיס ועוד ארבע כפול i.", do=show("i-r"),
      say="ולכן איבר מספר אַיי במערך מילים נמצא בכתובת הבסיס ועוד ארבע כפול אַיי."),
    P("והאיבר שלפניו נמצא בהיסט מינוס ארבע מהכתובת הזו, והאיבר שאחריו בהיסט ארבע.", do=show("i-2"), hold=0.3),
], stage=('<div class="mt-col">'
          + st.card("i-lw", "plain", ic("lw $t,k($s)") + " &nbsp;⟵&nbsp; " + lt("§t = MEM[§s + k]"))
          + st.card("i-sw", "plain", ic("sw $t,k($s)") + " &nbsp;⟵&nbsp; " + lt("MEM[§s + k] = §t"))
          + st.card("i-r", "rule", "🔑 " + lt("&array[i] = base + 4·i"))
          + '</div>'),
   panel=st.card("i-1", "plain", "מילה = 4 בתים: הכתובות " + lt("0, 4, 8, 12, …"))
         + st.card("i-2", "plain", lt("array[i−1]") + ": היסט " + lt("−4") + "&nbsp; " + lt("array[i+1]") + ": היסט " + lt("4")))

ex1 = Scene("ex1", "הכתובת של array[5]", [
    P("מערך מילים מתחיל בכתובת אלפיים וארבע מאות, שנמצאת ב-§4. ב-§6 יש i, שווה חמש.", do=show("a-0"),
      say="מערך מילים מתחיל בכתובת אלפיים וארבע מאות, שנמצאת בדולר ארבע. בדולר שש יש אַיי, שווה חמש."),
    P("אין כפל, אז ארבע כפול i בונים בשתי הכפלות עצמיות. ראשונה: עשר.", do=BA.go(0),
      say="אין כפל, אז ארבע כפול אַיי בונים בשתי הכפלות עצמיות. ראשונה: עשר."),
    P("שנייה: עשרים. זה ההיסט בבתים של איבר מספר חמש.", do=BA.go(1)),
    P("מוסיפים את הבסיס: אלפיים ארבע מאות ועשרים. זו הכתובת של האיבר.", do=BA.go(2)),
    P("lw עם היסט אפס קוראת את המילה שבכתובת הזו: שש עשרה.", do=BA.go(3)),
    P("ועם היסט מינוס ארבע, את המילה שלפניה, האיבר מספר ארבע: עשרים וחמש.", do=BA.go(4)),
    P("מי ששוכח להכפיל בארבע מקבל אלפיים ארבע מאות וחמש. זו לא כתובת של מילה בכלל.", do=BA.off() + show("a-t"),
      hold=0.4),
], stage=f'<div class="mt-row">{BA.code(fs=28)}{BA.regs(title="")}{BA.mem(labels=LAB1, title="")}</div>',
   panel=st.card("a-0", "ex", lt("§4 = 2400, §6 = i = 5"))
         + st.card("a-t", "trap", "⚠️ בלי הכפלה ב-4: " + lt("2405") + ", כתובת לא מיושרת"))

ex2 = Scene("ex2", "מצביע", [
    P("עכשיו §4 הוא מצביע: הוא מחזיק כתובת, שש מאות, של תחילת מערך.", do=show("b-0")),
    P("שתי קריאות: היסט אפס נותן שבע, והיסט שתים עשרה נותן את האיבר מספר שלוש, ארבע.", do=BB.go(1)),
    P("מחברים: אחת עשרה. ו-sw עם היסט שמונה כותבת אותו לאיבר מספר שתיים.", do=BB.go(3)),
    P("עכשיו מקדמים את המצביע. איבר אחד קדימה זה ארבעה בתים, אז מוסיפים ארבע, לא אחת.", do=BB.go(4) + show("b-r")),
    P("מעכשיו ההיסטים נמדדים מהמקום החדש. היסט ארבע כבר לא האיבר מספר אחת, אלא מספר שתיים.", do=BB.pc(5)),
    P("והוא כבר נכתב מחדש. lw קוראת את מה שיש בזיכרון עכשיו: אחת עשרה, ולא תשע.", do=BB.go(5) + show("b-t"),
      hold=0.4),
], stage=f'<div class="mt-row">{BB.code(fs=30)}{BB.regs(title="")}{BB.mem(labels=LAB2, title="")}</div>',
   panel=st.card("b-0", "ex", lt("§4 = 600") + ": מצביע")
         + st.card("b-r", "rule", "🔑 " + lt("ptr++") + " במערך מילים: " + ic("addi $4,$4,4"))
         + st.card("b-t", "trap", "⚠️ היסט נמדד מהערך הנוכחי של המצביע"))

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>'
        + "מערך מילים בכתובת " + lt("3000") + ": " + lt("6, 2, 8, 5, 1") + ". בהתחלה "
        + lt("§4 = 3000, §6 = 1") + h(". מה ערך §10 בסוף?") + '</div>')
exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן. המערך שש, שתיים, שמונה, חמש, אחת מתחיל בשלושת אלפים. מה ערך §10 בסוף?", do=show("q-opts")),
    P("שלוש השורות הראשונות: §8 מקבל שלושת אלפים ועוד ארבע כפול אחת. זו הכתובת של האיבר מספר אחת.", do=BX.go(2)),
    P("lw עם היסט ארבע: האיבר שאחריו, מספר שתיים. §9 שווה שמונה.", do=BX.go(3)),
    P("מי שמתעלם מההיסט קורא שתיים, ומגיע לשבע.", do=show("q-x-d", "q-n-d")),
    P("עכשיו §4 עולה בשמונה: שני איברים קדימה. הוא מצביע על האיבר מספר שתיים.", do=BX.go(4)),
    P("מי שמזיז רק איבר אחד מגיע לשש עשרה. ומי ששוכח ש-§4 זז, לעשר.", do=show("q-x-b", "q-n-b", "q-x-a", "q-n-a")),
    P("lw עם היסט ארבע מהמקום החדש: האיבר מספר שלוש, חמש.", do=BX.go(5)),
    P("ובסוף חמש ועוד שמונה: שלוש עשרה.", do=BX.go(6) + show("q-ok-c"), hold=0.6),
], stage=f'<div class="mt-row">{BX.code()}{BX.regs(title="")}{BX.mem(labels=LAB3, title="")}</div>',
   panel=STEM + st.options("q", OPTS, notes={"a": h("§4 לא זז"), "b": "מצביע זז באיבר אחד", "d": "בלי ההיסט"}))

recap = Scene("recap", "סיכום", [
    P("לסיכום: מילה היא ארבעה בתים, ואיבר מספר i נמצא בבסיס ועוד ארבע כפול i.", do=show("r-1"),
      say="לסיכום: מילה היא ארבעה בתים, ואיבר מספר אַיי נמצא בבסיס ועוד ארבע כפול אַיי."),
    P("ארבע כפול i בונים בשתי הכפלות עצמיות, ואז מוסיפים את הבסיס.", do=show("r-2"),
      say="ארבע כפול אַיי בונים בשתי הכפלות עצמיות, ואז מוסיפים את הבסיס."),
    P("ההיסט ב-lw וב-sw נמדד בבתים, מהערך הנוכחי של אוגר הבסיס.", do=show("r-3")),
    P("וקידום מצביע באיבר אחד הוא הוספה של ארבע. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage=f'<div class="mt-row">{mt.code_html("rc", A, fs=34)}</div>',
   panel=st.card("r-1", "rule", "🔑 " + lt("&array[i] = base + 4i"))
         + st.card("r-2", "plain", "פי 4: שתי הכפלות עצמיות")
         + st.card("r-3", "rule", "🔑 ההיסט בבתים, מהבסיס הנוכחי")
         + st.card("r-4", "trap", "⚠️ " + lt("ptr++") + " = הוספה של 4"))

VIDEO = Video("T06", "mips_trace", "מערכים ומצביעים", [title, idea, ex1, ex2, exam, recap], bank={})

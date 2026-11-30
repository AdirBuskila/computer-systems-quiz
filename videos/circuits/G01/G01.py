# -*- coding: utf-8 -*-
"""G01 · מפענח (Decoder) — video script (build: tools/video/vid.py G01).

Source: courses/circuits/C01.js (goal: which decoder output lights for each input; a function as an OR of outputs; Enable).
VIDEO_PLAN.md has no circuits rows, so the plan is derived from the level file.
Exam part: an original question "בסגנון מבחן" (bank={}): a 3->8 decoder with D0, D1, D6, D7 ORed together.
Avoided on purpose (C01 quiz): ABC=110 -> D6, the output count of a 4-input decoder, D1+D2+D4+D7, D1+D3 on a 2->4
decoder, and Enable=0 with AB=11. Worked here instead: ABC=101 and ABC=001 on a 3->8 decoder, 5 inputs -> 32 outputs,
F = D2+D3+D5+D7 (= A'B + AC), Enable with AB=01. Every output index / function is computed from the minterm table.
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_boolean as bl
import w_circuits as cx

lit = cx.lit

# ---------------------------------------------------------------- numbers (verified)
assert [cx.mt(i, "AB") for i in range(4)] == [r"\bar A\bar B", r"\bar AB", r"A\bar B", "AB"]
assert int("101", 2) == 5 and int("001", 2) == 1 and int("100", 2) == 4        # 001 read backwards is 100 -> D4
assert 2 ** 5 == 32 and 2 ** 3 == 8 and 2 ** 2 == 4
F_SET = [2, 3, 5, 7]
FEXPR = r"\bar AB+AC"
VS = "ABC"
assert bl.minterms(FEXPR, list(VS)) == F_SET
assert bl.minterms(r"\bar A B\bar C+\bar ABC+A\bar BC+ABC", list(VS)) == F_SET
assert bl.equal(r"\bar AB+AC", r"\bar AB\bar C+\bar ABC+A\bar BC+ABC", VS)
# Enable: D_i = E * minterm_i ; AB=01 lights D1 only when E=1
assert [int(e == 1 and (a, b) == (0, 1)) for e in (1, 0) for a, b in ((0, 1),)] == [1, 0]

# the exam-style part
EX = [("a", r"\overline{A\oplus B}"), ("b", r"A\oplus B"), ("c", r"\bar A\bar B"), ("d", r"\overline{A\oplus C}")]
EX_SET = [0, 1, 6, 7]
fs = {k: bl.minterms(e, list(VS)) for k, e in EX}
assert fs["a"] == EX_SET and fs["b"] == [2, 3, 4, 5] and fs["c"] == [0, 1] and fs["d"] == [0, 2, 5, 7]
assert sorted(EX_SET) == [i for i in range(8) if (i >> 2) == ((i >> 1) & 1)]            # A = B on exactly these rows
assert [k for k, e in EX if fs[k] == EX_SET] == ["a"]
OPTS = [(k, f"${e}$") for k, e in EX]

# ---------------------------------------------------------------- figures
DEC2 = cx.dec("d2", 2, "AB")
DEC3 = cx.dec("d3", 3, "ABC")
TT = bl.tt("tt", list(VS), [("f", "$F$", [int(i in F_SET) for i in range(8)], False)], idx=True, wi=60, wo=[120])

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכיר רכיב שנקרא מפענח, באנגלית דיקודר."),
    P("נלמד איזו יציאה שלו דולקת לכל קלט, ואיך בונים בעזרתו כל פונקציה."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">G01 · רכיבי צירוף</div><h1>מפענח (Decoder)</h1>'
         '<p>לדעת איזו יציאה דולקת לכל קלט, ולבנות פונקציה כ-OR של יציאות.</p>', layout="title")

idea = Scene("idea", "יציאה אחת דולקת", [
    P("למפענח יש $n$ כניסות, ושתיים בחזקת $n$ יציאות.", say="למפענח יש אֶן כניסות, ושתיים בחזקת אֶן יציאות."),
    P("כאן $n=2$: שתי כניסות, $A$ ו-$B$, וארבע יציאות.", say="כאן אֶן שווה שתיים: שתי כניסות, אֵיי ובִּי, וארבע יציאות.", do=show("k-1")),
    P("בכל רגע דולקת יציאה אחת בלבד: זו שהמספר שלה שווה לכניסות, כשקוראים אותן כמספר בינארי."),
    P("אפס אפס: זה המספר אפס, ולכן דולקת $D_0$.", say="אפס אפס: זה המספר אפס, ולכן דולקת דִּי אפס.", do=lit("d2", 0)),
    P("אפס אחת: זה המספר אחת, ודולקת $D_1$.", say="אפס אחת: זה המספר אחת, ודולקת דִּי אחת.", do=lit("d2", 1, 0)),
    P("אחת אפס הוא שתיים, ודולקת $D_2$.", say="אחת אפס הוא שתיים, ודולקת דִּי שתיים.", do=lit("d2", 2, 1)),
    P("ואחת אחת הוא שלוש, ודולקת $D_3$.", say="ואחת אחת הוא שלוש, ודולקת דִּי שלוש.", do=lit("d2", 3, 2)),
    P("שימו לב לעמודה האמצעית: כל יציאה שווה למכפלה אחת של הכניסות.", do=show("k-2")),
    P("זו בדיוק שורה אחת בטבלת האמת. כלומר, כל יציאה של מפענח היא מינטרם.", do=show("k-3"), hold=0.4),
], stage=DEC2,
   panel=st.card("k-1", "plain", "$n$ כניסות ← $2^n$ יציאות")
         + st.card("k-2", "plain", "$D_i=1$ רק כש-$AB$ כמספר בינארי שווה $i$")
         + st.card("k-3", "rule", "🔑 כל יציאה של מפענח היא מינטרם"))

order = Scene("order", "סדר הסיביות", [
    P("עכשיו מפענח עם שלוש כניסות: שמונה יציאות. $A$ היא ה-MSB, הסיבית השמאלית.",
      say="עכשיו מפענח עם שלוש כניסות: שמונה יציאות. אֵיי היא ה-אֶם אֶס בִּי, הסיבית השמאלית.", do=show("o-0")),
    P("הקלט אחת אפס אחת. כמספר בינארי: ארבע ועוד אחת, חמש.", do=lit("d3", 5) + show("o-1")),
    P("דולקת $D_5$, ושאר היציאות כבויות.", say="דולקת דִּי חמש, ושאר היציאות כבויות."),
    P("ועכשיו הקלט אפס אפס אחת. זה המספר אחת, ולכן דולקת $D_1$.", say="ועכשיו הקלט אפס אפס אחת. זה המספר אחת, ולכן דולקת דִּי אחת.",
      do=lit("d3", 1, 5) + show("o-2")),
    P("המלכודת: לקרוא את הסיביות מהסוף להתחלה. אז מקבלים אחת אפס אפס, שזה ארבע, ולא אחת.",
      do=show("o-3")),
    P("תמיד קוראים משמאל לימין: הסיבית של $A$ היא הגדולה ביותר.", say="תמיד קוראים משמאל לימין: הסיבית של אֵיי היא הגדולה ביותר.", hold=0.4),
], stage=DEC3,
   panel=st.card("o-0", "plain", "$A$ = MSB (הכי שמאלית)")
         + st.card("o-1", "ex", "$ABC=101$: $4+1=5$ ← $D_5$")
         + st.card("o-2", "ex", "$ABC=001$ ← $D_1$")
         + st.card("o-3", "trap", "⚠️ $001$ הפוך הוא $100$, שזה $D_4$. לא כך קוראים!"))

func = Scene("func", "פונקציה מ-OR של יציאות", [
    P("מפענח נותן עוד דבר חשוב: כל פונקציה. נבנה פונקציה של שלושה משתנים בעזרת שער OR."),
    P("נניח שהטבלה של $F$ היא אחת בשורות שתיים, שלוש, חמש ושבע.", say="נניח שהטבלה של אֶף היא אחת בשורות שתיים, שלוש, חמש ושבע.", do=show("tt")),
    P("כל שורה כזאת היא מינטרם, כלומר יציאה אחת של המפענח.", do=lit("d3", 2) + show("f-1")),
    P("לכן מחברים בשער OR את $D_2$, $D_3$, $D_5$ ו-$D_7$.", say="לכן מחברים בשער אוֹר את דִּי שתיים, דִּי שלוש, דִּי חמש ודִּי שבע.",
      do=show("d3-lit-3", "d3-on-3", "d3-lit-5", "d3-on-5", "d3-lit-7", "d3-on-7", "f-2")),
    P("בכל קלט, רק יציאה אחת דולקת, ולכן ה-OR שווה אחת בדיוק כשהקלט הוא אחד מהארבעה.",
      say="בכל קלט רק יציאה אחת דולקת, ולכן האוֹר שווה אחת בדיוק כשהקלט הוא אחד מהארבעה."),
    P("ואפשר גם לפשט: $F=\\bar A B+AC$.", say="ואפשר גם לפשט: אֶף שווה אֵיי בָּר בִּי, ועוד אֵיי סִי.", do=show("f-3")),
    P("אם $A$ אפס, התוצאה היא $B$. אם $A$ אחת, התוצאה היא $C$.", say="אם אֵיי אפס, התוצאה היא בִּי. אם אֵיי אחת, התוצאה היא סִי.", hold=0.4),
], stage='<div class="circ-row">' + DEC3.replace('class="circ-dec"', 'class="circ-dec" style="transform:scale(.8);margin:-40px -50px"')
         + TT.replace('<table', '<table style="transform:scale(.8);margin:-40px -40px"', 1) + "</div>",
   panel=st.card("f-1", "plain", "שורה עם $F=1$ ← מינטרם ← יציאה")
         + st.card("f-2", "rule", "🔑 $F=D_2+D_3+D_5+D_7$")
         + st.card("f-3", "ex", "$=\\bar AB+AC$"))

enable = Scene("enable", "כניסת Enable", [
    P("לרוב יש למפענח גם כניסה נוספת, שנקראת Enable.", say="לרוב יש למפענח גם כניסה נוספת, שנקראת אֶנֵייבֶּל.", do=show("e-1")),
    P("כש-$E$ שווה אחת, המפענח עובד כרגיל.", say="כשאִי שווה אחת, המפענח עובד כרגיל.", do=lit("d2", 1) + show("e-2")),
    P("עם הקלט אפס אחת, דולקת $D_1$.", say="עם הקלט אפס אחת, דולקת דִּי אחת."),
    P("כש-$E$ שווה אפס, כל היציאות אפס, בלי קשר לקלט.", say="כשאִי שווה אפס, כל היציאות אפס, בלי קשר לקלט.",
      do=hide("d2-lit-1", "d2-on-1") + show("e-3")),
    P("כלומר כל יציאה היא המינטרם שלה, כפול $E$.", say="כלומר כל יציאה היא המינטרם שלה, כפול אִי.", do=show("e-4"), hold=0.4),
], stage=DEC2,
   panel=st.card("e-1", "plain", "כניסה נוספת: $E$ (Enable)")
         + st.card("e-2", "ex", "$E=1$, $AB=01$ ← $D_1=1$")
         + st.card("e-3", "ex", "$E=0$ ← כל היציאות $0$")
         + st.card("e-4", "rule", "🔑 $D_i=E\\cdot m_i$"))

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>במפענח $3\\to8$ על $ABC$ ($A$ היא ה-MSB) מחברים בשער OR '
        'את $D_0, D_1, D_6, D_7$. איזו פונקציה מתקבלת?</div>')
exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: מחברים בשער OR את היציאות אפס, אחת, שש ושבע של מפענח עם שלוש כניסות. איזו פונקציה מתקבלת?",
      do=show("q-opts")),
    P("נכתוב את הקלטים של כל יציאה, בשלוש סיביות.", do=show("x-1")),
    P("אפס אפס אפס, אפס אפס אחת, אחת אחת אפס ואחת אחת אחת.", do=show("x-2")),
    P("בכל ארבע השורות, הסיבית הראשונה שווה לשנייה. והסיבית השלישית משתנה, כלומר לא משפיעה.",
      do=show("x-3")),
    P("לכן הפונקציה היא אחת בדיוק כש-$A$ שווה ל-$B$: זה XNOR של $A$ ו-$B$.",
      say="לכן הפונקציה היא אחת בדיוק כשאֵיי שווה לבִּי: זה אֶקְס נוֹר של אֵיי ובִּי.", do=show("x-4", "q-ok-a")),
    P("אפשרות אחת היא ההפך, XOR. היא אחת בשורות שבהן $A$ שונה מ-$B$.", say="אפשרות אחת היא ההפך, קְסוֹר. היא אחת בשורות שבהן אֵיי שונה מבִּי.", do=show("q-x-b")),
    P("המלכודת: $\\bar A\\bar B$ היא רק חצי, שורות אפס ואחת. היא שוכחת את שש ושבע.",
      say="המלכודת: אֵיי בָּר בִּי בָּר היא רק חצי, שורות אפס ואחת. היא שוכחת את שש ושבע.", do=show("q-x-c")),
    P("ו-XNOR של $A$ ו-$C$ נותן אחת בשורה שתיים, שאין לנו. אז נשארת התשובה הראשונה.",
      say="וקְסוֹר-נוֹר של אֵיי וסִי נותן אחת בשורה שתיים, שאין לנו. אז נשארת התשובה הראשונה.", do=show("q-x-d"), hold=0.4),
], stage='<div class="circ-stack">' + st.card("x-1", "plain", "$D_0,D_1,D_6,D_7$ ← הקלטים:")
         + st.card("x-2", "plain", "$000,\\;001,\\;110,\\;111$")
         + st.card("x-3", "rule", "🔑 תמיד $A=B$, ו-$C$ חופשי")
         + st.card("x-4", "ex", "$F=\\overline{A\\oplus B}$") + "</div>",
   panel=STEM + st.options("q", OPTS, notes={"b": "שורות 2-5", "c": "רק 0 ו-1", "d": "שורה 2"}))

recap = Scene("recap", "סיכום", [
    P("לסיכום: למפענח עם $n$ כניסות יש שתיים בחזקת $n$ יציאות.", say="לסיכום: למפענח עם אֶן כניסות יש שתיים בחזקת אֶן יציאות.", do=show("r-1")),
    P("יציאה אחת דולקת: זו שהמספר שלה הוא הקלט כמספר בינארי, כשהסיבית השמאלית היא הגדולה.", do=show("r-2")),
    P("כל יציאה היא מינטרם, ולכן שער OR של יציאות בונה כל פונקציה.", do=show("r-3")),
    P("וכש-Enable הוא אפס, כל היציאות כבויות. נתראה בשלב הבא.", say="וכשאֶנֵייבֶּל הוא אפס, כל היציאות כבויות. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage=DEC2.replace('class="circ-dec"', 'class="circ-dec" style="transform:scale(.9)"'),
   panel=st.card("r-1", "plain", "$n$ כניסות ← $2^n$ יציאות")
         + st.card("r-2", "rule", "🔑 $D_i=1$ כש-הקלט $=i$")
         + st.card("r-3", "rule", "🔑 OR של יציאות = כל פונקציה")
         + st.card("r-4", "plain", "$E=0$ ← הכול כבוי"))

VIDEO = Video("G01", "circuits", "מפענח (Decoder)", [title, idea, order, func, enable, exam, recap], bank={})
cx.check_says(VIDEO)

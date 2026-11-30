# -*- coding: utf-8 -*-
"""B04 · משלים של XOR (XNOR) — video script (build: tools/video/vid.py B04).

Source: courses/boolean/C04.js (goal: bars on XOR: move one, cancel pairs, open XOR into two terms).
Exam part: an original "בסגנון מבחן" "which is NOT correct" question (bank={}) with four fresh equations in B, C, D;
the false one has an even number of bars against an odd one, refuted by one assignment.
Avoided on purpose (the C04 quiz): not(A⊕B), Ā⊕B̄, Ā⊕B⊕C̄, A+(A⊕B), (A⊕B)(A⊕B̄), not(A⊕B)·C against ĀC⊕B̄C (also
C07-Q6), so the "bar does not enter an AND" trap is not worked here (it is the quiz). The plan's examples are quiz
items, so the rules are shown with X and Y (as the lesson does) and applied to not(C̄⊕D), Ā⊕B̄⊕C̄⊕D and not(C⊕D).
Every equation is checked by a full truth table (w_boolean -> bexpr).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_boolean as bl

# ---------------------------------------------------------------- values (verified)
assert bl.eq_tex(r"\bar X=X\oplus 1")
assert bl.eq_tex(r"\overline{X\oplus Y}=X\oplus Y\oplus 1=\bar X\oplus Y=X\oplus\bar Y")
assert bl.eq_tex(r"\bar X\oplus\bar Y=X\oplus Y") and not bl.eq_tex(r"\overline{X\oplus Y}=\bar X\oplus\bar Y")
BT = bl.tt("bt", "XY", [("x", "$X\\oplus Y$", bl.col(r"X\oplus Y", "XY"), True),
                        ("n", "$\\overline{X\\oplus Y}$", bl.col(r"\overline{X\oplus Y}", "XY"), True),
                        ("l", "$\\bar X\\oplus Y$", bl.col(r"\bar X\oplus Y", "XY"), True)], wo=[160, 170, 160])
assert bl.col(r"\overline{X\oplus Y}", "XY") == bl.col(r"\bar X\oplus Y", "XY") == [1, 0, 0, 1]

E1 = r"\overline{\bar C\oplus D}"
assert bl.eq_tex(E1 + r"=C\oplus 1\oplus D\oplus 1=C\oplus D")
E2 = r"\bar A\oplus\bar B\oplus\bar C\oplus D"
assert bl.eq_tex(E2 + r"=\overline{A\oplus B\oplus C\oplus D}") and not bl.eq_tex(E2 + r"=A\oplus B\oplus C\oplus D")

XN = bl.tt("xn", "CD", [("n", "$\\overline{C\\oplus D}$", bl.col(r"\overline{C\oplus D}", "CD"), True),
                        ("a", "$CD$", bl.col("CD", "CD"), True),
                        ("b", "$\\bar C\\bar D$", bl.col(r"\bar C\bar D", "CD"), True)], wo=[170, 120, 130])
assert bl.col(r"\overline{C\oplus D}", "CD") == [1, 0, 0, 1] and bl.col("CD", "CD") == [0, 0, 0, 1]
assert bl.eq_tex(r"\overline{C\oplus D}=CD+\bar C\bar D") and bl.eq_tex(r"C\oplus D=C\bar D+\bar C D")

# exam-style: which equation is NOT correct?
QO = [("a", r"\overline{\bar B\oplus C}=B\oplus C"), ("b", r"\overline{B\oplus C\oplus D}=\bar B\oplus\bar C\oplus D"),
      ("c", r"\overline{B\oplus C}=BC+\bar B\bar C"), ("d", r"B\oplus\overline{C\oplus D}=\bar B\oplus\bar C\oplus\bar D")]
assert [k for k, e in QO if not bl.eq_tex(e)] == ["b"]
assert bl.val(r"\overline{B\oplus C\oplus D}", B=0, C=0, D=0) == 1 and bl.val(r"\bar B\oplus\bar C\oplus D", B=0, C=0, D=0) == 0
OPTS = [(k, f"${e}$") for k, e in QO]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נטפל בקווים על XOR.", say="בסרטון הזה נטפל בקווים על קְסוֹר."),
    P("נראה לאן מותר להזיז קו, מתי שני קווים מתבטלים, ואיך פותחים XOR לסכום של שני מחוברים.",
      say="נראה לאן מותר להזיז קו, מתי שני קווים מתבטלים, ואיך פותחים קְסוֹר לסכום של שני מחוברים."),
    P("ובסוף נמצא משוואה שגויה בין ארבע.", hold=0.4),
], stage='<div class="kicker">B04 · אלגברה בוליאנית</div><h1>משלים של XOR (XNOR)</h1>'
         '<p>לטפל בקווים על XOR: להפוך, לבטל זוגות של משלימים, ולפתוח XOR לשני מחוברים.</p>', layout="title")

idea = Scene("idea", "קו הוא XOR עם 1", [
    P("נזכיר חוק מהשלב הקודם: $X$ קסור אחת שווה $\\bar X$. כלומר, קו הוא קסור עם אחת.", do=show("c-0"),
      say="נזכיר חוק מהשלב הקודם: אִקְס קְסוֹר אחת שווה אִקְס בָּר. כלומר, קו הוא קְסוֹר עם אחת."),
    P("אז קו מעל $X$ קסור $Y$ הוא $X$ קסור $Y$ קסור אחת.", do=show("c-1"),
      say="אז קו מעל, אִקְס קְסוֹר וַואי, הוא אִקְס קְסוֹר וַואי קְסוֹר אחת."),
    P("ובשרשרת קסור מותר לסדר מחדש. אפשר להצמיד את האחת ל-$X$, ולקבל $\\bar X$ קסור $Y$.", do=show("c-2"),
      say="ובשרשרת קְסוֹר מותר לסדר מחדש. אפשר להצמיד את האחת לאִקְס, ולקבל אִקְס בָּר קְסוֹר וַואי."),
    P("נוודא בטבלה. זו העמודה של $X$ קסור $Y$.", do=show("bt-hd-x", *[f"bt-v-x-{i}" for i in range(4)]),
      say="נוודא בטבלה. זו העמודה של אִקְס קְסוֹר וַואי."),
    P("המשלים שלה הופך כל שורה.", do=show("bt-hd-n", *[f"bt-v-n-{i}" for i in range(4)])),
    P("ו-$\\bar X$ קסור $Y$ נותן בדיוק אותה עמודה.", do=show("bt-hd-l", *[f"bt-v-l-{i}" for i in range(4)], "c-k"),
      say="ואִקְס בָּר קְסוֹר וַואי נותן בדיוק אותה עמודה.", hold=0.3),
    P("הכלל: קו על כל ה-XOR שווה קו על אופרנד אחד, איזה שתרצו.", say="הכלל: קו על כל הקְסוֹר שווה קו על אופרנד אחד, איזה שתרצו."),
    P("ומכאן גם: קו על שני האופרנדים הוא שתי אחדות, והן מתבטלות. אין שם קו בכלל.", do=show("c-3"), hold=0.4),
    P("הביטוי הזה, המשלים של XOR, נקרא XNOR. הוא אחת כשהקלטים שווים.", do=show("c-4"),
      say="הביטוי הזה, המשלים של קְסוֹר, נקרא אֶקְס נוֹר. הוא אחת כשהקלטים שווים.", hold=0.4),
], stage=f'<div class="bl-stack">{BT}</div>',
   panel=st.card("c-0", "plain", "$\\bar X=X\\oplus 1$")
         + st.card("c-1", "plain", "$\\overline{X\\oplus Y}=X\\oplus Y\\oplus 1$")
         + st.card("c-2", "plain", "$=\\bar X\\oplus Y=X\\oplus\\bar Y$")
         + st.card("c-k", "rule", "🔑 קו על XOR = קו על אופרנד <b>אחד</b>")
         + st.card("c-3", "trap", "⚠️ שני קווים מתבטלים: $\\bar X\\oplus\\bar Y=X\\oplus Y$")
         + st.card("c-4", "plain", "XNOR: $1$ כשהקלטים <b>שווים</b>"))

ex1 = Scene("ex1", "סופרים קווים", [
    P("מכאן שיטה פשוטה: כל קו הוא קסור אחת, אז פשוט סופרים קווים.",
      say="מכאן שיטה פשוטה: כל קו הוא קְסוֹר אחת, אז פשוט סופרים קווים."),
    P("מספר זוגי של קווים מתבטל. מספר אי זוגי שווה לקו אחד על כל השרשרת.", do=show("k-k")),
    P("דוגמה ראשונה: קו ארוך מעל $\\bar C$ קסור $D$.", do=show("p-0"),
      say="דוגמה ראשונה: קו ארוך, מעל סִי בָּר קְסוֹר דִּי."),
    P("יש כאן שני קווים: הקו הארוך, והקו על $C$. כל אחד הוא קסור אחת.", do=show("p-1"),
      say="יש כאן שני קווים: הקו הארוך, והקו על סִי. כל אחד הוא קְסוֹר אחת."),
    P("שתי אחדות מתבטלות, ונשאר $C$ קסור $D$, בלי קו.", do=show("p-2"),
      say="שתי אחדות מתבטלות, ונשאר סִי קְסוֹר דִּי, בלי קו.", hold=0.4),
    P("דוגמה שנייה: $\\bar A$ קסור $\\bar B$ קסור $\\bar C$ קסור $D$.", do=show("p-3"),
      say="דוגמה שנייה: אֵיי בָּר, קְסוֹר בִּי בָּר, קְסוֹר סִי בָּר, קְסוֹר דִּי."),
    P("שלושה קווים. שניים מתבטלים, ואחד נשאר.", do=show("p-4")),
    P("אז זה שווה לקו אחד מעל כל השרשרת $A$ קסור $B$ קסור $C$ קסור $D$.", do=show("p-5"),
      say="אז זה שווה לקו אחד, מעל כל השרשרת, אֵיי קְסוֹר בִּי קְסוֹר סִי קְסוֹר דִּי.", hold=0.3),
    P("המלכודת: לספור רק את הקווים שנראים זהים, או לשכוח את הקו הארוך. כל קו נספר, גם הארוך.", do=show("k-t"),
      hold=0.4),
], stage='<div class="bl-stack">' + bl.steps("p", [
    "$\\overline{\\bar C\\oplus D}$",
    "$=C\\oplus 1\\oplus D\\oplus 1$",
    "$=C\\oplus D$",
    "$\\bar A\\oplus\\bar B\\oplus\\bar C\\oplus D$",
    "$=A\\oplus B\\oplus C\\oplus D\\oplus 1\\oplus 1\\oplus 1$",
    "$=\\overline{A\\oplus B\\oplus C\\oplus D}$"]) + "</div>",
   panel=st.card("k-k", "rule", "🔑 זוגי: הקווים נעלמים. אי זוגי: קו אחד על הכול")
         + st.card("k-t", "trap", "⚠️ גם הקו הארוך נספר: הוא $\\oplus 1$ כמו כל קו"))

ex2 = Scene("ex2", "פתיחת XOR", [
    P("עכשיו נפתח XOR לסכום של מכפלות.", say="עכשיו נפתח קְסוֹר לסכום של מכפלות."),
    P("$C$ קסור $D$ הוא אחת כשהם שונים: או ש-$C$ אחת ו-$D$ אפס, או להפך.", do=show("o-0"),
      say="סִי קְסוֹר דִּי הוא אחת כשהם שונים: או שסִי אחת ודִּי אפס, או להפך."),
    P("לכן הוא $C\\bar D$ ועוד $\\bar C D$.", do=show("o-1"), say="לכן הוא סִי דִּי בָּר, ועוד סִי בָּר דִּי."),
    P("והמשלים, ה-XNOR, הוא אחת כשהם שווים: שניהם אחת, או שניהם אפס.",
      do=show("xn-hd-n", *[f"xn-v-n-{i}" for i in range(4)]),
      say="והמשלים, האֶקְס נוֹר, הוא אחת כשהם שווים: שניהם אחת, או שניהם אפס."),
    P("שניהם אחת זה $CD$.", do=show("xn-hd-a", *[f"xn-v-a-{i}" for i in range(4)]), say="שניהם אחת זה סִי דִּי."),
    P("שניהם אפס זה $\\bar C\\bar D$.", do=show("xn-hd-b", *[f"xn-v-b-{i}" for i in range(4)]),
      say="שניהם אפס זה סִי בָּר דִּי בָּר."),
    P("הסכום שלהם נותן אחת בשורה הראשונה ובאחרונה, בדיוק כמו ה-XNOR.", do=show("o-2", "xn-m-n-0", "xn-m-n-3"),
      say="הסכום שלהם נותן אחת בשורה הראשונה ובאחרונה, בדיוק כמו האֶקְס נוֹר.", hold=0.4),
    P("שימו לב: בפתיחה הזאת הקווים יושבים על שני המשתנים, וזה בסדר, כי הפעולה כבר אינה XOR.",
      do=show("o-t"), say="שימו לב: בפתיחה הזאת הקווים יושבים על שני המשתנים, וזה בסדר, כי הפעולה כבר אינה קְסוֹר.",
      hold=0.4),
], stage=f'<div class="bl-stack">{XN}</div>',
   panel=st.card("o-0", "plain", "$C\\oplus D=1$ כש-$C\\ne D$")
         + st.card("o-1", "ex", "$C\\oplus D=C\\bar D+\\bar C D$")
         + st.card("o-2", "ex", "$\\overline{C\\oplus D}=CD+\\bar C\\,\\bar D$")
         + st.card("o-t", "trap", "⚠️ $\\bar C\\,\\bar D$ במכפלה אינו $\\bar C\\oplus\\bar D$"))

STEM = '<div class="qstem"><span class="qid">בסגנון מבחן</span>איזו מהמשוואות הבאות <b>אינה</b> נכונה?</div>'
exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: איזו מהמשוואות אינה נכונה? בכל אחת נספור קווים.", do=show("q-opts")),
    P("קו ארוך מעל $\\bar B$ קסור $C$: שני קווים, מתבטלים. שווה $B$ קסור $C$. נכונה.", do=show("x-0"),
      say="קו ארוך, מעל בִּי בָּר קְסוֹר סִי: שני קווים, מתבטלים. שווה בִּי קְסוֹר סִי. נכונה."),
    P("קו מעל $B$ קסור $C$, שווה $BC$ ועוד $\\bar B\\bar C$: זו הפתיחה של XNOR. נכונה.", do=show("x-1"),
      say="קו מעל, בִּי קְסוֹר סִי, שווה בִּי סִי, ועוד בִּי בָּר סִי בָּר: זו הפתיחה של אֶקְס נוֹר. נכונה."),
    P("$B$ קסור קו מעל $C$ קסור $D$: קו אחד משמאל. מימין שלושה קווים, אי זוגי, כלומר קו אחד. נכונה.", do=show("x-2"),
      say="בִּי, קְסוֹר קו מעל סִי קְסוֹר דִּי: קו אחד משמאל. מימין שלושה קווים, אי זוגי, כלומר קו אחד. נכונה."),
    P("ונשארה קו ארוך מעל $B$ קסור $C$ קסור $D$: משמאל קו אחד. מימין, קווים על $B$ ועל $C$: שניים.", do=show("x-3"),
      say="ונשארה קו ארוך, מעל בִּי קְסוֹר סִי קְסוֹר דִּי: משמאל קו אחד. מימין, קווים על בִּי ועל סִי: שניים."),
    P("שניים מתבטלים, ולכן צד ימין הוא $B$ קסור $C$ קסור $D$ בלי קו. הצדדים הפוכים.", do=show("x-4"),
      say="שניים מתבטלים, ולכן צד ימין הוא בִּי קְסוֹר סִי קְסוֹר דִּי, בלי קו. הצדדים הפוכים."),
    P("בהצבה של שלושה אפסים: משמאל אחת, ומימין אחת קסור אחת קסור אפס, כלומר אפס.", do=show("x-5", "q-ok-b"),
      say="בהצבה של שלושה אפסים: משמאל אחת, ומימין אחת קְסוֹר אחת קְסוֹר אפס, כלומר אפס.", hold=0.4),
    P("המלכודת כאן: לפזר את הקו הארוך על כמה אופרנדים. קו ארוך שווה לקו על אופרנד אחד בלבד.", hold=0.6),
], stage='<div class="bl-stack">' + bl.steps("x", [
    "$\\overline{\\bar B\\oplus C}$: $2\\;\\checkmark$",
    "$\\overline{B\\oplus C}=BC+\\bar B\\bar C\\;\\checkmark$",
    "$B\\oplus\\overline{C\\oplus D}$: $1$, $\\;\\bar B\\oplus\\bar C\\oplus\\bar D$: $3\\;\\checkmark$",
    "$\\overline{B\\oplus C\\oplus D}$: $1$, $\\;\\bar B\\oplus\\bar C\\oplus D$: $2$",
    "$\\bar B\\oplus\\bar C\\oplus D=B\\oplus C\\oplus D$",
    "$(0,0,0):\\;\\;1\\ne 1\\oplus 1\\oplus 0=0$"], cls="sm") + "</div>",
   panel=STEM + st.options("q", OPTS))

recap = Scene("recap", "סיכום", [
    P("לסיכום: כל קו הוא קסור אחת.", do=show("r-1"), say="לסיכום: כל קו הוא קְסוֹר אחת."),
    P("קו על כל ה-XOR שווה קו על אופרנד אחד. ושני קווים מתבטלים.", do=show("r-2"),
      say="קו על כל הקְסוֹר שווה קו על אופרנד אחד. ושני קווים מתבטלים."),
    P("בשרשרת סופרים קווים: זוגי נעלם, אי זוגי הוא קו אחד על הכול.", do=show("r-3")),
    P("וה-XNOR נפתח לשניהם אחת, ועוד שניהם אפס. נתראה בשלב הבא.", do=show("r-4"),
      say="והאֶקְס נוֹר נפתח לשניהם אחת, ועוד שניהם אפס. נתראה בשלב הבא.", hold=0.6),
], stage='<div class="bl-stack"><div class="bl-big">$\\overline{X\\oplus Y}=\\bar X\\oplus Y$</div>'
         '<div class="bl-big">$\\bar X\\oplus\\bar Y=X\\oplus Y$</div></div>',
   panel=st.card("r-1", "rule", "🔑 $\\bar X=X\\oplus 1$")
         + st.card("r-2", "plain", "קו על XOR = קו על אופרנד אחד")
         + st.card("r-3", "rule", "🔑 סופרים קווים: זוגי נעלם, אי זוגי = קו אחד")
         + st.card("r-4", "plain", "$\\overline{X\\oplus Y}=XY+\\bar X\\,\\bar Y$"))

VIDEO = Video("B04", "boolean", "משלים של XOR (XNOR)", [title, idea, ex1, ex2, exam, recap], bank={})

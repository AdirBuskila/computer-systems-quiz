# -*- coding: utf-8 -*-
"""B03 · דה מורגן, בליעה ופישוט — video script (build: tools/video/vid.py B03).

Source: courses/boolean/C03.js (goal: De Morgan and the absorption laws to simplify AND/OR/NOT expressions).
Exam part: an original "בסגנון מבחן" "which is NOT correct" question (bank={}), four fresh equations; the false one
is a De Morgan slip, refuted by one assignment.
Avoided on purpose (the C03 quiz): not(A+B), A+AB, A+ĀB, A(Ā+B), not(ĀB) and the four equations of C03-Q5. The laws
are shown with X and Y (as in the lesson); the worked examples are not(A+B̄C) = Ā(B+C̄), ĀC+ĀCD = ĀC and B+B̄C̄ = B+C̄.
Every equation is checked by a full truth table (w_boolean -> bexpr).
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_boolean as bl

# ---------------------------------------------------------------- values (verified)
for law in (r"\overline{X+Y}=\bar X\bar Y", r"\overline{XY}=\bar X+\bar Y", r"X+XY=X", r"X(X+Y)=X", r"X+\bar X Y=X+Y"):
    assert bl.eq_tex(law.replace("X", "A").replace("Y", "B")), law
assert not bl.eq_tex(r"\overline{A+B}=\bar A+\bar B") and bl.diff_rows(r"\overline{A+B}", r"\bar A+\bar B", "AB") == [(0, 1), (1, 0)]

E1 = r"\overline{A+\bar B C}"
assert bl.equal(E1, r"\bar A\cdot\overline{\bar B C}") and bl.equal(r"\overline{\bar B C}", r"B+\bar C")
assert bl.equal(E1, r"\bar A(B+\bar C)")
assert bl.val(E1, A=0, B=0, C=1) == 0 == bl.val(r"\bar A(B+\bar C)", A=0, B=0, C=1)       # a spot check on screen
assert bl.val(E1, A=0, B=1, C=1) == 1 == bl.val(r"\bar A(B+\bar C)", A=0, B=1, C=1)
assert not bl.equal(E1, r"\bar A+B+\bar C")                                                   # the slip: forgetting the switch

assert bl.eq_tex(r"\bar A C+\bar A C D=\bar A C")
assert bl.eq_tex(r"B+\bar B\bar C=B+\bar C") and not bl.eq_tex(r"B+\bar B\bar C=B")
assert bl.diff_rows(r"B+\bar B\bar C", "B", "BC") == [(0, 0)]

# exam-style: which equation is NOT correct?
QO = [("a", r"\overline{A\bar B}=\bar A+B"), ("b", r"C+\bar C\bar A=C+\bar A"),
      ("c", r"B(B+D)=B"), ("d", r"\overline{\bar A+\bar C}=\bar A\bar C")]
assert [k for k, e in QO if not bl.eq_tex(e)] == ["d"]
assert bl.diff_rows(r"\overline{\bar A+\bar C}", r"\bar A\bar C", "AC") == [(0, 0), (1, 1)]
assert bl.val(r"\overline{\bar A+\bar C}", A=1, C=1) == 1 and bl.val(r"\bar A\bar C", A=1, C=1) == 0
assert bl.eq_tex(r"\overline{\bar A+\bar C}=AC")
OPTS = [(k, f"${e}$") for k, e in QO]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד ארבעה חוקים שמפשטים כמעט כל ביטוי בוליאני."),
    P("דה מורגן, שני חוקי בליעה, וחוק המשלים. נראה למה כל אחד נכון, ואיך משתמשים בו."),
    P("ובסוף נמצא משוואה שגויה בין ארבע, כמו במבחן.", hold=0.4),
], stage='<div class="kicker">B03 · אלגברה בוליאנית</div><h1>דה מורגן, בליעה ופישוט</h1>'
         '<p>להשתמש בדה מורגן ובחוקי הבליעה כדי לפשט ביטוי עם AND, OR ו-NOT.</p>', layout="title")

DMT = bl.tt("dm", "XY", [("l", "$\\overline{X+Y}$", bl.col(r"\overline{X+Y}", "XY"), True),
                         ("r", "$\\bar X\\bar Y$", bl.col(r"\bar X\bar Y", "XY"), True),
                         ("w", "$\\bar X+\\bar Y$", bl.col(r"\bar X+\bar Y", "XY"), True)], wo=[170, 150, 170])
idea = Scene("idea", "דה מורגן", [
    P("נתחיל בדה מורגן. מה זה קו ארוך מעל סכום, $X$ ועוד $Y$?", say="נתחיל בדה מורגן. מה זה קו ארוך מעל סכום, אִקְס ועוד וַואי?",
      do=show("dm-hd-l", *[f"dm-v-l-{i}" for i in range(4)])),
    P("הסכום הוא אחת כשלפחות אחד מהם אחת. אז המשלים הוא אחת רק כששניהם אפס."),
    P("וזה בדיוק המכפלה של המשלימים: $\\bar X$ כפול $\\bar Y$.", say="וזה בדיוק המכפלה של המשלימים: אִקְס בָּר כפול וַואי בָּר.",
      do=show("dm-hd-r", *[f"dm-v-r-{i}" for i in range(4)], "c-1")),
    P("הכלל: מורידים את הקו הארוך, שמים קו על כל משתנה, ומחליפים OR ב-AND.", do=show("c-k"),
      say="הכלל: מורידים את הקו הארוך, שמים קו על כל משתנה, ומחליפים אוֹר באֶנְד."),
    P("ובאותו אופן, קו מעל מכפלה הופך לסכום של המשלימים.", do=show("c-2"), hold=0.3),
    P("הטעות הנפוצה: לפזר את הקו ולשכוח להחליף את הפעולה.", do=show("dm-hd-w", *[f"dm-v-w-{i}" for i in range(4)])),
    P("העמודה הזאת שונה בשתי שורות, ולכן זה לא אותו ביטוי.", do=show("dm-m-w-1", "dm-m-w-2", "c-t"), hold=0.4),
], stage=f'<div class="bl-stack">{DMT}</div>',
   panel=st.card("c-1", "plain", "$\\overline{X+Y}=\\bar X\\,\\bar Y$")
         + st.card("c-2", "plain", "$\\overline{XY}=\\bar X+\\bar Y$")
         + st.card("c-k", "rule", "🔑 מורידים את הקו, קו על כל משתנה, ו-AND↔OR")
         + st.card("c-t", "trap", "⚠️ $\\overline{X+Y}\\ne\\bar X+\\bar Y$"))
assert bl.diff_rows(r"\overline{X+Y}", r"\bar X+\bar Y", "XY") == [(0, 1), (1, 0)]

ex1 = Scene("ex1", "דה מורגן בפעולה", [
    P("נפשט את הביטוי: קו ארוך מעל $A$ ועוד $\\bar B C$.", do=show("d-0"),
      say="נפשט את הביטוי: קו ארוך מעל, אֵיי ועוד בִּי בָּר סִי."),
    P("מתחת לקו יש סכום של שני מחוברים: $A$, והמכפלה $\\bar B C$.", say="מתחת לקו יש סכום של שני מחוברים: אֵיי, והמכפלה בִּי בָּר סִי."),
    P("דה מורגן על הסכום: הוא הופך למכפלה של שני משלימים.", do=show("d-1")),
    P("$\\bar A$ כפול קו מעל $\\bar B C$.", say="אֵיי בָּר, כפול קו מעל בִּי בָּר סִי."),
    P("נשאר קו מעל מכפלה, ושוב דה מורגן: הוא הופך לסכום של המשלימים.", do=show("d-2")),
    P("המשלים של $\\bar B$ הוא $B$, כי שני קווים מתבטלים. והמשלים של $C$ הוא $\\bar C$.", do=show("d-3"),
      say="המשלים של בִּי בָּר הוא בִּי, כי שני קווים מתבטלים. והמשלים של סִי הוא סִי בָּר."),
    P("התוצאה: $\\bar A$ כפול הסוגריים $B$ ועוד $\\bar C$.", do=show("d-4", "d-k"),
      say="התוצאה: אֵיי בָּר, כפול, בסוגריים בִּי ועוד סִי בָּר.", hold=0.3),
    P("נבדוק בהצבה אחת: $A$ אפס, $B$ אפס, $C$ אחת.", do=show("d-5"), say="נבדוק בהצבה אחת: אֵיי אפס, בִּי אפס, סִי אחת."),
    P("במקור, $\\bar B C$ הוא אחת, הסכום אחת, והמשלים אפס. ובתוצאה: אחת כפול אפס ועוד אפס, גם אפס.", do=show("d-6"),
      say="במקור, בִּי בָּר סִי הוא אחת, הסכום אחת, והמשלים אפס. ובתוצאה: אחת כפול, אפס ועוד אפס, גם אפס.", hold=0.3),
    P("הצבה אחת לא מוכיחה שוויון, אבל היא בדיקה מהירה שלא החלפנו פעולה בטעות. את השוויון מוכיחים שני צעדי דה מורגן.",
      do=show("d-t"), hold=0.4),
], stage='<div class="bl-stack">' + bl.steps("d", [
    "$\\overline{A+\\bar B C}$",
    "$=\\bar A\\cdot\\overline{\\bar B C}$",
    "$=\\bar A\\cdot(\\overline{\\bar B}+\\bar C)$",
    "$=\\bar A\\cdot(B+\\bar C)$",
    "",
    "$(A,B,C)=(0,0,1)$",
    "$\\overline{0+1\\cdot 1}=0\\qquad 1\\cdot(0+0)=0$"]) + "</div>",
   panel=st.card("d-k", "rule", "🔑 דה מורגן פעמיים: קודם על הסכום, אחר כך על המכפלה")
         + st.card("d-t", "trap", "⚠️ הצבה אחת שבה הצדדים שווים אינה הוכחה; היא רק בדיקה"))
ex1.stage = ex1.stage.replace('<div id="d-4" class="bl-step h"></div>', '<div id="d-4" class="bl-step h" style="height:6px"></div>')

ex2 = Scene("ex2", "בליעה", [
    P("עכשיו בליעה. $X$ ועוד $X$ כפול $Y$ שווה $X$.", do=show("a-0"), say="עכשיו בליעה. אִקְס, ועוד אִקְס כפול וַואי, שווה אִקְס."),
    P("למה? אם $X$ אחת, שני הצדדים אחת. ואם $X$ אפס, גם המכפלה אפס, ושני הצדדים אפס.", do=show("a-1"),
      say="למה? אם אִקְס אחת, שני הצדדים אחת. ואם אִקְס אפס, גם המכפלה אפס, ושני הצדדים אפס."),
    P("ו-$X$ יכול להיות ביטוי שלם. למשל $\\bar A C$ ועוד $\\bar A C D$.", do=show("a-2"),
      say="ואִקְס יכול להיות ביטוי שלם. למשל אֵיי בָּר סִי, ועוד אֵיי בָּר סִי דִּי."),
    P("המחובר השני הוא $\\bar A C$ כפול $D$, ולכן הוא נבלע. נשאר $\\bar A C$.", do=show("a-3"),
      say="המחובר השני הוא אֵיי בָּר סִי כפול דִּי, ולכן הוא נבלע. נשאר אֵיי בָּר סִי.", hold=0.4),
    P("החוק השני דומה, אבל עם משלים: $X$ ועוד $\\bar X Y$ שווה $X$ ועוד $Y$.", do=show("a-4"),
      say="החוק השני דומה, אבל עם משלים: אִקְס, ועוד אִקְס בָּר וַואי, שווה אִקְס ועוד וַואי."),
    P("אם $X$ אחת, שני הצדדים אחת. ואם $X$ אפס, $\\bar X$ אחת, ושני הצדדים שווים $Y$.", do=show("a-5"),
      say="אם אִקְס אחת, שני הצדדים אחת. ואם אִקְס אפס, אִקְס בָּר אחת, ושני הצדדים שווים וַואי."),
    P("דוגמה: $B$ ועוד $\\bar B\\bar C$. כאן $X$ הוא $B$, ו-$Y$ הוא $\\bar C$.", do=show("a-6"),
      say="דוגמה: בִּי, ועוד בִּי בָּר סִי בָּר. כאן אִקְס הוא בִּי, ווַואי הוא סִי בָּר."),
    P("לכן הביטוי שווה $B$ ועוד $\\bar C$.", do=show("a-7"), say="לכן הביטוי שווה בִּי ועוד סִי בָּר."),
    P("והמלכודת: לחשוב שזו בליעה רגילה ולכתוב רק $B$. בהצבה שבה $B$ ו-$C$ שניהם אפס, המקור אחת, ו-$B$ אפס.",
      do=show("a-t"), say="והמלכודת: לחשוב שזו בליעה רגילה ולכתוב רק בִּי. בהצבה שבה בִּי וסִי שניהם אפס, המקור אחת, ובִּי אפס.",
      hold=0.4),
], stage='<div class="bl-stack">' + bl.steps("a", [
    "$X+XY=X$",
    "$X=1:\\;1=1\\qquad X=0:\\;0=0$",
    "$\\bar A C+\\bar A C D$",
    "$=\\bar A C$",
    "$X+\\bar X Y=X+Y$",
    "$X=1:\\;1=1\\qquad X=0:\\;Y=Y$",
    "$B+\\bar B\\,\\bar C$",
    "$=B+\\bar C$"], cls="sm") + "</div>",
   panel=st.card("a-t", "trap", "⚠️ $B+\\bar B\\,\\bar C\\ne B$: ב-$B=C=0$ המקור $1$"))

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>איזו מהמשוואות הבאות <b>אינה</b> נכונה?</div>')
exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: איזו מארבע המשוואות אינה נכונה?", do=show("q-opts")),
    P("עוברים אחת אחת. קו מעל $A\\bar B$: דה מורגן נותן $\\bar A$ ועוד $B$. נכונה.", do=show("x-0"),
      say="עוברים אחת אחת. קו מעל אֵיי בִּי בָּר: דה מורגן נותן אֵיי בָּר ועוד בִּי. נכונה."),
    P("$C$ ועוד $\\bar C\\bar A$: זה החוק $X$ ועוד $\\bar X Y$, עם $X$ שווה $C$. נכונה.", do=show("x-1"),
      say="סִי, ועוד סִי בָּר אֵיי בָּר: זה החוק אִקְס, ועוד אִקְס בָּר וַואי, עם אִקְס שווה סִי. נכונה."),
    P("$B$ כפול הסוגריים $B$ ועוד $D$: בליעה, שווה $B$. נכונה.", do=show("x-2"),
      say="בִּי, כפול, בסוגריים בִּי ועוד דִּי: בליעה, שווה בִּי. נכונה."),
    P("ונשארה קו מעל $\\bar A$ ועוד $\\bar C$. דה מורגן: מכפלה של המשלימים, ושני קווים מתבטלים. יוצא $AC$.",
      do=show("x-3"), say="ונשארה קו מעל, אֵיי בָּר ועוד סִי בָּר. דה מורגן: מכפלה של המשלימים, ושני קווים מתבטלים. יוצא אֵיי סִי."),
    P("אבל בצד ימין כתוב $\\bar A\\bar C$. נוודא בהצבה: $A$ ו-$C$ שניהם אחת.", do=show("x-4"),
      say="אבל בצד ימין כתוב אֵיי בָּר סִי בָּר. נוודא בהצבה: אֵיי וסִי שניהם אחת."),
    P("משמאל, אפס ועוד אפס זה אפס, והקו נותן אחת. מימין, אפס כפול אפס, אפס. הצדדים שונים.", do=show("x-5", "q-ok-d"),
      hold=0.4),
    P("זו בדיוק הטעות שראינו: הקווים נשברו, אבל שכחו שגם הפעולה מתהפכת, וגם הקווים הפנימיים.", hold=0.6),
], stage='<div class="bl-stack">' + bl.steps("x", [
    "$\\overline{A\\bar B}=\\bar A+B\\;\\checkmark$",
    "$C+\\bar C\\bar A=C+\\bar A\\;\\checkmark$",
    "$B(B+D)=B\\;\\checkmark$",
    "$\\overline{\\bar A+\\bar C}=A\\,C$",
    "$(A,C)=(1,1)$",
    "$\\overline{0+0}=1\\;\\ne\\;0\\cdot 0=0$"], cls="sm") + "</div>",
   panel=STEM + st.options("q", OPTS))

recap = Scene("recap", "סיכום", [
    P("לסיכום, דה מורגן: מורידים קו ארוך, שמים קו על כל משתנה, ומחליפים AND ו-OR.", do=show("r-1"),
      say="לסיכום, דה מורגן: מורידים קו ארוך, שמים קו על כל משתנה, ומחליפים אֶנְד ואוֹר."),
    P("בליעה: $X$ ועוד $XY$ שווה $X$.", do=show("r-2"), say="בליעה: אִקְס, ועוד אִקְס וַואי, שווה אִקְס."),
    P("ועם משלים: $X$ ועוד $\\bar X Y$ שווה $X$ ועוד $Y$.", do=show("r-3"),
      say="ועם משלים: אִקְס, ועוד אִקְס בָּר וַואי, שווה אִקְס ועוד וַואי."),
    P("וכדי לפסול משוואה, מספיקה הצבה אחת שבה הצדדים שונים. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="bl-stack"><div class="bl-big">$\\overline{X+Y}=\\bar X\\,\\bar Y$</div>'
         '<div class="bl-big">$\\overline{XY}=\\bar X+\\bar Y$</div></div>',
   panel=st.card("r-1", "rule", "🔑 דה מורגן: קו על כל משתנה, ו-AND↔OR")
         + st.card("r-2", "plain", "$X+XY=X$")
         + st.card("r-3", "plain", "$X+\\bar X Y=X+Y$")
         + st.card("r-4", "rule", "🔑 משוואה שגויה: מספיקה הצבה אחת שבה הצדדים שונים"))

VIDEO = Video("B03", "boolean", "דה מורגן, בליעה ופישוט", [title, idea, ex1, ex2, exam, recap], bank={})

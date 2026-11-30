# -*- coding: utf-8 -*-
"""B07 · משוואות ארוכות כמו במבחן — video script (build: tools/video/vid.py B07).

Source: courses/boolean/C07.js (goal: long XOR chains and X+X̄Y chains, and catch the wrong equation of four).
Exam anchor: 23A-B-Q1 (which is NOT correct; key a), no guided quiz uses it and it has no twin in the bank. Option c
(the long De Morgan one) is confirmed by bars-on-XOR + De Morgan, then a is refuted at A=B=0, C=D=1, where the left
side is C+D and the right side C⊕D (OR is not XOR).
Avoided on purpose (the C07 quiz): (A⊕C)⊕(B̄⊕D)⊕not(C⊕D), A+Ā(B+B̄(C+C̄D)), the five-variable chain with three bars,
the four equations of C07-Q4 and of C07-Q6, (Ā⊕B)(A⊕B̄). Worked examples: (B⊕D̄)⊕(A⊕B)⊕not(A⊕C) = C⊕D,
C̄+C(D̄+D(A+ĀB)) = A+B+C̄+D̄, and (B⊕C)+not(B⊕C)·A = (B⊕C)+A. Every equation is a full truth table (w_boolean -> bexpr).
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_boolean as bl

# ---------------------------------------------------------------- values (verified)
CH = r"(B\oplus\bar D)\oplus(A\oplus B)\oplus\overline{(A\oplus C)}"
assert bl.eq_tex(CH + r"=B\oplus D\oplus 1\oplus A\oplus B\oplus A\oplus C\oplus 1=C\oplus D")
assert not bl.eq_tex(CH + r"=\overline{C\oplus D}")
CT = ["$B$", "$D$", "$1$", "$A$", "$B$", "$A$", "$C$", "$1$"]

AB = r"\bar C+C(\bar D+D(A+\bar A B))"
assert bl.eq_tex(r"A+\bar A B=A+B") and bl.eq_tex(r"\bar D+D(A+B)=\bar D+A+B") and bl.eq_tex(r"\bar C+C(\bar D+A+B)=\bar C+\bar D+A+B")
assert bl.eq_tex(AB + r"=A+B+\bar C+\bar D") and not bl.eq_tex(AB + r"=\bar C\bar D A B")
assert bl.eq_tex(r"(B\oplus C)+\overline{(B\oplus C)}\cdot A=(B\oplus C)+A")

# exam 23A-B-Q1
Q = BANK["23A-B-Q1"]
assert Q["correctId"] == "a" and "לא נכונה" in Q["question"]
QE = {o["id"]: o["value"].replace("$", "").replace("\n", "") for o in Q["options"]}
assert [k for k, e in QE.items() if not bl.eq_tex(e)] == ["a"]
AL, AR = QE["a"].split("=")
assert (0, 0, 1, 1) in bl.diff_rows(AL, AR, "ABCD") and len(bl.diff_rows(AL, AR, "ABCD")) == 6
assert bl.val(AL, A=0, B=0, C=1, D=1) == 1 and bl.val(AR, A=0, B=0, C=1, D=1) == 0
assert bl.equal(AL.replace("A", "0").replace("B", "0"), "C+D", "CD")
CL = QE["c"].split("=")[0]
assert bl.eq_tex(CL + r"=\overline{(\bar A\oplus B)}\cdot\overline{(C\oplus\bar D)}=(A\oplus B)\cdot(C\oplus D)")
assert bl.eq_tex(QE["c"])
OPTS = []
for o in Q["options"]:
    v = o["value"] if o.get("type") == "text" else f'${o["value"]}$'
    OPTS.append((o["id"], v.replace("=$\n$=", "=").replace("\n", " ")))

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נפתור משוואות ארוכות, כמו אלה שמופיעות במבחן."),
    P("נראה שהן נפתרות בשני צעדים קבועים: שרשראות XOR, ושרשראות של $X$ ועוד $\\bar X Y$.",
      say="נראה שהן נפתרות בשני צעדים קבועים: שרשראות קְסוֹר, ושרשראות של אִקְס, ועוד אִקְס בָּר וַואי."),
    P("ובסוף נפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">B07 · אלגברה בוליאנית</div><h1>משוואות ארוכות כמו במבחן</h1>'
         '<p>לפשט שרשראות XOR ארוכות ושרשראות של $X+\\bar X Y$, ולתפוס את המשוואה השגויה בין ארבע.</p>', layout="title")

ex1 = Scene("ex1", "שרשרת XOR", [
    P("נתחיל בשרשרת: בסוגריים $B$ קסור $\\bar D$, קסור בסוגריים $A$ קסור $B$, קסור קו מעל $A$ קסור $C$.", do=show("c-0"),
      say="נתחיל בשרשרת: בסוגריים בִּי קְסוֹר דִּי בָּר, קְסוֹר, בסוגריים אֵיי קְסוֹר בִּי, קְסוֹר, קו מעל אֵיי קְסוֹר סִי."),
    P("צעד ראשון: כל קו הופך לקסור אחת, והסוגריים נעלמים, כי בשרשרת קסור מותר לקבץ מחדש.", do=show("ct", "c-1"),
      say="צעד ראשון: כל קו הופך לקְסוֹר אחת, והסוגריים נעלמים, כי בשרשרת קְסוֹר מותר לקבץ מחדש."),
    P("הקו על $D$ נותן אחת אחת, והקו הארוך נותן עוד אחת. בסך הכול שמונה איברים.",
      do=show("ct-p-2", "ct-p-7"), say="הקו על דִּי נותן אחת אחת, והקו הארוך נותן עוד אחת. בסך הכול שמונה איברים."),
    P("צעד שני: מבטלים זוגות. $B$ מופיע פעמיים.", do=hide("ct-p-2", "ct-p-7") + show("ct-p-0", "ct-p-4", "ct-k-0", "ct-k-4"),
      say="צעד שני: מבטלים זוגות. בִּי מופיע פעמיים."),
    P("$A$ מופיע פעמיים.", do=hide("ct-p-0", "ct-p-4") + show("ct-p-3", "ct-p-5", "ct-k-3", "ct-k-5"), say="אֵיי מופיע פעמיים."),
    P("ושתי האחדות מתבטלות גם הן.", do=hide("ct-p-3", "ct-p-5") + show("ct-p-2", "ct-p-7", "ct-k-2", "ct-k-7")),
    P("נשארו $D$ ו-$C$: התוצאה $C$ קסור $D$, בלי קו.", do=hide("ct-p-2", "ct-p-7") + show("c-2"),
      say="נשארו דִּי וסִי: התוצאה סִי קְסוֹר דִּי, בלי קו.", hold=0.3),
    P("המלכודת: לשכוח את האחת של הקו הארוך. אז נשארת אחת לבד, ומקבלים בטעות את המשלים.", do=show("c-t"), hold=0.4),
], stage='<div class="bl-stack">'
         f'<div id="c-0" class="bl-mid h">${CH}$</div>'
         + bl.terms("ct", CT, cls="sm").replace("bl-terms sm", "bl-terms sm h", 1)
         + '<div id="c-2" class="bl-big h">$=C\\oplus D$</div></div>',
   panel=st.card("c-1", "rule", "🔑 (1) כל קו $=\\oplus 1$, ומורידים סוגריים")
         + st.card("c-k", "rule", "🔑 (2) מבטלים זוגות: משתנים ו-$1$-ים")
         + st.card("c-t", "trap", "⚠️ גם הקו הארוך הוא $\\oplus 1$"))
ex1.phrases[3].do += show("c-k")

ex2 = Scene("ex2", "שרשרת של X ועוד X̄Y", [
    P("עכשיו הכלל השני: $X$ ועוד $\\bar X Y$ שווה $X$ ועוד $Y$.", do=show("r-0"),
      say="עכשיו הכלל השני: אִקְס, ועוד אִקְס בָּר וַואי, שווה אִקְס ועוד וַואי."),
    P("במבחן הוא מופיע מקונן: $\\bar C$ ועוד $C$ כפול סוגריים, ובתוכם שוב אותו מבנה.", do=show("a-0"),
      say="במבחן הוא מופיע מקונן: סִי בָּר, ועוד סִי כפול סוגריים, ובתוכם שוב אותו מבנה."),
    P("מתחילים מבפנים. $A$ ועוד $\\bar A B$ שווה $A$ ועוד $B$.", do=show("a-1"),
      say="מתחילים מבפנים. אֵיי, ועוד אֵיי בָּר בִּי, שווה אֵיי ועוד בִּי."),
    P("שכבה אחת החוצה: $\\bar D$ ועוד $D$ כפול משהו. כאן $X$ הוא $\\bar D$, והמשלים שלו הוא $D$.", do=show("a-2"),
      say="שכבה אחת החוצה: דִּי בָּר, ועוד דִּי כפול משהו. כאן אִקְס הוא דִּי בָּר, והמשלים שלו הוא דִּי."),
    P("לכן ה-$D$ נעלם, ומקבלים $\\bar D$ ועוד $A$ ועוד $B$.", do=show("a-3"),
      say="לכן הדִּי נעלם, ומקבלים דִּי בָּר ועוד אֵיי ועוד בִּי."),
    P("ובשכבה החיצונית, באותו אופן, ה-$C$ נעלם. התוצאה: $A$ ועוד $B$ ועוד $\\bar C$ ועוד $\\bar D$.", do=show("a-4"),
      say="ובשכבה החיצונית, באותו אופן, הסִי נעלם. התוצאה: אֵיי ועוד בִּי ועוד סִי בָּר ועוד דִּי בָּר.", hold=0.3),
    P("ו-$X$ יכול להיות ביטוי שלם. למשל, $B$ קסור $C$, ועוד המשלים שלו כפול $A$.", do=show("a-5"),
      say="ואִקְס יכול להיות ביטוי שלם. למשל, בִּי קְסוֹר סִי, ועוד המשלים שלו כפול אֵיי."),
    P("המשלים נעלם, ונשאר $B$ קסור $C$, ועוד $A$.", do=show("a-6", "r-1"), say="המשלים נעלם, ונשאר בִּי קְסוֹר סִי, ועוד אֵיי.",
      hold=0.3),
    P("שימו לב: המשלים חייב להיות בדיוק המשלים של $X$. לפעמים הוא מוסתר, למשל כקו על אופרנד אחד של XOR.",
      do=show("r-t"), say="שימו לב: המשלים חייב להיות בדיוק המשלים של אִקְס. לפעמים הוא מוסתר, למשל כקו על אופרנד אחד של קְסוֹר.",
      hold=0.4),
], stage='<div class="bl-stack">' + bl.steps("a", [
    f"${AB}$",
    "$A+\\bar A B=A+B$",
    "$\\bar D+D(A+B)=\\bar D+A+B$",
    "$\\bar C+C(\\bar D+A+B)$",
    "$=A+B+\\bar C+\\bar D$",
    "$(B\\oplus C)+\\overline{(B\\oplus C)}\\cdot A$",
    "$=(B\\oplus C)+A$"], cls="sm") + "</div>",
   panel=st.card("r-0", "rule", "🔑 $X+\\bar X Y=X+Y$, מבפנים החוצה")
         + st.card("r-1", "plain", "גם ביטוי שלם יכול להיות $X$")
         + st.card("r-t", "trap", "⚠️ $\\bar A\\oplus B$ הוא המשלים של $A\\oplus B$: לזהות אותו"))

STEM = f'<div class="qstem"><span class="qid">{Q["id"]}</span>מי מהמשוואות הבאות <b>לא</b> נכונה?</div>'
exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: ארבע משוואות ארוכות, ואחת לא נכונה.", do=show("q-opts")),
    P("נתחיל בזו שבה קו ארוך מעל סכום. דה מורגן: הסכום הופך למכפלה של המשלימים.", do=show("x-0")),
    P("המשלים של $\\bar A$ קסור $B$ הוא $A$ קסור $B$, כי שני קווים מתבטלים. ובאותו אופן מקבלים $C$ קסור $D$.",
      do=show("x-1"), say="המשלים של אֵיי בָּר קְסוֹר בִּי הוא אֵיי קְסוֹר בִּי, כי שני קווים מתבטלים. ובאותו אופן מקבלים סִי קְסוֹר דִּי."),
    P("מכפלה של שני XOR: כל אחד נפתח לשני מינטרמים, וארבעת הצירופים הם בדיוק צד ימין. נכונה.", do=show("x-2", "q-n-c"),
      say="מכפלה של שני קְסוֹר: כל אחד נפתח לשני מינטרמים, וארבעת הצירופים הם בדיוק צד ימין. נכונה.", hold=0.3),
    P("עכשיו המשוואה שמערבבת OR ו-XOR: בסוגריים $A$ קסור $B$, קסור בסוגריים $C$ ועוד $D$.", do=show("x-3"),
      say="עכשיו המשוואה שמערבבת אוֹר וקְסוֹר: בסוגריים אֵיי קְסוֹר בִּי, קְסוֹר, בסוגריים סִי ועוד דִּי."),
    P("מציבים $A$ ו-$B$ אפס. משמאל נשאר אפס קסור $C$ ועוד $D$, כלומר $C$ ועוד $D$.", do=show("x-4"),
      say="מציבים אֵיי ובִּי אפס. משמאל נשאר, אפס קְסוֹר סִי ועוד דִּי, כלומר סִי ועוד דִּי."),
    P("ומימין, אפס ועוד אפס זה אפס, ונשאר $C$ קסור $D$.", do=show("x-5"),
      say="ומימין, אפס ועוד אפס זה אפס, ונשאר סִי קְסוֹר דִּי."),
    P("ו-OR שונה מ-XOR כששניהם אחת. ב-$C$ ו-$D$ אחת: משמאל אחת, מימין אפס.", do=show("x-6", "q-ok-a"),
      say="ואוֹר שונה מקְסוֹר כששניהם אחת. כשסִי ודִּי אחת: משמאל אחת, מימין אפס.", hold=0.3),
    P("דוגמה נגדית, ולכן זו המשוואה שלא נכונה. החלפה בין OR ל-XOR היא המלכודת הקבועה של השאלות האלה.",
      say="דוגמה נגדית, ולכן זו המשוואה שלא נכונה. החלפה בין אוֹר לקְסוֹר היא המלכודת הקבועה של השאלות האלה.", hold=0.6),
], stage=STEM + '<div class="bl-q">' + st.options("q", OPTS, notes={"c": "✓"}) + '</div>',
   panel='<div class="bl-stack">' + bl.steps("x", [
       "$\\overline{X+Y}=\\bar X\\,\\bar Y$",
       "$=(A\\oplus B)\\cdot(C\\oplus D)$",
       "$=(\\bar A B+A\\bar B)(\\bar C D+C\\bar D)\\;\\checkmark$",
       "$(A\\oplus B)\\oplus(C+D)$",
       "$A=B=0:\\;\\;L=C+D$",
       "$R=0\\oplus(C\\oplus D)=C\\oplus D$",
       "$C=D=1:\\;\\;1\\ne 0$"], cls="sm") + "</div>")

recap = Scene("recap", "סיכום", [
    P("לסיכום: שרשרת XOR פותרים בשני צעדים. כל קו הופך לקסור אחת, ומבטלים זוגות.", do=show("r2-1"),
      say="לסיכום: שרשרת קְסוֹר פותרים בשני צעדים. כל קו הופך לקְסוֹר אחת, ומבטלים זוגות."),
    P("שרשרת של $X$ ועוד $\\bar X Y$ פותרים מבפנים החוצה, וכל משלים נעלם.", do=show("r2-2"),
      say="שרשרת של אִקְס, ועוד אִקְס בָּר וַואי, פותרים מבפנים החוצה, וכל משלים נעלם."),
    P("ובמשוואה חשודה, מציבים כך שחלק מהמשתנים נעלם, ובודקים מה נשאר משני הצדדים.", do=show("r2-3")),
    P("ומחפשים את המקום שבו OR הוחלף ב-XOR. נתראה בשלב הבא.", do=show("r2-4"),
      say="ומחפשים את המקום שבו אוֹר הוחלף בקְסוֹר. נתראה בשלב הבא.", hold=0.6),
], stage='<div class="bl-stack"><div class="bl-big">$X\\oplus X=0,\\quad \\bar X=X\\oplus 1$</div>'
         '<div class="bl-big">$X+\\bar X Y=X+Y$</div></div>',
   panel=st.card("r2-1", "rule", "🔑 XOR: קו $=\\oplus 1$, ומבטלים זוגות")
         + st.card("r2-2", "rule", "🔑 $X+\\bar X Y=X+Y$ מבפנים החוצה")
         + st.card("r2-3", "plain", "הצבה שמאפסת חלק מהמשתנים מראה מה נשאר")
         + st.card("r2-4", "trap", "⚠️ $C+D\\ne C\\oplus D$ כש-$C=D=1$"))

VIDEO = Video("B07", "boolean", "משוואות ארוכות כמו במבחן", [title, ex1, ex2, exam, recap], bank={"23A-B-Q1": "a"})

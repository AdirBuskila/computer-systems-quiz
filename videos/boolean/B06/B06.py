# -*- coding: utf-8 -*-
"""B06 · מינטרמים וסכום מכפלות — video script (build: tools/video/vid.py B06).

Source: courses/boolean/C06.js (goal: write a function as a sum of minterms, index from the truth table).
Exam anchor: 22B-B-Q1 (which is NOT correct; key a), no guided quiz uses it. Solved by minterms: option c is
confirmed by listing the rows of both sides (Σ(1,2,3) twice), then option a is refuted at the row (1,0,0), index 4,
where the left side is 1 and no product of the right side is 1.
Avoided on purpose (the C06 quiz): the index of AB̄C (101 is never turned into a decimal here), XNOR = Σ(0,3),
the minterms of A⊕B⊕C (so a is NOT simplified to A⊕B⊕C on screen, which is also C04-Q3), A+BC, (A⊕B)C, Ā⊕B. The
plan's majority function contains AB̄C = m5 (the C06-Q1 answer), so the worked example is ĀB̄+BC = Σ(0,1,3,7).
Every list of minterms is computed with the course checker (w_boolean -> bexpr) and asserted.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_boolean as bl

V3 = "ABC"
# ---------------------------------------------------------------- values (verified)
MT2 = {r"\bar A\bar B": 0, r"\bar A B": 1, r"A\bar B": 2, "AB": 3}
for t, i in MT2.items():
    assert bl.minterms(t, ["A", "B"]) == [i]

F = r"\bar A\bar B+BC"
FM = bl.minterms(F, list(V3))
assert FM == [0, 1, 3, 7]
MTX = [r"\bar A\bar B\bar C", r"\bar A\bar B C", r"\bar A B\bar C", r"\bar A B C",
       r"A\bar B\bar C", r"A\bar B C", r"AB\bar C", "ABC"]
for i, t in enumerate(MTX):
    assert bl.minterms(t, list(V3)) == [i]
assert bl.eq_tex(F + "=" + "+".join(MTX[i] for i in FM))
FT = bl.tt("ft", V3, [("f", f"${F}$", bl.col(F, V3), True),
                      ("m", "מינטרם", [f"${MTX[i]}$" if i in FM else "" for i in range(8)], True)], idx=True, wo=[200, 200])

# exam 22B-B-Q1
Q = BANK["22B-B-Q1"]
assert Q["correctId"] == "a" and "אינה נכונה" in Q["question"]
QE = {o["id"]: o["value"] for o in Q["options"]}
assert [k for k, e in QE.items() if not bl.eq_tex(e)] == ["a"]
CL, CR = QE["c"].split("=")
assert bl.minterms(CL, list(V3)) == bl.minterms(CR, list(V3)) == [1, 2, 3]
assert bl.minterms(r"\bar A\cdot B", list(V3)) == [2, 3] and bl.minterms(r"(A+\bar B)\cdot C\cdot\bar A", list(V3)) == [1]
AL, AR = QE["a"].split("=")
assert bl.val(AL, A=1, B=0, C=0) == 1 and bl.val(AR, A=1, B=0, C=0) == 0
assert 4 in bl.minterms(AL, list(V3)) and 4 not in bl.minterms(AR, list(V3))
AT = [r"\bar A\cdot\bar B\cdot C", r"\bar A\cdot B\cdot\bar C", r"A\cdot\bar B\cdot C", r"A\cdot B\cdot C"]
assert AR == "+".join(AT) and all(bl.val(t, A=1, B=0, C=0) == 0 for t in AT)
OPTS = [(o["id"], f'${o["value"]}$') for o in Q["options"]]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכתוב כל פונקציה בוליאנית כסכום של מינטרמים."),
    P("נראה מה זה מינטרם, איך מוצאים את האינדקס שלו, ואיך עוברים מטבלת אמת לנוסחה."),
    P("ובסוף נפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">B06 · אלגברה בוליאנית</div><h1>מינטרמים וסכום מכפלות</h1>'
         '<p>לכתוב פונקציה כסכום מינטרמים ולמצוא את אינדקס המינטרם מתוך טבלת האמת.</p>', layout="title")

M2 = bl.tt("m2", "AB", [("m", "מינטרם", [f"${t}$" for t in MT2], True)], idx=True, wo=[200])
idea = Scene("idea", "מה זה מינטרם", [
    P("מינטרם הוא מכפלה שבה מופיעים כל המשתנים, כל אחד פעם אחת, עם קו או בלי.", do=show("c-0")),
    P("מכפלה שווה אחת רק כשכל הגורמים אחת. לכן מינטרם שווה אחת בשורה אחת בדיוק."),
    P("משתנה בלי קו צריך להיות אחת, ומשתנה עם קו צריך להיות אפס.", do=show("m2-hd-m", *[f"m2-v-m-{i}" for i in range(4)])),
    P("למשל, $\\bar A B$ הוא אחת רק בשורה שבה $A$ אפס ו-$B$ אחת.", do=show("m2-r-1"),
      say="למשל, אֵיי בָּר בִּי הוא אחת רק בשורה שבה אֵיי אפס ובִּי אחת."),
    P("האינדקס של מינטרם הוא מספר השורה: קוראים את ההצבה כמספר בינארי, כש-$A$ הספרה השמאלית, הגבוהה.",
      do=show("m2-ixh", *[f"m2-ix-{i}" for i in range(4)], "c-1"), say="האינדקס של מינטרם הוא מספר השורה: קוראים את ההצבה כמספר בינארי, כשאֵיי הספרה השמאלית, הגבוהה."),
    P("אפס אחת בבינארי זה אחת, ולכן $\\bar A B$ הוא מינטרם מספר אחת.", say="אפס אחת בבינארי זה אחת, ולכן אֵיי בָּר בִּי הוא מינטרם מספר אחת."),
    P("והמלכודת: $A\\bar B$ הוא אחת אפס, כלומר שתיים, ולא אחת. $A$ הוא הספרה הגבוהה.", do=show("m2-r-2", "c-t"),
      say="והמלכודת: אֵיי בִּי בָּר הוא אחת אפס, כלומר שתיים, ולא אחת. אֵיי הוא הספרה הגבוהה.", hold=0.4),
], stage=f'<div class="bl-stack">{M2}</div>',
   panel=st.card("c-0", "rule", "🔑 מינטרם: כל המשתנים, כל אחד פעם אחת; $1$ בשורה <b>אחת</b>")
         + st.card("c-1", "plain", "בלי קו $=1$, עם קו $=0$; $A$ הספרה הגבוהה")
         + st.card("c-t", "trap", "⚠️ $(A,B)=(1,0)$ הוא אינדקס $2$, לא $1$"))

ex1 = Scene("ex1", "מטבלה לסכום", [
    P("עכשיו פונקציה של שלושה משתנים: $\\bar A\\bar B$ ועוד $BC$.", do=show("e-0"),
      say="עכשיו פונקציה של שלושה משתנים: אֵיי בָּר בִּי בָּר, ועוד בִּי סִי."),
    P("שלב ראשון: טבלת אמת. האינדקסים הם פשוט מספרי השורות, מאפס עד שבע.",
      do=show("ft-ixh", *[f"ft-ix-{i}" for i in range(8)])),
    P("$\\bar A\\bar B$ הוא אחת כש-$A$ ו-$B$ אפס: שתי השורות הראשונות.", do=show("ft-hd-f", "ft-v-f-0", "ft-v-f-1"),
      say="אֵיי בָּר בִּי בָּר הוא אחת כשאֵיי ובִּי אפס: שתי השורות הראשונות."),
    P("$BC$ הוא אחת כש-$B$ ו-$C$ אחת: שורה שלוש ושורה שבע.", do=show("ft-v-f-3", "ft-v-f-7"),
      say="בִּי סִי הוא אחת כשבִּי וסִי אחת: שורה שלוש ושורה שבע."),
    P("ובשאר השורות הפונקציה אפס.", do=show(*[f"ft-v-f-{i}" for i in (2, 4, 5, 6)])),
    P("שלב שני: לכל שורה של אחת כותבים את המינטרם שלה.", do=show("ft-hd-m", *[f"ft-v-m-{i}" for i in FM])),
    P("בשורה שלוש, אפס אחת אחת: $A$ עם קו, $B$ ו-$C$ בלי קו.", do=show("ft-r-3"),
      say="בשורה שלוש, אפס אחת אחת: אֵיי עם קו, בִּי וסִי בלי קו."),
    P("שלב שלישי: מחברים. הפונקציה היא סכום ארבעת המינטרמים.", do=show("e-1")),
    P("ובקיצור כותבים סיגמא של האינדקסים: אפס, אחת, שלוש ושבע.", do=show("e-2"), hold=0.3),
    P("שימו לב: $BC$ הוא לא מינטרם, כי חסר בו $A$. הוא מכסה שתי שורות, ולכן הוא נפתח לשני מינטרמים.",
      do=show("e-t"), say="שימו לב: בִּי סִי הוא לא מינטרם, כי חסר בו אֵיי. הוא מכסה שתי שורות, ולכן הוא נפתח לשני מינטרמים.",
      hold=0.4),
], stage=f'<div class="bl-stack">{FT}</div>',
   panel=st.card("e-0", "ex", f"$F={F}$")
         + st.card("e-1", "plain", "$F=\\bar A\\bar B\\bar C+\\bar A\\bar B C+\\bar A BC+ABC$")
         + st.card("e-2", "rule", "🔑 $F=\\Sigma(0,1,3,7)$")
         + st.card("e-t", "trap", "⚠️ $BC$ אינו מינטרם: $BC=\\bar A BC+ABC$"))

STEM = f'<div class="qstem"><span class="qid">{Q["id"]}</span>מי מהמשוואות הבאות <b>אינה</b> נכונה?</div>'
exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: ארבע משוואות של שלושה משתנים, ואחת אינה נכונה. נשתמש במינטרמים.", do=show("q-opts")),
    P("נתחיל במשוואה שבה $A$ קסור הסוגריים $C$ ועוד $B$ ועוד $A$.", say="נתחיל במשוואה שבה אֵיי קְסוֹר, בסוגריים סִי ועוד בִּי ועוד אֵיי."),
    P("אם $A$ אחת, הסוגריים אחת, ואחת קסור אחת זה אפס. אם $A$ אפס, נשאר $B$ ועוד $C$.", do=show("x-0"),
      say="אם אֵיי אחת, הסוגריים אחת, ואחת קְסוֹר אחת זה אפס. אם אֵיי אפס, נשאר בִּי ועוד סִי."),
    P("אז צד שמאל הוא אחת בשורות שבהן $A$ אפס ולפחות אחד מ-$B$ ו-$C$ אחת: אחת, שתיים ושלוש.", do=show("x-1"),
      say="אז צד שמאל הוא אחת בשורות שבהן אֵיי אפס, ולפחות אחד מבִּי וסִי אחת: אחת, שתיים ושלוש."),
    P("בצד ימין, $\\bar A B$ נותן את השורות שתיים ושלוש.", do=show("x-2"),
      say="בצד ימין, אֵיי בָּר בִּי נותן את השורות שתיים ושלוש."),
    P("והמחובר השני כולל את $\\bar A$ ואת $C$, ו-$A$ כבר אפס, לכן נשאר רק $\\bar B$: שורה אחת.", do=show("x-3"),
      say="והמחובר השני כולל את אֵיי בָּר ואת סִי. אֵיי כבר אפס, לכן מהסוגריים נשאר רק בִּי בָּר: שורה אחת."),
    P("גם בצד ימין: אחת, שתיים ושלוש. אותם מינטרמים, ולכן המשוואה נכונה.", do=show("x-4", "q-n-c"), hold=0.4),
    P("עכשיו המשוואה שבה צד ימין הוא סכום של ארבעה מינטרמים, וצד שמאל $\\bar A$ קסור $B$ קסור $\\bar C$.",
      say="עכשיו המשוואה שבה צד ימין הוא סכום של ארבעה מינטרמים, וצד שמאל אֵיי בָּר קְסוֹר בִּי קְסוֹר סִי בָּר."),
    P("נבדוק שורה שאף מינטרם בצד ימין לא מכסה: שורה ארבע, אחת אפס אפס.", do=show("x-5")),
    P("שם צד שמאל הוא אפס קסור אפס קסור אחת, כלומר אחת.", do=show("x-6"),
      say="שם צד שמאל הוא אפס קְסוֹר אפס קְסוֹר אחת, כלומר אחת."),
    P("ובצד ימין, כל מכפלה דורשת $A$ אפס, או $C$ אחת, או $B$ אחת. אף אחת לא מתקיימת, וצד ימין אפס.", do=show("x-7", "q-ok-a"),
      say="ובצד ימין, כל מכפלה דורשת אֵיי אפס, או סִי אחת, או בִּי אחת. אף אחת לא מתקיימת, וצד ימין אפס.", hold=0.3),
    P("אחת מול אפס: זו המשוואה שאינה נכונה. במבחן כדאי לחפש שורה שחסרה ברשימת המינטרמים.", hold=0.6),
], stage=STEM + '<div class="bl-q">' + st.options("q", OPTS, notes={"c": "$\\Sigma(1,2,3)$ ✓"}) + '</div>',
   panel='<div class="bl-stack">' + bl.steps("x", [
       "$A\\oplus(A+B+C)=\\bar A\\,(B+C)$",
       "$L=\\Sigma(1,2,3)$",
       "$\\bar A B\\;\\to\\;2,3$",
       "$(A+\\bar B)\\,C\\,\\bar A=\\bar A\\bar B C\\;\\to\\;1$",
       "$R=\\Sigma(1,2,3)\\;\\checkmark$",
       "$(A,B,C)=(1,0,0)=4$",
       "$L:\\;0\\oplus 0\\oplus 1=1$",
       "$R:\\;0+0+0+0=0$"], cls="sm") + "</div>")

recap = Scene("recap", "סיכום", [
    P("לסיכום: מינטרם הוא מכפלה של כל המשתנים, והוא אחת בשורה אחת בדיוק.", do=show("r-1")),
    P("האינדקס שלו: בלי קו אחת, עם קו אפס, וקוראים בבינארי כש-$A$ הספרה הגבוהה.", do=show("r-2"),
      say="האינדקס שלו: בלי קו אחת, עם קו אפס, וקוראים בבינארי כשאֵיי הספרה הגבוהה."),
    P("כל פונקציה היא סכום המינטרמים של השורות שבהן היא אחת.", do=show("r-3")),
    P("ושתי פונקציות שוות בדיוק כשיש להן אותה רשימת מינטרמים. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage=f'<div class="bl-stack"><div class="bl-big">$F=\\Sigma(0,1,3,7)$</div></div>',
   panel=st.card("r-1", "rule", "🔑 מינטרם: $1$ בשורה אחת בדיוק")
         + st.card("r-2", "plain", "בלי קו $=1$, עם קו $=0$; $A$ הספרה הגבוהה")
         + st.card("r-3", "rule", "🔑 $F$ = סכום המינטרמים של שורות ה-$1$")
         + st.card("r-4", "plain", "אותה רשימת מינטרמים ⇔ אותה פונקציה"))

VIDEO = Video("B06", "boolean", "מינטרמים וסכום מכפלות", [title, idea, ex1, exam, recap], bank={"22B-B-Q1": "a"})

# -*- coding: utf-8 -*-
"""B05 · בדיקת שקילות והצבה פוסלת — video script (build: tools/video/vid.py B05).

Source: courses/boolean/C05.js (goal: refute an equation with one assignment, or confirm it with a full table).
Exam anchor: 25A-A-Q1 (which is NOT correct; key a), no guided quiz uses it and it has no twin in the bank. Solved by
trying the all-zero assignment on every option: only a differs there (L=1, R=0); the reason is then shown with
X+X̄Y and a bar on one XOR operand. The other three options are equal at 0000, which by itself proves nothing.
Avoided on purpose (the C05 quiz): (A⊕B)+(A⊕C) vs A⊕(B+C), A⊕BC vs (A⊕B)(A⊕C), the ones of A⊕B⊕C, A⊕AB=AB,
A⊕B vs 0. Worked examples: A+(B⊕C) vs (A+B)⊕(A+C) (refuted at (1,0,0), not at (0,0,0) or (0,1,1)), and the true
AB+ĀC+BC = AB+ĀC confirmed by all 8 rows. Every verdict is a full truth table (w_boolean -> bexpr).
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_boolean as bl

V3 = "ABC"
# ---------------------------------------------------------------- values (verified)
L1, R1 = r"A+(B\oplus C)", r"(A+B)\oplus(A+C)"
assert bl.diff_rows(L1, R1, V3) == [(1, 0, 0), (1, 0, 1), (1, 1, 0), (1, 1, 1)]
assert bl.val(L1, A=0, B=0, C=0) == bl.val(R1, A=0, B=0, C=0) == 0
assert bl.val(L1, A=0, B=1, C=1) == bl.val(R1, A=0, B=1, C=1) == 0
assert bl.val(L1, A=1, B=0, C=0) == 1 and bl.val(R1, A=1, B=0, C=0) == 0

L2, R2 = r"AB+\bar A C+BC", r"AB+\bar A C"
assert bl.eq_tex(L2 + "=" + R2) and bl.col(L2, V3) == bl.col(R2, V3) == [0, 1, 0, 1, 0, 0, 1, 1]
assert bl.col("BC", V3) == [0, 0, 0, 1, 0, 0, 0, 1]
assert all(bl.val(R2, A=a, B=1, C=1) == 1 for a in (0, 1))                     # BC adds no new row
CT = bl.tt("ct", V3, [("l", f"${L2}$", bl.col(L2, V3), True), ("r", f"${R2}$", bl.col(R2, V3), True)], wo=[260, 210])

# exam 25A-A-Q1
Q = BANK["25A-A-Q1"]
assert Q["correctId"] == "a" and "לא נכונה" in Q["question"]
QE = {o["id"]: o["value"] for o in Q["options"]}
assert [k for k, e in QE.items() if not bl.eq_tex(e)] == ["a"]
Z = dict(A=0, B=0, C=0, D=0)
SIDES = {k: [bl.val(s, **Z) for s in e.split("=")] for k, e in QE.items()}
assert SIDES["a"] == [1, 0] and all(SIDES[k][0] == SIDES[k][1] for k in "bcd")
assert [SIDES[k][0] for k in "bcd"] == [1, 1, 0]
assert bl.eq_tex(r"A\oplus\bar B=\overline{A\oplus B}") and bl.eq_tex(r"\bar C\oplus D=\overline{C\oplus D}")
assert bl.eq_tex(QE["a"].split("=")[0] + r"=(A\oplus B)+\overline{C\oplus D}")
assert bl.eq_tex(QE["a"].split("=")[1] + r"=(A\oplus B)+(C\oplus D)")
OPTS = [(o["id"], f'${o["value"]}$') for o in Q["options"]]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד להכריע אם משוואה בוליאנית נכונה."),
    P("נראה מתי מספיקה הצבה אחת כדי לפסול, ומתי חייבים לבדוק את כל השורות."),
    P("ובסוף נפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">B05 · אלגברה בוליאנית</div><h1>בדיקת שקילות והצבה פוסלת</h1>'
         '<p>להכריע אם משוואה בוליאנית נכונה: לפסול אותה בהצבה אחת, או לאשר אותה בטבלת אמת שלמה.</p>', layout="title")

idea = Scene("idea", "שני כלים", [
    P("כמעט בכל מבחן יש שאלה כזאת: ארבע משוואות, ואחת מהן אינה נכונה."),
    P("משוואה נכונה אם שני הצדדים שווים בכל ההצבות. לכן יש שני כלים שונים מאוד."),
    P("כדי לפסול משוואה, מספיקה הצבה אחת שבה הצדדים שונים. זו דוגמה נגדית.", do=show("i-1")),
    P("אבל כדי לאשר משוואה, הצבה אחת לא מספיקה. צריך את כל השורות, או פישוט אלגברי.", do=show("i-2")),
    P("עם שלושה משתנים זה שמונה שורות. עבודה, אבל אפשרית.", hold=0.4),
], stage='<div class="bl-stack"><div class="bl-big">$L\\overset{?}{=}R$</div></div>',
   panel=st.card("i-1", "rule", "🔑 <b>פסילה:</b> הצבה <b>אחת</b> שבה $L\\ne R$")
         + st.card("i-2", "rule", "🔑 <b>אישור:</b> <b>כל</b> השורות, או פישוט"))

ex1 = Scene("ex1", "פסילה בהצבה אחת", [
    P("האם $A$ ועוד הסוגריים $B$ קסור $C$, שווה לסוגריים $A$ ועוד $B$, קסור הסוגריים $A$ ועוד $C$?", do=show("f-0"),
      say="האם אֵיי, ועוד בסוגריים בִּי קְסוֹר סִי, שווה, בסוגריים אֵיי ועוד בִּי, קְסוֹר, בסוגריים אֵיי ועוד סִי?"),
    P("ננסה קודם שלושה אפסים. משמאל אפס, ומימין אפס קסור אפס, גם אפס. אין הכרעה.", do=show("f-1"),
      say="ננסה קודם שלושה אפסים. משמאל אפס, ומימין אפס קְסוֹר אפס, גם אפס. אין הכרעה."),
    P("עכשיו אפס, אחת, אחת. משמאל אחת קסור אחת, אפס. מימין אחת קסור אחת, אפס. שוב שווים.", do=show("f-2"),
      say="עכשיו אפס, אחת, אחת. משמאל אחת קְסוֹר אחת, אפס. מימין אחת קְסוֹר אחת, אפס. שוב שווים."),
    P("שתי הצבות שוות לא מוכיחות כלום. ממשיכים.", do=show("f-t"), hold=0.3),
    P("אחת, אפס, אפס. משמאל, אחת ועוד משהו זה אחת.", do=show("f-3")),
    P("מימין, שני הסוגריים הם אחת, ואחת קסור אחת זה אפס. אחת מול אפס: הצדדים שונים.", do=show("f-4", "f-x"),
      say="מימין, שני הסוגריים הם אחת, ואחת קְסוֹר אחת זה אפס. אחת מול אפס: הצדדים שונים."),
    P("זו דוגמה נגדית, והמשוואה אינה נכונה. אין צורך לבדוק שורות נוספות.", hold=0.3),
    P("שימו לב שבשתי ההצבות הראשונות לא מצאנו הבדל. לכן כדאי לנסות כמה הצבות, ולא להסיק מהראשונה.", hold=0.4),
], stage='<div class="bl-stack">' + bl.steps("f", [
    f"${L1}\\overset{{?}}{{=}}{R1}$",
    "$(0,0,0):\\;\\;0+0=0,\\quad 0\\oplus 0=0$",
    "$(0,1,1):\\;\\;0+(1\\oplus 1)=0,\\quad 1\\oplus 1=0$",
    "$(1,0,0):\\;\\;1+(0\\oplus 0)=1$",
    "$(1+0)\\oplus(1+0)=1\\oplus 1=0$"], cls="sm") + "</div>",
   panel=st.card("f-t", "trap", "⚠️ הצבה שבה הצדדים שווים אינה מוכיחה שקילות")
         + st.card("f-x", "rule", "🔑 $(1,0,0)$: $1\\ne 0$, ולכן המשוואה אינה נכונה"))

ex2 = Scene("ex2", "אישור בטבלה שלמה", [
    P("עכשיו משוואה שנראית חשודה: $AB$ ועוד $\\bar A C$ ועוד $BC$, שווה $AB$ ועוד $\\bar A C$.", do=show("t-0"),
      say="עכשיו משוואה שנראית חשודה: אֵיי בִּי, ועוד אֵיי בָּר סִי, ועוד בִּי סִי, שווה אֵיי בִּי, ועוד אֵיי בָּר סִי."),
    P("נראה כאילו המחובר $BC$ פשוט נעלם. האם מותר?", say="נראה כאילו המחובר בִּי סִי פשוט נעלם. האם מותר?"),
    P("כאן הצבות בודדות לא יעזרו, כי אם המשוואה נכונה לא נמצא דוגמה נגדית. בונים את כל שמונה השורות.",
      do=show("ct-hd-l", *[f"ct-v-l-{i}" for i in range(8)])),
    P("וזו עמודת צד ימין.", do=show("ct-hd-r", *[f"ct-v-r-{i}" for i in range(8)])),
    P("משווים שורה אחר שורה: כל שמונה השורות זהות. המשוואה נכונה.", do=show(*[f"ct-r-{i}" for i in range(8)], "t-k"),
      hold=0.3),
    P("ולמה? $BC$ הוא אחת רק כש-$B$ ו-$C$ אחת. ואז אם $A$ אחת, $AB$ כבר אחת, ואם $A$ אפס, $\\bar A C$ כבר אחת.",
      do=show("ct-m-l-3", "ct-m-l-7", "t-w"),
      say="ולמה? בִּי סִי הוא אחת רק כשבִּי וסִי אחת. ואז אם אֵיי אחת, אֵיי בִּי כבר אחת, ואם אֵיי אפס, אֵיי בָּר סִי כבר אחת."),
    P("כלומר המחובר הזה לא מוסיף אף שורה חדשה, ולכן אפשר למחוק אותו.", hold=0.4),
], stage=f'<div class="bl-stack">{CT}</div>',
   panel=st.card("t-0", "ex", f"${L2}$<br>$\\overset{{?}}{{=}}{R2}$")
         + st.card("t-k", "rule", "🔑 כל השורות זהות: המשוואה <b>נכונה</b>")
         + st.card("t-w", "plain", "$BC=1$: אם $A=1$ אז $AB=1$, ואם $A=0$ אז $\\bar A C=1$"))

STEM = f'<div class="qstem"><span class="qid">{Q["id"]}</span>מי מהמשוואות הבאות <b>לא</b> נכונה?</div>'
exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: ארבע משוואות עם ארבעה משתנים, ואחת מהן לא נכונה.", do=show("q-opts")),
    P("טבלה של ארבעה משתנים ארוכה מדי למבחן. נתחיל בהצבה הכי פשוטה: הכול אפס."),
    P("כש-$A$ ו-$B$ אפס, $A$ קסור $B$ הוא אפס, וכל קסור עם קו אחד הוא אחת.", do=show("x-0"),
      say="כשאֵיי ובִּי אפס, אֵיי קְסוֹר בִּי הוא אפס, וכל קְסוֹר עם קו אחד הוא אחת."),
    P("במשוואה הארוכה שבה הקווים על $\\bar B$ ועל $\\bar C$: משמאל, אפס ועוד אחת כפול אחת, כלומר אחת.", do=show("x-1"),
      say="במשוואה שבה הקווים על בִּי ועל סִי: משמאל, אפס, ועוד אחת כפול אחת, כלומר אחת."),
    P("ומימין ארבע מכפלות, ובכל אחת יש משתנה בלי קו, ששווה אפס. צד ימין אפס.", do=show("x-2", "q-ok-a"),
      hold=0.3),
    P("אחת מול אפס: זו דוגמה נגדית, וזו המשוואה הלא נכונה.", hold=0.3),
    P("ובשלוש האחרות, בהצבה הזאת שני הצדדים יצאו שווים. זה לא מוכיח שהן נכונות, אבל הן לא נפסלו.",
      do=show("q-n-b", "q-n-c", "q-n-d")),
    P("למה זה קרה? $A$ קסור $\\bar B$ הוא המשלים של $A$ קסור $B$. אז לפי $X$ ועוד $\\bar X Y$, הצד השמאלי הוא $X$ ועוד $Y$.",
      do=show("x-3"),
      say="למה זה קרה? אֵיי קְסוֹר בִּי בָּר הוא המשלים של אֵיי קְסוֹר בִּי. אז לפי אִקְס, ועוד אִקְס בָּר וַואי, הצד השמאלי הוא אִקְס ועוד וַואי."),
    P("$Y$ הוא $\\bar C$ קסור $D$, כלומר XNOR. אבל בצד ימין כתוב $C\\bar D$ ועוד $\\bar C D$, וזה XOR.",
      do=show("x-4"),
      say="וַואי הוא סִי בָּר קְסוֹר דִּי, כלומר אֶקְס נוֹר. אבל בצד ימין כתוב סִי דִּי בָּר, ועוד סִי בָּר דִּי, וזה קְסוֹר.", hold=0.6),
], stage=STEM + '<div class="bl-q">' + st.options("q", OPTS, notes={k: "$L=R$ ב-$0000$" for k in "bcd"}) + '</div>',
   panel='<div class="bl-stack">' + bl.steps("x", [
       "$A\\oplus B=0,\\;\\;A\\oplus\\bar B=1,\\;\\;\\bar C\\oplus D=1$",
       "$L=0+1\\cdot 1=1$",
       "$R=0+0+0+0=0$",
       "$L=(A\\oplus B)+\\overline{C\\oplus D}$",
       "$R=(A\\oplus B)+(C\\oplus D)$"], cls="sm") + "</div>")

recap = Scene("recap", "סיכום", [
    P("לסיכום: כדי לפסול משוואה, מספיקה הצבה אחת שבה הצדדים שונים.", do=show("r-1")),
    P("הצבות שבהן הצדדים שווים לא מוכיחות כלום. ממשיכים לנסות.", do=show("r-2")),
    P("כדי לאשר, בודקים את כל השורות, או מפשטים את שני הצדדים לאותו ביטוי.", do=show("r-3")),
    P("ובמבחן: מתחילים בהצבה פשוטה, ועוברים על כל האפשרויות. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage='<div class="bl-stack"><div class="bl-big" style="direction:rtl">הצבה אחת ⇐ $L\\ne R$</div>'
         '<div class="bl-big" style="direction:rtl">כל השורות ⇐ $L=R$</div></div>',
   panel=st.card("r-1", "rule", "🔑 פסילה: הצבה אחת שבה $L\\ne R$")
         + st.card("r-2", "trap", "⚠️ $L=R$ בכמה הצבות אינו הוכחה")
         + st.card("r-3", "rule", "🔑 אישור: כל $2^n$ השורות, או פישוט")
         + st.card("r-4", "plain", "מתחילים בהצבה פשוטה, ובודקים את כל האפשרויות"))

VIDEO = Video("B05", "boolean", "בדיקת שקילות והצבה פוסלת", [title, idea, ex1, ex2, exam, recap], bank={"25A-A-Q1": "a"})

# -*- coding: utf-8 -*-
"""B08 · מבחן גמר: שאלות מהמבחנים — boss walkthrough (build: tools/video/vid.py B08).

Source: courses/boolean/C08.js (boss; goal: real "which equation is (not) correct" questions without hints).
Walkthrough of two questions:
  1. 24B-A-Q1 (which is NOT correct; key a). a is refuted at (A,B,C)=(1,0,0); b is confirmed by splitting on A and c
     by the XOR chain (both sides A⊕E). d is not worked: its right side and value are those of option d of 22A-A-Q1,
     a boss item, so the video stops once a has a counterexample.
  2. An original "בסגנון מבחן" "which IS correct" question (bank={} for it): three equations refuted by one
     assignment each, the fourth confirmed by De Morgan + X+X̄Y.
Deviation from VIDEO_PLAN (anchors 22B-A-Q1, 23B-B-Q1), on purpose:
  - 22B-A-Q1 has TWO equations that are not correct (a and c: in c the left side is not(A⊕E), the right side A⊕E;
    the bank's own explanation says so). 24B-A-Q1 is the same question with c fixed (C⊕E), so it is used instead.
  - 23B-B-Q1 (= 24A-A-Q1): its key, not(A⊕B)·C = (ĀC)⊕(B̄C), is the key of the boss item 24S-A-Q1 and the quiz items
    C04-Q6 / C07-Q6, and its option b is C07-Q5. A content twin, never used.
Avoided: every boss id of C08 (22A-A-Q1, 23A-A-Q1, 23B-A-Q1, 24S-A-Q1, 25B-A-Q1) and every level-quiz equation.
Every verdict is a full truth table (w_boolean -> bexpr).
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_boolean as bl

# ---------------------------------------------------------------- question 1: 24B-A-Q1 (verified)
Q = BANK["24B-A-Q1"]
assert Q["correctId"] == "a" and "אינה נכונה" in Q["question"]
QE = {o["id"]: o["value"] for o in Q["options"]}
assert [k for k, e in QE.items() if not bl.eq_tex(e)] == ["a"]
AL, AR = QE["a"].split("=")
assert bl.val(AL, A=1, B=0, C=0) == 1 and bl.val(AR, A=1, B=0, C=0) == 0
assert bl.val(AL, A=0, B=0, C=0) == 0 and bl.val(AR, A=0, B=0, C=0) == 1           # (0,0,0) refutes it too
BL, BR = QE["b"].split("=")
assert bl.equal(BL, r"\bar A\cdot B\bar C+A\cdot\bar B C", "ABC") and bl.equal(BL, BR, "ABC")
assert bl.equal(r"(0\oplus B)\cdot\overline{(0\oplus C)}", r"B\bar C", "BC")
assert bl.equal(r"(1\oplus B)\cdot\overline{(1\oplus C)}", r"\bar B C", "BC")
CL, CR = QE["c"].split("=")
assert bl.equal(CL, r"A\oplus E") and bl.equal(CR, r"A\oplus E")
assert bl.eq_tex(CL + r"=A\oplus B\oplus C\oplus E\oplus D\oplus C\oplus 1\oplus B\oplus 1\oplus D")
assert bl.eq_tex(CR + r"=A\oplus 1\oplus C\oplus C\oplus 1\oplus E")
# 22B-A-Q1, the plan's anchor: two equations are not correct (a and c)
Q22 = BANK["22B-A-Q1"]
assert [o["id"] for o in Q22["options"] if not bl.eq_tex(o["value"])] == ["a", "c"]
OPTS1 = [(o["id"], f'${o["value"]}$') for o in Q["options"]]
CT = ["$A$", "$B$", "$C$", "$E$", "$D$", "$C$", "$1$", "$B$", "$1$", "$D$"]

# ---------------------------------------------------------------- question 2: original, which IS correct
Q2 = [("a", r"\overline{A+B}\oplus A=\bar B"), ("b", r"\bar A+\overline{B+\bar A}=\bar A+\bar B"),
      ("c", r"(A\oplus\bar B)\cdot(B\oplus C)=\bar A B\bar C+A\bar B C"), ("d", r"A\oplus B\oplus\overline{A\oplus C}=B\oplus C")]
assert [k for k, e in Q2 if bl.eq_tex(e)] == ["b"]
Q2E = dict(Q2)
assert [bl.val(s, A=1, B=1) for s in Q2E["a"].split("=")] == [1, 0]
assert [bl.val(s, A=0, B=0, C=0) for s in Q2E["d"].split("=")] == [1, 0]
assert [bl.val(s, A=1, B=1, C=0) for s in Q2E["c"].split("=")] == [1, 0]
assert bl.eq_tex(r"\overline{B+\bar A}=\bar B A") and bl.eq_tex(r"\bar A+A\bar B=\bar A+\bar B")
assert bl.eq_tex(r"A\oplus B\oplus\overline{A\oplus C}=B\oplus C\oplus 1")
OPTS2 = [(k, f"${e}$") for k, e in Q2]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("זה מבחן הגמר של הנושא: שאלות של איזו משוואה נכונה, ואיזו אינה נכונה."),
    P("נפתור יחד שתי שאלות: אחת אמיתית ממבחן, ואחת בסגנון מבחן, ונראה איך עובדים בלי רמזים."),
    P("לפני כל שאלה, קראו בעיון: האם מבקשים את הנכונה, או את זו שאינה נכונה?", hold=0.4),
], stage='<div class="kicker">B08 · אלגברה בוליאנית</div><h1>מבחן גמר: שאלות מהמבחנים</h1>'
         '<p>לפתור שאלות אמיתיות של "איזו משוואה נכונה / אינה נכונה" בלי רמזים.</p>', layout="title")

tools = Scene("tools", "ארגז הכלים", [
    P("נזכיר את הכלים. כדי לפסול משוואה, מספיקה הצבה אחת שבה הצדדים שונים.", do=show("t-1")),
    P("כדי לאשר, צריך פישוט או טבלה שלמה.", do=show("t-2")),
    P("בשרשרת XOR: כל קו הוא קסור אחת, ומבטלים זוגות.", do=show("t-3"),
      say="בשרשרת קְסוֹר: כל קו הוא קְסוֹר אחת, ומבטלים זוגות."),
    P("ומחוץ ל-XOR: דה מורגן, ו-$X$ ועוד $\\bar X Y$ שווה $X$ ועוד $Y$.", do=show("t-4"),
      say="ומחוץ לקְסוֹר: דה מורגן, ואִקְס, ועוד אִקְס בָּר וַואי, שווה אִקְס ועוד וַואי."),
    P("ועוד טריק: פיצול לפי משתנה אחד. מציבים אותו אפס ואחת, ומקבלים שני ביטויים קטנים.", do=show("t-5"), hold=0.4),
], stage='<div class="bl-stack"><div class="bl-big">$\\bar X=X\\oplus 1$</div><div class="bl-big">$X+\\bar X Y=X+Y$</div>'
         '<div class="bl-big">$\\overline{X+Y}=\\bar X\\,\\bar Y$</div></div>',
   panel=st.card("t-1", "rule", "🔑 פסילה: הצבה אחת")
         + st.card("t-2", "rule", "🔑 אישור: פישוט או כל השורות")
         + st.card("t-3", "plain", "XOR: קו $=\\oplus 1$, מבטלים זוגות")
         + st.card("t-4", "plain", "דה מורגן, $X+\\bar X Y=X+Y$")
         + st.card("t-5", "plain", "פיצול: $A=0$ ו-$A=1$ בנפרד"))

STEM1 = f'<div class="qstem"><span class="qid">{Q["id"]}</span>מי מהמשוואות הבאות <b>אינה</b> נכונה?</div>'
q1 = Scene("q1", "שאלה 1", [
    P("שאלה ראשונה, ממבחן: איזו משוואה אינה נכונה?", do=show("q-opts")),
    P("נתחיל במשוואה עם המכפלה של שני XOR, שבצד ימין שלה יש קו מעל $B$ קסור $C$.",
      say="נתחיל במשוואה עם המכפלה של שני קְסוֹר, שבצד ימין שלה יש קו מעל, בִּי קְסוֹר סִי."),
    P("ננסה הצבה מעורבת: $A$ אחת, $B$ ו-$C$ אפס.", do=show("x-0"), say="ננסה הצבה מעורבת: אֵיי אחת, בִּי וסִי אפס."),
    P("משמאל: אחת קסור אפס זה אחת, פעמיים. המכפלה אחת.", do=show("x-1"), say="משמאל: אחת קְסוֹר אפס זה אחת, פעמיים. המכפלה אחת."),
    P("מימין: אפס קסור אפס זה אפס, הקו נותן אחת, ואחת קסור אחת זה אפס.", do=show("x-2", "q-ok-a"),
      say="מימין: אפס קְסוֹר אפס זה אפס, הקו נותן אחת, ואחת קְסוֹר אחת זה אפס."),
    P("אחת מול אפס: דוגמה נגדית. זו המשוואה שאינה נכונה.", hold=0.3),
    P("ובכל זאת, נבדוק עוד שתיים, כדי לראות שהשאלה לא מסתירה עוד משוואה שגויה.", hold=0.2),
    P("המכפלה של $A$ קסור $B$ במשלים של $A$ קסור $C$: מפצלים לפי $A$.", do=show("x-3"),
      say="המכפלה של אֵיי קְסוֹר בִּי, במשלים של אֵיי קְסוֹר סִי: מפצלים לפי אֵיי."),
    P("כש-$A$ אפס, נשאר $B$ כפול $\\bar C$. וכש-$A$ אחת, נשאר $\\bar B$ כפול $C$.", do=show("x-4"),
      say="כשאֵיי אפס, נשאר בִּי כפול סִי בָּר. וכשאֵיי אחת, נשאר בִּי בָּר כפול סִי."),
    P("וזה בדיוק צד ימין, רק בסדר אחר. נכונה.", do=show("q-n-b"), hold=0.3),
    P("והשרשרת הארוכה: כל קו הופך לקסור אחת. משמאל יש עשרה איברים.", do=show("ct"),
      say="והשרשרת הארוכה: כל קו הופך לקְסוֹר אחת. משמאל יש עשרה איברים."),
    P("$B$ פעמיים, $C$ פעמיים, $D$ פעמיים, ושתי אחדות. הכול מתבטל, ונשאר $A$ קסור $E$.",
      do=show(*[(f"c1-k-{i}" if i < 5 else f"c2-k-{i-5}") for i in (1, 2, 4, 5, 6, 7, 8, 9)], "x-5"),
      say="בִּי פעמיים, סִי פעמיים, דִּי פעמיים, ושתי אחדות. הכול מתבטל, ונשאר אֵיי קְסוֹר אִי."),
    P("ומימין: שני קווים מתבטלים, $C$ עם $C$ מתבטל, ושוב $A$ קסור $E$. נכונה.", do=show("x-6", "q-n-c"),
      say="ומימין: שני קווים מתבטלים, סִי עם סִי מתבטל, ושוב אֵיי קְסוֹר אִי. נכונה.", hold=0.3),
    P("בשאלה של אינה נכונה, דוגמה נגדית אחת מכריעה. התשובה היא המשוואה שפסלנו.", hold=0.6),
], stage=STEM1 + '<div class="bl-q">' + st.options("q", OPTS1, notes={"b": "✓", "c": "✓"}) + '</div>',
   panel='<div class="bl-stack">' + bl.steps("x", [
       "$(A,B,C)=(1,0,0)$",
       "$L=(1\\oplus 0)(1\\oplus 0)=1$",
       "$R=1\\oplus\\overline{0\\oplus 0}=1\\oplus 1=0$",
       "$(A\\oplus B)\\cdot\\overline{(A\\oplus C)}$",
       "$A=0:\\;B\\bar C\\qquad A=1:\\;\\bar B C$",
       "$L=A\\oplus E$",
       "$R=\\bar A\\oplus C\\oplus\\bar C\\oplus E=A\\oplus E$"], cls="sm")
         + '<div id="ct" class="bl-stack h" style="gap:10px">' + bl.terms("c1", CT[:5], cls="sm") + bl.terms("c2", CT[5:], cls="sm") + "</div></div>")

STEM2 = '<div class="qstem"><span class="qid">בסגנון מבחן</span>מי מהמשוואות הבאות <b>נכונה</b>?</div>'
q2 = Scene("q2", "שאלה 2", [
    P("שאלה שנייה, בסגנון מבחן, והפעם הפוך: איזו משוואה נכונה?", do=show("p-opts")),
    P("כאן דוגמה נגדית לא מספיקה כדי למצוא את התשובה. צריך לפסול שלוש, ולאשר אחת."),
    P("משוואה ראשונה: $A$ קסור $B$ קסור קו מעל $A$ קסור $C$. שני ה-$A$ מתבטלים, אבל הקו נשאר.", do=show("y-0"),
      say="משוואה ראשונה: אֵיי קְסוֹר בִּי, קְסוֹר קו מעל, אֵיי קְסוֹר סִי. שני האֵיי מתבטלים, אבל הקו נשאר."),
    P("שלושה אפסים: משמאל אחת, מימין אפס. נפסלה.", do=show("y-1", "p-x-d")),
    P("משוואה שנייה: קו מעל $A$ ועוד $B$, קסור $A$. נציב $A$ ו-$B$ אחת.", do=show("y-2"),
      say="משוואה שנייה: קו מעל אֵיי ועוד בִּי, קְסוֹר אֵיי. נציב אֵיי ובִּי אחת."),
    P("הקו נותן אפס, ואפס קסור אחת זה אחת. אבל $\\bar B$ הוא אפס. נפסלה.", do=show("y-3", "p-x-a"),
      say="הקו נותן אפס, ואפס קְסוֹר אחת זה אחת. אבל בִּי בָּר הוא אפס. נפסלה."),
    P("משוואה שלישית: המכפלה של $A$ קסור $\\bar B$ ו-$B$ קסור $C$. נציב אחת, אחת, אפס.", do=show("y-4"),
      say="משוואה שלישית: המכפלה של אֵיי קְסוֹר בִּי בָּר, ובִּי קְסוֹר סִי. נציב אחת, אחת, אפס."),
    P("משמאל, אחת כפול אחת. ומימין, שתי המכפלות אפס. נפסלה.", do=show("y-5", "p-x-c"), hold=0.3),
    P("נשארה אחת. במבחן אפשר לעצור כאן, אבל בואו נוודא שהיא באמת נכונה.", hold=0.2),
    P("דה מורגן על הקו: קו מעל $B$ ועוד $\\bar A$ הוא $\\bar B$ כפול $A$.", do=show("y-6"),
      say="דה מורגן על הקו: קו מעל, בִּי ועוד אֵיי בָּר, הוא בִּי בָּר כפול אֵיי."),
    P("אז צד שמאל הוא $\\bar A$ ועוד $A\\bar B$, ולפי $X$ ועוד $\\bar X Y$, זה $\\bar A$ ועוד $\\bar B$. נכונה.",
      do=show("y-7", "p-ok-b"),
      say="אז צד שמאל הוא אֵיי בָּר, ועוד אֵיי בִּי בָּר. ולפי אִקְס, ועוד אִקְס בָּר וַואי, זה אֵיי בָּר ועוד בִּי בָּר. נכונה.",
      hold=0.6),
], stage=STEM2 + '<div class="bl-q">' + st.options("p", OPTS2) + '</div>',
   panel='<div class="bl-stack">' + bl.steps("y", [
       "$=B\\oplus C\\oplus 1$",
       "$(0,0,0):\\;\\;1\\ne 0$",
       "$(A,B)=(1,1)$",
       "$\\overline{1}\\oplus 1=1\\ne\\bar B=0$",
       "$(1,1,0)$",
       "$L=1\\cdot 1=1,\\;\\;R=0$",
       "$\\overline{B+\\bar A}=\\bar B A$",
       "$\\bar A+A\\bar B=\\bar A+\\bar B\\;\\checkmark$"], cls="sm") + "</div>")

recap = Scene("recap", "סיכום", [
    P("לסיכום מבחן הגמר: קודם קוראים אם מבקשים נכונה או אינה נכונה.", do=show("r-1")),
    P("באינה נכונה, מחפשים דוגמה נגדית. מתחילים בהצבות מעורבות ופשוטות.", do=show("r-2")),
    P("בנכונה, פוסלים שלוש, ואם יש זמן, מאשרים את הרביעית בפישוט.", do=show("r-3")),
    P("והכלים קבועים: קו הוא קסור אחת, מבטלים זוגות, דה מורגן, ו-$X$ ועוד $\\bar X Y$. בהצלחה במבחן.", do=show("r-4"),
      say="והכלים קבועים: קו הוא קְסוֹר אחת, מבטלים זוגות, דה מורגן, ואִקְס, ועוד אִקְס בָּר וַואי. בהצלחה במבחן.", hold=0.6),
], stage='<div class="bl-stack"><div class="bl-big">$\\bar X=X\\oplus 1$</div><div class="bl-big">$X+\\bar X Y=X+Y$</div></div>',
   panel=st.card("r-1", "trap", "⚠️ נכונה, או <b>אינה</b> נכונה?")
         + st.card("r-2", "rule", "🔑 אינה נכונה: דוגמה נגדית אחת")
         + st.card("r-3", "rule", "🔑 נכונה: לפסול שלוש, לאשר אחת")
         + st.card("r-4", "plain", "קו $=\\oplus 1$, זוגות, דה מורגן, $X+\\bar X Y$"))

VIDEO = Video("B08", "boolean", "מבחן גמר: שאלות מהמבחנים", [title, tools, q1, q2, recap], bank={"24B-A-Q1": "a"})

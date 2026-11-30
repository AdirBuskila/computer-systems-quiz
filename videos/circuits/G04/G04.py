# -*- coding: utf-8 -*-
"""G04 · מפענח שמזין מרבב — video script (build: tools/video/vid.py G04).

Source: courses/circuits/C04.js (goal: a table AB -> XY -> selected input, then the output equation).
Worked example (own): 2->4 decoder on AB, X = D2, Y = D0 + D1 feed the select lines of a 4:1 mux (X is the MSB), data
inputs I0 = C, I1 = D, I2 = not C, I3 = 1 (never selected). Second idea: OR gates after the decoder (exam form).
Exam part: bank 22B-B-Q15 (figure images/exams/22B-B-Q15.png: decoder on AB, OR gates build the data inputs
B, B, 1, A of a mux whose selects are C, D; key F = B C' + C D' + A C). Its sibling 22B-A-Q15 / 22A-A-Q15 are not used.
Avoided on purpose (C04 quiz / lesson): X=D2+D3 & Y=D1+D3, X=D1 & Y=D1+D2, X=D3 & Y=D0 (inputs C, D, C', 1), the lesson's
X=D1 & Y=D2+D3, and the boss/quiz bank items 23A-A-Q15, 24B-A-Q15, 25B-A-Q15, 24S-A-Q15.
Every table row and the key are recomputed from the circuit by brute force.
"""
import itertools
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_boolean as bl
import w_circuits as cx

lit = lambda pfx, new, old=None: cx.lit(pfx, new, old, kind="sel")


# ---------------------------------------------------------------- the worked circuit (verified)
def dec(a, b):
    return [int(2 * a + b == i) for i in range(4)]


def sel_of(a, b):
    d = dec(a, b)
    return (d[2], d[0] | d[1])                       # X = D2, Y = D0 + D1


ROWS = [(a, b) for a in (0, 1) for b in (0, 1)]
XY = [sel_of(a, b) for a, b in ROWS]
SEL = [2 * x + y for x, y in XY]
assert XY == [(0, 1), (0, 1), (1, 0), (0, 0)] and SEL == [1, 1, 2, 0] and 3 not in SEL
DATA = {0: lambda c, d: c, 1: lambda c, d: d, 2: lambda c, d: 1 - c, 3: lambda c, d: 1}
FN = lambda a, b, c, d: DATA[SEL[2 * a + b]](c, d)
FEXPR = r"\bar AD+A\bar B\bar C+ABC"
assert all(FN(*v) == bl.val(FEXPR, A=v[0], B=v[1], C=v[2], D=v[3]) for v in itertools.product((0, 1), repeat=4))
assert bl.equal(r"\bar A\bar BD+\bar ABD", r"\bar AD")
assert FN(0, 0, 1, 1) == FN(0, 1, 1, 1) == 1 and FN(0, 0, 0, 0) == 0 and FN(1, 0, 0, 1) == 1 and FN(1, 0, 1, 0) == 0

# OR gates after a decoder (the exam form)
G1 = [dec(a, b)[1] | dec(a, b)[3] for a, b in ROWS]          # D1 + D3
G2 = [dec(a, b)[2] | dec(a, b)[3] for a, b in ROWS]          # D2 + D3
assert G1 == [b for a, b in ROWS] and G2 == [a for a, b in ROWS]

# ---------------------------------------------------------------- exam: 22B-B-Q15
Q = BANK["22B-B-Q15"]
QE = {o["id"]: o["value"] for o in Q["options"]}
I = lambda c, d, a, b: [b, dec(a, b)[1] | dec(a, b)[3], 1, dec(a, b)[2] | dec(a, b)[3]][2 * c + d]
assert all(I(c, d, a, b) == [b, b, 1, a][2 * c + d] for a, b, c, d in itertools.product((0, 1), repeat=4))
FX = lambda a, b, c, d: I(c, d, a, b)
ok = [k for k, e in QE.items() if all(FX(*v) == bl.val(e.split("=")[1], A=v[0], B=v[1], C=v[2], D=v[3])
                                      for v in itertools.product((0, 1), repeat=4))]
assert ok == [Q["correctId"]] == ["a"]
assert bl.equal(r"\bar C\bar D B+\bar CDB+C\bar D\cdot1+CDA", r"B\bar C+C\bar D+AC")
assert bl.equal(r"C\bar D+ACD", r"C\bar D+AC")
REF = {"b": (0, 0, 0, 0), "c": (0, 0, 1, 0), "d": (1, 0, 0, 0)}                  # ABCD, one per wrong option
for k, v in REF.items():
    e = QE[k].split("=")[1]
    assert FX(*v) != bl.val(e, A=v[0], B=v[1], C=v[2], D=v[3]), k
assert [FX(*v) for v in REF.values()] == [0, 1, 0]
OPTS = [(o["id"], f'${o["value"]}$') for o in Q["options"]]

# ---------------------------------------------------------------- figures
ROWV = lambda f: [f(a, b) for a, b in ROWS]
TT = bl.tt("tt", ["A", "B"], [
    ("x", "$X$", [x for x, y in XY], True),
    ("y", "$Y$", [y for x, y in XY], True),
    ("s", "הנבחרת", ["$I_1$", "$I_1$", "$I_2$", "$I_0$"], True),
    ("v", "ערכה", ["$D$", "$D$", "$\\bar C$", "$C$"], True)], wi=70, wo=[80, 80, 140, 120])
TTV = bl.tt("tv", ["A", "B"], [
    ("x", "$X$", [x for x, y in XY], False),
    ("y", "$Y$", [y for x, y in XY], False),
    ("s", "הנבחרת", ["$I_1$", "$I_1$", "$I_2$", "$I_0$"], False),
    ("v", "ערכה", ["$D$", "$D$", "$\\bar C$", "$C$"], False)], wi=70, wo=[80, 80, 140, 120])
TTG = bl.tt("tg", ["A", "B"], [("g1", "$D_1+D_3$", G1, True), ("g2", "$D_2+D_3$", G2, True)], wi=70, wo=[200, 200])

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נחבר מפענח למרבב."),
    P("נבנה טבלה שמראה איזו כניסה של המרבב נבחרת בכל קלט, ומתוכה נכתוב את משוואת היציאה."),
    P("ובסוף נפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">G04 · רכיבי צירוף</div><h1>מפענח שמזין מרבב</h1>'
         '<p>טבלה של $AB$ אל $XY$ אל הכניסה הנבחרת.</p>', layout="title")

table = Scene("table", "הטבלה", [
    P("נתחיל במעגל. מפענח עם שתי כניסות, $A$ ו-$B$, וארבע יציאות.", say="נתחיל במעגל. מפענח עם שתי כניסות, אֵיי ובִּי, וארבע יציאות."),
    P("שני אותות, $X$ ו-$Y$, בנויים מהיציאות, והם קווי הבחירה של מרבב. $X$ הוא ה-MSB.",
      say="שני אותות, אִקְס ווַואי, בנויים מהיציאות, והם קווי הבחירה של מרבב. אִקְס הוא ה-אֶם אֶס בִּי.", do=show("c-1")),
    P("כאן $X$ הוא $D_2$, ו-$Y$ הוא $D_0$ ועוד $D_1$.", say="כאן אִקְס הוא דִּי שתיים, ווַואי הוא דִּי אפס ועוד דִּי אחת.", do=show("c-2")),
    P("הכניסות של המרבב הן $C$, $D$, $\\bar C$ ואחת.", say="הכניסות של המרבב הן סִי, דִּי, סִי בָּר ואחת.", do=show("c-3")),
    P("הכלי הוא טבלה של ארבע שורות, אחת לכל צירוף של $AB$.", say="הכלי הוא טבלה של ארבע שורות, אחת לכל צירוף של אֵיי בִּי."),
    P("אפס אפס: דולקת $D_0$. לכן $X$ אפס, ו-$Y$ אחת.", say="אפס אפס: דולקת דִּי אפס. לכן אִקְס אפס, ווַואי אחת.", do=show("tt-hd-x", "tt-hd-y", "tt-v-x-0", "tt-v-y-0", "tt-r-0")),
    P("אפס אחת: דולקת $D_1$, ושוב $X$ אפס ו-$Y$ אחת.", say="אפס אחת: דולקת דִּי אחת, ושוב אִקְס אפס ווַואי אחת.", do=hide("tt-r-0") + show("tt-v-x-1", "tt-v-y-1", "tt-r-1")),
    P("אחת אפס: דולקת $D_2$. אז $X$ אחת, ו-$Y$ אפס.", say="אחת אפס: דולקת דִּי שתיים. אז אִקְס אחת, ווַואי אפס.", do=hide("tt-r-1") + show("tt-v-x-2", "tt-v-y-2", "tt-r-2")),
    P("ואחת אחת: דולקת $D_3$, שאינה מחוברת לשום דבר. שניהם אפס.", say="ואחת אחת: דולקת דִּי שלוש, שאינה מחוברת לשום דבר. שניהם אפס.", do=hide("tt-r-2") + show("tt-v-x-3", "tt-v-y-3", "tt-r-3"), hold=0.3),
    P("עכשיו $XY$ כמספר בינארי אומר איזו כניסה נבחרת.", say="עכשיו אִקְס ווַואי כמספר בינארי אומרים איזו כניסה נבחרת.", do=hide("tt-r-3") + show("tt-hd-s", "tt-v-s-0", "tt-v-s-1", "tt-v-s-2", "tt-v-s-3")),
    P("אפס אחת היא $I_1$. אחת אפס היא $I_2$. ואפס אפס היא $I_0$.", say="אפס אחת היא אַיי אחת. אחת אפס היא אַיי שתיים. ואפס אפס היא אַיי אפס.", do=show("c-4")),
    P("ולבסוף כותבים את ערך הכניסה הנבחרת בכל שורה.", do=show("tt-hd-v", "tt-v-v-0", "tt-v-v-1", "tt-v-v-2", "tt-v-v-3"), hold=0.4),
], stage=TT,
   panel=st.card("c-1", "plain", "מפענח $AB$ ← $X,Y$ ← מרבב")
         + st.card("c-2", "plain", "$X=D_2$ ,  $Y=D_0+D_1$")
         + st.card("c-3", "plain", "$I_0=C,\\;I_1=D,\\;I_2=\\bar C,\\;I_3=1$")
         + st.card("c-4", "rule", "🔑 $XY$ כמספר בינארי = הכניסה הנבחרת"))

eq = Scene("eq", "משוואת היציאה", [
    P("מהטבלה כותבים את היציאה: לכל שורה, המינטרם של $AB$ כפול הכניסה שנבחרה.", say="מהטבלה כותבים את היציאה: לכל שורה, המינטרם של אֵיי בִּי כפול הכניסה שנבחרה.", do=show("e-0")),
    P("$\\bar A\\bar B$ כפול $D$, ועוד $\\bar A B$ כפול $D$, ועוד $A\\bar B$ כפול $\\bar C$, ועוד $AB$ כפול $C$.",
      say="אֵיי בָּר בִּי בָּר כפול דִּי, ועוד אֵיי בָּר בִּי כפול דִּי, ועוד אֵיי בִּי בָּר כפול סִי בָּר, ועוד אֵיי בִּי כפול סִי.", do=show("e-1")),
    P("שתי השורות הראשונות בוחרות את אותה כניסה, ולכן מצטרפות: $\\bar A$ כפול $D$.", say="שתי השורות הראשונות בוחרות את אותה כניסה, ולכן מצטרפות: אֵיי בָּר כפול דִּי.", do=show("e-2")),
    P("התוצאה: $F=\\bar A D+A\\bar B\\bar C+ABC$.", say="התוצאה: אֶף שווה אֵיי בָּר דִּי, ועוד אֵיי בִּי בָּר סִי בָּר, ועוד אֵיי בִּי סִי.", do=show("e-3")),
    P("שימו לב: הכניסה $I_3$, שהיא אחת, לא נבחרת אף פעם. לכן אין לה שום השפעה.", say="שימו לב: הכניסה אַיי שלוש, שהיא אחת, לא נבחרת אף פעם. לכן אין לה שום השפעה.", do=show("e-4")),
    P("זו המלכודת: מה שמחובר לכניסה שלא נבחרת, לא נכנס למשוואה, גם אם הוא נראה מסובך.", hold=0.4),
], stage='<div class="circ-stack">' + bl.steps("e", [
    "$F=\\sum m(AB)\\cdot I_{XY}$",
    "$\\bar A\\bar B D+\\bar A B D+A\\bar B\\bar C+AB C$",
    "$\\bar A\\bar B D+\\bar A B D=\\bar A D$",
    "$F=\\bar A D+A\\bar B\\bar C+ABC$",
    "$I_3$ ← אף שורה"], cls="sm") + "</div>",
   panel=st.card("g-1", "trap", "⚠️ כניסה שלא נבחרת לא משפיעה").replace(' h"', '"'))

orgate = Scene("orgate", "שערי OR אחרי המפענח", [
    P("במבחן הצורה קצת שונה: היציאות של המפענח עוברות דרך שערי OR, והתוצאה נכנסת ככניסות נתונים של המרבב.",
      say="במבחן הצורה קצת שונה: היציאות של המפענח עוברות דרך שערי אוֹר, והתוצאה נכנסת ככניסות נתונים של המרבב."),
    P("אז צריך לדעת מה נותן כל שער. נבדוק שער אחד שמחבר את $D_1$ עם $D_3$.", say="אז צריך לדעת מה נותן כל שער. נבדוק שער אחד שמחבר את דִּי אחת עם דִּי שלוש.", do=show("tg-hd-g1")),
    P("הוא אחת כשהקלט אפס אחת או אחת אחת. אלה בדיוק השורות שבהן $B$ הוא אחת.", say="הוא אחת כשהקלט אפס אחת או אחת אחת. אלה בדיוק השורות שבהן בִּי הוא אחת.", do=show("tg-v-g1-0", "tg-v-g1-1", "tg-v-g1-2", "tg-v-g1-3", "o-1")),
    P("ושער שמחבר את $D_2$ עם $D_3$ הוא אחת כש-$A$ הוא אחת.", say="ושער שמחבר את דִּי שתיים עם דִּי שלוש הוא אחת כשאֵיי הוא אחת.", do=show("tg-hd-g2", "tg-v-g2-0", "tg-v-g2-1", "tg-v-g2-2", "tg-v-g2-3", "o-2")),
    P("כלל אצבע: שער OR של יציאות הוא סכום מינטרמים. מאחדים מינטרמים ומפשטים.", do=show("o-3"), hold=0.4),
], stage=TTG,
   panel=st.card("o-1", "ex", "$D_1+D_3=\\bar AB+AB=B$")
         + st.card("o-2", "ex", "$D_2+D_3=A\\bar B+AB=A$")
         + st.card("o-3", "rule", "🔑 OR של יציאות = סכום מינטרמים"))

STEM = f'<div class="qstem"><span class="qid">{Q["id"]}</span>איזו מהמשוואות מתארת נכון את המעגל הבא?</div>'
exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: איזו משוואה מתארת נכון את המעגל? זה המעגל.", do=show("q-opts")),
    P("הפעם קווי הבחירה של המרבב הם $C$ ו-$D$, וכניסות הנתונים באות מהמפענח של $AB$.", say="הפעם קווי הבחירה של המרבב הם סִי ודִּי, וכניסות הנתונים באות מהמפענח של אֵיי בִּי."),
    P("הכניסה הראשונה, שבחירה אפס אפס, מחוברת ישר ל-$B$.", say="הכניסה הראשונה, שבחירה אפס אפס, מחוברת ישר לבִּי.", do=show("x-0")),
    P("השנייה מקבלת שער OR של $D_1$ ו-$D_3$. כבר ראינו: זה $B$.", say="השנייה מקבלת שער אוֹר של דִּי אחת ודִּי שלוש. כבר ראינו: זה בִּי.", do=show("x-1")),
    P("השלישית מחוברת לאחת קבועה.", do=show("x-2")),
    P("והרביעית מקבלת שער OR של $D_2$ ו-$D_3$. זה $A$.", say="והרביעית מקבלת שער אוֹר של דִּי שתיים ודִּי שלוש. זה אֵיי.", do=show("x-3")),
    P("עכשיו מכפילים כל כניסה במינטרם של $C$ ו-$D$ שבוחר אותה.", say="עכשיו מכפילים כל כניסה במינטרם של סִי ודִּי שבוחר אותה.", do=show("x-4")),
    P("שתי הראשונות הן $B$ כפול $\\bar C$, בשני הערכים של $D$.", say="שתי הראשונות הן בִּי כפול סִי בָּר, בשני הערכים של דִּי.", do=show("x-5")),
    P("נשארו $C\\bar D$ ועוד $A C D$. ומכיוון ש-$\\bar D+AD$ שווה $\\bar D+A$, זה $C\\bar D+AC$.",
      say="נשארו סִי דִּי בָּר, ועוד אֵיי סִי דִּי. ומכיוון שדִּי בָּר ועוד אֵיי דִּי שווה דִּי בָּר ועוד אֵיי, זה סִי דִּי בָּר ועוד אֵיי סִי.", do=show("x-6", "q-ok-a")),
    P("בדיקה מהירה של האחרות. תשובה אחת מכילה את $\\bar A\\bar C$. נציב אפס בכל המשתנים.", say="בדיקה מהירה של האחרות. תשובה אחת מכילה את אֵיי בָּר סִי בָּר. נציב אפס בכל המשתנים.", do=show("q-x-b", "q-n-b")),
    P("הכניסה שנבחרת היא $B$, כלומר אפס, אבל $\\bar A\\bar C$ הוא אחת. נפסלה.", say="הכניסה שנבחרת היא בִּי, כלומר אפס, אבל אֵיי בָּר סִי בָּר הוא אחת. נפסלה."),
    P("אחרת מכילה את $CD$ במקום $C\\bar D$. ב-$A$ אפס, $C$ אחת ו-$D$ אפס, המרבב נותן אחת, והיא נותנת אפס.",
      say="אחרת מכילה את סִי דִּי במקום סִי דִּי בָּר. באֵיי אפס, סִי אחת ודִּי אפס, המרבב נותן אחת, והיא נותנת אפס.", do=show("q-x-c", "q-n-c")),
    P("והאחרונה מכילה את $A\\bar C$. נציב $A$ אחת והשאר אפס: הכניסה הנבחרת היא $B$, אפס.", say="והאחרונה מכילה את אֵיי סִי בָּר. נציב אֵיי אחת והשאר אפס: הכניסה הנבחרת היא בִּי, אפס.", do=show("q-x-d", "q-n-d"), hold=0.4),
], stage='<div class="circ-stack">' + st.raster("fig", "images/exams/22B-B-Q15.png", 640, (2170, 1060))
         + bl.steps("x", [
             "$I_0=B$",
             "$I_1=D_1+D_3=B$",
             "$I_2=1$",
             "$I_3=D_2+D_3=A$",
             "$F=\\bar C\\bar D\\cdot B+\\bar C D\\cdot B+C\\bar D\\cdot 1+CD\\cdot A$",
             "$=B\\bar C+C\\bar D+ACD$",
             "$=B\\bar C+C\\bar D+AC$"], cls="sm") + "</div>",
   panel=STEM + st.options("q", OPTS, notes={"b": "$ABCD=0000$", "c": "$ABCD=0010$", "d": "$ABCD=1000$"}))

recap = Scene("recap", "סיכום", [
    P("לסיכום: בונים טבלה של ארבע שורות, לפי $AB$.", say="לסיכום: בונים טבלה של ארבע שורות, לפי אֵיי בִּי.", do=show("r-1")),
    P("בכל שורה: איזו יציאה דולקת, מה $XY$, איזו כניסה נבחרת, ומה ערכה.", say="בכל שורה: איזו יציאה דולקת, מה אִקְס ווַואי, איזו כניסה נבחרת, ומה ערכה.", do=show("r-2")),
    P("היציאה היא סכום של מינטרם $AB$ כפול הכניסה הנבחרת.", say="היציאה היא סכום של מינטרם אֵיי בִּי כפול הכניסה הנבחרת.", do=show("r-3")),
    P("ושער OR אחרי המפענח הוא סכום מינטרמים. כניסה שלא נבחרת לא משפיעה. נתראה.", say="ושער אוֹר אחרי המפענח הוא סכום מינטרמים. כניסה שלא נבחרת לא משפיעה. נתראה.", do=show("r-4"), hold=0.6),
], stage=TTV.replace('<table', '<table style="transform:scale(.9)"', 1),
   panel=st.card("r-1", "plain", "טבלה: שורה לכל $AB$")
         + st.card("r-2", "plain", "$AB\\to XY\\to I\\to$ ערך")
         + st.card("r-3", "rule", "🔑 $F=\\sum m(AB)\\cdot I$")
         + st.card("r-4", "rule", "🔑 OR של יציאות = סכום מינטרמים"))

VIDEO = Video("G04", "circuits", "מפענח שמזין מרבב", [title, table, eq, orgate, exam, recap], bank={"22B-B-Q15": "a"})
cx.check_says(VIDEO)

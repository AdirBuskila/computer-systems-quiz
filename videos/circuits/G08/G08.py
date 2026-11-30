# -*- coding: utf-8 -*-
"""G08 · בוס: שאלות מבחן אמיתיות — boss walkthrough (build: tools/video/vid.py G08).

Source: courses/circuits/C08.js (boss; goal: solve real mux / decoder / multiplier / shift-register questions without hints).
Walkthrough of three bank questions that no quiz or boss item of the course uses:
  1. 24S-A-Q14 (figure; 8:1 mux ABC with inputs D, D, 1, 1, 0, 0, not D, 1; key F = B D' + A' D + C B).
  2. 22B-A-Q16 (4-bit unsigned times 29 = [11101]_2; key 3 HA, 7 FA, 9 outputs). Text question, a shortened stem is shown.
  3. 22B-A-Q9 (figure; 3 flip-flops, D2 = (not Q2) xor Q0, state [0,1,1], what was it 8 rises ago; key [1,1,0]).
The plan has no circuits rows, so the three were picked by topic: a mux with D inputs, a multiplier count, a shift register.
Left unused on purpose: the boss items themselves (25B-A-Q14/15/16, 24S-A-Q15, 25A-A-Q9, 25B-A-Q9), the level quiz items and
their twins (24B-A-Q9 = 22B-A-Q9 is the same question; it is used only here, G07 uses 22A-A-Q9). Every verdict and every number
below is computed (mux truth table, mplan / mult.py, simulation of the register).
"""
import itertools
import re
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_boolean as bl
import w_circuits as cx
from mult import mult

# ---------------------------------------------------------------- question 1: 24S-A-Q14
Q1 = BANK["24S-A-Q14"]
QE = {o["id"]: o["value"] for o in Q1["options"]}
Dv, Dn = (lambda d: d), (lambda d: 1 - d)
I8 = [Dv, Dv, lambda d: 1, lambda d: 1, lambda d: 0, lambda d: 0, Dn, lambda d: 1]
F1 = lambda a, b, c, d: I8[4 * a + 2 * b + c](d)
ok = [k for k, e in QE.items() if all(F1(*v) == bl.val(e.split("=")[1], A=v[0], B=v[1], C=v[2], D=v[3])
                                      for v in itertools.product((0, 1), repeat=4))]
assert ok == [Q1["correctId"]] == ["a"]
# the four groups of two inputs (the select pair AB decides the group)
assert [F1(0, 0, c, d) for c in (0, 1) for d in (0, 1)] == [0, 1, 0, 1]                    # AB=00: D
assert [F1(0, 1, c, d) for c in (0, 1) for d in (0, 1)] == [1, 1, 1, 1]                    # AB=01: 1
assert [F1(1, 0, c, d) for c in (0, 1) for d in (0, 1)] == [0, 0, 0, 0]                    # AB=10: 0
assert [F1(1, 1, c, d) for c in (0, 1) for d in (0, 1)] == [1, 0, 1, 1]                    # AB=11: D' if C=0, 1 if C=1
KEY = r"B\bar D+\bar AD+CB"
assert bl.equal(r"\bar A\bar BD+\bar AB+AB(\bar D+C)", KEY)
for ab in itertools.product((0, 1), repeat=2):                                              # the key group by group
    for c, d in itertools.product((0, 1), repeat=2):
        assert bl.val(KEY, A=ab[0], B=ab[1], C=c, D=d) == F1(ab[0], ab[1], c, d)
REF1 = {"b": (1, 0, 1, 0), "c": (1, 0, 0, 0), "d": (0, 0, 1, 0)}                           # ABCD refuting each wrong option
for k, v in REF1.items():
    assert F1(*v) != bl.val(QE[k].split("=")[1], A=v[0], B=v[1], C=v[2], D=v[3]), k
OPTS1 = [(o["id"], f'${o["value"]}$') for o in Q1["options"]]

# ---------------------------------------------------------------- question 2: 22B-A-Q16
Q2 = BANK["22B-A-Q16"]
PL, HA2, FA2, OUT2 = cx.mplan(4, 29)
assert (HA2, FA2, OUT2) == mult(4, 29) == (3, 7, 9) and 29 == 0b11101 and [i for i in range(5) if 29 >> i & 1] == [0, 2, 3, 4]
assert 4 * 4 - 9 == 7 and (29 * 15).bit_length() == 9 and 29 * 15 == 435 and 256 <= 435 < 512
nums = lambda o: tuple(int(x) for x in re.findall(r"\d+", o["value"]))
NUM = {o["id"]: nums(o) for o in Q2["options"]}
assert [k for k, v in NUM.items() if v == (3, 7, 9)] == [Q2["correctId"]] == ["a"]
assert {k for k, v in NUM.items() if v[2] == 9} == {"a", "b", "c"} and {k for k, v in NUM.items() if v[1] == 7} == {"a", "d"}
OPTS2 = [(o["id"], o["value"]) for o in Q2["options"]]
M2 = cx.mcols("mq", 4, 29)

# ---------------------------------------------------------------- question 3: 22B-A-Q9
Q3 = BANK["22B-A-Q9"]
fb = lambda q: (1 - q[0]) ^ q[2]                               # state [Q2,Q1,Q0]; D2 = (not Q2) xor Q0
CY = [[0, 1, 1]]
for _ in range(7):
    CY.append(cx.step(CY[-1], fb))
assert CY == [[0, 1, 1], [0, 0, 1], [0, 0, 0], [1, 0, 0], [0, 1, 0], [1, 0, 1], [1, 1, 0], [0, 1, 1]]
assert len({tuple(s) for s in CY[:7]}) == 7 and CY[7] == CY[0] and 8 % 7 == 1
PREV = cx.back([0, 1, 1], fb)
assert PREV == [1, 1, 0] and cx.run(PREV, fb, 8) == [0, 1, 1] == cx.run(PREV, fb, 1 + 7)
OPT3 = {o["id"]: [int(x) for x in re.findall(r"\d", o["value"].split("=")[1])] for o in Q3["options"]}
assert [k for k, v in OPT3.items() if v == PREV] == [Q3["correctId"]] == ["a"]
OPTS3 = [(o["id"], f'${o["value"]}$') for o in Q3["options"]]
SEQ = cx.seq("sq", CY, ["Q_2", "Q_1", "Q_0"])

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("זה שלב הבוס של רכיבי הצירוף. נפתור שלוש שאלות אמיתיות מהמבחנים, בלי רמזים."),
    P("מרבב עם כניסות $D$, מכפל בקבוע, ואוגר הזזה.", say="מרבב עם כניסות דִּי, מכפל בקבוע, ואוגר הזזה."),
    P("לכל שאלה נבחר שיטה, ונראה איך מגיעים לתשובה ואיך פוסלים את השאר.", hold=0.4),
], stage='<div class="kicker">G08 · רכיבי צירוף</div><h1>בוס: שאלות מבחן אמיתיות</h1>'
         '<p>מרבב, מכפל ואוגר הזזה, כמו במבחן.</p>', layout="title")

tools = Scene("tools", "ארגז הכלים", [
    P("קודם, רשימת בדיקה. במרבב: קודם קווי הבחירה קובעים כניסה, ורק אחר כך מציבים.", do=show("t-1")),
    P("במכפל: יציאות לפי המכפלה הגדולה ביותר, ומחברים מלאים הם סיביות נכנסות פחות יציאות.", do=show("t-2")),
    P("באוגר הזזה: מוצאים את המחזור, ולוקחים את מספר העליות מודולו אורך המחזור.", do=show("t-3")),
    P("ובכל שאלה: מי שפוסל תשובה בהצבה אחת חוסך זמן.", do=show("t-4"), hold=0.4),
], stage='<div class="circ-stack"><div class="circ-big">$F=\\sum m_i\\cdot I_i$</div>'
         '<div class="circ-big">$FA=\\text{in}-\\text{out}$</div><div class="circ-big">$N\\bmod L$</div></div>',
   panel=st.card("t-1", "rule", "🔑 מרבב: קודם הכניסה הנבחרת")
         + st.card("t-2", "rule", "🔑 מכפל: יציאות, ואז FA")
         + st.card("t-3", "rule", "🔑 אוגר: מחזור ומודולו")
         + st.card("t-4", "plain", "פסילה בהצבה אחת"))

STEM1 = f'<div class="qstem"><span class="qid">{Q1["id"]}</span>איזו מהמשוואות מתארת נכון את המעגל הבא?</div>'
q1 = Scene("q1", "שאלה 1: מרבב", [
    P("שאלה ראשונה: מרבב עם שמונה כניסות, ואיזו משוואה מתארת אותו.", do=show("q-opts")),
    P("הכניסות הן: $D$, $D$, אחת, אחת, אפס, אפס, $\\bar D$, אחת.", say="הכניסות הן: דִּי, דִּי, אחת, אחת, אפס, אפס, דִּי בָּר, אחת.", do=show("x-0")),
    P("נקבץ לפי $AB$, כל קבוצה היא שתי כניסות, לפי $C$.", say="נקבץ לפי אֵיי בִּי, כל קבוצה היא שתי כניסות, לפי סִי.", do=show("x-1")),
    P("אפס אפס: שתי כניסות $D$, ולכן $\\bar A\\bar B D$.", say="אפס אפס: שתי כניסות דִּי, ולכן אֵיי בָּר בִּי בָּר דִּי.", do=show("x-2")),
    P("אפס אחת: שתי אחדות, ולכן $\\bar A B$.", say="אפס אחת: שתי אחדות, ולכן אֵיי בָּר בִּי.", do=show("x-3")),
    P("אחת אפס: שני אפסים, ולכן כלום.", do=show("x-4")),
    P("אחת אחת: כש-$C$ אפס, $\\bar D$. כש-$C$ אחת, אחת. זה $AB$ כפול $\\bar D$ ועוד $C$.", say="אחת אחת: כשסִי אפס, דִּי בָּר. כשסִי אחת, אחת. זה אֵיי בִּי, כפול דִּי בָּר ועוד סִי.", do=show("x-5")),
    P("עכשיו נבדוק את התשובות, קבוצה אחרי קבוצה. מתחילים באפשרות הראשונה.", do=show("x-6", "q-ok-a")),
    P("אפס אפס: מהמשוואה נשאר $\\bar A D$, שזה $D$. מסכים. אפס אחת: מופיע $B\\bar D$ ו-$\\bar A D$, ואחד מהם תמיד אחת.",
      say="אפס אפס: מהמשוואה נשאר אֵיי בָּר דִּי, שזה דִּי. מסכים. אפס אחת: מופיעים בִּי דִּי בָּר ואֵיי בָּר דִּי, ואחד מהם תמיד אחת."),
    P("אחת אפס: כל המחוברים אפס. אחת אחת: $\\bar D$ ועוד $C$, בדיוק כמו במעגל. נכונה.", say="אחת אפס: כל המחוברים אפס. אחת אחת: דִּי בָּר ועוד סִי, בדיוק כמו במעגל. נכונה.", do=show("q-n-a")),
    P("ובמבחן אפשר לפסול בהצבה. $C\\bar B$ באפשרות השנייה: נציב $A$ אחת, $B$ אפס, $C$ אחת. המעגל נותן אפס, והביטוי אחת.",
      say="ובמבחן אפשר לפסול בהצבה. סִי בִּי בָּר באפשרות השנייה: נציב אֵיי אחת, בִּי אפס, סִי אחת. המעגל נותן אפס, והביטוי אחת.", do=show("q-x-b", "q-n-b")),
    P("בשלישית, $A\\bar D$ עם $A$ אחת, $B$ אפס ו-$D$ אפס נותן אחת, אבל המעגל נותן אפס.", say="בשלישית, אֵיי דִּי בָּר עם אֵיי אחת, בִּי אפס ודִּי אפס נותן אחת, אבל המעגל נותן אפס.", do=show("q-x-c", "q-n-c")),
    P("וברביעית, $\\bar A C$ עם הכול אפס חוץ מ-$C$ נותן אחת, אבל המעגל נותן אפס. נפסלה.", say="וברביעית, אֵיי בָּר סִי עם הכול אפס חוץ מסִי נותן אחת, אבל המעגל נותן אפס. נפסלה.", do=show("q-x-d", "q-n-d"), hold=0.4),
], stage='<div class="circ-row">' + st.raster("fig", "images/exams/24S-A-Q14.png", 440, (1650, 1290))
         + bl.steps("x", [
             "$I=D,D,1,1,0,0,\\bar D,1$",
             "קבוצות לפי $AB$",
             "$00:\\;\\bar A\\bar B D$",
             "$01:\\;\\bar A B$",
             "$10:\\;0$",
             "$11:\\;AB(\\bar D+C)$",
             "$F=\\bar AD+B\\bar D+BC$"], cls="sm") + "</div>",
   panel='<div class="bl-q">' + STEM1 + st.options("q", OPTS1, notes={"a": "✓", "b": "$1010$", "c": "$1000$", "d": "$0010$"}) + "</div>")

STEM2 = ('<div class="qstem"><span class="qid">' + Q2["id"] + '</span>מכפל מ-HA ומ-FA, כמה שפחות רכיבים, כופל מספר unsigned '
         'בן $4$ סיביות ב-$29=[11101]_2$. מה נכון?</div>')
q2 = Scene("q2", "שאלה 2: מכפל", [
    P("שאלה שנייה: מכפל מספר בן ארבע סיביות בעשרים ותשע. כמה HA, כמה FA, וכמה יציאות?", say="שאלה שנייה: מכפל מספר בן ארבע סיביות בעשרים ותשע. כמה אֵיי אֵייץ', כמה אֶף אֵיי, וכמה יציאות?", do=show("p-opts")),
    P("עשרים ותשע בבינארי הוא אחת אחת אחת אפס אחת. ארבע סיביות דולקות, ארבע שורות.", do=show("y-1")),
    P("סיביות נכנסות: ארבע כפול ארבע, שש עשרה.", do=show("y-1")),
    P("המכפלה הגדולה ביותר: עשרים ותשע כפול חמש עשרה, ארבע מאות שלושים וחמש.", do=show("y-3")),
    P("זה בין מאתיים חמישים ושש לחמש מאות ואחת עשרה, ולכן תשע יציאות.", do=show("y-3")),
    P("תשע יציאות משאירות שלוש אפשרויות. שאר האפשרויות עם שמונה יציאות נפסלות.", do=show("p-x-d", "p-x-e", "p-x-f")),
    P("מחברים מלאים: שש עשרה פחות תשע, שבעה. מהשלוש שנשארו, רק אחת עם שבעה.", do=show("y-5", "p-x-b", "p-x-c", "p-ok-a")),
    P("בציור: שלושה חצאי מחברים ושבעה מחברים מלאים. מסכים.", do=show(*[f"mq-op-{j}" for j in range(9)], *[f"mq-cd-{j}" for j in range(9)], *[f"mq-ou-{j}" for j in range(9)]), hold=0.4),
], stage='<div class="circ-stack">' + M2.replace('class="circ-mcols"', 'class="circ-mcols" style="zoom:.74"')
         + st.card("y-1", "plain", "$29=[11101]_2$ ← 4 שורות").replace('class="card plain h"', 'class="card plain h"')
         + st.card("y-3", "plain", "$29\\cdot15=435$ , $256\\le435<512$ ← 9 יציאות")
         + st.card("y-5", "rule", "🔑 FA $=16-9=7$") + "</div>",
   panel='<div class="bl-q">' + STEM2 + st.options("p", OPTS2) + "</div>")

STEM3 = ('<div class="qstem"><span class="qid">' + Q3["id"] + '</span>שלושה דלגלגים, $D_2=\\bar Q_2\\oplus Q_0$. מצב $[0,1,1]$. '
         'מה היה לפני $8$ עליות?</div>')
q3 = Scene("q3", "שאלה 3: אוגר הזזה", [
    P("שאלה שלישית: אוגר הזזה של שלושה דלגלגים. המצב עכשיו אפס אחת אחת. מה היה לפני שמונה עליות?", do=show("o-opts")),
    P("שמונה עליות אחורה הן הרבה. נחפש מחזור.", do=show("sq-r-0")),
    P("המשוב הוא $Q_2$ מהופך קסור $Q_0$. מאפס אחת אחת מקבלים אפס אפס אחת.", say="המשוב הוא קְיוּ שתיים מהופך, קְסוֹר קְיוּ אפס. מאפס אחת אחת מקבלים אפס אפס אחת.", do=show("sq-r-1")),
    P("אחר כך אפס אפס אפס, אחת אפס אפס, אפס אחת אפס.", do=show("sq-r-2", "sq-r-3", "sq-r-4")),
    P("אחר כך אחת אפס אחת, אחת אחת אפס, ואחרי שבע עליות חזרנו לאפס אחת אחת.", do=show("sq-r-5", "sq-r-6", "sq-r-7")),
    P("המחזור באורך שבע. שמונה עליות אחורה הן כמו עלייה אחת אחורה, כי שמונה מודולו שבע הוא אחת.", do=show("w-1")),
    P("עלייה אחת אחורה: המצב שלפני אפס אחת אחת הוא השורה שלפני האחרונה בטבלה, אחת אחת אפס.", do=show("sq-hl-6", "w-2", "o-ok-a")),
    P("בדיקה קדימה: מאחת אחת אפס, המשוב הוא אפס קסור אפס, אפס. מקבלים אפס אחת אחת. נכון.", say="בדיקה קדימה: מאחת אחת אפס, המשוב הוא אפס קְסוֹר אפס, אפס. מקבלים אפס אחת אחת. נכון.", do=show("w-3")),
    P("שאר האפשרויות הן מצבים אחרים במחזור, שמתאימים למספר אחר של עליות לאחור.", do=show("o-x-b", "o-x-d", "o-x-c", "o-x-e"), hold=0.4),
], stage='<div class="circ-stack">' + st.raster("fig3", "images/exams/22B-A-Q9.png", 700, (2140, 400))
         + '<div class="circ-row" style="gap:20px">' + SEQ.replace('class="circ-seq"', 'class="circ-seq" style="zoom:.78"')
         + '<div class="circ-stack" style="width:420px">' + st.card("w-1", "rule", "🔑 $8\\bmod7=1$")
         + st.card("w-2", "plain", "אחורה: $[1,1,0]$")
         + st.card("w-3", "plain", "$[1,1,0]\\to[0,1,1]$") + "</div></div></div>",
   panel='<div class="bl-q">' + STEM3 + st.options("o", OPTS3) + "</div>")

recap = Scene("recap", "סיכום", [
    P("לסיכום: במרבב קודם הכניסה הנבחרת, ורק אחר כך מציבים. מקבצים לפי קווי הבחירה ופוסלים בהצבה.", do=show("r-1")),
    P("במכפל: יציאות לפי המכפלה הגדולה, ומחברים מלאים הם נכנסות פחות יציאות. כך פוסלים כמעט כל תשובה.", do=show("r-2")),
    P("באוגר הזזה: מחזור, ומספר עליות מודולו אורך המחזור, גם אחורה.", do=show("r-3")),
    P("זה סוף הקורס. בהצלחה במבחן!", hold=0.6),
], stage='<div class="circ-stack"><div class="circ-big">$F=\\sum m_i\\cdot I_i$</div><div class="circ-big">$FA=\\text{in}-\\text{out}$</div>'
         '<div class="circ-big">$N\\bmod L$</div></div>',
   panel=st.card("r-1", "rule", "🔑 מרבב: הכניסה הנבחרת, פסילה בהצבה")
         + st.card("r-2", "rule", "🔑 מכפל: יציאות ואז FA")
         + st.card("r-3", "rule", "🔑 אוגר: מחזור ומודולו"))

VIDEO = Video("G08", "circuits", "בוס: שאלות מבחן אמיתיות", [title, tools, q1, q2, q3, recap],
              bank={"24S-A-Q14": "a", "22B-A-Q16": "a", "22B-A-Q9": "a"})
cx.check_says(VIDEO)

# -*- coding: utf-8 -*-
"""G06 · מכפל בקבוע מ-HA ומ-FA — video script (build: tools/video/vid.py G06).

Source: courses/circuits/C06.js (goal: count HA, FA and outputs of a circuit that multiplies an unsigned number by a constant).
Exam part: bank 23A-A-Q16 (4-bit unsigned number times 23 = [10111]_2; key: 4 HA, 7 FA, 9 outputs). No figure (text question).
Its same-constant relatives 23B-B-Q16 / 24B-A-Q16 (5 bits, K = 23) differ in width and are not used here.
Avoided on purpose (C06 quiz + boss): 4-bit x 9, 4-bit x 5, 5-bit x 21, 5-bit x 13, 5-bit x 25, 4-bit x 15, 4-bit x 27 (boss),
and the lesson's own 3-bit x 7 and 3-bit x 17. Worked instead: 3-bit x 11 (column by column), 4-bit x 17 (no components at all:
the "n + bits(K)" trap) and the exam item 4-bit x 23. Every column plan is computed by w_circuits.mplan and checked against
the course's mult.py (HA, FA, outputs), and against "FA = incoming bits - outputs".
"""
import re
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_circuits as cx
from mult import mult

# ---------------------------------------------------------------- numbers (verified)
PL1, HA1, FA1, OUT1 = cx.mplan(3, 11)                                  # 3-bit x 11 = [1011]
assert (HA1, FA1, OUT1) == mult(3, 11) == (3, 2, 7)
assert [(c["base"], c["cin"], c["ops"], c["cout"]) for c in PL1] == [
    (1, 0, [], 0), (2, 0, ["HA"], 1), (2, 1, ["FA"], 1), (2, 1, ["FA"], 1), (1, 1, ["HA"], 1), (1, 1, ["HA"], 1), (0, 1, [], 0)]
assert 11 == 0b1011 and [i for i in range(4) if 11 >> i & 1] == [0, 1, 3]
assert (11 * 7).bit_length() == 7 and 77 < 128 and 77 >= 64
assert 3 * 3 - 7 == 2                                                   # FA = incoming bits - outputs
PL2, HA2, FA2, OUT2 = cx.mplan(4, 17)                                  # 4-bit x 17: nothing overlaps
assert (HA2, FA2, OUT2) == mult(4, 17) == (0, 0, 8) and (17 * 15).bit_length() == 8 and 255 == 17 * 15
assert 4 + (17).bit_length() == 9 != OUT2                              # the trap: n + bits(K)
PL3, HA3, FA3, OUT3 = cx.mplan(4, 23)                                  # the exam item
assert (HA3, FA3, OUT3) == mult(4, 23) == (4, 7, 9) and (23 * 15).bit_length() == 9 and 23 * 15 == 345
assert 23 == 0b10111 and [i for i in range(5) if 23 >> i & 1] == [0, 1, 2, 4] and 4 * 4 - 9 == 7 and 256 <= 345 < 512

Q = BANK["23A-A-Q16"]
nums = lambda o: tuple(int(x) for x in re.findall(r"\d+", o["value"]))
assert [o["id"] for o in Q["options"] if nums(o) == (HA3, FA3, OUT3)] == [Q["correctId"]] == ["a"]
OPT_NUMS = {o["id"]: nums(o) for o in Q["options"]}
assert {k for k, v in OPT_NUMS.items() if v[2] == 9} == {"a", "c", "e"} and {k for k, v in OPT_NUMS.items() if v[1] == 7} == {"a", "b"}
assert {k for k, v in OPT_NUMS.items() if v[2] == 9 and v[1] == 7} == {"a"}
OPTS = [(o["id"], o["value"]) for o in Q["options"]]

# ---------------------------------------------------------------- figures
M1 = cx.mcols("m1", 3, 11)
M2 = cx.mcols("m2", 4, 17)
M3 = cx.mcols("mx", 4, 23)

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נספור רכיבים במעגל שכופל מספר בקבוע."),
    P("נלמד לספור כמה חצאי מחברים, כמה מחברים מלאים וכמה יציאות יש."),
    P("ובסוף נפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">G06 · רכיבי צירוף</div><h1>מכפל בקבוע מ-HA ומ-FA</h1>'
         '<p>לספור HA, FA ויציאות במעגל שכופל מספר unsigned בקבוע.</p>', layout="title")

idea = Scene("idea", "כפל הוא סכום של הזזות", [
    P("כפל במספר קבוע הוא סכום של עותקים מוזזים של המספר."),
    P("נכפול מספר בן שלוש סיביות, $A$, באחת עשרה.", say="נכפול מספר בן שלוש סיביות, אֵיי, באחת עשרה.", do=show("i-1")),
    P("אחת עשרה בבינארי היא אחת אפס אחת אחת. שלוש סיביות דולקות: מקומות אפס, אחת ושלוש.", do=show("i-2")),
    P("לכן $11A$ הוא $A$ ועוד פעמיים $A$ ועוד שמונה $A$.", say="לכן אחת עשרה אֵיי הוא אֵיי, ועוד פעמיים אֵיי, ועוד שמונה אֵיי.", do=show("i-3")),
    P("כל עותק הוא שורה של שלוש סיביות, מוזזת שמאלה לפי מקום הסיבית.", do=show("i-4")),
    P("בציור, כל עמודה היא מיקום, ובכל עמודה יש נקודה לכל סיבית שנופלת בה.", do=show("i-5")),
    P("בעמודה אפס יש סיבית אחת. בעמודה אחת, שתיים. ובעמודות שתיים ושלוש גם שתיים.", hold=0.3),
    P("ובעמודות ארבע וחמש, סיבית אחת בכל אחת.", hold=0.4),
], stage=M1,
   panel=st.card("i-1", "plain", "$A$ (3 סיביות) $\\times 11$")
         + st.card("i-2", "plain", "$11=[1011]_2$ ← הזזות $0,1,3$")
         + st.card("i-3", "plain", "$11A=A+2A+8A$")
         + st.card("i-4", "plain", "3 שורות × 3 סיביות = 9 סיביות נכנסות")
         + st.card("i-5", "rule", "🔑 סופרים סיביות בכל עמודה"))

walk = Scene("walk", "עמודה אחרי עמודה", [
    P("עכשיו מצמצמים עמודה אחרי עמודה, מימין לשמאל. הכלל פשוט."),
    P("סיבית אחת בעמודה היא יציאה. שתי סיביות: חצי מחבר. שלוש סיביות או יותר: מחבר מלא.", do=show("w-1")),
    P("מחבר מלא מחליף שלוש סיביות בסיבית אחת, ושולח נשא לעמודה שמשמאל. חצי מחבר מחליף שתיים באחת, וגם שולח נשא.", do=show("w-2")),
    P("עמודה אפס: סיבית אחת. היא יציאה.", do=show("m1-ou-0")),
    P("עמודה אחת: שתי סיביות. חצי מחבר, ונשא אחד לעמודה הבאה.", do=show("m1-op-1", "m1-ou-1", "m1-cd-2")),
    P("עמודה שתיים: שתי סיביות ועוד הנשא, שלוש. מחבר מלא, ושוב נשא.", do=show("m1-op-2", "m1-ou-2", "m1-cd-3")),
    P("עמודה שלוש: גם כן שתיים ועוד נשא. מחבר מלא.", do=show("m1-op-3", "m1-ou-3", "m1-cd-4")),
    P("עמודה ארבע: סיבית אחת ועוד נשא. שתיים, חצי מחבר.", do=show("m1-op-4", "m1-ou-4", "m1-cd-5")),
    P("עמודה חמש: שוב סיבית ועוד נשא, חצי מחבר.", do=show("m1-op-5", "m1-ou-5", "m1-cd-6")),
    P("ובעמודה שש יש רק את הנשא האחרון. הוא היציאה האחרונה.", do=show("m1-ou-6")),
    P("הספירה: שלושה חצאי מחברים, שני מחברים מלאים, ושבע יציאות.", do=show("w-3"), hold=0.4),
], stage=M1,
   panel=st.card("w-1", "rule", "🔑 1 ← יציאה · 2 ← HA · 3+ ← FA")
         + st.card("w-2", "plain", "FA: 3 ← 1 + נשא. HA: 2 ← 1 + נשא")
         + st.card("w-3", "ex", "3 HA , 2 FA , 7 יציאות"))

quick = Scene("quick", "בדיקות מהירות", [
    P("אפשר לבדוק את הספירה בלי לצייר את כל העמודות."),
    P("מספר היציאות הוא מספר הסיביות של המכפלה הגדולה ביותר, כש-$A$ הכי גדול.", say="מספר היציאות הוא מספר הסיביות של המכפלה הגדולה ביותר, כשאֵיי הכי גדול.", do=show("q-1")),
    P("$A$ בן שלוש סיביות, ולכן הערך הגדול ביותר שלו הוא שבע. שבע כפול אחת עשרה הוא שבעים ושבע.", say="אֵיי בן שלוש סיביות, ולכן הערך הגדול ביותר שלו הוא שבע. שבע כפול אחת עשרה הוא שבעים ושבע.", do=show("q-2")),
    P("שבעים ושבע הוא בין שישים וארבע למאה עשרים ושמונה, ולכן הוא צריך שבע סיביות.", do=show("q-3")),
    P("ומספר המחברים המלאים הוא הסיביות שנכנסות, פחות היציאות. תשע פחות שבע, שניים.", do=show("q-4")),
    P("כי כל מחבר מלא מקטין את מספר הסיביות באחת, וחצי מחבר לא מקטין בכלל.", hold=0.4),
], stage='<div class="circ-stack">' + M1.replace('class="circ-mcols"', 'class="circ-mcols" style="zoom:.8"') + "</div>",
   panel=st.card("q-1", "rule", "🔑 יציאות = סיביות של $K\\cdot(2^n-1)$")
         + st.card("q-2", "plain", "$11\\cdot 7=77$")
         + st.card("q-3", "plain", "$64\\le77<128$ ← 7 יציאות")
         + st.card("q-4", "rule", "🔑 FA = סיביות נכנסות − יציאות $=9-7=2$"))

trap = Scene("trap", "המלכודת", [
    P("מלכודת נפוצה: לחשוב שמספר היציאות הוא $n$ ועוד מספר הסיביות של $K$.", say="מלכודת נפוצה: לחשוב שמספר היציאות הוא אֶן ועוד מספר הסיביות של קֵיי."),
    P("ניקח מספר בן ארבע סיביות, ונכפול בשבע עשרה: אחת אפס אפס אפס אחת.", do=show("t-1")),
    P("שתי השורות, מוזזות ב-אפס ובארבע, לא חופפות בכלל.", say="שתי השורות, מוזזות באפס ובארבע, לא חופפות בכלל.", do=show("t-2")),
    P("בכל עמודה יש סיבית אחת, ולכן אין צורך באף רכיב. אפס HA ואפס FA.", say="בכל עמודה יש סיבית אחת, ולכן אין צורך באף רכיב. אפס אֵיי אֵייץ' ואפס אֶף אֵיי.", do=show("m2-ou-0", "m2-ou-1", "m2-ou-2", "m2-ou-3", "m2-ou-4", "m2-ou-5", "m2-ou-6", "m2-ou-7")),
    P("והיציאות? שמונה, כי המכפלה הגדולה ביותר היא מאתיים חמישים וחמש.", do=show("t-3")),
    P("ארבע ועוד חמש הוא תשע. זה רק חסם עליון, לא מספר היציאות.", do=show("t-4"), hold=0.4),
], stage=M2,
   panel=st.card("t-1", "plain", "$4$ סיביות $\\times\\,17=[10001]_2$")
         + st.card("t-2", "plain", "אין חפיפה ← 0 HA , 0 FA")
         + st.card("t-3", "ex", "$17\\cdot15=255<256$ ← 8 יציאות")
         + st.card("t-4", "trap", "⚠️ $n+\\text{bits}(K)=9$ הוא רק חסם"))

STEM = ('<div class="qstem"><span class="qid">' + Q["id"] + '</span>מכפל מ-HA ומ-FA, כמה שפחות רכיבים, כופל מספר unsigned בן '
        '$4$ סיביות ב-$23=[10111]_2$. מה נכון?</div>')
exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: מעגל שכופל מספר בן ארבע סיביות בעשרים ושלוש. כמה רכיבי HA, כמה FA, וכמה יציאות?",
      say="שאלה ממבחן: מעגל שכופל מספר בן ארבע סיביות בעשרים ושלוש. כמה רכיבי אֵיי אֵייץ', כמה אֶף אֵיי, וכמה יציאות?", do=show("q-opts")),
    P("עשרים ושלוש בבינארי הוא אחת אפס אחת אחת אחת. ארבע סיביות דולקות, ולכן ארבע שורות.", do=show("x-1")),
    P("סיביות נכנסות: ארבע שורות כפול ארבע סיביות, שש עשרה.", do=show("x-1")),
    P("יציאות: המכפלה הגדולה ביותר היא עשרים ושלוש כפול חמש עשרה, שלוש מאות ארבעים וחמש.", do=show("x-3")),
    P("זה בין מאתיים חמישים ושש לחמש מאות ואחת עשרה, ולכן תשע סיביות. תשע יציאות.", do=show("x-3")),
    P("תשע יציאות פוסלות את האפשרויות עם שמונה יציאות.", do=show("q-x-b", "q-x-d", "q-x-f")),
    P("מחברים מלאים: שש עשרה פחות תשע, שבעה. זה פוסל את האפשרויות עם חמישה ועם שישה.", do=show("x-5", "q-x-c", "q-x-e")),
    P("נשארה אפשרות אחת: ארבעה חצאי מחברים, שבעה מחברים מלאים, ותשע יציאות.", do=show("q-ok-a")),
    P("ונוודא בציור. בעמודות עם שלוש סיביות או יותר מופיעים המחברים המלאים, ובעמודות עם שתיים, החצאים.", do=show(*[f"mx-op-{j}" for j in range(9)], *[f"mx-cd-{j}" for j in range(9)], *[f"mx-ou-{j}" for j in range(9)])),
    P("סופרים בציור: ארבעה חצאי מחברים ושבעה מחברים מלאים. מסכים.", hold=0.4),
], stage='<div class="circ-stack">' + M3.replace('class="circ-mcols"', 'class="circ-mcols" style="zoom:.74"')
         + st.card("x-1", "plain", "$23=[10111]_2$ ← 4 שורות , נכנסות: $4\\cdot4=16$")
         + st.card("x-3", "plain", "$23\\cdot15=345$ , $256\\le345<512$ ← 9 יציאות")
         + st.card("x-5", "rule", "🔑 FA $=16-9=7$") + "</div>",
   panel='<div class="bl-q">' + STEM + st.options("q", OPTS) + '</div>')

recap = Scene("recap", "סיכום", [
    P("לסיכום: כפל בקבוע הוא סכום של עותקים מוזזים, אחד לכל סיבית דולקת ב-$K$.", say="לסיכום: כפל בקבוע הוא סכום של עותקים מוזזים, אחד לכל סיבית דולקת בקֵיי.", do=show("r-1")),
    P("בכל עמודה: סיבית אחת היא יציאה, שתיים הן חצי מחבר, ושלוש או יותר הן מחבר מלא. הנשאים עוברים שמאלה.", do=show("r-2")),
    P("יציאות: מספר הסיביות של המכפלה הגדולה ביותר.", do=show("r-3")),
    P("ומחברים מלאים: סיביות נכנסות פחות יציאות. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage=cx.mcols("mr", 3, 11).replace(' h"', '"').replace('class="h"', 'class=""'),
   panel=st.card("r-1", "plain", "$K\\cdot A$ = סכום הזזות")
         + st.card("r-2", "rule", "🔑 1 ← יציאה · 2 ← HA · 3+ ← FA")
         + st.card("r-3", "plain", "יציאות = סיביות של $K(2^n-1)$")
         + st.card("r-4", "rule", "🔑 FA = נכנסות − יציאות"))

VIDEO = Video("G06", "circuits", "מכפל בקבוע מ-HA ומ-FA", [title, idea, walk, quick, trap, exam, recap], bank={"23A-A-Q16": "a"})
cx.check_says(VIDEO)

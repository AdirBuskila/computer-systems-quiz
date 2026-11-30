# -*- coding: utf-8 -*-
"""I06 · מרווחים, יחסים וספירה — video script (build: tools/video/vid.py I06).

Source: courses/ieee754/C06.js (lesson + goal: the gap between neighbours, ratios, counting numbers at a fixed gap).
Exam anchor: 22B-A-Q7 (which interval holds more numbers), which no guided quiz uses and has no content twin.
Solved exactly, binade by binade (each exponent holds 2^23 numbers), and checked against the hardware: the count
of an interval [a,b] of positive floats is encode(b) - encode(a) + 1. The bank's explanation (ratio of the ends)
gives the same order; the video shows why: a full binade is a factor 2 between the ends.
Avoided on purpose: every closed form a quiz item asks for: the gap in [1,2) (C06-Q1), the gap between the two
largest numbers (C06-Q2 / boss 24S-A-Q3), 2^24+1 (C06-Q3), the ratio 2-2^-23 inside one exponent (C06-Q4 / boss
25A-A-Q7: so the ratio part of the goal is taught only as "a binade spans a factor 2"), E for gap 2^-100 and the
"two groups of 2^23+1" count (C06-Q5/Q6, boss 24B-A-Q7). Worked examples: gaps at E=130 and E=140, the E of gap 1/8,
counts in [8,12], [8,32) and [6,40].
"""
from fractions import Fraction as Fr
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_ieee754 as fp


def gap(E):
    return Fr(2) ** (E - 127 - 23)


def count(a, b):
    """how many float32 numbers lie in [a, b], 0 < a < b, both representable"""
    assert fp.value(fp.encode(a)) == a and fp.value(fp.encode(b)) == b
    return fp.encode(b) - fp.encode(a) + 1


N = 2 ** 23
# ---------------------------------------------------------------- numbers (verified)
assert fp.value(fp.encode(8.0) + 1) - 8 == gap(130) == Fr(1, 2 ** 20)
assert fp.value(fp.encode(15.0) + 1) - 15 == gap(130)                     # the same gap all over [8,16)
assert fp.value(fp.encode(8192.0) + 1) - 8192 == gap(140) == Fr(1, 2 ** 10) and 2 ** 13 == 8192
assert gap(131) == 2 * gap(130)
assert [E for E in range(1, 255) if gap(E) == Fr(1, 8)] == [147] and 147 - 127 == 20
assert fp.value(fp.encode(2.0 ** 20) + 1) - 2 ** 20 == Fr(1, 8)

assert fp.encode(16.0) - fp.encode(8.0) == N                              # [8,16): 2^23 numbers
assert count(8.0, 12.0) == N // 2 + 1 == 2 ** 22 + 1
assert fp.encode(32.0) - fp.encode(8.0) == 2 * N == 2 ** 24               # [8,32): two exponents
c640 = count(6.0, 40.0)
assert c640 == 2 ** 22 + 2 ** 24 + 2 ** 21 + 1 == Fr(11, 4) * N + 1
assert (8 - 6) / gap(129) == 2 ** 22 and (40 - 32) / gap(132) == 2 ** 21

# exam 22B-A-Q7
Q = BANK["22B-A-Q7"]
assert Q["correctId"] == "a"
IV = {"a": (1, 88), "b": (100, 352), "c": (100, 352), "d": (25, 255), "e": (0.25, 18), "f": (0.125, 10)}
assert [o["value"] for o in Q["options"]] == ["[-1,-88]", "[100,352]", "[-100,-352]", "[25,255]", "[0.25,18]",
                                              "[0.125,10]"]
CNT = {k: count(float(a), float(b)) for k, (a, b) in IV.items()}          # a negative interval counts the same
assert CNT["a"] == 6 * N + 3 * 2 ** 20 + 1 == Fr(51, 8) * N + 1            # 6 exponents + [64,88]
assert CNT["f"] == 6 * N + 2 ** 21 + 1 == Fr(25, 4) * N + 1               # 6 exponents + [8,10]
assert CNT["e"] == 6 * N + 2 ** 20 + 1 == Fr(49, 8) * N + 1               # 6 exponents + [16,18]
assert (88 - 64) / gap(133) == 3 * 2 ** 20 and (10 - 8) / gap(130) == 2 ** 21 and (18 - 16) / gap(131) == 2 ** 20
assert CNT["d"] < 4 * N and CNT["b"] < 2 * N
assert max(CNT, key=CNT.get) == "a" and sorted(CNT, key=CNT.get, reverse=True)[:3] == ["a", "f", "e"]
OPTS = [(o["id"], f'<span class="nobr" dir="ltr">${o["value"]}$</span>') for o in Q["options"]]


# ---------------------------------------------------------------- figures
def ruler(pfx, marks, w=900):
    """a number line split into binades: marks = [(label, frac x)], ids {pfx}-<k> on each segment (hidden)"""
    o = [f'<div style="position:relative;width:{w}px;height:110px" dir="ltr">'
         f'<div style="position:absolute;left:0;right:0;top:40px;height:4px;background:var(--line)"></div>']
    for k, (lab, x) in enumerate(marks):
        o.append(f'<div style="position:absolute;left:{x * w - 2:.0f}px;top:26px;width:4px;height:32px;background:var(--ink)"></div>'
                 f'<div style="position:absolute;left:{x * w - 60:.0f}px;width:120px;top:64px;text-align:center;'
                 f'font-size:28px">{lab}</div>')
    for k in range(len(marks) - 1):
        x0, x1 = marks[k][1], marks[k + 1][1]
        o.append(f'<div id="{pfx}-{k}" class="h" style="position:absolute;left:{x0 * w + 4:.0f}px;width:{(x1 - x0) * w - 8:.0f}px;'
                 f'top:30px;height:24px;border-radius:6px;background:rgba(56,189,248,.35)"></div>')
    o.append("</div>")
    return "".join(o)


RUL = ruler("ru", [("$8$", 0), ("$16$", 1 / 3), ("$32$", 2 / 3), ("$64$", 1)])

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("המספרים בנקודה צפה לא מפוזרים באופן אחיד על הישר. ליד האפס הם צפופים, ורחוק ממנו הם דלילים."),
    P("היום נחשב את המרחק בין שני מספרים סמוכים, ונלמד לספור כמה מספרים יש בקטע."),
    P("ובסוף נפתור שאלה אמיתית ממבחן: באיזה קטע יש יותר מספרים.", hold=0.4),
], stage='<div class="kicker">I06 · נקודה צפה IEEE-754</div><h1>מרווחים, יחסים וספירה</h1>'
         '<p>המרחק בין מספרים סמוכים, וכמה מספרים יש בקטע.</p>', layout="title")

idea = Scene("idea", "אקספוננט אחד", [
    P("נקבע את השדה $E$, ונסתכל על כל המספרים החיוביים שיש להם אותו אקספוננט.",
      say="נקבע את השדה אִי, ונסתכל על כל המספרים החיוביים שיש להם אותו אקספוננט."),
    P("הם שתיים בחזקת האקספוננט האמיתי, כפול אחת נקודה $F$. רק $F$ משתנה.", do=show("i-1"),
      say="הם שתיים בחזקת האקספוננט האמיתי, כפול אחת נקודה אֶף. רק אֶף משתנה."),
    P("ל-$F$ יש עשרים ושלושה ביטים, כלומר שתיים בחזקת עשרים ושלוש ערכים. כולם באותו אקספוננט.", do=show("i-2"),
      say="לאֶף יש עשרים ושלושה ביטים, כלומר שתיים בחזקת עשרים ושלוש ערכים. כולם באותו אקספוננט."),
    P("והם מתחילים בשתיים בחזקת האקספוננט, ומגיעים כמעט עד פי שתיים ממנו. אקספוננט אחד מכסה טווח של פי שתיים.",
      do=show("i-3")),
    P("כשמוסיפים אחת לביט האחרון של $F$, המנטיסה גדלה בשתיים בחזקת מינוס עשרים ושלוש.", do=show("i-4"),
      say="כשמוסיפים אחת לביט האחרון של אֶף, המנטיסה גדלה בשתיים בחזקת מינוס עשרים ושלוש."),
    P("ולכן המרחק בין שכנים הוא שתיים בחזקת האקספוננט, כפול שתיים בחזקת מינוס עשרים ושלוש.", do=show("c-1")),
    P("המרחק קבוע בתוך אקספוננט אחד, וכל פעם שהאקספוננט עולה באחת, המרחק מוכפל בשתיים.", do=show("c-2"),
      hold=0.4),
], stage='<div class="fp-stack" style="gap:26px">'
         '<div id="i-1" class="fp-mid h" style="font-size:40px">$2^{E-127}\\cdot 1.F$</div>'
         '<div id="i-2" class="fp-mid h" style="direction:rtl">$F:\\ 2^{23}$ ערכים</div>'
         '<div id="i-3" class="fp-mid h">$[\\,2^{E-127},\\ 2\\cdot 2^{E-127})$</div>'
         '<div id="i-4" class="fp-mid h">$1.F \\to 1.F+2^{-23}$</div></div>',
   panel=st.card("c-1", "rule", "🔑 מרווח $=2^{E-127}\\cdot 2^{-23}=2^{E-150}$")
         + st.card("c-2", "plain", "$E$ גדל ב-1 ← המרווח כפול 2"))

ex1 = Scene("ex1", "מרווחים", [
    P("דוגמה: השדה $E$ הוא מאה שלושים. האקספוננט האמיתי שלוש, והמספרים הם בין שמונה לשש עשרה.", do=show("a-1"),
      say="דוגמה: השדה אִי הוא מאה שלושים. האקספוננט האמיתי שלוש, והמספרים הם בין שמונה לשש עשרה."),
    P("המרחק: שתיים בחזקת שלוש כפול שתיים בחזקת מינוס עשרים ושלוש, כלומר שתיים בחזקת מינוס עשרים.",
      do=show("a-2")),
    P("והוא אותו מרחק ליד שמונה וליד חמש עשרה: בתוך האקספוננט הוא לא משתנה.", hold=0.2),
    P("עכשיו מאה ארבעים: האקספוננט האמיתי שלוש עשרה, והמספרים בין שמונה אלפים מאה תשעים ושתיים לכפליים מזה.",
      do=show("a-3")),
    P("המרחק שתיים בחזקת מינוס עשר. עשרה אקספוננטים למעלה, והמרחק גדל פי שתיים בחזקת עשר.", do=show("a-4")),
    P("ואפשר גם הפוך: באיזה אקספוננט המרחק הוא שמינית?", do=show("a-5")),
    P("שמינית היא שתיים בחזקת מינוס שלוש. אז האקספוננט האמיתי פחות עשרים ושלוש שווה מינוס שלוש, והוא עשרים.",
      do=show("a-6")),
    P("והשדה $E$ הוא עשרים ועוד מאה עשרים ושבע, מאה ארבעים ושבע. אלה המספרים בין שתיים בחזקת עשרים לכפליים מזה.",
      do=show("a-7"), say="והשדה אִי הוא עשרים ועוד מאה עשרים ושבע, מאה ארבעים ושבע. אלה המספרים בין שתיים בחזקת עשרים לכפליים מזה."),
    P("המלכודת: לשכוח את מינוס עשרים ושלוש, ולחשוב שהמרחק הוא פשוט שתיים בחזקת האקספוננט.", do=show("a-t"),
      hold=0.4),
], stage='<div class="fp-stack" style="gap:22px">'
         '<div id="a-1" class="fp-mid h">$E=130:\\quad [8,16)$</div>'
         '<div id="a-2" class="fp-mid h">$2^{3}\\cdot 2^{-23}=2^{-20}$</div>'
         '<div id="a-3" class="fp-mid h">$E=140:\\quad [8192,16384)$</div>'
         '<div id="a-4" class="fp-mid h">$2^{13}\\cdot 2^{-23}=2^{-10}$</div>'
         '<div id="a-5" class="fp-mid h">$\\tfrac18=2^{-3}$</div>'
         '<div id="a-6" class="fp-mid h">$e-23=-3 \\;\\Rightarrow\\; e=20$</div>'
         '<div id="a-7" class="fp-mid h">$E=20+127=147:\\quad [2^{20},2^{21})$</div></div>',
   panel=st.card("a-r", "rule", "🔑 מרווח $=2^{e}\\cdot 2^{-23}$, $e=E-127$")
         + st.card("a-t", "trap", "⚠️ לא לשכוח את $2^{-23}$: המרווח קטן פי $2^{23}$ מתחילת הקטע"))
ex1.phrases[0].do += show("a-r")

ex2 = Scene("ex2", "ספירה בקטע", [
    P("עכשיו ספירה. כמה מספרים יש בין שמונה לשתים עשרה, כולל הקצוות?", do=show("b-1")),
    P("המרחק שם הוא שתיים בחזקת מינוס עשרים. אורך הקטע ארבע, אז יש ארבע חלקי המרחק קפיצות.", do=show("b-2")),
    P("זה שתיים בחזקת עשרים ושתיים קפיצות, ועוד אחד בשביל הקצה: שתיים בחזקת עשרים ושתיים ועוד אחת.", do=show("b-3")),
    P("ומשמונה עד שלושים ושתיים, בלי שלושים ושתיים? אלה שני אקספוננטים שלמים.", do=show("ru-0", "ru-1", "b-4")),
    P("בכל אקספוננט שתיים בחזקת עשרים ושלוש מספרים, ביחד שתיים בחזקת עשרים וארבע. הצפיפות השתנתה, אבל הספירה לא.",
      do=show("b-5")),
    P("ועכשיו הכלל: כל אקספוננט שלם הוא טווח של פי שתיים, ובו אותה כמות של מספרים.", do=show("c-r")),
    P("לכן סופרים אקספוננטים. בין שש לארבעים: חצי אקספוננט, שניים שלמים, ורבע אקספוננט.", do=show("b-6")),
    P("בסך הכול שתיים ושלושה רבעים כפול שתיים בחזקת עשרים ושלוש, ועוד אחת.", do=show("b-7"), hold=0.4),
], stage='<div class="fp-stack" style="gap:20px">'
         '<div id="b-1" class="fp-mid h">$[8,12]$</div>'
         '<div id="b-2" class="fp-mid h">$\\frac{12-8}{2^{-20}}=2^{22}$</div>'
         '<div id="b-3" class="fp-mid h">$2^{22}+1$</div>'
         f'<div id="b-4" class="h">{RUL}</div>'
         '<div id="b-5" class="fp-mid h">$[8,32):\\ 2\\cdot 2^{23}=2^{24}$</div>'
         '<div id="b-6" class="fp-mid h">$[6,40]:\\ \\tfrac12+2+\\tfrac14$</div>'
         '<div id="b-7" class="fp-mid h">$=\\tfrac{11}{4}\\cdot 2^{23}+1$</div></div>',
   panel=st.card("c-r", "rule", "🔑 בכל אקספוננט (טווח פי 2) יש $2^{23}$ מספרים")
         + st.card("c-s", "plain", "ספירה = כמה אקספוננטים הקטע מכסה"))
ex2.phrases[6].do += show("c-s")

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>ב-Single Precision Floating Point, '
        'באיזה קטע יש יותר מספרים?</div>')
exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: באיזה מששת הקטעים יש יותר מספרים?", do=show("q-opts")),
    P("קטע שלילי סופר כמו הקטע החיובי המתאים: מינוס אחת עד מינוס שמונים ושמונה הוא כמו אחת עד שמונים ושמונה."),
    P("נספור אקספוננטים. מאחת עד שישים וארבע יש שישה אקספוננטים שלמים: פי שתיים, שש פעמים.", do=show("z-1")),
    P("ומשישים וארבע עד שמונים ושמונה: עשרים וארבע מתוך שישים וארבע, שלוש שמיניות אקספוננט. ביחד שש ושלוש שמיניות.",
      do=show("z-2")),
    P("משמינית עד עשר: משמינית עד שמונה שישה אקספוננטים, ומשמונה עד עשר רבע. שש ורבע.", do=show("z-3")),
    P("מרבע עד שמונה עשרה: מרבע עד שש עשרה שישה, ומשש עשרה עד שמונה עשרה שמינית. שש ושמינית.", do=show("z-4")),
    P("ומעשרים וחמש עד מאתיים חמישים וחמש? פחות מארבעה אקספוננטים, כי שמונה כפול עשרים וחמש כבר מאתיים.",
      do=show("z-5", "q-x-d")),
    P("ומאה עד שלוש מאות חמישים ושתיים, בשני הסימנים: פחות משני אקספוננטים.", do=show("z-6", "q-x-b", "q-x-c")),
    P("המנצח הוא שש ושלוש שמיניות: הקטע ממינוס אחת עד מינוס שמונים ושמונה.",
      do=show("q-ok-a", "q-x-e", "q-x-f")),
    P("ושימו לב: מה שקובע הוא היחס בין הקצוות, לא האורך. הקטע הקצר ביותר ניצח.", hold=0.5),
], stage='<div class="fp-stack" style="gap:18px">'
         '<div id="z-1" class="fp-mid h">$[1,64):\\ 6$</div>'
         '<div id="z-2" class="fp-mid h">$[1,88]:\\ 6+\\tfrac{24}{64}=6\\tfrac38$</div>'
         '<div id="z-3" class="fp-mid h">$[0.125,10]:\\ 6+\\tfrac{2}{8}=6\\tfrac14$</div>'
         '<div id="z-4" class="fp-mid h">$[0.25,18]:\\ 6+\\tfrac{2}{16}=6\\tfrac18$</div>'
         '<div id="z-5" class="fp-mid h">$[25,255]:\\ <4$</div>'
         '<div id="z-6" class="fp-mid h">$[100,352]:\\ <2$</div>'
         '<div class="fp-cap">(ביחידות של $2^{23}$ מספרים)</div></div>',
   panel=STEM + st.options("q", OPTS))

recap = Scene("recap", "סיכום", [
    P("לסיכום: בתוך אקספוננט אחד המרחק בין שכנים קבוע: שתיים בחזקת האקספוננט, כפול שתיים בחזקת מינוס עשרים ושלוש.",
      do=show("r-1")),
    P("אקספוננט אחד למעלה, והמרחק כפול שתיים.", do=show("r-2")),
    P("בכל אקספוננט שתיים בחזקת עשרים ושלוש מספרים, והוא מכסה טווח של פי שתיים.", do=show("r-3")),
    P("וכדי לספור מספרים בקטע, סופרים כמה אקספוננטים הוא מכסה. נתראה בשלב הבא, בחיבור.", do=show("r-4"),
      hold=0.6),
], stage=f'<div class="fp-stack">{RUL.replace(" class=\"h\"", "").replace('id="ru-', 'id="rr-')}</div>',
   panel=st.card("r-1", "rule", "🔑 מרווח $=2^{E-127-23}$")
         + st.card("r-2", "plain", "$E+1$ ← מרווח כפול 2")
         + st.card("r-3", "plain", "אקספוננט = טווח פי 2 = $2^{23}$ מספרים")
         + st.card("r-4", "rule", "🔑 ספירה: כמה אקספוננטים בקטע"))

VIDEO = Video("I06", "ieee754", "מרווחים, יחסים וספירה", [title, idea, ex1, ex2, exam, recap], bank={"22B-A-Q7": "a"})

# -*- coding: utf-8 -*-
"""N08 · בוס: שאלות מבחן אמיתיות — video script (build: tools/video/vid.py N08).

Source: courses/ints/C08.js (boss: real exam questions on bases, repeating fractions, ranges and overflow).
Exam anchors, three real bank questions that no guided quiz or boss uses (vid.py refuses quiz and boss ids):
  23A-A-Q11  [0.128]_9 -> base 3 (six options, one of them a periodic fraction)      (the boss has 25B-A-Q11, a "what is
             wrong" over four equalities; 24A-A-Q11 / 23B-A-Q11 are quiz items of other shapes)
  24S-A-Q8   "which is NOT correct": four differences of repeating fractions           (the quiz has 24B-A-Q8, a quotient)
  23B-B-Q5   14 bits, 7 after the point, X4, X1, X-2 are 1: "which is NOT correct"    (the boss has 25B-A-Q5 and the quiz
             23A-A-Q5: other widths / bits / options)
The other ints videos use 22B-B-Q11, 23B-B-Q11, 24A-A-Q4, 22A-A-Q6 and 23B-B-Q12, so each anchor appears in one video only.
Avoided on purpose: the six boss questions (25B-A-Q11, Q4, 25A-A-Q6, 25B-A-Q6, Q5, Q12) and every quiz item of the course.
Each verdict below is computed exactly (Fractions, w_ints.tc_bits) and asserted against the bank's key.
"""
import re
from fractions import Fraction as Fr
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_ints as it

BIG = lambda i, t: f'<div id="{i}" class="ints-big h">{t}</div>'

# ================================================================ Q1: 23A-A-Q11
Q1 = BANK["23A-A-Q11"]
assert Q1["correctId"] == "a"
X1 = it.val("0.128", 9)
assert X1 == Fr(107, 729)
O1 = {}
for o in Q1["options"]:
    m = re.search(r"\[(0\.[0-9]+)\]_3", o["value"])
    O1[o["id"]] = m.group(1) if m else None
assert O1["e"] is None and "ldots" in Q1["options"][4]["value"]
assert [k for k, v in O1.items() if v and it.val(v, 3) == X1] == ["a"] and O1["a"] == "0.010222"
PAIR = {d: it.to_base(int(d), 3).zfill(2) for d in "128"}
assert PAIR == {"1": "01", "2": "02", "8": "22"} and "".join(PAIR[d] for d in "128") == "010222"
assert it.groups_of("0.010222", 2, ub=3) == "0.128"
for k in "bcdf":                                               # each wrong option is one pair off
    assert it.groups_of(O1[k], 2, ub=3) != "0.128"
assert it.groups_of("0.011222", 2, ub=3) == "0.158" and it.groups_of("0.010212", 2, ub=3) == "0.125"
assert it.groups_of("0.010211", 2, ub=3) == "0.124" and it.groups_of("0.010221", 2, ub=3) == "0.127"
OPT1 = [(o["id"], f'<span class="ints-opt">[0.0102 0102 0102…]<sub>3</sub></span>' if O1[o["id"]] is None
         else f'<span class="ints-opt">[{O1[o["id"]]}]<sub>3</sub></span>') for o in Q1["options"]]
RQ1 = it.ruler("rq1", "0.010222".replace("0.", "."), top=(2, 9), ub=3, units_hidden=True)

# ================================================================ Q2: 24S-A-Q8
Q2 = BANK["24S-A-Q8"]
assert Q2["correctId"] == "a" and "לא נכון" in Q2["question"]
EQ = [("a", 6, 4, 7, 4, Fr(1, 15)), ("b", 7, 6, 7, 1, Fr(5, 6)), ("c", 7, 6, 5, 1, Fr(3, 4)), ("d", 8, 7, 4, 1, Fr(2, 3))]
for (k, b1, d1, b2, d2, claim), o in zip(EQ, Q2["options"]):
    assert o["id"] == k and o["value"].count("]_") == 2
    assert re.findall(r"\]_(\d)", o["value"]) == [str(b1), str(b2)]
VAL = {k: it.rep(str(d1), b1) - it.rep(str(d2), b2) for k, b1, d1, b2, d2, claim in EQ}
assert VAL == {"a": Fr(2, 15), "b": Fr(5, 6), "c": Fr(3, 4), "d": Fr(2, 3)}
assert [k for k, *_, claim in EQ if VAL[k] != claim] == ["a"]
assert it.rep("4", 6) == Fr(4, 5) and it.rep("4", 7) == Fr(2, 3) and it.rep("6", 7) == 1 and it.rep("1", 7) == Fr(1, 6)
assert it.rep("1", 5) == Fr(1, 4) and it.rep("7", 8) == 1 and it.rep("1", 4) == Fr(1, 3)
assert abs(it.val("0." + "4" * 40, 6) - Fr(4, 5)) < Fr(1, 6 ** 39)
OPT2 = [(o["id"], f'<span class="ints-opt3">${o["value"]}$</span>') for o in Q2["options"]]

# ================================================================ Q3: 23B-B-Q5
Q3 = BANK["23B-B-Q5"]
assert Q3["correctId"] == "a" and "14" in Q3["question"] and "לא נכון" in Q3["question"]
NUM = {"a": (Fr(-17) - Fr(1, 128), True), "b": (Fr(30) + Fr(7, 8), True), "c": (Fr(-1) - Fr(7, 8), False),
       "d": (Fr(42) + Fr(25, 64), False), "e": (-(Fr(42) + Fr(25, 64)), False), "f": (Fr(18) + Fr(33, 128), True)}   # (value, claimed "can be")


def bits_of(x):
    return it.tc_bits(x, 7, 7)


def ok3(b):
    """X4, X1 and X-2 are all 1"""
    i, f = b.split(".")
    return i[2] == "1" and i[5] == "1" and f[1] == "1"


TRUE = {k: ok3(bits_of(v)) == can for k, (v, can) in NUM.items()}
assert TRUE == {"a": False, "b": True, "c": True, "d": True, "e": True, "f": True}
assert [k for k, t in TRUE.items() if not t] == ["a"]
assert bits_of(NUM["a"][0]) == "1101110.1111111" and bits_of(NUM["b"][0]) == "0011110.1110000"
assert bits_of(NUM["c"][0]) == "1111110.0010000" and bits_of(NUM["d"][0]) == "0101010.0110010"
assert bits_of(NUM["e"][0]) == "1010101.1001110" and bits_of(NUM["f"][0]) == "0010010.0100001"
for k, (v, _) in NUM.items():
    assert it.tc(bits_of(v)) == v
TEXT3 = {"a": "-17\\tfrac1{128}", "b": "30\\tfrac78", "c": "-1\\tfrac78", "d": "42\\tfrac{25}{64}", "e": "-42\\tfrac{25}{64}", "f": "18\\tfrac{33}{128}"}


def row3(k):
    b = bits_of(NUM[k][0])
    i, f = b.split(".")
    pos = {2: "X4", 5: "X1"}
    cells = ""
    for j, c in enumerate(i):
        cells += f'<b class="{"y" if c == "1" else "n"}">{c}</b>' if j in (2, 5) else c
    cells += "."
    for j, c in enumerate(f):
        cells += f'<b class="{"y" if c == "1" else "n"}">{c}</b>' if j == 1 else c
    verdict = "✓ יכול" if ok3(b) else "✗ לא יכול"
    return (f'<div id="t-{k}" class="ints-trow h"><span class="ints-tn">${TEXT3[k]}$</span>'
            f'<span class="ints-tb">{cells}</span><span class="ints-tv">{verdict}</span></div>')


OPT3 = [(o["id"], '<span class="ints-opt3">' + o["value"].replace(r"\frac", r"\tfrac") + "</span>") for o in Q3["options"]]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("זה הסרטון האחרון בקורס, וכאן נפתור שלוש שאלות אמיתיות ממבחנים."),
    P("שאלה אחת על המרת שבר בין בסיסים, אחת על שברים מחזוריים, ואחת על סיביות של מספר עם סימן ושבר."),
    P("בכל שאלה נחשב את התשובה, ונראה גם איך לפסול אפשרויות מהר.", hold=0.4),
], stage='<div class="kicker">N08 · בסיסים, unsigned ומשלים ל-2</div><h1>בוס: שאלות מבחן אמיתיות</h1>'
         '<p>שאלות על בסיסים, שברים מחזוריים, טווחים וסיביות, כמו במבחן.</p>', layout="title")

STEM1 = '<div class="qstem"><span class="qid">23A-A-Q11</span>השבר $[0.128]_9$, שבר Unsigned בבסיס $9$, הומר לבסיס $3$. הערך הנכון:</div>'
q1 = Scene("q1", "שאלה 1: שבר בין בסיסים", [
    P("שאלה ראשונה: השבר אפס נקודה אחת שתיים שמונה בבסיס תשע מומר לבסיס שלוש. איזה ערך נכון?",
      say=f"שאלה ראשונה: השבר {it.sp('0.128')} בבסיס תשע מומר לבסיס שלוש. איזה ערך נכון?", do=show("q1-opts")),
    P("תשע הוא שלוש בריבוע, ולכן אין צורך בעשרוני: כל ספרה בבסיס תשע היא שתי ספרות בבסיס שלוש.", do=show("a1-1")),
    P("אחת היא אפס אחת.", do=show("rq1-u-0", "rq1-u-1")),
    P("שתיים היא אפס שתיים.", do=show("rq1-u-2", "rq1-u-3")),
    P("ושמונה היא שתיים שתיים: שמונה הוא שניים כפול שלוש ועוד שתיים.", do=show("rq1-u-4", "rq1-u-5", "a1-2")),
    P("ביחד: אפס נקודה אפס אחת, אפס שתיים, שתיים שתיים. זו האפשרות הראשונה.", say=f"ביחד: {it.sp('0.010222')}. זו התשובה.",
      do=show("q1-ok-a")),
    P("אפשר גם לפסול. לשבר שלוש ספרות בבסיס תשע, כלומר בדיוק שש ספרות בבסיס שלוש, בלי חזרה. האפשרות המחזורית נפסלת.",
      do=show("q1-x-e", "a1-3")),
    P("בכל אחת מהאחרות זוג אחד שגוי, ולכן ספרה אחת בבסיס תשע יוצאת שונה: חמש, חמש, ארבע או שבע.",
      do=show("q1-x-b", "q1-x-c", "q1-x-d", "q1-x-f"), hold=0.4),
], stage=RQ1 + '<div class="ints-stack" style="gap:12px">' + st.card("a1-1", "rule", "🔑 $9=3^2$: ספרה אחת $=$ שתי ספרות")
         + st.card("a1-2", "plain", "$1\\to01,\\ 2\\to02,\\ 8\\to22$")
         + st.card("a1-3", "plain", "$3$ ספרות בבסיס $9$ $\\Rightarrow$ בדיוק $6$ בבסיס $3$") + '</div>',
   panel=STEM1 + st.options("q1", OPT1))

STEM2 = '<div class="qstem"><span class="qid">24S-A-Q8</span>מה לא נכון?</div>'
q2 = Scene("q2", "שאלה 2: שברים מחזוריים", [
    P("שאלה שנייה: ארבע משוואות עם שברים מחזוריים, ואנחנו מחפשים את זו שאינה נכונה.", do=show("q2-opts")),
    P("בכולן המחזור הוא ספרה אחת. אז הערך הוא הספרה חלקי הבסיס פחות אחת.", do=show("b2-1")),
    P("בראשונה: אפס נקודה ארבע ארבע ארבע בבסיס שש הוא ארבע חמישיות. ובבסיס שבע, ארבע שישיות, שני שלישים.",
      do=show("b2-a")),
    P("ההפרש: שתים עשרה חמש עשריות פחות עשר חמש עשריות: שתי חמש עשריות. לא אחת. המשוואה הראשונה לא נכונה.",
      do=show("b2-a2", "q2-ok-a")),
    P("נבדוק את השאר. בשנייה: שש שישיות הן אחת, פחות שישית: חמש שישיות. נכון.", do=show("b2-b", "q2-x-b")),
    P("בשלישית: אחת פחות רבע. שלושה רבעים. נכון.", do=show("b2-c", "q2-x-c")),
    P("ברביעית: שבע שביעיות הן אחת, פחות שליש. שני שלישים. נכון.", do=show("b2-d", "q2-x-d")),
    P("שימו לב: ספרה הגדולה ביותר שחוזרת, כמו שש בבסיס שבע, תמיד נותנת בדיוק אחת.", hold=0.4, do=show("b2-t")),
], stage='<div class="ints-stack" style="gap:14px">' + st.card("b2-1", "rule", "🔑 $[0.ddd\\ldots]_b=\\frac{d}{b-1}$")
         + BIG("b2-a", "$\\frac45-\\frac46=\\frac45-\\frac23$") + BIG("b2-a2", "$=\\frac{12-10}{15}=\\frac2{15}\\ne\\frac1{15}$")
         + BIG("b2-b", "$1-\\frac16=\\frac56$ ✓") + BIG("b2-c", "$1-\\frac14=\\frac34$ ✓") + BIG("b2-d", "$1-\\frac13=\\frac23$ ✓")
         + st.card("b2-t", "plain", "$[0.666\\ldots]_7=1$") + '</div>',
   panel=STEM2 + st.options("q2", OPT2))

STEM3 = ('<div class="qstem"><span class="qid">23B-B-Q5</span>$X$ במשלים ל-$2$, $14$ סיביות, $7$ מהן אחרי הנקודה. '
         '$X_4,X_1,X_{-2}$ הן $1$. מה לא נכון?</div>')
q3 = Scene("q3", "שאלה 3: סיביות וטווח", [
    P("שאלה שלישית: מספר בארבע עשרה סיביות, שבע אחרי הנקודה. שלוש סיביות ידועות כאחת: X ארבע, X אחת, ו-X מינוס שתיים.",
      say="שאלה שלישית: מספר בארבע עשרה סיביות, שבע אחרי הנקודה. שלוש סיביות ידועות כאחת: אִיקְס ארבע, אִיקְס אחת, ואִיקְס מינוס שתיים.",
      do=show("q3-opts")),
    P("כל טענה אומרת שמספר מסוים יכול או לא יכול להיות כזה. נכתוב כל מספר בשבע נקודה שבע ונבדוק את שלוש הסיביות.",
      do=show("t-hdr")),
    P("מינוס 17 ואחד חלקי 128 נכתב כך: 1101110.1111111. מהפכים את החיובי ומוסיפים LSB.",
      say="מינוס שבע עשרה ואחד חלקי מאה עשרים ושמונה נכתב כך: אחת אחת אפס אחת אחת אחת אפס, נקודה, שבע אחדות. מהפכים את החיובי ומוסיפים אֶל אֶס בִּי.",
      do=show("t-a")),
    P("X ארבע כבויה. לכן המספר לא יכול להיות כזה, והטענה שהוא יכול, שגויה. זו התשובה.",
      say="אִיקְס ארבע כבויה. לכן המספר לא יכול להיות כזה, והטענה שהוא יכול, שגויה. זו התשובה.", do=show("q3-ok-a")),
    P("נוודא שהאחרות נכונות. שלושים ושבע שמיניות: שלוש הסיביות דלוקות. אז הוא יכול, והטענה נכונה.", do=show("t-b", "q3-x-b")),
    P("שמונה עשרה ושלושים ושלוש חלקי מאה עשרים ושמונה: שלוש דלוקות. הוא יכול. נכון.", do=show("t-f", "q3-x-f")),
    P("מינוס אחד ושבע שמיניות: X מינוס שתיים כבויה, ולכן לא יכול. נכון.", say="מינוס אחד ושבע שמיניות: אִיקְס מינוס שתיים כבויה, ולכן לא יכול. נכון.",
      do=show("t-c", "q3-x-c")),
    P("ארבעים ושתיים ועשרים וחמש חלקי שישים וארבע: X ארבע כבויה. לא יכול. נכון.", say="ארבעים ושתיים ועשרים וחמש חלקי שישים וארבע: אִיקְס ארבע כבויה. לא יכול. נכון.",
      do=show("t-d", "q3-x-d")),
    P("ומינוס ארבעים ושתיים ועשרים וחמש חלקי שישים וארבע: X אחת כבויה. לא יכול. נכון.", say="ומינוס ארבעים ושתיים ועשרים וחמש חלקי שישים וארבע: אִיקְס אחת כבויה. לא יכול. נכון.",
      do=show("t-e", "q3-x-e")),
    P("וכך נשארה רק הטענה הראשונה, כלא נכונה.", hold=0.5),
], stage='<div class="ints-stack" style="gap:14px"><div id="t-hdr" class="ints-cap h">הסיביות X4, X1, X-2 מסומנות בצבע</div>'
         + "".join(row3(k) for k in "abfcde") + '</div>',
   panel=STEM3 + st.options("q3", OPT3))

recap = Scene("recap", "סיכום", [
    P("לסיכום: בין בסיסים שהם חזקות של אותו בסיס מקבצים ספרות, ואחרת עוברים דרך העשרוני.", do=show("r-1")),
    P("שבר מחזורי: המחזור חלקי הבסיס בחזקת אורכו פחות אחת, וספרה אחת שחוזרת היא הספרה חלקי הבסיס פחות אחת.", do=show("r-2")),
    P("עם סימן ושבר: כותבים כל ערך בבינארי ובודקים את הסיביות. וקוראים היטב: מה נכון, או מה לא נכון.",
      say="עם סימן ושבר: כותבים כל ערך בבינארי, שלילי בהיפוך ועוד אֶל אֶס בִּי, ובודקים את הסיביות. וקוראים היטב אם שואלים מה נכון או מה לא נכון.",
      do=show("r-3")),
    P("סיימתם את הקורס. בהצלחה במבחן.", hold=0.6),
], stage='<div class="ints-stack" style="gap:20px">' + BIG("rr-1", "$[0.128]_9=[0.010222]_3$").replace(" h\"", "\"")
         + BIG("rr-2", "$[0.ddd\\ldots]_b=\\frac d{b-1}$").replace(" h\"", "\"")
         + BIG("rr-3", "$\\langle X\\rangle$: בינארי, ובודקים סיביות").replace(" h\"", "\"") + '</div>',
   panel=st.card("r-1", "rule", "🔑 חזקות של אותו בסיס: קיבוץ ספרות")
         + st.card("r-2", "plain", "מחזור: $\\frac{[p]_b}{b^k-1}$")
         + st.card("r-3", "trap", "⚠️ נכון או לא נכון? קוראים את השאלה"))

VIDEO = Video("N08", "ints", "בוס: שאלות מבחן אמיתיות", [title, q1, q2, q3, recap], bank={"23A-A-Q11": "a", "24S-A-Q8": "a", "23B-B-Q5": "a"})
it.check_says(VIDEO)

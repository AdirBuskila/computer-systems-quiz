# -*- coding: utf-8 -*-
"""I07 · חיבור, שגיאת עיגול ודנורמלים — video script (build: tools/video/vid.py I07).

Source: courses/ieee754/C07.js (lesson + goal: when a float addition is exact, rounded, infinite or zero).
Exam anchor: 23A-B-Q7 (two normal numbers whose exponents differ by 1: is the sum always exact?), which no guided
quiz uses and which has no content twin (23B-B-Q7 = 24A-A-Q7 ask about the order B < A, another question). Solved
with three sums of my own, each checked on the hardware (numpy float32) against the exact Fraction sum:
(1+2^-23) + 2 is a tie and rounds (so "always exact" is false), 2 + 1 and 2 + (-1) are exact (so neither sign rule holds).
Avoided on purpose: 2^24 and its neighbours (C07-Q1/Q2/Q5), 1 + 2^-24 (C05-Q4), every denormal sum (C07-Q3/Q4/Q6,
boss 23B-A-Q7: the denormal side of the goal is only named, not worked), largest + 2^104 (the gap of C06-Q2).
Worked examples: 12 + 0.375 (exact), 10 + 2^-22 (swallowed), 10 + 3·2^-22 (rounded up), 2^127 + 2^127 (infinity).
"""
from fractions import Fraction as Fr
import numpy as np
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_ieee754 as fp

f32 = np.float32


def add(a, b):
    """(hardware float32 sum, exact sum, error) of two float32 numbers given as exact Fractions"""
    fa, fb = f32(float(a)), f32(float(b))
    assert Fr(float(fa)) == a and Fr(float(fb)) == b
    with np.errstate(over="ignore"):
        r = fa + fb
    rr = float(r)
    return rr, a + b, (Fr(rr) - (a + b)) if np.isfinite(r) else None


# ---------------------------------------------------------------- numbers (verified)
r, x, err = add(Fr(12), Fr(3, 8))
assert fp.encode(12.0) >> 23 == 130 and fp.encode(0.375) >> 23 == 125 and 130 - 125 == 5
assert x == Fr(99, 8) and err == 0 and r == 12.375                                   # 1.100011_2 · 2^3
G = Fr(1, 2 ** 20)                                                                   # the gap in [8,16)
assert fp.value(fp.encode(10.0) + 1) - 10 == G
r, x, err = add(Fr(10), Fr(1, 2 ** 22))
assert r == 10 and err == -Fr(1, 2 ** 22) and Fr(1, 2 ** 22) == G / 4                # swallowed
r, x, err = add(Fr(10), 3 * Fr(1, 2 ** 22))
assert Fr(r) == 10 + G and err == Fr(1, 2 ** 22) and 3 * Fr(1, 2 ** 22) == G * 3 / 4  # rounded up
r, x, err = add(Fr(2) ** 127, Fr(2) ** 127)
assert r == float("inf") and x == Fr(2) ** 128 > fp.value(0x7F7FFFFF)               # overflow
r, x, err = add(Fr(5, 2), -Fr(5, 2))
assert r == 0 and err == 0

# exam 23A-B-Q7
Q = BANK["23A-B-Q7"]
assert Q["correctId"] == "a"
A1 = 1 + Fr(1, 2 ** 23)
assert fp.fields(fp.encode(float(A1))) == (0, 127, 1) and fp.fields(fp.encode(2.0)) == (0, 128, 0)
r, x, err = add(A1, Fr(2))
assert x == 3 + Fr(1, 2 ** 23) and Fr(1, 2 ** 23) == Fr(1, 2 ** 22) / 2              # half a gap of [2,4): a tie
assert r == 3 and err == -Fr(1, 2 ** 23) and fp.bits(fp.encode(3.0))[-1] == "0"      # ties to even: 3
assert fp.bits(fp.encode(3.0) + 1)[-1] == "1"
r, x, err = add(Fr(2), Fr(1))
assert r == 3 and err == 0                                                          # both positive, exact
r, x, err = add(Fr(2), Fr(-1))
assert r == 1 and err == 0 and fp.fields(fp.encode(-1.0))[1] == 127                # opposite signs, exact
OPTS = [(o["id"], o["value"]) for o in Q["options"]]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("מחשב מחבר שני מספרי נקודה צפה, ומקבל מספר נקודה צפה. אבל האם התוצאה תמיד נכונה?"),
    P("היום נראה מתי חיבור מדויק, מתי הוא מעוגל, ומתי התוצאה אינסוף או אפס."),
    P("ובסוף נפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">I07 · נקודה צפה IEEE-754</div><h1>חיבור, שגיאת עיגול ודנורמלים</h1>'
         '<p>מתי חיבור מדויק, מתי הוא מעוגל, ומתי התוצאה אינסוף או אפס.</p>', layout="title")

idea = Scene("idea", "ארבעה צעדים", [
    P("חיבור בנקודה צפה נעשה בארבעה צעדים.", do=show("i-0")),
    P("ראשון, מיישרים: מזיזים את הנקודה של המספר הקטן, עד שיש לו אותה חזקה כמו לגדול.", do=show("i-1")),
    P("שני, מחברים את המנטיסות. שלישי, מנרמלים את התוצאה, אם היא עברה את השתיים.", do=show("i-2", "i-3")),
    P("ורביעי, מעגלים לעשרים ושלושה ביטים: לקרוב, ובתיקו לזוגי, בדיוק כמו בקידוד.", do=show("i-4")),
    P("כלומר, התוצאה היא תמיד המספר המיוצג הקרוב ביותר לסכום המדויק.", do=show("c-1")),
    P("ההפרש בין התוצאה לבין הסכום המדויק נקרא שגיאת העיגול. אם הסכום עצמו מיוצג, השגיאה אפס.", do=show("c-2"),
      hold=0.4),
], stage='<div class="fp-stack" style="gap:24px">'
         '<div id="i-0" class="fp-mid h" style="font-size:40px">$a+b$</div>'
         '<div id="i-1" class="fp-mid h" style="direction:rtl">1. יישור החזקות</div>'
         '<div id="i-2" class="fp-mid h" style="direction:rtl">2. חיבור המנטיסות</div>'
         '<div id="i-3" class="fp-mid h" style="direction:rtl">3. נירמול</div>'
         '<div id="i-4" class="fp-mid h" style="direction:rtl">4. עיגול ל-23 ביטים</div></div>',
   panel=st.card("c-1", "rule", "🔑 התוצאה = המספר המיוצג הקרוב ביותר לסכום המדויק")
         + st.card("c-2", "plain", "שגיאה = תוצאה פחות הסכום המדויק"))

ex1 = Scene("ex1", "מדויק או מעוגל", [
    P("נחבר שתים עשרה ועוד שלוש שמיניות. שתים עשרה זה אחת נקודה אחת כפול שתיים בחזקת שלוש.", do=show("a-1")),
    P("ושלוש שמיניות זה אחת נקודה אחת כפול שתיים בחזקת מינוס שתיים.", do=show("a-2")),
    P("מיישרים: מזיזים את הנקודה של הקטן חמישה מקומות שמאלה.", do=show("a-3")),
    P("מחברים, ומקבלים אחת נקודה אחת אפס אפס אפס אחת אחת כפול שתיים בחזקת שלוש. שבעה ביטים: נכנס בקלות.",
      do=show("a-4")),
    P("הסכום מיוצג בדיוק, ולכן אין שגיאה: שתים עשרה ושלוש שמיניות.", do=show("a-v"), hold=0.2),
    P("עכשיו עשר ועוד שתיים בחזקת מינוס עשרים ושתיים. ליד עשר, המרחק בין שכנים הוא שתיים בחזקת מינוס עשרים.",
      do=hide("x-sw1") + show("x-sw2", "b-1")),
    P("המספר הקטן הוא רק רבע מהמרחק הזה. הסכום נופל בין עשר לשכן שלו, קרוב יותר לעשר.", do=show("b-2")),
    P("אז התוצאה היא עשר. המספר הקטן נבלע, והשגיאה היא מינוס שתיים בחזקת מינוס עשרים ושתיים.", do=show("b-3")),
    P("ואם נוסיף פי שלושה, שלושה רבעים מהמרחק? עכשיו השכן העליון קרוב יותר, ומעגלים למעלה.", do=show("b-4")),
    P("השגיאה הפעם חיובית: התוצאה גדולה מהסכום המדויק. שגיאת עיגול יכולה להיות בשני הכיוונים.", do=show("b-t"),
      hold=0.4),
], stage='<div class="swap" style="--swap-h:520px">'
         '<div id="x-sw1"><div class="fp-stack" style="gap:22px">'
         '<div id="a-1" class="fp-mid h">$12=1.1_2\\cdot 2^{3}$</div>'
         '<div id="a-2" class="fp-mid h">$\\tfrac38=1.1_2\\cdot 2^{-2}=0.000011_2\\cdot 2^{3}$</div>'
         '<div id="a-3" class="fp-mid h">$1.100000_2+0.000011_2$</div>'
         '<div id="a-4" class="fp-mid h">$=1.100011_2\\cdot 2^{3}=12.375$</div></div></div>'
         '<div id="x-sw2" class="h"><div class="fp-stack" style="gap:22px">'
         '<div id="b-1" class="fp-mid h" style="direction:rtl">$[8,16):\\ $ מרווח $\\ 2^{-20}$</div>'
         '<div id="b-2" class="fp-mid h">$10+2^{-22}=10+\\tfrac14\\cdot 2^{-20}$</div>'
         '<div id="b-3" class="fp-mid h" style="direction:rtl">$\\to 10,\\quad$ שגיאה $\\ -2^{-22}$</div>'
         '<div id="b-4" class="fp-mid h" style="direction:rtl">$10+\\tfrac34\\cdot 2^{-20}\\to 10+2^{-20},\\quad$ שגיאה $\\ +2^{-22}$</div>'
         '</div></div></div>',
   panel=st.card("a-v", "rule", "🔑 סכום שמיוצג בדיוק: אין שגיאה")
         + st.card("b-t", "trap", "⚠️ שגיאת העיגול יכולה להיות חיובית או שלילית"))

ex2 = Scene("ex2", "אינסוף ואפס", [
    P("ומה אם הסכום גדול מדי? שתיים בחזקת מאה עשרים ושבע ועוד שתיים בחזקת מאה עשרים ושבע.", do=show("d-1")),
    P("הסכום המדויק הוא שתיים בחזקת מאה עשרים ושמונה. אבל המספר הסופי הגדול ביותר קטן ממנו.", do=show("d-2")),
    P("זאת גלישה, והתוצאה היא אינסוף.", do=show("d-3")),
    P("בצד השני, מספר ועוד הנגדי שלו נותן אפס בדיוק. למשל שתיים וחצי ועוד מינוס שתיים וחצי.", do=show("d-4")),
    P("וגם התוצאה יכולה לרדת מתחת לנורמלי הקטן ביותר, ואז היא דנורמלית. את זה תתרגלו בשאלות של השלב.",
      do=show("d-5"), hold=0.4),
], stage='<div class="fp-stack" style="gap:24px">'
         '<div id="d-1" class="fp-mid h">$2^{127}+2^{127}$</div>'
         '<div id="d-2" class="fp-mid h">$=2^{128}>(2-2^{-23})\\cdot 2^{127}$</div>'
         '<div id="d-3" class="fp-mid h">$\\to\\ \\infty$</div>'
         '<div id="d-4" class="fp-mid h">$2.5+(-2.5)=0$</div></div>',
   panel=st.card("d-5", "rule", "🔑 התוצאה יכולה להיות מדויקת, מעוגלת, $\\infty$, $0$ או דנורמלית"))

STEM = (f'<div class="qstem" style="font-size:30px"><span class="qid">{Q["id"]}</span>חיברנו שני מספרים מנורמלים, '
        'והאקספוננט של אחד מהם גדול ב-1 מהאקספוננט של השני. מה נכון?</div>')
exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: מחברים שני מספרים מנורמלים, והאקספוננט של אחד גדול באחת מהשני. מה נכון?", do=show("q-opts")),
    P("שלוש מהטענות הן 'תמיד' או 'רק אם'. כדי לפסול אותן מספיקה דוגמה אחת לכל אחת."),
    P("נבחר אחת ועוד שתיים בחזקת מינוס עשרים ושלוש, שהביט האחרון שלו אחת. ונוסיף לו שתיים, שהאקספוננט שלו גדול באחת.",
      do=show("z-1")),
    P("הסכום המדויק: שלוש ועוד שתיים בחזקת מינוס עשרים ושלוש.", do=show("z-2")),
    P("אבל בין שתיים לארבע המרחק הוא שתיים בחזקת מינוס עשרים ושתיים. הסכום נופל בדיוק באמצע: תיקו.", do=show("z-3")),
    P("לזוגי, והתוצאה היא שלוש. יש שגיאה, ולכן החיבור לא תמיד מדויק.", do=show("z-4", "q-x-d")),
    P("עכשיו שתיים ועוד אחת: שלוש בדיוק. שניהם חיוביים, והתוצאה מדויקת.", do=show("z-5", "q-x-c")),
    P("זה פוסל את הטענה שמדויק רק כשהסימנים שונים.", hold=0.2),
    P("ושתיים ועוד מינוס אחת: אחת בדיוק. סימנים שונים, ועדיין מדויק. זה פוסל את הטענה שמדויק רק כששניהם חיוביים.",
      do=show("z-6", "q-x-b")),
    P("נשארה התשובה: החיבור לא תמיד ייתן תוצאה מדויקת.", do=show("q-ok-a")),
    P("ומה מכריע? הביט האחרון של המספר הקטן. הוא שווה חצי מרווח של האקספוננט הגדול. אם הוא אחת, יכול להיווצר תיקו.",
      do=show("z-r"), hold=0.5),
], stage='<div class="fp-stack" style="gap:18px">'
         '<div id="z-1" class="fp-mid h">$(1+2^{-23})+2$</div>'
         '<div id="z-2" class="fp-mid h">$=3+2^{-23}$</div>'
         '<div id="z-3" class="fp-mid h" style="direction:rtl">$[2,4):\\ $ מרווח $\\ 2^{-22}$, $\\ 2^{-23}=\\tfrac12\\cdot 2^{-22}$</div>'
         '<div id="z-4" class="fp-mid h" style="direction:rtl">$\\to 3,\\quad$ שגיאה $\\ -2^{-23}$</div>'
         '<div id="z-5" class="fp-mid h">$2+1=3\\ \\checkmark$</div>'
         '<div id="z-6" class="fp-mid h">$2+(-1)=1\\ \\checkmark$</div>'
         '<div id="z-r" class="card rule h" style="font-size:30px">🔑 הביט האחרון של הקטן = חצי מרווח של הגדול</div></div>',
   panel=STEM + st.options("q", OPTS))

recap = Scene("recap", "סיכום", [
    P("לסיכום: מיישרים, מחברים, מנרמלים, ומעגלים לקרוב.", do=show("r-1")),
    P("אם הסכום המדויק מיוצג, אין שגיאה. אם לא, מקבלים את המספר הקרוב ביותר, והשגיאה יכולה להיות בכל כיוון.",
      do=show("r-2")),
    P("מספר קטן מספיק נבלע לגמרי, סכום גדול מדי נותן אינסוף, ומספר ועוד הנגדי שלו נותן אפס.", do=show("r-3")),
    P("ובשלב הבא, שלב הבוס, נפתור שאלות מבחן אמיתיות מכל הנושאים. בהצלחה!", hold=0.6),
], stage='<div class="fp-stack"><div class="fp-mid" style="font-size:40px">'
         '$a+b \\;\\to\\;$ יישור, חיבור, נירמול, עיגול</div></div>',
   panel=st.card("r-1", "rule", "🔑 התוצאה = המספר המיוצג הקרוב ביותר")
         + st.card("r-2", "plain", "סכום מיוצג: מדויק. אחרת: שגיאה $\\pm$")
         + st.card("r-3", "trap", "⚠️ קטן מדי נבלע · גדול מדי $\\infty$ · $x+(-x)=0$"))

VIDEO = Video("I07", "ieee754", "חיבור, שגיאת עיגול ודנורמלים", [title, idea, ex1, ex2, exam, recap],
              bank={"23A-B-Q7": "a"})

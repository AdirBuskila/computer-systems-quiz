# -*- coding: utf-8 -*-
"""I08 · בוס: שאלות מבחן אמיתיות — boss walkthrough (build: tools/video/vid.py I08).

Source: courses/ieee754/C08.js (boss: encode, decode, gaps, ratios, addition, as in the exam).
Exam anchors (none is a quiz/boss id, none a twin of one): 23B-B-Q3 (333 2/9; its twin 24A-A-Q3 is unused too),
23B-B-Q7 (the exponent field of A is larger by 1: can we tell B < A?), 23A-A-Q7 (A + B with A = 0x327FFFFF,
B = 0x197F0000: the rounding error).
Changed from the plan on purpose: 22B-B-Q7 ("the smallest number whose distance to its neighbour is 4") was left out.
Its key (E = 152, F all ones, negative) holds only if "distance" means the gap inside the exponent: -2^26
(E = 153, F = 0) is smaller and its neighbour toward zero, -(2^26 - 4), is also 4 away. 23B-B-Q7 replaces it.
Avoided on purpose: the six boss items (25B-A-Q3, 22B-B-Q3, 24B-A-Q7, 25A-A-Q7, 23B-A-Q7, 24S-A-Q3) and their
twins. Every word, field and sum is computed and checked on the hardware (fp.encode / numpy float32).
"""
from fractions import Fraction as Fr
import numpy as np
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_ieee754 as fp


def norm(a):
    e = 0
    while a >= 2:
        a, e = a / 2, e + 1
    while a < 1:
        a, e = a * 2, e - 1
    return e, a


def bits_after(m, n):
    r, out = m - 1, ""
    for _ in range(n):
        r *= 2
        out += str(int(r))
        r -= int(r)
    return out


# ---------------------------------------------------------------- Q1: 23B-B-Q3, 333 2/9
Q1 = BANK["23B-B-Q3"]
assert Q1["correctId"] == "a" and "333\\frac{2}{9}" in Q1["question"]
O1 = {o["id"]: int(o["value"], 16) for o in Q1["options"]}
X1 = 333 + Fr(2, 9)
e1, m1 = norm(X1)
assert f"{333:b}" == "101001101" and 333 == 256 + 64 + 8 + 4 + 1
assert bits_after(Fr(2, 9) + 1, 12) == "001110" * 2                       # the given 2/9 = 0.001110…
assert e1 == 8 and e1 + 127 == 135 == 0b10000111
F1 = bits_after(m1, 23)
assert F1 == "01001101" + "001110" * 2 + "001" and bits_after(m1, 27)[23:] == "1100"
q, cut = divmod((m1 - 1) * 2 ** 23, 1)
assert cut > Fr(1, 2)                                                     # 110… : more than half, round up
W1 = (135 << 23) + int(q) + 1
assert W1 == O1["a"] == 0x43A69C72 == fp.encode(float(X1)) and O1["b"] == W1 - 1
assert all(fp.fields(O1[i])[0] == 1 for i in "cd")                        # 8…: negative
assert O1["d"] == (W1 << 1) & 0xFFFFFFFF and O1["c"] == O1["d"] - 1                                 # the whole word shifted: no sign bit
assert {i for i in "abef" if fp.bits(O1[i])[9:17] == "01001101"} == {"a", "b"}
assert all(fp.fields(O1[i])[1] == 135 for i in "abef")
OPTS1 = [(o["id"], f'<span class="nobr" dir="ltr" style="font-family:Consolas">{o["value"]}</span>')
         for o in Q1["options"]]

# ---------------------------------------------------------------- Q2: 23B-B-Q7, E_A = E_B + 1
Q2 = BANK["23B-B-Q7"]
assert Q2["correctId"] == "a"
EX = {"pos": (2.0, 1.5), "neg": (-2.0, 1.0), "den": (2.0 ** -126, 2.0 ** -127), "frac": (2.0, 1.5)}
for A, B in EX.values():
    assert fp.fields(fp.encode(A))[1] == fp.fields(fp.encode(B))[1] + 1
assert -2.0 < 1.0                                                          # E_A larger, yet A < B
assert fp.fields(fp.encode(2.0 ** -127))[1] == 0 and 2.0 ** -127 < 2.0 ** -126   # B < A with B denormal
assert fp.fields(fp.encode(2.0))[2] < fp.fields(fp.encode(1.5))[2] and 1.5 < 2.0  # B < A with F_A < F_B
OPTS2 = [(o["id"], o["value"]) for o in Q2["options"]]

# ---------------------------------------------------------------- Q3: 23A-A-Q7, A + B
Q3 = BANK["23A-A-Q7"]
assert Q3["correctId"] == "a"
A, B = 0x327FFFFF, 0x197F0000
assert fp.fields(A) == (0, 100, 2 ** 23 - 1) and fp.fields(B) == (0, 50, 0x7F0000)
VA, VB = fp.value(A), fp.value(B)
ULP = Fr(2) ** (100 - 127 - 23)
assert ULP == Fr(2) ** -50 and Fr(2) ** -77 < VB < Fr(2) ** -76 < ULP / 2 == Fr(2) ** -51
R = np.float32(fp.hw(A)) + np.float32(fp.hw(B))
assert Fr(float(R)) == VA                                                  # B disappears
err = Fr(float(R)) - (VA + VB)
assert err == -VB and abs(err) == VB                                       # |error| = the smaller addend
G = Fr(1, 2 ** 20)                                                         # the general case: both signs occur
assert Fr(float(np.float32(10) + np.float32(2.0 ** -22))) - (10 + G / 4) < 0
assert Fr(float(np.float32(10) + np.float32(3 * 2.0 ** -22))) - (10 + 3 * G / 4) > 0
OPTS3 = [(o["id"], o["value"]) for o in Q3["options"]]

# ---------------------------------------------------------------- figures
CUT = lambda keep, cut: (f'<div class="fp-mid" dir="ltr" style="font-family:Consolas">'
                         f'<span class="fp-g fp-f">{keep}</span> | <span style="color:var(--warn)">{cut}…</span></div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("הגענו לשלב הבוס. בסרטון הזה נפתור שלוש שאלות אמיתיות ממבחנים, כמו שהן."),
    P("שאלת קידוד עם עיגול, שאלה על השוואה בין מספרים, ושאלה על שגיאת עיגול בחיבור."),
    P("בכל שאלה: קודם מחשבים בעצמנו, ורק אחר כך פוסלים מסיחים.", hold=0.4),
], stage='<div class="kicker">I08 · נקודה צפה IEEE-754</div><h1>בוס: שאלות מבחן אמיתיות</h1>'
         '<p>שלוש שאלות ממבחנים: קידוד ועיגול, השוואה, ושגיאה בחיבור.</p>', layout="title")

STEM1 = (f'<div class="qstem" style="font-size:31px"><span class="qid">{Q1["id"]}</span>כיצד ייוצג $333\\frac{{2}}{{9}}$ '
         'ב-Single Precision? נתון: $\\frac29=[0.001110\\,001110\\ldots]_2$</div>')
q1 = Scene("q1", "שאלה 1: קידוד", [
    P("שאלה ראשונה: איך ייוצג שלוש מאות שלושים ושלוש ושני תשיעיות? נתון ששני תשיעיות הם אפס אפס אחת אחת אחת אפס שחוזר.",
      do=show("q1-opts")),
    P("שלוש מאות שלושים ושלוש: מאתיים חמישים ושש, שישים וארבע, שמונה, ארבע ואחת.", do=show("a-1")),
    P("בבינארי: אחת אפס אחת אפס אפס אחת אחת אפס אחת. תשע ספרות, ולכן החזקה שמונה.", do=show("a-2")),
    P("השדה $E$: שמונה ועוד מאה עשרים ושבע, מאה שלושים וחמש. והמספר חיובי.", do=show("a-3"),
      say="השדה אִי: שמונה ועוד מאה עשרים ושבע, מאה שלושים וחמש. והמספר חיובי."),
    P("כבר אפשר לפסול: המילים שמתחילות בשמונה הן שליליות. הן בעצם המילה הנכונה, מוזזת ביט אחד שמאלה.",
      do=show("q1-x-c", "q1-x-d")),
    P("השבר מתחיל בשמונת הביטים של שלוש מאות שלושים ושלוש אחרי האחת: אפס אחת אפס אפס אחת אחת אפס אחת.", do=show("a-4")),
    P("במילים שמתחילות ב-$\\mathtt{4393}$ השבר מתחיל אחרת. גם הן נפסלות.", do=show("q1-x-e", "q1-x-f"),
      say="במילים שמתחילות בארבע שלוש תשע שלוש השבר מתחיל אחרת. גם הן נפסלות."),
    P("אחרי שמונת הביטים באים חמישה עשר ביטים של שני תשיעיות: אפס אפס אחת אחת אחת אפס, פעמיים, ועוד אפס אפס אחת.",
      do=show("a-5")),
    P("והחתוך מתחיל באחת אחת אפס: הביט הראשון אחת ויש אחריו עוד אחת. יותר מחצי, ומעגלים למעלה.", do=show("a-6")),
    P("אפס אפס אחת בסוף הופך לאפס אחת אפס. הספרה האחרונה שתיים, והתשובה $\\mathtt{0x43A69C72}$.",
      do=show("q1-ok-a", "q1-x-b", "q1-n-b"),
      say="אפס אפס אחת בסוף הופך לאפס אחת אפס. הספרה האחרונה שתיים, והתשובה הֶקְסָה ארבע שלוש אֵיי שש תשע סִי שבע שתיים."),
    P("והמילה שנגמרת באחת היא שוב החיתוך בלי עיגול.", hold=0.5),
], stage='<div class="fp-stack" style="gap:16px">'
         '<div id="a-1" class="fp-mid h">$333=256+64+8+4+1$</div>'
         '<div id="a-2" class="fp-mid h">$=101001101_2=1.01001101_2\\cdot 2^{8}$</div>'
         '<div id="a-3" class="fp-mid h">$S=0,\\quad E=8+127=135=10000111_2$</div>'
         '<div id="a-4" class="fp-mid h" style="font-family:Consolas"><span class="fp-g fp-f">01001101</span>'
         '<span style="color:var(--muted)">???????????????</span></div>'
         f'<div id="a-5" class="h">{CUT(F1, bits_after(m1, 27)[23:])}</div>'
         f'<div id="a-6" class="h">{CUT(fp.bits(W1)[9:], "")}</div></div>',
   panel=STEM1 + st.options("q1", OPTS1, notes={"b": "בלי עיגול"}))

STEM2 = (f'<div class="qstem" style="font-size:31px"><span class="qid">{Q2["id"]}</span>שדה האקספוננט של $A$ '
         'גדול ב-1 משדה האקספוננט של $B$. מה נכון?</div>')
q2 = Scene("q2", "שאלה 2: השוואה", [
    P("שאלה שנייה: שדה האקספוננט של $A$ גדול באחת משדה האקספוננט של $B$. מה נכון?", do=show("q2-opts"),
      say="שאלה שנייה: שדה האקספוננט של אֵיי גדול באחת משדה האקספוננט של בִּי. מה נכון?"),
    P("האינטואיציה אומרת: אקספוננט גדול, מספר גדול. אבל זה נכון רק לגודל, כלומר לערך המוחלט.", do=show("b-0")),
    P("נבדוק דוגמה שלילית: $A$ מינוס שתיים, $B$ אחת. השדות מאה עשרים ושמונה ומאה עשרים ושבע, כמו שצריך.",
      do=show("b-1"), say="נבדוק דוגמה שלילית: אֵיי מינוס שתיים, בִּי אחת. השדות מאה עשרים ושמונה ומאה עשרים ושבע, כמו שצריך."),
    P("ופה $B$ גדול מ-$A$. אז אי אפשר להבטיח ש-$B$ קטן. זה פוסל את 'בטוח שתמיד'.", do=show("q2-x-b"),
      say="ופה בִּי גדול מאֵיי. אז אי אפשר להבטיח שבִּי קטן. זה פוסל את 'בטוח שתמיד'."),
    P("'רק אם שניהם מנורמלים'? $A$ שתיים בחזקת מינוס מאה עשרים ושש, השדה שלו אחת. $B$ חצי ממנו, דנורמלי.",
      do=show("b-2"), say="'רק אם שניהם מנורמלים'? אֵיי שתיים בחזקת מינוס מאה עשרים ושש, השדה שלו אחת. בִּי חצי ממנו, דנורמלי."),
    P("השדות אחת ואפס, ו-$B$ קטן מ-$A$, למרות ש-$B$ אינו מנורמל. נפסל.", do=show("q2-x-c"),
      say="השדות אחת ואפס, ובִּי קטן מאֵיי, למרות שבִּי אינו מנורמל. נפסל."),
    P("'רק אם גם השבר של $A$ גדול'? $A$ שתיים, השבר שלו אפס. $B$ אחת וחצי, השבר שלו חצי.", do=show("b-3"),
      say="'רק אם גם השבר של אֵיי גדול'? אֵיי שתיים, השבר שלו אפס. בִּי אחת וחצי, השבר שלו חצי."),
    P("והנה $B$ קטן מ-$A$ עם שבר גדול יותר. נפסל.", do=show("q2-x-d"), say="והנה בִּי קטן מאֵיי עם שבר גדול יותר. נפסל."),
    P("התשובה: אי אפשר לדעת. הסימן קובע, והשדות לבדם לא מספיקים.", do=show("q2-ok-a"), hold=0.5),
], stage='<div class="fp-stack" style="gap:24px">'
         '<div id="b-0" class="fp-mid h" style="direction:rtl">$E_A=E_B+1 \\;\\Rightarrow\\; |B|<|A|$</div>'
         '<div id="b-1" class="fp-mid h">$A=-2\\ (E=128),\\quad B=1\\ (E=127):\\quad B>A$</div>'
         '<div id="b-2" class="fp-mid h">$A=2^{-126}\\ (E=1),\\quad B=2^{-127}\\ (E=0):\\quad B<A$</div>'
         '<div id="b-3" class="fp-mid h">$A=2\\ (F=0),\\quad B=1.5\\ (F=0.5):\\quad B<A$</div></div>',
   panel=STEM2 + st.options("q2", OPTS2))

STEM3 = (f'<div class="qstem" style="font-size:26px"><span class="qid">{Q3["id"]}</span>'
         '<span dir="ltr">$A=\\mathtt{0x327FFFFF}$, $B=\\mathtt{0x197F0000}$</span>. '
         'השגיאה היא $R-(A+B)$. מה נכון?</div>')
q3 = Scene("q3", "שאלה 3: שגיאה בחיבור", [
    P("שאלה שלישית: מחברים שתי מילים, ושואלים על שגיאת העיגול: התוצאה פחות הסכום המדויק.", do=show("q3-opts")),
    P("$A$ הוא $\\mathtt{0x327FFFFF}$. השדה $E$ שלו מאה, והשבר כולו אחדות.", do=show("c-1"),
      say="אֵיי הוא הֶקְסָה שלוש שתיים שבע ואחריו חמש פעמים אֶף. השדה אִי שלו מאה, והשבר כולו אחדות."),
    P("האקספוננט האמיתי מינוס עשרים ושבע, ולכן $A$ קצת פחות משתיים בחזקת מינוס עשרים ושש. המרווח שם: שתיים בחזקת מינוס חמישים.",
      do=show("c-2"), say="האקספוננט האמיתי מינוס עשרים ושבע, ולכן אֵיי קצת פחות משתיים בחזקת מינוס עשרים ושש. המרווח שם: שתיים בחזקת מינוס עשרים ושבע ועוד מינוס עשרים ושלוש, כלומר מינוס חמישים."),
    P("$B$ הוא $\\mathtt{0x197F0000}$: השדה $E$ חמישים, כלומר $B$ בערך שתיים בחזקת מינוס שבעים ושש.",
      do=show("c-3"), say="בִּי הוא הֶקְסָה אחת תשע שבע אֶף וארבעה אפסים: השדה אִי חמישים, כלומר בִּי בערך שתיים בחזקת מינוס שבעים ושש."),
    P("חצי מרווח ליד $A$ הוא שתיים בחזקת מינוס חמישים ואחת. $B$ קטן ממנו בהרבה.", do=show("c-4"),
      say="חצי מרווח ליד אֵיי הוא שתיים בחזקת מינוס חמישים ואחת. בִּי קטן ממנו בהרבה."),
    P("לכן הסכום מעוגל חזרה ל-$A$. $B$ נבלע לגמרי.", do=show("c-5"), say="לכן הסכום מעוגל חזרה לאֵיי. בִּי נבלע לגמרי."),
    P("השגיאה: $A$ פחות $A$ ועוד $B$, כלומר מינוס $B$. בערכה המוחלט היא בדיוק המחובר הקטן.", do=show("c-6", "q3-ok-a"),
      say="השגיאה: אֵיי פחות, בסוגריים, אֵיי ועוד בִּי. כלומר מינוס בִּי. בערכה המוחלט היא בדיוק המחובר הקטן."),
    P("זה פוסל את 'קטנה מהמחובר', את 'גדולה ממנו', ואת 'השגיאה אפס'.", do=show("q3-x-b", "q3-x-c", "q3-x-d")),
    P("ושתי הטענות על המקרה הכללי? כבר ראינו בשלב הקודם שגיאה שלילית בעשר ועוד מעט, ושגיאה חיובית בעשר ועוד קצת יותר.",
      do=show("c-7", "q3-x-e", "q3-x-f")),
    P("אז גם כשהמחוברים חיוביים, השגיאה יכולה להיות בכל סימן.", hold=0.5),
], stage='<div class="fp-stack" style="gap:18px">'
         '<div id="c-1" class="fp-mid h">$A:\\ E=100,\\ F=11\\ldots1$</div>'
         '<div id="c-2" class="fp-mid h" style="direction:rtl">$A\\approx 2^{-26},\\quad$ מרווח $\\ 2^{-27-23}=2^{-50}$</div>'
         '<div id="c-3" class="fp-mid h">$B:\\ E=50,\\quad B\\approx 2^{-76}$</div>'
         '<div id="c-4" class="fp-mid h">$B<2^{-51}=\\tfrac12\\cdot 2^{-50}$</div>'
         '<div id="c-5" class="fp-mid h">$R=A$</div>'
         '<div id="c-6" class="fp-mid h">$R-(A+B)=-B$</div>'
         '<div id="c-7" class="fp-mid h">$10+2^{-22}:\\ -\\qquad 10+3\\cdot 2^{-22}:\\ +$</div></div>',
   panel='<div class="fp-q3">' + STEM3 + st.options("q3", OPTS3) + "</div>")

recap = Scene("recap", "סיכום", [
    P("סיכום הבוס: בשאלות קידוד, בונים את המילה בעצמנו, ואז פוסלים לפי סימן, אקספוננט, תחילת השבר, ועיגול.",
      do=show("r-1")),
    P("בשאלות 'מה נכון', לכל טענה של 'תמיד' או 'רק אם' מחפשים דוגמה נגדית אחת. ולא לשכוח את הסימן ואת הדנורמלים.",
      do=show("r-2")),
    P("ובשאלות חיבור, משווים את המחובר הקטן לחצי המרווח ליד הגדול.", do=show("r-3")),
    P("זהו, סיימתם את כל שלבי הנקודה הצפה. בהצלחה במבחן!", hold=0.6),
], stage='<div class="fp-stack"><div class="fp-big" style="font-size:54px">$X=(-1)^S\\cdot 2^{E-127}\\cdot 1.F$</div></div>',
   panel=st.card("r-1", "rule", "🔑 קידוד: סימן · $E$ · תחילת $F$ · עיגול")
         + st.card("r-2", "rule", "🔑 'תמיד' / 'רק אם': דוגמה נגדית אחת")
         + st.card("r-3", "rule", "🔑 חיבור: הקטן מול חצי מרווח של הגדול"))

VIDEO = Video("I08", "ieee754", "בוס: שאלות מבחן אמיתיות", [title, q1, q2, q3, recap],
              bank={"23B-B-Q3": "a", "23B-B-Q7": "a", "23A-A-Q7": "a"})

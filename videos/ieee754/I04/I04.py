# -*- coding: utf-8 -*-
"""I04 · קידוד מספר פשוט — video script (build: tools/video/vid.py I04).

Source: courses/ieee754/C04.js (lesson + goal: a decimal with a finite binary form -> the 32-bit hex word).
Exam part: an original question "בסגנון מבחן" (bank={}): every encoding item of the bank has an infinite binary
fraction (they belong to I05 and the boss). The question, -37.125, has the exam's shape: one word and its usual wrong
neighbours (the sign, the exponent off by one, the hidden 1 written into F).
Avoided on purpose: every number of the C04 quiz and lesson (12.5, -0.75, 100, 0.15625 = 5/32, -6.625) and so the
plan's -0.15625 (a sign twin of C04-Q6), and 6.75 (a C02 option). Worked examples: 22.25 -> 0x41B20000 and
-0.40625 = -13/32 -> 0xBED00000. Each word is built bit by bit here and asserted against the hardware (fp.encode).
"""
from fractions import Fraction as Fr
from vid import P, Scene, Video, show, hide
import stage as st
import w_ieee754 as fp


def build(x):
    """exact encoding of a number whose binary form is finite and short: (S, e, E, fraction bits, word)"""
    s, a = (1, -x) if x < 0 else (0, x)
    e = 0
    while a >= 2:
        a, e = a / 2, e + 1
    while a < 1:
        a, e = a * 2, e - 1
    f, r = "", a - 1
    for _ in range(23):
        r *= 2
        f += str(int(r))
        r -= int(r)
    assert r == 0, "not finite in 23 bits"
    E = e + 127
    return s, e, E, f, int(f"{s}{E:08b}{f}", 2)


# ---------------------------------------------------------------- numbers (verified)
X1 = Fr(89, 4)                                                       # 22.25
S1, e1, E1, F1, W1 = build(X1)
assert 22 == 16 + 4 + 2 and f"{22:b}" == "10110" and Fr(1, 4) == Fr(int("01", 2), 4)   # 10110.01_2
assert (S1, e1, E1) == (0, 4, 131) and f"{E1:08b}" == "10000011" and F1.startswith("011001") and set(F1[6:]) == {"0"}
assert build(Fr(21, 4))[2] == 129 and build(Fr(21, 4))[3].startswith("0101")
assert W1 == 0x41B20000 == fp.encode(22.25) and fp.value(W1) == X1
assert [f"{W1:032b}"[i:i + 4] for i in range(0, 16, 4)] == ["0100", "0001", "1011", "0010"]

X2 = -Fr(13, 32)                                                     # -0.40625
S2, e2, E2, F2, W2 = build(X2)
doubles, r = [], Fr(13, 32)                                          # the doubling table
while r:
    r *= 2
    doubles.append((r, int(r)))
    r -= int(r)
assert [d for _, d in doubles] == [0, 1, 1, 0, 1]                    # 0.01101_2
assert (S2, e2, E2) == (1, -2, 125) and f"{E2:08b}" == "01111101" and F2.startswith("101") and set(F2[3:]) == {"0"}
assert W2 == 0xBED00000 == fp.encode(-0.40625) and fp.value(W2) == X2
assert [f"{W2:032b}"[i:i + 4] for i in range(0, 16, 4)] == ["1011", "1110", "1101", "0000"]
assert fp.encode(0.40625) == 0x3ED00000 != W2

# the original exam question: -37.125
XQ = -Fr(297, 8)
SQ, eQ, EQ, FQ, WQ = build(XQ)
assert f"{37:b}" == "100101" and (SQ, eQ, EQ) == (1, 5, 132) and FQ.startswith("00101001") and set(FQ[8:]) == {"0"}
assert WQ == 0xC2148000 == fp.encode(-37.125)
OPT = {"a": WQ,
       "b": WQ & 0x7FFFFFFF,                                        # the sign forgotten
       "c": WQ - (1 << 23),                                         # E = 131: one shift too few
       "d": int(f"1{EQ:08b}" + ("1" + FQ)[:23], 2)}                 # the hidden 1 written into F
assert {k: f"{v:08X}" for k, v in OPT.items()} == {"a": "C2148000", "b": "42148000", "c": "C1948000", "d": "C24A4000"}
assert fp.value(OPT["c"]) == XQ / 2 and fp.value(OPT["b"]) == -XQ
assert [k for k, v in OPT.items() if fp.value(v) == XQ] == ["a"]
OPTS = [(k, f'<span class="nobr" dir="ltr" style="font-family:Consolas">0x{OPT[k]:08X}</span>') for k in "cadb"]


def word(pfx, w):
    """the word widget with its hex digits hidden too: they are the answer here, shown last"""
    return fp.word(pfx, w).replace('class="fp-hex"', 'class="fp-hex h"')


HEX = lambda p: [f"{p}-h-{k}" for k in range(8)]
NIB = lambda p: [f"{p}-n-{k}" for k in range(8)]
FLD = lambda p: [f"{p}-{n}" for n in "sef"] + [f"{p}-l{n}" for n in "sef"]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("עד עכשיו קראנו מילים. היום נלך בכיוון ההפוך: ממספר עשרוני למילה בהקסה."),
    P("נכיר מתכון של חמישה צעדים, ונפעיל אותו על מספר חיובי ועל מספר שלילי קטן מאחת."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">I04 · נקודה צפה IEEE-754</div><h1>קידוד מספר פשוט</h1>'
         '<p>להפוך מספר עשרוני עם כתיב בינארי סופי להקסה של 32 ביטים.</p>', layout="title")

idea = Scene("idea", "המתכון", [
    P("קידוד הוא פענוח הפוך. יש חמישה צעדים.", do=show("i-0")),
    P("ראשון, הסימן: אם המספר שלילי, $S$ הוא אחת, וממשיכים עם הערך המוחלט.", do=show("p-1"),
      say="ראשון, הסימן: אם המספר שלילי, אֶס הוא אחת, וממשיכים עם הערך המוחלט."),
    P("שני, כותבים את הערך בבינארי: את החלק השלם לחוד, ואת החלק שאחרי הנקודה לחוד.", do=show("p-2", "i-2")),
    P("שלישי, מנרמלים: מזיזים את הנקודה עד שנשארת בדיוק אחת אחת משמאל לה.", do=show("p-3", "i-3")),
    P("רביעי, האקספוננט: מספר ההזזות, ועוד מאה עשרים ושבע. בפענוח חיסרנו, ובקידוד מוסיפים.", do=show("p-4", "i-4")),
    P("חמישי, השבר: מה שאחרי הנקודה, ומשלימים באפסים עד עשרים ושלושה ביטים. את האחת שמשמאל לא כותבים.",
      do=show("p-5")),
    P("ואז מחברים את שלושת השדות, וקוראים אותם בארבעות כספרות הקסה.", do=show("i-r"), hold=0.4),
], stage='<div class="fp-stack" style="gap:24px">'
         '<div id="i-0" class="fp-mid h" style="font-size:40px">$x \\;\\to\\; S\\,|\\,E\\,|\\,F \\;\\to\\; \\mathtt{0x\\ldots}$</div>'
         '<div id="i-2" class="fp-mid h">$|x| = 101.01_2$</div>'
         '<div id="i-3" class="fp-mid h">$=1.0101_2\\cdot 2^{2}$</div>'
         '<div id="i-4" class="fp-mid h">$E=2+127=129$</div></div>',
   panel=st.card("p-1", "plain", "1. סימן: $S=1$ לשלילי")
         + st.card("p-2", "plain", "2. הערך המוחלט בבינארי")
         + st.card("p-3", "plain", "3. נירמול: $1.F\\cdot 2^{e}$")
         + st.card("p-4", "plain", "4. $E=e+127$")
         + st.card("p-5", "plain", "5. $F$: אחרי הנקודה, עד 23 ביטים")
         + st.card("i-r", "rule", "🔑 ואז: ארבעה ביטים = ספרת הקסה אחת"))

ex1 = Scene("ex1", "22.25", [
    P("נקודד את עשרים ושתיים ורבע. המספר חיובי, ולכן הסימן אפס.", do=show("a-1", "a-s")),
    P("החלק השלם: עשרים ושתיים הם שש עשרה ועוד ארבע ועוד שתיים, כלומר אחת אפס אחת אחת אפס.", do=show("x-1")),
    P("והרבע הוא אפס נקודה אפס אחת בבינארי. ביחד: אחת אפס אחת אחת אפס, נקודה, אפס אחת.", do=show("x-2")),
    P("מנרמלים: מזיזים את הנקודה ארבעה מקומות שמאלה, עד שנשארת אחת אחת לפניה. לכן החזקה ארבע.",
      do=show("x-3")),
    P("האקספוננט: ארבע ועוד מאה עשרים ושבע, מאה שלושים ואחת. בבינארי: אחת, ארבעה אפסים, אחת אחת.",
      do=show("a-e")),
    P("השבר הוא מה שאחרי הנקודה: אפס אחת אחת אפס אפס אחת, ואחריו אפסים.", do=show("a-f")),
    P("עכשיו מציבים את הביטים במילה.", do=show(*NIB("wa"), *FLD("wa"))),
    P("וקוראים בארבעות: אפס אחת אפס אפס זה ארבע. אפס אפס אפס אחת זה אחת.", do=show("wa-h-0", "wa-h-1")),
    P("אחת אפס אחת אחת זה $\\mathtt{B}$, ואפס אפס אחת אפס זה שתיים. השאר אפסים.",
      do=show(*HEX("wa")[2:]), say="אחת אפס אחת אחת זה בִּי, ואפס אפס אחת אפס זה שתיים. השאר אפסים."),
    P("המילה: $\\mathtt{0x41B20000}$.", do=show("a-v")),
    P("שימו לב: ספרות ההקסה לא מתחלקות לפי השדות. הן נחתכות כל ארבעה ביטים, מההתחלה.", do=show("a-t"), hold=0.4),
], stage=f'<div class="fp-stack" style="gap:18px">'
         '<div id="x-1" class="fp-mid h">$22=16+4+2=10110_2$</div>'
         '<div id="x-2" class="fp-mid h">$22.25=10110.01_2$</div>'
         '<div id="x-3" class="fp-mid h">$=1.011001_2\\cdot 2^{4}$</div>'
         f'{word("wa", W1)}</div>',
   panel=st.card("a-1", "ex", "$22.25$")
         + st.card("a-s", "plain", "$S=0$")
         + st.card("a-e", "plain", "$E=4+127=131=10000011_2$")
         + st.card("a-f", "plain", "$F=\\mathtt{011001}0\\ldots0$")
         + st.card("a-v", "rule", "🔑 $22.25=\\mathtt{0x41B20000}$")
         + st.card("a-t", "trap", "⚠️ קובצים לארבעות מתחילת המילה, לא מתחילת כל שדה"))

ex2 = Scene("ex2", "מספר קטן מאחת", [
    P("עכשיו מינוס שלוש עשרה חלקי שלושים ושתיים. הסימן אחת, וממשיכים עם שלוש עשרה חלקי שלושים ושתיים.",
      do=show("b-1", "b-s")),
    P("לשבר כזה משתמשים בהכפלות: כופלים בשתיים, ורושמים את הספרה שלפני הנקודה.", do=show("t-h")),
    P("פעמיים שלוש עשרה חלקי שלושים ושתיים זה שלוש עשרה חלקי שש עשרה: פחות מאחת. רושמים אפס.", do=show("t-1")),
    P("שוב פעמיים: שלוש עשרה חלקי שמונה, יותר מאחת. רושמים אחת, ומורידים את האחת.", do=show("t-2")),
    P("ממשיכים כך עד שנשאר אפס: אפס, אחת, אחת, אפס, אחת.", do=show("t-3", "t-4", "t-5")),
    P("אז המספר הוא אפס נקודה אפס אחת אחת אפס אחת. כאן הנקודה זזה ימינה, שני מקומות, והחזקה מינוס שתיים.",
      do=show("y-1")),
    P("האקספוננט: מינוס שתיים ועוד מאה עשרים ושבע, מאה עשרים וחמש. אפס, חמש אחדות, אפס, אחת.", do=show("b-e")),
    P("השבר: אחת אפס אחת ואפסים. ומציבים במילה.", do=show("b-f", *NIB("wb"), *FLD("wb"))),
    P("בארבעות: $\\mathtt{B}$, $\\mathtt{E}$, $\\mathtt{D}$, ואפסים. המילה היא $\\mathtt{0xBED00000}$.",
      do=show(*HEX("wb"), "b-v"), say="בארבעות: בִּי, אִי, דִּי, ואפסים. המילה היא הֶקְסָה בִּי אִי דִּי ואחריו חמישה אפסים."),
    P("ומספר קטן מאחת תמיד נותן חזקה שלילית, ולכן השדה $E$ קטן ממאה עשרים ושבע.", do=show("b-t"),
      say="ומספר קטן מאחת תמיד נותן חזקה שלילית, ולכן השדה אִי קטן ממאה עשרים ושבע.", hold=0.4),
], stage='<div class="fp-stack" style="gap:14px">'
         '<table class="fp-tbl h" id="t-h"><thead><tr><th>כפול 2</th><th>ספרה</th></tr></thead><tbody>'
         + "".join(f'<tr id="t-{i + 1}" class="h"><td>$\\tfrac{{{v.numerator}}}{{{v.denominator}}}$</td><td>${d}$</td></tr>'
                   for i, (v, d) in enumerate(doubles))
         + '</tbody></table>'
         '<div id="y-1" class="fp-mid h">$\\tfrac{13}{32}=0.01101_2=1.101_2\\cdot 2^{-2}$</div>'
         f'{word("wb", W2)}</div>',
   panel=st.card("b-1", "ex", "$-0.40625=-\\tfrac{13}{32}$")
         + st.card("b-s", "plain", "$S=1$")
         + st.card("b-e", "plain", "$E=-2+127=125=01111101_2$")
         + st.card("b-f", "plain", "$F=\\mathtt{101}0\\ldots0$")
         + st.card("b-v", "rule", "🔑 $-0.40625=\\mathtt{0xBED00000}$")
         + st.card("b-t", "trap", "⚠️ $|x|<1$: החזקה שלילית ו-$E<127$"))

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>כיצד ייוצג המספר $-37.125$ בייצוג '
        'Single Precision Floating Point?</div>')
exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: איך ייוצג מינוס שלושים ושבע ושמינית? יש ארבע מילים לבחירה.", do=show("q-opts")),
    P("הסימן שלילי, ולכן הספרה הראשונה שמונה או יותר. המילה שמתחילה בארבע נפסלת.", do=show("q-x-b")),
    P("שלושים ושבע הם שלושים ושתיים ועוד ארבע ועוד אחת: אחת אפס אפס אחת אפס אחת. והשמינית היא אפס אפס אחת.",
      do=show("z-1")),
    P("מנרמלים: הנקודה זזה חמישה מקומות שמאלה, ולכן השדה $E$ הוא מאה שלושים ושתיים.", do=show("z-2"),
      say="מנרמלים: הנקודה זזה חמישה מקומות שמאלה, ולכן השדה אִי הוא מאה שלושים ושתיים."),
    P("השבר: אפס אפס אחת אפס אחת אפס אפס אחת, ואחריו אפסים.", do=show("z-3")),
    P("מציבים ומקבצים: אחת אחת אפס אפס זה $\\mathtt{C}$, ואחר כך שתיים, אחת, ארבע, שמונה. $\\mathtt{0xC2148000}$.",
      do=show(*NIB("wq"), *FLD("wq"), *HEX("wq"), "q-ok-a"),
      say="מציבים ומקבצים: אחת אחת אפס אפס זה סִי, ואחר כך שתיים, אחת, ארבע, שמונה. הֶקְסָה סִי שתיים אחת ארבע שמונה ושלושה אפסים."),
    P("המסיח שמתחיל ב-$\\mathtt{C19}$ הוא חזקה ארבע במקום חמש: חצי מהמספר.", do=show("q-x-c", "q-n-c"),
      say="המסיח שמתחיל בסִי אחת תשע הוא חזקה ארבע במקום חמש: חצי מהמספר."),
    P("והמסיח $\\mathtt{0xC24A4000}$ כתב גם את האחת שלפני הנקודה בתוך השבר. זאת הטעות של האחת הסמויה.",
      do=show("q-x-d", "q-n-d"),
      say="והמסיח הֶקְסָה סִי שתיים ארבע אֵיי ארבע ושלושה אפסים כתב גם את האחת שלפני הנקודה בתוך השבר. זאת הטעות של האחת הסמויה.",
      hold=0.5),
], stage=f'<div class="fp-stack" style="gap:18px">'
         '<div id="z-1" class="fp-mid h">$37.125=100101.001_2$</div>'
         '<div id="z-2" class="fp-mid h">$=1.00101001_2\\cdot 2^{5},\\quad E=132=10000100_2$</div>'
         '<div id="z-3" class="fp-mid h">$F=\\mathtt{00101001}0\\ldots0$</div>'
         f'{word("wq", WQ)}</div>',
   panel=STEM + st.options("q", OPTS, notes={"c": "$\\div 2$", "d": "1 בתוך F"}))

recap = Scene("recap", "סיכום", [
    P("לסיכום, המתכון: סימן, ערך מוחלט בבינארי, נירמול, אקספוננט, שבר.", do=show("r-1")),
    P("חלק שלם כותבים כסכום של חזקות של שתיים. חלק שבור מוצאים בהכפלות.", do=show("r-2")),
    P("בקידוד מוסיפים מאה עשרים ושבע לחזקה, ומספר קטן מאחת נותן שדה קטן ממאה עשרים ושבע.", do=show("r-3")),
    P("את האחת שלפני הנקודה לא כותבים, ואת ההקסה קוראים בארבעות מתחילת המילה.", do=show("r-4")),
    P("בשלב הבא נקודד מספרים שהכתיב הבינארי שלהם לא נגמר, ונלמד לעגל. נתראה.", hold=0.6),
], stage='<div class="fp-stack"><div class="fp-mid" style="font-size:40px">'
         '$x \\;\\to\\; \\pm 1.F\\cdot 2^{e} \\;\\to\\; S\\,|\\,e+127\\,|\\,F \\;\\to\\; \\mathtt{0x\\ldots}$</div></div>',
   panel=st.card("r-1", "rule", "🔑 סימן · בינארי · נירמול · $E=e+127$ · $F$")
         + st.card("r-2", "plain", "שבר: כופלים ב-2 ורושמים את הספרה השלמה")
         + st.card("r-3", "plain", "$|x|<1$ נותן $E<127$")
         + st.card("r-4", "trap", "⚠️ בלי ה-1 הסמוי ב-$F$; ארבעות מתחילת המילה"))

VIDEO = Video("I04", "ieee754", "קידוד מספר פשוט", [title, idea, ex1, ex2, exam, recap], bank={})

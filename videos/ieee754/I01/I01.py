# -*- coding: utf-8 -*-
"""I01 · מבנה 32 הביטים — video script (build: tools/video/vid.py I01).

Source: courses/ieee754/C01.js (lesson + goal: split a 32-bit hex word into S | E | F).
Exam anchor: 23A-A-Q3 (how is -17 1/7 stored), which no guided quiz uses (vid.py refuses quiz ids) and which has no
content twin in the bank (23B-A-Q3 is 3 6/7, a different number). Solved here by reading the fields of the options:
the sign eliminates nothing, the E field eliminates three, and F decides (the 24th bit is 0, so no rounding: the
rounding rule itself is left to I05).
Avoided on purpose: every word used by any ieee754 level (0x41200000 of the lesson, 0xC0D40000, 0x40490FDB,
0x3F800000, 0x40000000, 0xBF800000, 0x7F800000, …) and the boss exam ids. Worked examples: 0x40B00000, 0xC2F50000.
Every field below is computed from the word and asserted; the exam answer is checked as the nearest float32.
"""
from fractions import Fraction as Fr
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_ieee754 as fp

# ---------------------------------------------------------------- numbers (verified)
W1 = 0x40B00000
S1, E1, F1 = fp.fields(W1)
assert fp.bits(W1) == "0" "10000001" "01100000000000000000000"
assert (S1, E1) == (0, 129) and fp.bits(W1)[9:12] == "011" and F1 == 0b011 << 20
assert fp.hexs(W1)[:3] == "40B" and f"{0x4:04b}{0x0:04b}{0xB:04b}" == "010000001011"

W2 = 0xC2F50000
S2, E2, F2 = fp.fields(W2)
assert fp.bits(W2)[:16] == "1100" "0010" "1111" "0101"
assert (S2, E2) == (1, 133) and E2 == 128 + 4 + 1 and fp.bits(W2)[9:16] == "1110101" and F2 == 0b1110101 << 16
assert 0xC2 == 194 != E2                                   # the trap: the first two hex digits are not E
assert fp.bits(W2)[1:9] == f"{0xC:04b}"[1:] + f"{0x2:04b}" + f"{0xF:04b}"[0]   # E = 3 bits of C, all of 2, 1 of F

SIGN = {d: int(d, 16) >> 3 for d in "0123456789ABCDEF"}
assert [d for d in SIGN if SIGN[d]] == list("89ABCDEF")

# exam 23A-A-Q3: -17 1/7
Q = BANK["23A-A-Q3"]
assert Q["correctId"] == "a" and "-17\\frac{1}{7}" in Q["question"]
OW = {o["id"]: int(o["value"], 16) for o in Q["options"]}
X = -(17 + Fr(1, 7))
assert all(fp.fields(w)[0] == 1 for w in OW.values())                       # the sign eliminates nothing
assert {fp.fields(OW[i])[1] for i in "abc"} == {131} and {fp.fields(OW[i])[1] for i in "def"} == {5}
assert 2 ** 4 <= -X < 2 ** 5 and 131 - 127 == 4 and 5 - 127 == -122
assert all(abs(fp.value(OW[i])) < Fr(1, 2 ** 100) for i in "def")          # E = 5: about 2^-122, not 17
M = -X / 16                                                                  # 1.f, the significand
frac = [(M - 1) * 2 ** k // 1 % 2 for k in range(1, 30)]                    # its binary digits after the point
assert "".join(map(str, frac[:23])) == fp.bits(OW["a"])[9:] == "0001" + "001" * 6 + "0"
assert frac[23] == 0                                                         # 24th bit 0: just cut
assert min("abc", key=lambda i: abs(fp.value(OW[i]) - X)) == "a"             # nearest float32 of the three
assert [fp.hexs(OW[i])[-1] for i in "abc"] == ["2", "3", "1"]
OPTS = [(o["id"], f'<span class="nobr" dir="ltr" style="font-family:Consolas">{o["value"]}</span>') for o in Q["options"]]

# ---------------------------------------------------------------- figures
WI = fp.word("wi", W1)
WA = fp.word("wa", W1)
WB = fp.word("wb", W2)
WX = fp.word("wx", OW["d"], labels={"e": "E = 5"})
WY = fp.word("wy", OW["a"], labels={"e": "E = 131"})
NIB = lambda p: [f"{p}-n-{k}" for k in range(8)]
FLD = lambda p: [f"{p}-{n}" for n in "sef"] + [f"{p}-l{n}" for n in "sef"]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נפתח מספר נקודה צפה ונראה ממה הוא בנוי."),
    P("נראה איך מילה של שמונה ספרות הקסה הופכת לשלושים ושניים ביטים, ואיך מחלקים אותם לשלושה שדות."),
    P("ובסוף נפתור שאלה אמיתית ממבחן, רק בעזרת השדות.", hold=0.4),
], stage='<div class="kicker">I01 · נקודה צפה IEEE-754</div><h1>מבנה 32 הביטים</h1>'
         '<p>לפרק מילה של 32 ביטים, שכתובה בהקסה, לשלושת השדות: סימן, אקספוננט ושבר.</p>', layout="title")

idea = Scene("idea", "שלושה שדות", [
    P("מספר נקודה צפה בדיוק יחיד הוא מילה אחת של שלושים ושניים ביטים.", do=show(*NIB("wi"))),
    P("המילה מחולקת לשלושה שדות, לפי הסדר משמאל לימין."),
    P("הביט הראשון, ביט שלושים ואחת, הוא ביט הסימן, $S$.", do=show("wi-s", "wi-ls", "wi-ix", "c-s")),
    P("אפס פירושו מספר חיובי, ואחת פירושו מספר שלילי.", hold=0.2),
    P("שמונת הביטים הבאים, משלושים עד עשרים ושלוש, הם האקספוננט, $E$.", do=show("wi-e", "wi-le", "c-e")),
    P("ועשרים ושלושת הביטים האחרונים הם השבר, $F$.", do=show("wi-f", "wi-lf", "c-f")),
    P("אחת ועוד שמונה ועוד עשרים ושלוש: בדיוק שלושים ושניים.", do=show("c-sum"), hold=0.3),
    P("את $E$ קוראים כמספר בינארי רגיל, לא מכוון: מאפס ועד מאתיים חמישים וחמש.", do=show("c-r")),
    P("איך משתמשים בשדות כדי לחשב את הערך? את זה נראה בשלב הבא. היום רק מפרקים.", hold=0.4),
], stage=f'<div class="fp-stack">{WI}</div>',
   panel=st.card("c-s", "plain", "<b>S</b>: ביט 31, סימן. 0 חיובי, 1 שלילי")
         + st.card("c-e", "plain", "<b>E</b>: ביטים 30 עד 23, אקספוננט (8 ביטים)")
         + st.card("c-f", "plain", "<b>F</b>: ביטים 22 עד 0, שבר (23 ביטים)")
         + st.card("c-sum", "ex", "$1+8+23=32$")
         + st.card("c-r", "rule", "🔑 $E$ הוא מספר לא מכוון: $0$ עד $255$"))

ex1 = Scene("ex1", "מהקסה לביטים", [
    P("את המילה כותבים בדרך כלל בהקסה. למשל, $\\mathtt{0x40B00000}$.", do=show("a-1")),
    P("כל ספרת הקסה היא בדיוק ארבעה ביטים, ולכן שמונה ספרות הן שלושים ושניים ביטים.", do=show("a-2")),
    P("פותחים ספרה אחרי ספרה. ארבע: אפס אחת אפס אפס.", do=show("wa-n-0")),
    P("אפס: ארבעה אפסים.", do=show("wa-n-1")),
    P("$\\mathtt{B}$ זה אחת עשרה: אחת אפס אחת אחת.", do=show("wa-n-2"),
      say="בִּי זה אחת עשרה: אחת אפס אחת אחת."),
    P("ושאר הספרות אפסים.", do=show(*[f"wa-n-{k}" for k in range(3, 8)]), hold=0.3),
    P("עכשיו מתעלמים מהגבולות של ספרות ההקסה, וחותכים אחד, שמונה, עשרים ושלוש.", do=show(*FLD("wa"))),
    P("הסימן: אפס. המספר חיובי.", do=show("a-s")),
    P("האקספוננט: אחת ואחריו שישה אפסים ואחת. כלומר מאה עשרים ושמונה ועוד אחת, מאה עשרים ותשע.", do=show("a-e")),
    P("והשבר מתחיל באפס אחת אחת, ואחריו רק אפסים.", do=show("a-f"), hold=0.4),
], stage=f'<div class="fp-stack">{WA}</div>',
   panel=st.card("a-1", "ex", "$\\mathtt{0x40B00000}$")
         + st.card("a-2", "rule", "🔑 ספרת הקסה אחת = 4 ביטים")
         + st.card("a-s", "plain", "$S=0$: חיובי")
         + st.card("a-e", "plain", "$E=10000001_2=128+1=129$")
         + st.card("a-f", "plain", "$F$ מתחיל ב-$\\mathtt{011}$, ואחריו רק אפסים"))

ex2 = Scene("ex2", "מספר שלילי", [
    P("עוד מילה: $\\mathtt{0xC2F50000}$.", do=show("b-1")),
    P("קודם הסימן. הוא הביט הראשון של הספרה הראשונה.", do=show("wb-n-0", "wb-b-31")),
    P("$\\mathtt{C}$ זה שתים עשרה: אחת אחת אפס אפס. הביט הראשון אחת, ולכן המספר שלילי.",
      say="סִי זה שתים עשרה: אחת אחת אפס אפס. הביט הראשון אחת, ולכן המספר שלילי.", do=show("wb-s", "wb-ls", "b-2")),
    P("וזה כלל מהיר: אם הספרה הראשונה היא שמונה או יותר, המספר שלילי.", do=show("b-r"), hold=0.3),
    P("עכשיו האקספוננט. כאן נמצאת המלכודת.", do=hide("wb-b-31") + show(*[f"wb-n-{k}" for k in range(1, 8)])),
    P("$E$ לא מתחיל בגבול של ספרה. הוא לוקח שלושה ביטים מ-$\\mathtt{C}$, את כל ה-$\\mathtt{2}$, וביט אחד מ-$\\mathtt{F}$.",
      say="אִי לא מתחיל בגבול של ספרה. הוא לוקח שלושה ביטים מסִי, את כל השתיים, וביט אחד מאֶף.",
      do=show("wb-e", "wb-le")),
    P("אז $E$ הוא אחת ארבעה אפסים אחת אפס אחת: מאה עשרים ושמונה ועוד ארבע ועוד אחת, מאה שלושים ושלוש.",
      say="אז אִי הוא אחת, ארבעה אפסים, אחת, אפס, אחת: מאה עשרים ושמונה ועוד ארבע ועוד אחת, מאה שלושים ושלוש.",
      do=show("b-e")),
    P("הטעות הנפוצה: לקרוא את שתי הספרות הראשונות, $\\mathtt{C2}$, כאקספוננט. זה מאה תשעים וארבע, ולא נכון.",
      say="הטעות הנפוצה: לקרוא את שתי הספרות הראשונות, סִי שתיים, כאקספוננט. זה מאה תשעים וארבע, ולא נכון.",
      do=show("b-t")),
    P("ביט הסימן יושב לפני האקספוננט, ולכן כל השדה זז בביט אחד.", hold=0.3),
    P("והשבר: עשרים ושלושה הביטים שנשארו, שמתחילים באחת אחת אחת אפס אחת אפס אחת.", do=show("wb-f", "wb-lf", "b-f"),
      hold=0.4),
], stage=f'<div class="fp-stack">{WB}</div>',
   panel=st.card("b-1", "ex", "$\\mathtt{0xC2F50000}$")
         + st.card("b-2", "plain", "$\\mathtt{C}=1100_2$, ולכן $S=1$: שלילי")
         + st.card("b-r", "rule", "🔑 ספרה ראשונה $\\mathtt{8}$ עד $\\mathtt{F}$: שלילי")
         + st.card("b-e", "plain", "$E=10000101_2=128+4+1=133$")
         + st.card("b-t", "trap", "⚠️ $E$ אינו $\\mathtt{0xC2}=194$: הוא מתחיל בביט השני")
         + st.card("b-f", "plain", "$F$ מתחיל ב-$\\mathtt{1110101}$, ואחריו רק אפסים"))

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>כיצד ייוצג המספר $-17\\frac{{1}}{{7}}$ בנקודה צפה בדיוק יחיד? '
        'נתון: $\\frac{1}{7}=[0.001\\,001\\,001\\ldots]_2$</div>')
exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: איך ייוצג המספר מינוס שבע עשרה ושביעית? יש שש מילים לבחירה.", do=show("q-opts")),
    P("לפני שמחשבים משהו, נפרק את האפשרויות לשדות."),
    P("הסימן: המספר שלילי. אבל כל שש המילים מתחילות בשמונה או ב-$\\mathtt{C}$, כך שהסימן לא פוסל אף אחת.",
      say="הסימן: המספר שלילי. אבל כל שש המילים מתחילות בשמונה או בסִי, כך שהסימן לא פוסל אף אחת."),
    P("האקספוננט כבר מפריד. במילים שמתחילות ב-$\\mathtt{82}$, השדה $E$ הוא חמש.", do=show(*NIB("wx"), *FLD("wx")),
      say="האקספוננט כבר מפריד. במילים שמתחילות בשמונה שתיים, השדה אִי הוא חמש."),
    P("ובמילים שמתחילות ב-$\\mathtt{C1}$, הוא מאה שלושים ואחת.", do=show(*NIB("wy"), *FLD("wy")),
      say="ובמילים שמתחילות בסִי אחת, הוא מאה שלושים ואחת."),
    P("בשלב הבא נלמד שהחזקה של שתיים היא $E$ פחות מאה עשרים ושבע.", do=show("x-1"),
      say="בשלב הבא נלמד שהחזקה של שתיים היא אִי פחות מאה עשרים ושבע."),
    P("אז $E$ שווה חמש נותן בערך שתיים בחזקת מינוס מאה עשרים ושתיים: מספר זעיר, לא שבע עשרה.",
      say="אז אִי שווה חמש נותן בערך שתיים בחזקת מינוס מאה עשרים ושתיים: מספר זעיר, לא שבע עשרה.",
      do=show("q-x-d", "q-x-e", "q-x-f", "q-n-d")),
    P("ושבע עשרה נמצא בין שש עשרה לשלושים ושתיים, כלומר שתיים בחזקת ארבע. ואכן, מאה שלושים ואחת פחות מאה עשרים ושבע זה ארבע.",
      do=show("x-2")),
    P("נשארו שלוש מילים, שנבדלות רק בספרה האחרונה. את זה מכריע השבר.", do=show("x-sw2") + hide("x-sw1"), hold=0.3),
    P("שבע עשרה ושביעית בבינארי: אחת אפס אפס אפס אחת, נקודה, ואחר כך אפס אפס אחת שחוזר.", do=show("x-3")),
    P("השבר הוא מה שבא אחרי האחת המובילה: אפס אפס אפס אחת, ואז אפס אפס אחת שוב ושוב.", do=show("x-4")),
    P("לוקחים עשרים ושלושה ביטים. הביט שאחריהם הוא אפס, ולכן פשוט חותכים. בעיגול נטפל בשלב אחר.", do=show("x-5"),
      hold=0.2),
    P("הביטים האחרונים הם אפס אפס אחת אפס, כלומר הספרה שתיים. התשובה: $\\mathtt{0xC1892492}$.",
      do=show("q-ok-a"), hold=0.6),
], stage=f'<div class="swap" style="--swap-h:640px">'
         f'<div id="x-sw1"><div class="fp-cap">$\\mathtt{{0x82892492}}$</div>{WX}'
         f'<div class="fp-cap">$\\mathtt{{0xC1892492}}$</div>{WY}</div>'
         f'<div id="x-sw2" class="h">'
         '<div id="x-1" class="fp-mid h" style="direction:rtl">החזקה של 2 היא $E-127$</div>'
         '<div id="x-2" class="fp-mid h">$16 \\le 17\\tfrac17 < 32 \\;\\Rightarrow\\; E=4+127=131$</div>'
         '<div id="x-3" class="fp-mid h">$17\\tfrac17 = 10001.001\\,001\\,001\\ldots_2$</div>'
         '<div id="x-4" class="fp-mid h">$= 1.0001\\,001\\,001\\ldots_2 \\cdot 2^4$</div>'
         f'<div id="x-5" class="h">{fp.split("xs", OW["a"]).replace(" h", "")}</div>'
         '</div></div>',
   panel=STEM + st.options("q", OPTS, notes={"d": "E = 5"}))

recap = Scene("recap", "סיכום", [
    P("לסיכום: שלושים ושניים ביטים, בשלושה שדות.", do=show("r-1")),
    P("ביט אחד של סימן, שמונה של אקספוננט, ועשרים ושלושה של שבר.", do=show("r-2")),
    P("מהקסה לביטים: כל ספרה היא ארבעה ביטים, ואז חותכים אחד, שמונה, עשרים ושלוש.", do=show("r-3")),
    P("ספרה ראשונה שמונה ומעלה: המספר שלילי.", do=show("r-4")),
    P("וזכרו: $E$ מתחיל בביט השני, ולא בגבול של ספרת הקסה. נתראה בשלב הבא.", do=show("r-5"), hold=0.6,
      say="וזכרו: אִי מתחיל בביט השני, ולא בגבול של ספרת הקסה. נתראה בשלב הבא."),
], stage=f'<div class="fp-stack">{fp.split("rs", W2).replace(" h", "")}'
         '<div class="fp-cap" style="direction:ltr">$S$ (1) · $E$ (8) · $F$ (23)</div></div>',
   panel=st.card("r-1", "rule", "🔑 $32 = 1 + 8 + 23$")
         + st.card("r-2", "plain", "$S$ סימן, $E$ אקספוננט (לא מכוון), $F$ שבר")
         + st.card("r-3", "rule", "🔑 ספרת הקסה = 4 ביטים, ואז חותכים $1\\,|\\,8\\,|\\,23$")
         + st.card("r-4", "rule", "🔑 ספרה ראשונה $\\mathtt{8}$ עד $\\mathtt{F}$: שלילי")
         + st.card("r-5", "trap", "⚠️ $E$ מתחיל בביט השני, לא בספרה השנייה"))

VIDEO = Video("I01", "ieee754", "מבנה 32 הביטים", [title, idea, ex1, ex2, exam, recap], bank={"23A-A-Q3": "a"})

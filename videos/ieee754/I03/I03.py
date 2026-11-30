# -*- coding: utf-8 -*-
"""I03 · אפס, דנורמלים, אינסוף ו-NaN — video script (build: tools/video/vid.py I03).

Source: courses/ieee754/C03.js (lesson + goal: recognise E = 0 / E = 255 and compute the extreme values).
Exam part: an original question "בסגנון מבחן" (bank={}): the bank's special-value items, 23B-A-Q7 and 24S-A-Q3, are
boss items. The question asks the value of a fresh denormal word, 0x80600000, with distractors built from the two
classic mistakes (a hidden 1, the power -127).
Avoided on purpose: every word of the C03 quiz and lesson (0x80000000 = -0, 0x7F800000 = +inf, 0x7FC00000,
0x00000001, 0x007FFFFF, 0x00800000 only as the smallest normal of the lesson), the smallest denormal 2^-149, the
largest denormal, the NaN count, and the gap 2^104 between the two largest finite numbers (C06/boss).
Worked examples: 0x00000000, 0x00300000 (3·2^-129), 0xFF800000 (-inf), 0xFFA00000 (NaN), 0x7F7FFFFF (largest).
Every value is computed from the word and asserted against the hardware float32 (fp.hw).
"""
import math
from fractions import Fraction as Fr
from vid import P, Scene, Video, show, hide
import stage as st
import w_ieee754 as fp

# ---------------------------------------------------------------- numbers (verified)
assert fp.fields(0x00000000) == (0, 0, 0) and fp.hw(0x00000000) == 0.0

WD = 0x00300000                                                     # a denormal
SD, ED, FD = fp.fields(WD)
assert (SD, ED) == (0, 0) and fp.bits(WD)[9:12] == "011" and FD == 0b011 << 20
assert Fr(FD, 2 ** 23) == Fr(3, 8)
assert fp.value(WD) == Fr(3, 8) * Fr(2) ** -126 == 3 * Fr(2) ** -129 == Fr(fp.hw(WD))
assert Fr(3, 8) * Fr(2) ** -126 < Fr(2) ** -126                                  # below every normal number
assert (1 + Fr(3, 8)) * Fr(2) ** -127 != fp.value(WD)                             # the normal formula is wrong here

WI = 0xFF800000                                                     # -inf
assert fp.fields(WI) == (1, 255, 0) and fp.hw(WI) == -math.inf
WN = 0xFFA00000                                                     # NaN
assert fp.fields(WN)[:2] == (1, 255) and fp.fields(WN)[2] != 0 and math.isnan(fp.hw(WN))

WM = 0x7F7FFFFF                                                     # the largest finite number
assert fp.fields(WM) == (0, 254, 2 ** 23 - 1)
assert fp.value(WM) == (2 - Fr(2) ** -23) * Fr(2) ** 127 == Fr(fp.hw(WM))
assert 3.40e38 < fp.hw(WM) < 3.41e38
WS = 0x00800000                                                     # the smallest positive normal number
assert fp.fields(WS) == (0, 1, 0) and fp.value(WS) == Fr(2) ** -126 == Fr(fp.hw(WS))

# the original exam question: 0x80600000
WQ = 0x80600000
SQ, EQ, FQ = fp.fields(WQ)
assert (SQ, EQ) == (1, 0) and fp.bits(WQ)[9:12] == "110" and FQ == 0b11 << 21
assert fp.value(WQ) == -Fr(3, 4) * Fr(2) ** -126 == -3 * Fr(2) ** -128 == Fr(fp.hw(WQ))
OPT = {"a": -3 * Fr(2) ** -128,
       "b": -(1 + Fr(3, 4)) * Fr(2) ** -126,     # a hidden 1
       "c": -Fr(3, 4) * Fr(2) ** -127,           # the power E - 127
       "d": -(1 + Fr(3, 4)) * Fr(2) ** -127}     # the normal formula as is
assert OPT["b"] == -7 * Fr(2) ** -128 and OPT["c"] == -3 * Fr(2) ** -129 and OPT["d"] == -7 * Fr(2) ** -129
assert [k for k, v in OPT.items() if v == fp.value(WQ)] == ["a"]
OPTS = [("b", "$-7\\cdot 2^{-128}$"), ("c", "$-3\\cdot 2^{-129}$"), ("a", "$-3\\cdot 2^{-128}$"),
        ("d", "$-7\\cdot 2^{-129}$")]

# ---------------------------------------------------------------- figures
WZ = fp.word("wz", 0)
WDW = fp.word("wd", WD)
WIW = fp.word("wi", WI)
WNW = fp.word("wn", WN)
WQW = fp.word("wq", WQ)
ALL = lambda p: [f"{p}-n-{k}" for k in range(8)] + [f"{p}-{n}" for n in "sef"] + [f"{p}-l{n}" for n in "sef"]

TABLE = ('<table class="fp-tbl"><thead><tr><th>$E$</th><th>$F$</th><th>מה זה</th><th>ערך</th></tr></thead><tbody>'
         '<tr id="t-0" class="h"><td>$0$</td><td>$0$</td><td>אפס</td><td>$\\pm 0$</td></tr>'
         '<tr id="t-1" class="h"><td>$0$</td><td>$\\ne 0$</td><td>דנורמלי</td><td>$\\pm 0.F\\cdot 2^{-126}$</td></tr>'
         '<tr id="t-2" class="h"><td>$1..254$</td><td>כלשהו</td><td>נורמלי</td><td>$\\pm 1.F\\cdot 2^{E-127}$</td></tr>'
         '<tr id="t-3" class="h"><td>$255$</td><td>$0$</td><td>אינסוף</td><td>$\\pm\\infty$</td></tr>'
         '<tr id="t-4" class="h"><td>$255$</td><td>$\\ne 0$</td><td>NaN</td><td>אין ערך</td></tr></tbody></table>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("הנוסחה של המספר הנורמלי עובדת רק כשהאקספוננט אינו אפס ואינו מאתיים חמישים וחמש."),
    P("בסרטון הזה נראה מה שני הערכים האלה שומרים: אפס, מספרים דנורמליים, אינסוף, ו-נאן."),
    P("נחשב גם את הקצוות של הפורמט, ונפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">I03 · נקודה צפה IEEE-754</div><h1>אפס, דנורמלים, אינסוף ו-NaN</h1>'
         '<p>לזהות מילים מיוחדות (E=0 או E=255) ולחשב את הערכים הקיצוניים של הפורמט.</p>', layout="title")

idea = Scene("idea", "חמשת המקרים", [
    P("מסתכלים קודם על השדה $E$. יש לו שלושה מצבים: אפס, מאתיים חמישים וחמש, וכל השאר.",
      say="מסתכלים קודם על השדה אִי. יש לו שלושה מצבים: אפס, מאתיים חמישים וחמש, וכל השאר."),
    P("מאחת ועד מאתיים חמישים וארבע: מספר נורמלי, עם הנוסחה שכבר מכירים.", do=show("t-2")),
    P("כשהשדה $E$ הוא אפס, שואלים אם $F$ הוא אפס. אם כן, זה אפס.", do=show("t-0"),
      say="כשהשדה אִי הוא אפס, שואלים אם אֶף הוא אפס. אם כן, זה אפס."),
    P("ויש שני אפסים, פלוס ומינוס, לפי ביט הסימן. שניהם שווים לאפס.", hold=0.2),
    P("ואם $F$ אינו אפס, זה מספר דנורמלי: בלי אחת סמויה, ועם חזקה קבועה של מינוס מאה עשרים ושש.", do=show("t-1"),
      say="ואם אֶף אינו אפס, זה מספר דנורמלי: בלי אחת סמויה, ועם חזקה קבועה של מינוס מאה עשרים ושש."),
    P("כשהשדה $E$ הוא מאתיים חמישים וחמש, כל הביטים שלו אחדות. אם $F$ אפס, זה אינסוף, עם סימן.", do=show("t-3"),
      say="כשהשדה אִי הוא מאתיים חמישים וחמש, כל הביטים שלו אחדות. אם אֶף אפס, זה אינסוף, עם סימן."),
    P("ואם $F$ אינו אפס, זה נאן, כלומר לא מספר. למשל התוצאה של אפס חלקי אפס.", do=show("t-4", "c-n"),
      say="ואם אֶף אינו אפס, זה נאן, כלומר לא מספר. למשל התוצאה של אפס חלקי אפס."),
    P("הסדר בבדיקה: קודם $E$, ורק אחר כך $F$.", do=show("c-r"), say="הסדר בבדיקה: קודם אִי, ורק אחר כך אֶף.",
      hold=0.4),
], stage=TABLE,
   panel=st.card("c-r", "rule", "🔑 קודם בודקים את $E$: $0$, $255$ או באמצע. אחר כך את $F$")
         + st.card("c-n", "plain", "NaN = Not a Number, לא מספר"))

ex1 = Scene("ex1", "אפס ודנורמלי", [
    P("המילה $\\mathtt{0x00000000}$: כל הביטים אפס. השדה $E$ אפס והשבר אפס, ולכן זה אפס.",
      do=show("a-1", *ALL("wz")),
      say="המילה הֶקְסָה שמונה אפסים: כל הביטים אפס. השדה אִי אפס והשבר אפס, ולכן זה אפס."),
    P("שימו לב: הנוסחה הרגילה לא יכולה לתת אפס, כי המנטיסה תמיד לפחות אחת. לכן צריך מקרה מיוחד.",
      do=show("a-t")),
    P("עכשיו $\\mathtt{0x00300000}$. השדה $E$ שוב אפס, אבל השבר מתחיל באפס אחת אחת.",
      do=hide("x-sw1", "a-1", "a-t") + show("x-sw2", *ALL("wd"), "a-2"),
      say="עכשיו הֶקְסָה אפס אפס שלוש ואחריו חמישה אפסים. השדה אִי שוב אפס, אבל השבר מתחיל באפס אחת אחת."),
    P("זה מספר דנורמלי. במקום אחת נקודה $F$, לוקחים אפס נקודה $F$: אפס נקודה אפס אחת אחת, שלוש שמיניות.",
      do=show("d-1"), say="זה מספר דנורמלי. במקום אחת נקודה אֶף, לוקחים אפס נקודה אֶף: אפס נקודה אפס אחת אחת, שלוש שמיניות."),
    P("והחזקה היא מינוס מאה עשרים ושש, ולא מינוס מאה עשרים ושבע.", do=show("d-2")),
    P("הערך: שלוש שמיניות כפול שתיים בחזקת מינוס מאה עשרים ושש, כלומר שלוש כפול שתיים בחזקת מינוס מאה עשרים ותשע.",
      do=show("d-3")),
    P("למה מינוס מאה עשרים ושש? כי זאת גם החזקה של המספר הנורמלי הקטן ביותר, שהשדה $E$ שלו הוא אחת.",
      do=show("a-w"), say="למה מינוס מאה עשרים ושש? כי זאת גם החזקה של המספר הנורמלי הקטן ביותר, שהשדה אִי שלו הוא אחת."),
    P("כך הדנורמלים ממלאים את הרווח בין אפס לבין שתיים בחזקת מינוס מאה עשרים ושש, בלי חור באמצע.", hold=0.4),
], stage='<div class="swap" style="--swap-h:560px">'
         f'<div id="x-sw1"><div class="fp-stack">{WZ}</div></div>'
         f'<div id="x-sw2" class="h"><div class="fp-stack" style="gap:20px">{WDW}'
         '<div id="d-1" class="fp-mid h">$0.F=0.011_2=\\tfrac38$</div>'
         '<div id="d-2" class="fp-mid h">$\\tfrac38\\cdot 2^{-126}$</div>'
         '<div id="d-3" class="fp-mid h">$=3\\cdot 2^{-129}$</div></div></div></div>',
   panel=st.card("a-1", "ex", "$\\mathtt{0x00000000}=0$")
         + st.card("a-t", "plain", "$1.F\\ge 1$: הנוסחה הרגילה אף פעם לא נותנת $0$")
         + st.card("a-2", "ex", "$\\mathtt{0x00300000}$: $E=0$, $F\\ne 0$")
         + st.card("a-w", "rule", "🔑 דנורמלי: $\\pm 0.F\\cdot 2^{-126}$, בלי $1$ סמוי"))

ex2 = Scene("ex2", "אינסוף ו-NaN", [
    P("עכשיו הצד השני. $\\mathtt{0xFF800000}$: הסימן אחת, ואחריו שמונה אחדות.", do=show("b-1", *ALL("wi")),
      say="עכשיו הצד השני. הֶקְסָה אֶף אֶף שמונה וחמישה אפסים: הסימן אחת, ואחריו שמונה אחדות."),
    P("השדה $E$ מאתיים חמישים וחמש, והשבר כולו אפסים. זה מינוס אינסוף.", do=show("b-2"),
      say="השדה אִי מאתיים חמישים וחמש, והשבר כולו אפסים. זה מינוס אינסוף."),
    P("הנוסחה הרגילה הייתה נותנת מינוס שתיים בחזקת מאה עשרים ושמונה. אבל הערך הזה שמור, והוא לא מספר רגיל.",
      do=show("b-t")),
    P("ואם נשנה ביט אחד בשבר, למשל $\\mathtt{0xFFA00000}$?", do=hide("y-sw1") + show("y-sw2", *ALL("wn")),
      say="ואם נשנה ביט אחד בשבר, למשל הֶקְסָה אֶף אֶף אֵיי ואחריו חמישה אפסים?"),
    P("השדה $E$ עדיין מאתיים חמישים וחמש, אבל השבר אינו אפס. זה נאן, ואין לו ערך בכלל.", do=show("b-3"),
      say="השדה אִי עדיין מאתיים חמישים וחמש, אבל השבר אינו אפס. זה נאן, ואין לו ערך בכלל."),
    P("ביט הסימן של נאן לא משנה את זה: גם עם סימן אפס, זה נאן.", hold=0.4),
], stage='<div class="swap" style="--swap-h:300px">'
         f'<div id="y-sw1"><div class="fp-stack">{WIW}</div></div>'
         f'<div id="y-sw2" class="h"><div class="fp-stack">{WNW}</div></div></div>',
   panel=st.card("b-1", "ex", "$\\mathtt{0xFF800000}$")
         + st.card("b-2", "plain", "$S=1,\\ E=255,\\ F=0$: $-\\infty$")
         + st.card("b-t", "trap", "⚠️ $E=255$ שמור: לא $2^{128}$")
         + st.card("b-3", "plain", "$\\mathtt{0xFFA00000}$: $E=255,\\ F\\ne 0$: NaN"))

ex3 = Scene("ex3", "הקצוות", [
    P("ומה המספר הסופי הגדול ביותר? השדה $E$ הכי גדול שעוד אינו שמור: מאתיים חמישים וארבע.", do=show("e-1"),
      say="ומה המספר הסופי הגדול ביותר? השדה אִי הכי גדול שעוד אינו שמור: מאתיים חמישים וארבע."),
    P("והשבר כולו אחדות. המילה היא $\\mathtt{0x7F7FFFFF}$.", do=show("e-2"),
      say="והשבר כולו אחדות. המילה היא הֶקְסָה שבע אֶף שבע ואחריו חמש פעמים אֶף."),
    P("המנטיסה היא אחת נקודה ועשרים ושלוש אחדות: שתיים פחות שתיים בחזקת מינוס עשרים ושלוש.", do=show("e-3")),
    P("והחזקה היא מאתיים חמישים וארבע פחות מאה עשרים ושבע, מאה עשרים ושבע. בערך שלוש נקודה ארבע כפול עשר בחזקת שלושים ושמונה.",
      do=show("e-4")),
    P("ובצד הקטן: המספר הנורמלי החיובי הקטן ביותר. השדה $E$ אחת והשבר אפס: שתיים בחזקת מינוס מאה עשרים ושש.",
      do=show("e-5"), say="ובצד הקטן: המספר הנורמלי החיובי הקטן ביותר. השדה אִי אחת והשבר אפס: שתיים בחזקת מינוס מאה עשרים ושש."),
    P("מתחתיו נמצאים רק הדנורמלים, ואחריהם האפס.", hold=0.4),
], stage='<div class="fp-stack" style="gap:24px">'
         '<div id="e-1" class="fp-mid h">$E=254=11111110_2$</div>'
         '<div id="e-2" class="fp-mid h">$\\mathtt{0x7F7FFFFF}=0\\,|\\,11111110\\,|\\,11\\ldots 1$</div>'
         '<div id="e-3" class="fp-mid h">$1.11\\ldots1_2=2-2^{-23}$</div>'
         '<div id="e-4" class="fp-mid h">$(2-2^{-23})\\cdot 2^{127}\\approx 3.4\\cdot 10^{38}$</div>'
         '<div id="e-5" class="fp-mid h">$\\mathtt{0x00800000}=2^{-126}$</div></div>',
   panel=st.card("e-r", "rule", "🔑 הסופי הגדול ביותר: $E=254$ ו-$F$ כולו אחדות")
         + st.card("e-s", "rule", "🔑 הנורמלי החיובי הקטן ביותר: $E=1$, $F=0$"))
ex3.phrases[0].do += show("e-r")
ex3.phrases[4].do += show("e-s")

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>מה ערכו של המספר '
        '<span dir="ltr">$\\mathtt{0x80600000}$</span> המיוצג ב-Single Precision?</div>')
exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: מה הערך של המילה $\\mathtt{0x80600000}$?", do=show("q-opts"),
      say="שאלה בסגנון מבחן: מה הערך של המילה הֶקְסָה שמונה אפס שש ואחריו חמישה אפסים?"),
    P("כל התשובות שליליות, אז הסימן לא יעזור. מפרקים לשדות.", do=show(*ALL("wq"))),
    P("ספרת השמונה נותנת סימן אחת, ושלושת הביטים שלה אחריו אפסים. גם ארבעת הביטים של האפס.", do=show("y-1")),
    P("ומהספרה שש נכנס עוד ביט אפס לשדה $E$. כל שמונת הביטים אפס: זה דנורמלי!", do=show("y-2"),
      say="ומהספרה שש נכנס עוד ביט אפס לשדה אִי. כל שמונת הביטים אפס: זה דנורמלי!"),
    P("השבר מתחיל באחת אחת. אז אפס נקודה $F$ שווה שלושה רבעים.", do=show("y-3"),
      say="השבר מתחיל באחת אחת. אז אפס נקודה אֶף שווה שלושה רבעים."),
    P("כופלים בשתיים בחזקת מינוס מאה עשרים ושש: מינוס שלוש כפול שתיים בחזקת מינוס מאה עשרים ושמונה.",
      do=show("y-4", "q-ok-a")),
    P("המסיח הראשון שם אחת סמויה: אחת ושלושה רבעים, שזה שבע רבעים. זה פוסל את שתי התשובות עם שבע.",
      do=show("q-x-b", "q-x-d")),
    P("והמסיח השני משתמש בחזקה מינוס מאה עשרים ושבע, כמו בנוסחה הרגילה. אבל בדנורמלי החזקה קבועה: מינוס מאה עשרים ושש.",
      do=show("q-x-c", "q-n-c"), hold=0.5),
], stage=f'<div class="fp-stack" style="gap:20px">{WQW}'
         '<div id="y-1" class="fp-mid h">$\\mathtt{8}=1000_2,\\quad \\mathtt{0}=0000_2$</div>'
         '<div id="y-2" class="fp-mid h">$E=00000000_2=0,\\quad F\\ne 0$</div>'
         '<div id="y-3" class="fp-mid h">$0.F=0.11_2=\\tfrac34$</div>'
         '<div id="y-4" class="fp-mid h">$-\\tfrac34\\cdot 2^{-126}=-3\\cdot 2^{-128}$</div></div>',
   panel=STEM + st.options("q", OPTS, notes={"c": "חזקה $-127$"}))

recap = Scene("recap", "סיכום", [
    P("לסיכום: קודם בודקים את השדה $E$.", do=show("r-1"), say="לסיכום: קודם בודקים את השדה אִי."),
    P("אפס עם שבר אפס הוא אפס, ועם שבר אחר הוא דנורמלי: אפס נקודה $F$, כפול שתיים בחזקת מינוס מאה עשרים ושש.",
      do=show("r-2"), say="אפס עם שבר אפס הוא אפס, ועם שבר אחר הוא דנורמלי: אפס נקודה אֶף, כפול שתיים בחזקת מינוס מאה עשרים ושש."),
    P("מאתיים חמישים וחמש עם שבר אפס הוא אינסוף, ועם שבר אחר הוא נאן.", do=show("r-3")),
    P("והקצוות: הגדול ביותר עם אקספוננט מאתיים חמישים וארבע, והנורמלי הקטן ביותר עם אקספוננט אחת.", do=show("r-4")),
    P("בשלב הבא נלך בכיוון ההפוך: ממספר עשרוני למילה. נתראה.", hold=0.6),
], stage=TABLE.replace(' class="h"', '').replace('id="t-', 'id="rt-'),
   panel=st.card("r-1", "rule", "🔑 קודם $E$, אחר כך $F$")
         + st.card("r-2", "plain", "$E=0$: אפס, או דנורמלי $\\pm 0.F\\cdot 2^{-126}$")
         + st.card("r-3", "plain", "$E=255$: $\\pm\\infty$ או NaN")
         + st.card("r-4", "rule", "🔑 קצוות: $(2-2^{-23})\\cdot 2^{127}$ ו-$2^{-126}$"))

VIDEO = Video("I03", "ieee754", "אפס, דנורמלים, אינסוף ו-NaN", [title, idea, ex1, ex2, ex3, exam, recap], bank={})

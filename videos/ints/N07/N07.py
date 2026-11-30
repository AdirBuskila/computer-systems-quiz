# -*- coding: utf-8 -*-
"""N07 · חיבור, חיסור וגלישה (Overflow) — video script (build: tools/video/vid.py N07).

Source: courses/ints/C07.js (goal: when an addition or subtraction in two's complement overflows, and how overflow
differs from a carry out).
Exam anchor: 23B-B-Q12 ("which of these will NOT light the overflow output", five 8-bit additions/subtractions),
which no guided quiz uses (vid.py refuses quiz ids) and which is no twin of the quiz items 22A-A-Q12 / 24S-A-Q12 /
25B-A-Q12 (other operands and results; 24A-A-Q12 has the same results but is not a quiz item and is not shown).
Solved by converting each operand to decimal and checking the range -128 .. 127, with the sign rule as a shortcut.
Avoided on purpose: every operand of the C07 quiz and lesson (11110000+11110000, 01111111+00000001, 10000000+01111111,
11111111+11111111, 00111111+00111111, 10000000-00000001, 00000000-01111111, 11111111-10000000, 01111111-01111111,
11001000+01100100, 01100100+00110010) and of the quiz / boss bank items. Worked examples: 01101110 + 01001001 = 183
(overflow, no carry out), 10100110 + 11100010 = -120 (carry out but no overflow), 01000000 - 10110100 = 140 (subtraction
as A + ~B + 1).
Every sum, carry and verdict is computed here (w_ints.adder / tc / ovf).
"""
import re
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_ints as it

# ---------------------------------------------------------------- numbers (verified)
it.assert_fresh("01101110", "01001001", "10100110", "11100010", "01000000", "10110100", "01001011")
A1, B1 = "01101110", "01001001"
AD1, R1, C1 = it.adder("a1", A1, B1)
assert it.tc(A1) == 110 and it.tc(B1) == 73 and it.tc(A1) + it.tc(B1) == 183 > 127
assert R1 == "10110111" and it.tc(R1) == -73 == 183 - 256 and it.ovf(A1, B1)
assert C1[7] == 1 and C1[8] == 0                                          # carry into the MSB differs from the carry out
assert int(A1, 2) + int(B1, 2) == 183 <= 255                              # unsigned: no overflow, no carry out

A2, B2 = "10100110", "11100010"
AD2, R2, C2 = it.adder("a2", A2, B2)
assert it.tc(A2) == -90 and it.tc(B2) == -30 and it.tc(R2) == -120 == -90 - 30 and not it.ovf(A2, B2)
assert R2 == "10001000" and C2[7] == 1 and C2[8] == 1                     # carry out = 1, yet no overflow
assert int(A2, 2) + int(B2, 2) == 392 > 255                               # unsigned: this one IS an overflow (carry out)

A3, B3 = "01000000", "10110100"
NB3 = it.flip(B3)
AD3, R3, C3 = it.adder("a3", A3, NB3, cin=1)
assert NB3 == "01001011" and it.tc(B3) == -76 and it.tc(A3) - it.tc(B3) == 140 > 127 and it.ovf(A3, B3, "-")
assert R3 == "10001100" and it.tc(R3) == -116 and int(NB3, 2) + 1 == 76 == -it.tc(B3)

# the exam question
Q = BANK["23B-B-Q12"]
assert Q["correctId"] == "a" and "לא תידלק" in Q["question"]
OPT = {}
for o in Q["options"]:
    a, op, b = re.match(r"`(\d+) ([+-]) (\d+)`", o["value"]).groups()
    OPT[o["id"]] = (a, op, b)
RES = {k: (it.tc(a) + it.tc(b) if op == "+" else it.tc(a) - it.tc(b)) for k, (a, op, b) in OPT.items()}
assert [k for k, v in RES.items() if -128 <= v <= 127] == ["a"] and [k for k in OPT if not it.ovf(*OPT[k][0:1], OPT[k][2], OPT[k][1])] == ["a"]
assert RES == {"a": 126, "b": -150, "c": 130, "d": 139, "e": -146}
# sign rule: an addition overflows only for equal signs; a subtraction only for different signs
for k, (a, op, b) in OPT.items():
    sa, sb = a[0], b[0]
    assert (sa == sb) == (op == "+") or not it.ovf(a, b, op), k
OPTS = [(k, f'<span class="ints-opt">{a} {op} {b}</span>') for k, (a, op, b) in OPT.items()]
OPTS = [OPTS[2], OPTS[0], OPTS[4], OPTS[3], OPTS[1]]

BIG = lambda i, t: f'<div id="{i}" class="ints-big h">{t}</div>'
SHOWBITS = lambda p, ids: [f"{p}-s-{i}" for i in ids]
LINE = lambda k: f'$\\mathtt{{{OPT[k][0]}}}\\ {OPT[k][1]}\\ \\mathtt{{{OPT[k][2]}}}$'

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נחבר ונחסר מספרים במשלים ל-2, ונלמד מתי התוצאה לא נכונה."),
    P("נראה מה זו גלישה, בדיוק מתי היא קורית, ואיך להבדיל אותה מנשא יוצא."),
    P("ובסוף נפתור שאלה אמיתית ממבחן, שבה צריך למצוא את החישוב היחיד בלי גלישה.", hold=0.4),
], stage='<div class="kicker">N07 · בסיסים, unsigned ומשלים ל-2</div><h1>חיבור, חיסור וגלישה (Overflow)</h1>'
         '<p>לזהות מתי חיבור או חיסור במשלים ל-2 גולש, ולהבדיל בין גלישה לנשא יוצא.</p>', layout="title")

idea = Scene("idea", "מתי יש גלישה", [
    P("מחבר של שמונה סיביות מחבר את המחרוזות כמו מספרים רגילים, וזורק כל נשא שיוצא מהסיבית השמאלית."),
    P("התוצאה נכונה כל עוד היא בטווח של שמונה סיביות במשלים ל-2: מינוס מאה עשרים ושמונה עד מאה עשרים ושבע.", do=show("i-1")),
    P("מחוץ לטווח התוצאה שגויה, והמחבר מדליק יציאה שנקראת גלישה, אוברפלו.", do=show("i-2")),
    P("מתי זה קורה? כשמחברים שני מספרים חיוביים ומקבלים שלילי. כמו מאה ועוד מאה.", do=show("i-3")),
    P("או כששניים שליליים נותנים חיובי.", do=show("i-4")),
    P("חיבור של חיובי ושלילי לעולם אינו גולש, כי התוצאה נמצאת בין שני המחוברים.", do=show("i-5")),
    P("בחיסור כותבים A פחות B כ-A ועוד B הפוך ועוד אחד, ולכן הכלל מתהפך: גלישה אפשרית רק כשהסימנים שונים.",
      say="בחיסור כותבים אֵיי פחות בִּי כאֵיי ועוד בִּי הפוך ועוד אחד, ולכן הכלל מתהפך: גלישה אפשרית רק כשהסימנים שונים.",
      do=show("i-6"), hold=0.4),
], stage='<div class="ints-stack" style="gap:20px">' + BIG("i-1", "$-128\\ \\ldots\\ 127$") + BIG("i-2", "מחוץ לטווח $\\Rightarrow$ גלישה")
         + BIG("i-3", "$+\\ +\\ \\to\\ -$ גולש") + BIG("i-4", "$-\\ -\\ \\to\\ +$ גולש") + BIG("i-5", "$+\\ -$: אף פעם") + '</div>',
   panel=st.card("i-6", "rule", "🔑 חיבור: אותו סימן. חיסור: סימנים שונים")
         + st.card("i-7", "plain", "הדרך הבטוחה: לעשרוני, ובודקים את הטווח"))

ex1 = Scene("ex1", "חיבור שגולש", [
    P("נחבר 01101110 ועוד 01001001, בשמונה סיביות.", say=f"נחבר {it.sp(A1)} ועוד {it.sp(B1)}, בשמונה סיביות.", do=show("a-n")),
    P("שניהם מתחילים באפס, כלומר חיוביים: מאה ועשר ושבעים ושלוש.", do=show("a-d")),
    P("מחברים מימין לשמאל, עם נשאים.", do=show(*[f"a1-c-{p}" for p in range(9)], *SHOWBITS("a1", range(8)))),
    P("התוצאה: אחת אפס אחת אחת, אפס אחת אחת אחת. סיבית הסימן שלה אחת.", say=f"התוצאה: {it.sp(R1)}. סיבית הסימן שלה אחת.", do=show("a1-sg")),
    P("שני חיוביים נתנו שלילי: זו גלישה. בעשרוני מאה שמונים ושלוש, מעל מאה עשרים ושבע, והמחרוזת נקראת מינוס שבעים ושלוש.",
      do=show("a-v")),
    P("שימו לב לנשאים: אל סיבית הסימן נכנס נשא, וממנה לא יצא נשא. כשהם שונים, יש גלישה.",
      do=show("a1-k", "a-k")),
    P("וכ-unsigned אין גלישה: 110 ועוד 73 הם 183, בטווח עד 255.",
      say="ואם נקרא את אותן מחרוזות כאנסיינד, אין גלישה: מאה ועשר ועוד שבעים ושלוש הם מאה שמונים ושלוש, בטווח עד מאתיים חמישים וחמש.",
      do=show("a-u"), hold=0.4),
], stage=AD1,
   panel=st.card("a-n", "ex", "$01101110+01001001$")
         + st.card("a-d", "plain", "$110+73$")
         + st.card("a-v", "rule", "🔑 $183>127$: גלישה, וקוראים $-73$")
         + st.card("a-k", "plain", "נשא פנימה $1$, נשא החוצה $0$")
         + st.card("a-u", "plain", "כ-unsigned: $183\\le255$, בלי גלישה"))

ex2 = Scene("ex2", "נשא יוצא בלי גלישה", [
    P("עכשיו 10100110 ועוד 11100010.", say=f"עכשיו {it.sp(A2)} ועוד {it.sp(B2)}.", do=show("b-n")),
    P("שניהם שליליים: מינוס תשעים ומינוס שלושים. התוצאה האמיתית: מינוס מאה ועשרים.", do=show("b-d")),
    P("מחברים עמודה עמודה.", do=show(*[f"a2-c-{p}" for p in range(9)], *SHOWBITS("a2", range(8)))),
    P("התוצאה אחת אפס אפס אפס, אחת אפס אפס אפס, וזה מינוס מאה ועשרים.", say=f"התוצאה {it.sp(R2)}, וזה מינוס מאה ועשרים.", do=show("a2-sg")),
    P("סימן אחד שלילי, והתוצאה שלילית. אין גלישה, התוצאה נכונה, אף על פי שיצא נשא מהסיבית השמאלית.",
      do=show("b-v", "a2-k")),
    P("הנשא היוצא פשוט נזרק. כ-unsigned, לעומת זאת, זו גלישה: 166 ועוד 226 הם 392, מעל 255.",
      say="הנשא היוצא פשוט נזרק. כאנסיינד, לעומת זאת, זו גלישה: מאה שישים ושש ועוד מאתיים עשרים ושש הם שלוש מאות תשעים ושתיים, מעל מאתיים חמישים וחמש.",
      do=show("b-u")),
    P("לכן: ב-signed מסתכלים על הסימנים, וב-unsigned על הנשא היוצא.", say="לכן: בסיינד מסתכלים על הסימנים, ובאנסיינד על הנשא היוצא.",
      do=show("b-t"), hold=0.4),
], stage=AD2,
   panel=st.card("b-n", "ex", "$10100110+11100010$")
         + st.card("b-d", "plain", "$-90+(-30)=-120$")
         + st.card("b-v", "rule", "🔑 נשא יוצא $1$, אבל $-120$ בטווח: אין גלישה")
         + st.card("b-u", "plain", "כ-unsigned: $166+226=392>255$")
         + st.card("b-t", "trap", "⚠️ נשא יוצא $\\ne$ גלישה ב-signed"))

ex3 = Scene("ex3", "חיסור", [
    P("נחסר: 01000000 פחות 10110100. כותבים אותו כחיבור: A ועוד B הפוך ועוד אחד.",
      say=f"נחסר: {it.sp(A3)} פחות {it.sp(B3)}. כותבים אותו כחיבור: אֵיי ועוד בִּי הפוך ועוד אחד.", do=show("c-n")),
    P("הסימנים שונים: חיובי פחות שלילי. זה בעצם חיבור של שני חיוביים, ולכן אפשרית גלישה.", do=show("c-d")),
    P("B הפוך הוא 01001011, ובנוסף נכנס אחד כנשא בצד ימין.",
      say="בִּי הפוך הוא אפס אחת אפס אפס אחת אפס אחת אחת, ובנוסף נכנס אחד כנשא בצד ימין.", do=show(*[f"a3-c-{p}" for p in range(9)])),
    P("מחברים.", do=show(*SHOWBITS("a3", range(8)), "a3-sg")),
    P("התוצאה היא 10001100, מינוס מאה ושש עשרה. אבל התוצאה האמיתית היא מאה וארבעים: גלישה.",
      say=f"התוצאה היא {it.sp(R3)}, מינוס מאה ושש עשרה. אבל התוצאה האמיתית היא מאה וארבעים: גלישה.", do=show("c-v"), hold=0.4),
], stage=AD3,
   panel=st.card("c-n", "ex", "$01000000-10110100$")
         + st.card("c-d", "plain", "$64-(-76)=140$")
         + st.card("c-v", "rule", "🔑 $140>127$: גלישה"))

STEM = '<div class="qstem"><span class="qid">23B-B-Q12</span>במחבר 2\'s Comp. של 8 ביט יש יציאה הנדלקת כאשר יש Overflow. באיזה מהחישובים הבאים <b>לא</b> תידלק יציאה זו?</div>'
exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: באיזה חישוב לא תידלק יציאת הגלישה? חמישה חישובים, ואנחנו מחפשים את היחיד בלי גלישה.", do=show("q-opts")),
    P("הדרך הבטוחה: ממירים לעשרוני ובודקים אם התוצאה בין מינוס מאה עשרים ושמונה למאה עשרים ושבע.", do=show("z-0")),
    P("הראשון: שבעים ושבע ועוד ארבעים ותשע. מאה עשרים ושש. בטווח.", do=show("z-a")),
    P("השני חיסור: מינוס שלושים ושלוש פחות מאה ושבע עשרה. מינוס מאה וחמישים. מחוץ לטווח: גלישה.", do=show("z-b")),
    P("השלישי: חמישים ושבע ועוד שבעים ושלוש. מאה ושלושים. גלישה.", do=show("z-c")),
    P("הרביעי: שישים פחות מינוס שבעים ותשע. מאה שלושים ותשע. גלישה.", do=show("z-d")),
    P("והחמישי: מינוס חמישים ושמונה ועוד מינוס שמונים ושמונה. מינוס מאה ארבעים ושש. גלישה.", do=show("z-e")),
    P("רק הראשון בטווח, ולכן זו התשובה.", do=show("q-ok-a", "q-x-b", "q-x-c", "q-x-d", "q-x-e")),
    P("ואפשר לזהות גם לפי הסימנים: בראשון שני חיוביים קטנים. בכל השאר סימנים כאלה שהסכום חייב לחצות את הגבול.",
      do=show("z-t"), hold=0.5),
], stage='<div class="ints-stack" style="gap:12px">'
         + BIG("z-0", "בטווח $-128\\ \\ldots\\ 127$?")
         + "".join(BIG(f"z-{k}", f"$({it.tc(a)}){op}({it.tc(b)})={RES[k]}$ " + ("✓" if k == "a" else "✗")) for k, (a, op, b) in OPT.items())
         + st.card("z-t", "rule", "🔑 חיבור: אותו סימן. חיסור: סימנים שונים") + '</div>',
   panel=STEM + st.options("q", OPTS))

recap = Scene("recap", "סיכום", [
    P("לסיכום: גלישה היא כשהתוצאה מחוץ לטווח, ובמשלים ל-2 זה סימן שאינו הגיוני.", do=show("r-1", *[f"ar-s-{i}" for i in range(8)])),
    P("בחיבור, גלישה רק כששני המחוברים באותו סימן. בחיסור, רק כשהסימנים שונים.", do=show("r-2")),
    P("נשא יוצא אינו גלישה ב-signed. הדרך הבטוחה במבחן: ממירים לעשרוני ובודקים את הטווח.", do=show("r-3"),
      say="נשא יוצא אינו גלישה בסיינד. הדרך הבטוחה במבחן: ממירים לעשרוני ובודקים את הטווח."),
    P("זה היה השלב האחרון לפני מבחן הגמר. בהצלחה.", hold=0.6),
], stage=AD2.replace('id="a2', 'id="ar').replace('"a2-', '"ar-'),
   panel=st.card("r-1", "rule", "🔑 גלישה: מחוץ ל-$-128\\ldots127$")
         + st.card("r-2", "plain", "חיבור: אותו סימן · חיסור: סימנים שונים")
         + st.card("r-3", "plain", "נשא יוצא $\\ne$ גלישה"))

VIDEO = Video("N07", "ints", "חיבור, חיסור וגלישה (Overflow)", [title, idea, ex1, ex2, ex3, exam, recap], bank={"23B-B-Q12": "a"})
it.check_says(VIDEO)

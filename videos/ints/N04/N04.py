# -*- coding: utf-8 -*-
"""N04 · Unsigned: טווח, נקודה קבועה ועיגול — video script (build: tools/video/vid.py N04).

Source: courses/ints/C04.js (goal: the range of an unsigned number with fraction bits, how many bits a value needs, the
error of truncation versus rounding).
Exam part: an original question "בסגנון מבחן" (bank={}), because every bank item on this topic is a quiz item or a twin of one
(24A-A-Q6 and 23B-B-Q6 are C04 quiz items; 24B-A-Q6 is a twin of 23B-B-Q6): X is unsigned with 4 bits before the point and 5
after it; the options combine the largest value and the rounding error.
Avoided on purpose: every numeral of the C04 quiz and lesson (8 bits, 1000 needs 10 bits, [5.3], [101.11], [4.3] = 15.875,
7 fraction bits / 1/256, 1/128) and the 7-fraction-bit answer of 23B-B-Q6 (the exam part uses 5 fraction bits, so its
numbers are 2^-5 and 2^-6). Worked examples: 5000 needs 13 bits, [6.4] (LSB 1/16, largest 63.9375), 2.4 in [3.2]
(truncated to 2.25, rounded to 2.5).
Everything is computed here (Fractions) and the number line is drawn from the same numbers.
"""
from fractions import Fraction as Fr
from vid import P, Scene, Video, show, hide
import stage as st
import w_ints as it

# ---------------------------------------------------------------- numbers (verified)
it.assert_fresh("5000", "63.9375", "2.525")
assert min(n for n in range(1, 40) if 2 ** n - 1 >= 5000) == 13 and 2 ** 12 - 1 == 4095 < 5000 <= 2 ** 13 - 1 == 8191
assert sum(2 ** k for k in range(5)) == 31 == 2 ** 5 - 1
A, B, M = 6, 4, Fr(1, 16)                                                       # [6.4]
assert A + B == 10 and 2 ** B == 16 and 2 ** A - M == Fr(1023, 16) == it.val("111111.1111", 2) == Fr(639375, 10000)
assert 2 ** (A + B) == 1024 and (2 ** (A + B) - 1) * M == 2 ** A - M              # 1024 values, 0 .. 1023 steps of 1/16
assert sum(Fr(1, 2 ** k) for k in range(1, 5)) == Fr(15, 16)

# truncation / rounding of 2.4 in [3.2]
LSB, X = Fr(1, 4), Fr(12, 5)
assert X == Fr("2.4") and LSB == Fr(1, 2 ** 2)
NL, (TR, RO) = it.nline("nl", LSB, X, 8, 12)
assert TR == Fr(9, 4) == Fr("2.25") and RO == Fr(5, 2) == Fr("2.5")
assert 0 < X - TR < LSB and abs(X - RO) <= LSB / 2 and X - TR == Fr("0.15") and RO - X == Fr("0.1")
assert (X + LSB / 2) == Fr("2.525") and int((X + LSB / 2) / LSB) * LSB == RO          # add half an LSB, then cut
assert (TR + LSB / 2) < X                                                        # past the midpoint 2.375: rounds up

# the exam question (original): [4.5] unsigned
N, M5 = 4, 5
LS = Fr(1, 2 ** M5)
MAX = 2 ** N - LS
assert N + M5 == 9 and MAX == it.val("1111.11111", 2) == Fr(511, 32) == Fr("15.96875") and 2 ** N - 1 < MAX < 2 ** N
OPT = {  # (largest value, largest rounding error)
    "a": (2 ** N - LS, LS / 2),             # correct: the all-ones string, and half an LSB
    "b": (2 ** N - LS, LS),                 # the error of a whole LSB can only happen when cutting
    "c": (Fr(2 ** N), LS / 2),              # forgot the minus LSB: 16 itself needs a fifth integer bit
    "d": (Fr(2 ** (N + M5) - 1), LS / 2),   # read the 9 bits as an integer
}
assert [k for k, (mx, er) in OPT.items() if mx == MAX and er == LS / 2] == ["a"]
assert Fr(2 ** (N + M5) - 1) == 511 and LS / 2 == Fr(1, 64) and LS == Fr(1, 32)
OPTS = [("c", "הגדול ביותר $2^{4}$, שגיאה $2^{-6}$"), ("a", "הגדול ביותר $2^{4}-2^{-5}$, שגיאה $2^{-6}$"),
        ("d", "הגדול ביותר $2^{9}-1$, שגיאה $2^{-6}$"), ("b", "הגדול ביותר $2^{4}-2^{-5}$, שגיאה $2^{-5}$")]

P5 = it.place("p5", ["1"] * 5, [f"2^{{{k}}}" for k in range(4, -1, -1)], ["16", "8", "4", "2", "1"], "=31=2^{5}-1", cp=True)
W6 = [f"2^{{{k}}}" for k in range(5, -5, -1)]
PR6 = ["32", "16", "8", "4", "2", "1", "\\frac12", "\\frac14", "\\frac18", "\\frac1{16}"]
P64 = it.place("p6", ["1"] * 10, W6, PR6, "=63\\tfrac{15}{16}=63.9375=64-\\tfrac1{16}", point=5, cp=True)
P64R = it.place("pr", ["1"] * 10, W6, PR6, "=2^{6}-2^{-4}", point=5, cp=True)
BIG = lambda i, t: f'<div id="{i}" class="ints-big h">{t}</div>'

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נלמד על מספרים בלי סימן, ועל נקודה קבועה."),
    P("נראה כמה סיביות צריך לכל מספר, מה הערך הגדול ביותר כשיש גם שבר, ומה ההבדל בין קיצוץ לעיגול."),
    P("ובסוף נפתור שאלה בסגנון מבחן על טווח ושגיאת עיגול.", hold=0.4),
], stage='<div class="kicker">N04 · בסיסים, unsigned ומשלים ל-2</div><h1>Unsigned: טווח, נקודה קבועה ועיגול</h1>'
         '<p>לחשב טווח של מספר unsigned עם סיביות שבר, ולדעת מה השגיאה בקיצוץ ובעיגול.</p>', layout="title")

idea = Scene("idea", "טווח ו-LSB", [
    P("מספר unsigned הוא סתם מספר בינארי. כל הסיביות הן ערך, ואין סיבית סימן."),
    P("עם חמש סיביות, הערך הגדול ביותר הוא כשכולן אחת: שש עשרה, שמונה, ארבע, שתיים ואחת.",
      do=show(*[f"p5-w-{i}" for i in range(5)], *[f"p5-p-{i}" for i in range(5)])),
    P("ביחד שלושים ואחת. זה שתיים בחמישית פחות אחת.", do=show("p5-sum", "c-1")),
    P("בכלל, n סיביות מציגות מאפס עד שתיים בחזקת n פחות אחת. כדי שיהיה מקום למספר N, צריך את n הקטן שמקיים זאת.",
      say="בכלל, אֶן סיביות מציגות מאפס עד שתיים בחזקת אֶן פחות אחת. כדי שיהיה מקום למספר גדול, צריך את הכמות הקטנה ביותר של סיביות שמקיימת זאת.",
      do=show("c-2")),
    P("עכשיו נקודה קבועה. בכל מספר יש n סיביות לפני הנקודה ו-m סיביות אחריה.",
      say="עכשיו נקודה קבועה. בכל מספר יש אֶן סיביות לפני הנקודה ואֶם סיביות אחריה.", do=show("c-3")),
    P("הסיבית הימנית, ה-LSB, שווה שתיים בחזקת מינוס m. זה גם ההפרש בין כל שני ערכים סמוכים.",
      say="הסיבית הימנית, האֶל אֶס בִּי, שווה שתיים בחזקת מינוס אֶם. זה גם ההפרש בין כל שני ערכים סמוכים.", do=show("c-4")),
    P("והערך הגדול ביותר, כשכל הסיביות אחת, קטן מ-2 בחזקת n בדיוק ב-LSB אחד.",
      say="והערך הגדול ביותר, כשכל הסיביות אחת, קטן משתיים בחזקת אֶן בדיוק באֶל אֶס בִּי אחד.", do=show("c-5"), hold=0.4),
], stage=P5,
   panel=st.card("c-1", "rule", "🔑 $n$ סיביות: מ-$0$ עד $2^n-1$")
         + st.card("c-2", "plain", "הקטן ביותר שמקיים $2^n-1\\ge N$")
         + st.card("c-3", "plain", "$[n.m]$: $n$ סיביות שלם, $m$ סיביות שבר")
         + st.card("c-4", "plain", "$\\mathrm{LSB}=2^{-m}$ = הצעד בין ערכים סמוכים")
         + st.card("c-5", "rule", "🔑 הגדול ביותר: $2^n-2^{-m}$"))

ex1 = Scene("ex1", "כמה סיביות צריך", [
    P("כמה סיביות צריך כדי להציג את חמשת אלפים כמספר unsigned?", do=show("a-n")),
    P("מנסים חזקות של שתיים. שתיים בחזקת שתים עשרה היא ארבעת אלפים תשעים ושש. הערך הגדול בשתים עשרה סיביות הוא 4095.",
      do=show("a-1")),
    P("זה קטן מחמשת אלפים. לא מספיק.", do=show("a-x")),
    P("שלוש עשרה סיביות: שתיים בחזקת שלוש עשרה היא שמונת אלפים מאה תשעים ושתיים. הגדול ביותר הוא 8191.", do=show("a-2")),
    P("זה כבר מעל חמשת אלפים, ולכן שלוש עשרה סיביות מספיקות, ואף אחת פחות לא.", do=show("a-v"), hold=0.4),
], stage='<div class="ints-stack" style="gap:26px">'
         + BIG("a-1", "$2^{12}-1=4095$") + BIG("a-x", "$4095<5000$ ✗") + BIG("a-2", "$2^{13}-1=8191$")
         + BIG("a-v", "$8191\\ge5000$ ✓ $\\Rightarrow$ $13$ סיביות") + '</div>',
   panel=st.card("a-n", "ex", "$N=5000$: מהו $n$ הקטן ביותר?"))

ex2 = Scene("ex2", "נקודה קבועה", [
    P("נבחן את הפורמט שש נקודה ארבע: שש סיביות שלם וארבע סיביות שבר, עשר סיביות בסך הכול.",
      do=show("b-n")),
    P("משקלי החלק השלם: שלושים ושתיים, שש עשרה, שמונה, ארבע, שתיים ואחת.",
      do=show(*[f"p6-w-{i}" for i in range(6)], *[f"p6-p-{i}" for i in range(6)])),
    P("ואחרי הנקודה: חצי, רבע, שמינית ושש עשרית. הסיבית האחרונה, ה-LSB, היא שש עשרית.",
      say="ואחרי הנקודה: חצי, רבע, שמינית ושש עשרית. הסיבית האחרונה, האֶל אֶס בִּי, היא שש עשרית.",
      do=show(*[f"p6-w-{i}" for i in range(6, 10)], *[f"p6-p-{i}" for i in range(6, 10)], "p6-r-9")),
    P("לכן כל שני ערכים סמוכים נבדלים בשש עשרית, ויש בסך הכול אלף עשרים וארבעה ערכים.", do=show("b-1")),
    P("הערך הגדול ביותר: כל האחדות. שישים ושלוש, ועוד חמש עשרה שש עשריות.", do=show("p6-sum")),
    P("זה שישים ושלוש נקודה תשע שלוש שבע חמש, וזה בדיוק שישים וארבע פחות שש עשרית.", do=show("b-2")),
    P("המלכודת היא לכתוב שישים וארבע. הוא כבר דורש סיבית שביעית לפני הנקודה.", do=show("b-t"), hold=0.4),
], stage=P64,
   panel=st.card("b-n", "ex", "$[6.4]$ unsigned: $\\mathrm{LSB}=2^{-4}=\\frac1{16}$")
         + st.card("b-1", "plain", "$2^{10}=1024$ ערכים, בצעדים של $\\frac1{16}$")
         + st.card("b-2", "rule", "🔑 מ-$0$ עד $2^{6}-2^{-4}=63.9375$")
         + st.card("b-t", "trap", "⚠️ הטווח לא מגיע ל-$2^n$"))

ex3 = Scene("ex3", "קיצוץ ועיגול", [
    P("מספר שלא נופל בדיוק על אחד הערכים צריך לקצץ או לעגל. נסתכל על שלוש נקודה שתיים: הצעד הוא רבע.",
      do=show("c3-n")),
    P("המספר 2.4 נמצא בין 2.25 ל-2.5.", do=show("nl-x"), say="המספר שתיים נקודה ארבע נמצא בין שתיים נקודה שתיים חמש לשתיים נקודה חמש."),
    P("קיצוץ זורק את מה שמימין ל-LSB, ולכן יורדים אל הערך שמתחת: 2.25. השגיאה היא 0.15.",
      say="קיצוץ זורק את מה שמימין לאֶל אֶס בִּי, ולכן יורדים אל הערך שמתחת: שתיים נקודה שתיים חמש. השגיאה היא אפס נקודה חמש עשרה.",
      do=show("nl-tr", "nl-et", "c3-t")),
    P("בקיצוץ השגיאה תמיד קטנה מצעד שלם, כלומר מרבע.", do=show("c3-t2")),
    P("עיגול מוסיף חצי צעד, כאן שמינית, ורק אז מקצץ. 2.4 ועוד 0.125 הוא 2.525.",
      say="עיגול מוסיף חצי צעד, כאן שמינית, ורק אז מקצץ. שתיים נקודה ארבע ועוד אפס נקודה אחת שתיים חמש הוא שתיים נקודה חמש שתיים חמש.",
      do=show("nl-m", "c3-r")),
    P("מקצצים ל-2.5. השגיאה היא רק עשירית.", say="מקצצים לשתיים נקודה חמש. השגיאה היא רק עשירית.", do=show("nl-ro", "nl-er")),
    P("הנקודה הצהובה היא אמצע הקטע. אם המספר עבר אותה מעגלים למעלה, ואם לא, למטה. בעיגול השגיאה אף פעם אינה יותר מחצי צעד.",
      do=show("c3-v"), hold=0.4),
], stage=NL,
   panel=st.card("c3-n", "ex", "$[3.2]$: $\\mathrm{LSB}=\\frac14$, המספר $2.4$")
         + st.card("c3-t", "plain", "קיצוץ: $2.25$, שגיאה $0.15$")
         + st.card("c3-t2", "rule", "🔑 קיצוץ: שגיאה $<\\mathrm{LSB}$")
         + st.card("c3-r", "plain", "עיגול: $2.4+\\frac18=2.525\\to2.5$")
         + st.card("c3-v", "rule", "🔑 עיגול: שגיאה $\\le\\frac12\\mathrm{LSB}$"))

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>$X$ הוא מספר unsigned בן $9$ סיביות, $4$ מהן משמאל לנקודה '
        'הבינרית. מהו הערך הגדול ביותר, ומהי השגיאה הגדולה ביותר כשמעגלים (הוספת חצי LSB וקיצוץ)?</div>')
exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן. מספר unsigned בן תשע סיביות, ארבע מהן משמאל לנקודה. מהו הערך הגדול ביותר, ומה השגיאה בעיגול?",
      do=show("q-opts")),
    P("קודם הפורמט. ארבע סיביות שלם ותשע פחות ארבע, חמש סיביות שבר.", do=show("z-1")),
    P("ה-LSB הוא שתיים בחזקת מינוס חמש, אחד חלקי שלושים ושניים.", say="האֶל אֶס בִּי הוא שתיים בחזקת מינוס חמש, אחד חלקי שלושים ושניים.", do=show("z-2")),
    P("הערך הגדול ביותר: כל התשע אחדות. זה שתיים בחזקת ארבע פחות LSB אחד: שש עשרה פחות אחד חלקי שלושים ושניים.",
      say="הערך הגדול ביותר: כל התשע אחדות. זה שתיים בחזקת ארבע פחות אֶל אֶס בִּי אחד: שש עשרה פחות אחד חלקי שלושים ושניים.",
      do=show("z-3")),
    P("זה פוסל את האפשרות ששווה בדיוק שש עשרה. ואת האפשרות של 511, שקוראת את הסיביות כמספר שלם.",
      do=show("q-x-c", "q-x-d")),
    P("נשארו שתי אפשרויות, שנבדלות בשגיאת העיגול. בעיגול מוסיפים חצי LSB ומקצצים, והשגיאה לכל היותר חצי LSB.",
      say="נשארו שתי אפשרויות, שנבדלות בשגיאת העיגול. בעיגול מוסיפים חצי אֶל אֶס בִּי ומקצצים, והשגיאה לכל היותר חצי אֶל אֶס בִּי.",
      do=show("z-4")),
    P("חצי של אחד חלקי שלושים ושניים הוא אחד חלקי שישים וארבע: שתיים בחזקת מינוס שש.", do=show("z-5")),
    P("שגיאה של LSB שלם, שתיים בחזקת מינוס חמש, אפשרית רק בקיצוץ. לכן זו התשובה.",
      say="שגיאה של אֶל אֶס בִּי שלם, שתיים בחזקת מינוס חמש, אפשרית רק בקיצוץ. לכן זו התשובה.", do=show("q-ok-a", "q-x-b"), hold=0.5),
], stage='<div class="ints-stack" style="gap:20px">'
         + BIG("z-1", "$[4.5]$: $4+5=9$")
         + BIG("z-2", "$\\mathrm{LSB}=2^{-5}=\\frac1{32}$")
         + BIG("z-3", "$\\max=[1111.11111]_2=16-\\frac1{32}$")
         + BIG("z-4", "עיגול: שגיאה $\\le\\frac12\\mathrm{LSB}$")
         + BIG("z-5", "$\\frac12\\cdot\\frac1{32}=\\frac1{64}=2^{-6}$") + '</div>',
   panel=STEM + st.options("q", OPTS))

recap = Scene("recap", "סיכום", [
    P("לסיכום: n סיביות unsigned מציגות מאפס עד שתיים בחזקת n פחות אחת.", do=show("r-1"),
      say="לסיכום: אֶן סיביות מציגות מאפס עד שתיים בחזקת אֶן פחות אחת."),
    P("בפורמט n נקודה m, הצעד הוא שתיים בחזקת מינוס m, והגדול ביותר קטן מ-2 בחזקת n בצעד אחד.", do=show("r-2"),
      say="בפורמט אֶן נקודה אֶם, הצעד הוא שתיים בחזקת מינוס אֶם, והגדול ביותר קטן משתיים בחזקת אֶן בצעד אחד."),
    P("קיצוץ טועה בפחות מצעד שלם. עיגול טועה בלכל היותר חצי צעד.", do=show("r-3")),
    P("בשלב הבא נוסיף מספרים שליליים: משלים ל-2. נתראה.", hold=0.6),
], stage=P64R.replace('class="ints-wt h"', 'class="ints-wt"').replace('class="ints-pr h"', 'class="ints-pr"').replace('class="ints-sum h"', 'class="ints-sum"'),
   panel=st.card("r-1", "rule", "🔑 $0$ עד $2^n-1$")
         + st.card("r-2", "plain", "$[n.m]$: צעד $2^{-m}$, הגדול ביותר $2^n-2^{-m}$")
         + st.card("r-3", "plain", "קיצוץ: שגיאה $<\\mathrm{LSB}$ · עיגול: $\\le\\frac12\\mathrm{LSB}$"))

VIDEO = Video("N04", "ints", "Unsigned: טווח, נקודה קבועה ועיגול", [title, idea, ex1, ex2, ex3, exam, recap], bank={})
it.check_says(VIDEO)

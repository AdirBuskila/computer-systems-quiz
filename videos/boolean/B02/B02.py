# -*- coding: utf-8 -*-
"""B02 · XOR: ההגדרה והחוקים — video script (build: tools/video/vid.py B02).

Source: courses/boolean/C02.js (goal: XOR of several bits, and the XOR laws to shrink a chain).
Exam part: an original "בסגנון מבחן" question (bank={}): (A⊕B)⊕(B⊕C)⊕C. The bank's XOR material sits inside the
four-equation questions of B05..B08.
Avoided on purpose (the C02 quiz): 1⊕1⊕1, the parity of 1,1,1,0 (and of 1011, the plan's example, which is the same
multiset of bits), (A⊕B)⊕A, A⊕B⊕A⊕C (the plan's example is that quiz item). The laws are taught with X, as in
the lesson, never applied to A⊕1 or A⊕Ā on screen. Worked examples: the parity of 110101, and D⊕B⊕D̄⊕C⊕B = C̄.
Every value is computed with the course checker's parser (w_boolean -> bexpr) and asserted.
"""
from functools import reduce
from vid import P, Scene, Video, show, hide
import stage as st
import w_boolean as bl

# ---------------------------------------------------------------- values (verified)
XT = bl.tt("xt", "AB", [("x", "$A\\oplus B$", bl.col(r"A\oplus B", "AB"), True),
                        ("o", "$A+B$", bl.col("A+B", "AB"), True)], wo=[170, 150])
assert bl.col(r"A\oplus B", "AB") == [0, 1, 1, 0] and bl.col("A+B", "AB") == [0, 1, 1, 1]

BITS = "110101"
RUN = [int(BITS[0])]
for c in BITS[1:]:
    RUN.append(RUN[-1] ^ int(c))
assert RUN == [1, 0, 0, 1, 1, 0] and reduce(lambda a, b: a ^ b, map(int, BITS)) == 0 == BITS.count("1") % 2
assert BITS.count("1") == 4
PAIRS = [(0, 1), (3, 5)]                                         # the four ones, cancelled two by two
assert all(BITS[i] == BITS[j] == "1" for i, j in PAIRS)

LAWS = [("X\\oplus 0", "X", "X\\oplus 0=X"), ("X\\oplus 1", "\\bar X", "X\\oplus 1=\\bar X"),
        ("X\\oplus X", "0", "X\\oplus X=0"), ("X\\oplus\\bar X", "1", "X\\oplus\\bar X=1")]
for l, r, _ in LAWS:
    assert bl.eq_tex(l.replace("X", "A") + "=" + r.replace("X", "A"))

CH = ["D", "B", "\\bar D", "C", "B"]
CHX = r"D\oplus B\oplus\bar D\oplus C\oplus B"
assert bl.eq_tex(CHX + r"=\bar C") and bl.eq_tex(r"D\oplus\bar D=1") and bl.eq_tex(r"B\oplus B=0")
assert bl.eq_tex(r"1\oplus 0\oplus C=\bar C")
CHAIN = bl.terms("ch", [f"${t}$" for t in CH])

# exam-style: (A⊕B)⊕(B⊕C)⊕C
QX = r"(A\oplus B)\oplus(B\oplus C)\oplus C"
QO = [("a", "A"), ("b", r"A\oplus C"), ("c", "0"), ("d", r"\bar A")]
QOK = [k for k, v in QO if bl.equal(QX, v, "ABC")]
assert QOK == ["a"]
assert bl.eq_tex(r"A\oplus B\oplus B\oplus C\oplus C=A")
OPTS = [(k, f"${v}$") for k, v in QO]
QT = bl.terms("qc", ["$A$", "$B$", "$B$", "$C$", "$C$"])

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכיר את XOR, האו המוציא."),
    P("נחשב XOR של כמה ביטים, ונלמד חוקים שמכווצים שרשרת ארוכה לביטוי קצר."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">B02 · אלגברה בוליאנית</div><h1>XOR: ההגדרה והחוקים</h1>'
         '<p>לחשב XOR של כמה ביטים, ולהשתמש בחוקי XOR כדי לצמצם שרשרת.</p>', layout="title")

idea = Scene("idea", "מה זה XOR", [
    P("XOR מסומן בפלוס בתוך עיגול. הוא שווה אחת כשהקלטים שונים.",
      do=show("xt-hd-x", *[f"xt-v-x-{i}" for i in range(4)], "c-1")),
    P("אפס ואפס: אפס. אפס ואחת: אחת. אחת ואפס: אחת."),
    P("ואחת ואחת? הם שווים, ולכן התוצאה אפס.", do=show("xt-r-3", "xt-m-x-3")),
    P("כאן בדיוק XOR נבדל מ-OR. ב-OR, אחת ועוד אחת זה אחת.",
      do=show("xt-hd-o", *[f"xt-v-o-{i}" for i in range(4)], "xt-m-o-3", "c-2"),
      say="כאן בדיוק קְסוֹר נבדל מאוֹר. באוֹר, אחת ועוד אחת זה אחת."),
    P("בשלוש השורות הראשונות הם מסכימים. רק השורה האחרונה מפרידה ביניהם.", hold=0.4),
    P("דרך נוספת לחשוב על XOR: זה חיבור בלי נשא. אחת ועוד אחת זה שתיים, ושומרים רק את הביט האחרון, אפס.",
      do=show("c-3"), hold=0.4),
], stage=f'<div class="bl-stack">{XT}</div>',
   panel=st.card("c-1", "rule", "🔑 $A\\oplus B=1$ כשהקלטים <b>שונים</b>")
         + st.card("c-2", "trap", "⚠️ $1\\oplus 1=0$, אבל $1+1=1$")
         + st.card("c-3", "plain", "XOR = חיבור בלי נשא: $1+1=10_2$, נשאר $0$"))

ex1 = Scene("ex1", "XOR של כמה ביטים", [
    P("עכשיו XOR של שישה ביטים: אחת, אחת, אפס, אחת, אפס, אחת.", do=show("b-x")),
    P("אפשר לחשב משמאל לימין. אחת קְסוֹר אחת זה אפס.", do=show("b-r1"),
      say="אפשר לחשב משמאל לימין. אחת קְסוֹר אחת זה אפס."),
    P("אפס קסור אפס זה אפס. אפס קסור אחת זה אחת. אחת קסור אפס זה אחת.", do=show("b-r2"),
      say="אפס קְסוֹר אפס זה אפס. אפס קְסוֹר אחת זה אחת. אחת קְסוֹר אפס זה אחת."),
    P("ואחרון: אחת קסור אחת זה אפס. התוצאה אפס.", do=show("b-r3"), hold=0.4,
      say="ואחרון: אחת קְסוֹר אחת זה אפס. התוצאה אפס."),
    P("אבל יש דרך מהירה יותר: כל שתי אחדות מתבטלות, כי אחת קסור אחת זה אפס.",
      do=show("bb-b-0", "bb-b-1", "bb-k-0", "bb-k-1"),
      say="אבל יש דרך מהירה יותר: כל שתי אחדות מתבטלות, כי אחת קְסוֹר אחת זה אפס."),
    P("ואפסים לא משנים דבר. כאן יש ארבע אחדות: שני זוגות, והכול מתבטל.",
      do=show("bb-b-3", "bb-b-5", "bb-k-3", "bb-k-5")),
    P("זה הכלל: XOR של כמה ביטים שווה אחת כשמספר האחדות אי זוגי, ואפס כשהוא זוגי.", do=show("b-k"), hold=0.4),
], stage=f'<div class="bl-stack">{bl.bitrow("bb", BITS)}'
         '<div id="b-x" class="bl-mid h">$1\\oplus 1\\oplus 0\\oplus 1\\oplus 0\\oplus 1$</div>'
         '<div id="b-r1" class="bl-mid h">$1\\oplus 1=0$</div>'
         '<div id="b-r2" class="bl-mid h">$0\\oplus 0=0,\\quad 0\\oplus 1=1,\\quad 1\\oplus 0=1$</div>'
         '<div id="b-r3" class="bl-mid h">$1\\oplus 1=0$</div></div>',
   panel=st.card("b-k", "rule", "🔑 מספר אחדות <b>אי זוגי</b>: התוצאה $1$"))

LAWP = "".join(st.card(f"l-{k}", "plain", f"${t}$") for k, (_, _, t) in enumerate(LAWS))
laws = Scene("laws", "חוקי XOR", [
    P("מהטבלה יוצאים ארבעה חוקים. כתוב כאן איקס, וזה יכול להיות כל ביטוי.", say="מהטבלה יוצאים ארבעה חוקים. כתוב כאן אִקְס, וזה יכול להיות כל ביטוי."),
    P("קסור עם אפס לא משנה כלום: אפס קסור אפס זה אפס, ואחת קסור אפס זה אחת.", do=show("l-0"),
      say="קְסוֹר עם אפס לא משנה כלום: אפס קְסוֹר אפס זה אפס, ואחת קְסוֹר אפס זה אחת."),
    P("קסור עם אחת הופך: אפס הופך לאחת, ואחת הופך לאפס. כלומר המשלים.", do=show("l-1"),
      say="קְסוֹר עם אחת הופך: אפס הופך לאחת, ואחת הופך לאפס. כלומר המשלים."),
    P("ביטוי קסור עצמו נותן אפס, כי שני הקלטים תמיד שווים.", do=show("l-2"),
      say="ביטוי קְסוֹר עצמו נותן אפס, כי שני הקלטים תמיד שווים."),
    P("וביטוי קסור המשלים שלו נותן אחת, כי הם תמיד שונים.", do=show("l-3"),
      say="וביטוי קְסוֹר המשלים שלו נותן אחת, כי הם תמיד שונים.", hold=0.3),
    P("ועוד שני חוקים: מותר להחליף סדר, ומותר להזיז סוגריים. לכן בשרשרת קסור אפשר לסדר את האיברים כרצוננו.",
      do=show("l-c"), say="ועוד שני חוקים: מותר להחליף סדר, ומותר להזיז סוגריים. לכן בשרשרת קְסוֹר אפשר לסדר את האיברים כרצוננו.",
      hold=0.4),
], stage=f'<div class="bl-stack">{bl.tt("lt", "X", [("z", "$X\\oplus 0$", bl.col(r"X\oplus 0", "X"), False), ("o", "$X\\oplus 1$", bl.col(r"X\oplus 1", "X"), False), ("s", "$X\\oplus X$", bl.col(r"X\oplus X", "X"), False), ("c", "$X\\oplus\\bar X$", bl.col(r"X\oplus\bar X", "X"), False)], wo=[150, 150, 150, 150])}</div>',
   panel=LAWP + st.card("l-c", "rule", "🔑 חילוף וקיבוץ: בשרשרת XOR הסדר לא חשוב"))
assert bl.col(r"X\oplus 1", "X") == [1, 0] and bl.col(r"X\oplus X", "X") == [0, 0] and bl.col(r"X\oplus\bar X", "X") == [1, 1]

ex2 = Scene("ex2", "צמצום שרשרת", [
    P("עכשיו שרשרת של משתנים: $D$ קסור $B$ קסור $\\bar D$ קסור $C$ קסור $B$.", do=show("ch"),
      say="עכשיו שרשרת של משתנים: דִּי, קְסוֹר בִּי, קְסוֹר דִּי בָּר, קְסוֹר סִי, קְסוֹר בִּי."),
    P("מחפשים זוגות. $B$ מופיע פעמיים, ו-$B$ קסור $B$ זה אפס.", do=show("ch-p-1", "ch-p-4", "ch-k-1", "ch-k-4", "s-0"),
      say="מחפשים זוגות. בִּי מופיע פעמיים, ובִּי קְסוֹר בִּי זה אפס."),
    P("ו-$D$ מופיע עם המשלים שלו. $D$ קסור $\\bar D$ זה אחת, ולא אפס.", do=show("ch-p-0", "ch-p-2", "s-1"),
      say="ודִּי מופיע עם המשלים שלו. דִּי קְסוֹר דִּי בָּר זה אחת, ולא אפס."),
    P("נשאר: אחת, קסור אפס, קסור $C$.", do=show("s-2", "ch-k-0", "ch-k-2"),
      say="נשאר: אחת, קְסוֹר אפס, קְסוֹר סִי."),
    P("האפס לא משנה, ואחת קסור $C$ הופך את $C$. התוצאה: $\\bar C$.", do=show("s-3", "s-k"),
      say="האפס לא משנה, ואחת קְסוֹר סִי הופך את סִי. התוצאה: סִי בָּר.", hold=0.4),
    P("המלכודת: לבטל גם את $D$ עם $\\bar D$ כאילו היו זוג זהה. אז הייתם מקבלים $C$, וזה בדיוק ההפך.",
      do=show("s-t"), say="המלכודת: לבטל גם את דִּי עם דִּי בָּר כאילו היו זוג זהה. אז הייתם מקבלים סִי, וזה בדיוק ההפך.",
      hold=0.4),
], stage=f'<div class="bl-stack">{CHAIN.replace("bl-terms", "bl-terms h", 1)}'
         + bl.steps("s", ["$B\\oplus B=0$", "$D\\oplus\\bar D=1$", "$1\\oplus 0\\oplus C$", "$=\\bar C$"]) + '</div>',
   panel=st.card("s-k", "rule", "🔑 זוג זהה נותן $0$, ומשתנה עם המשלים שלו נותן $1$")
         + st.card("s-t", "trap", "⚠️ $D\\oplus\\bar D$ אינו מתבטל ל-$0$: הוא $1$, והוא הופך את מה שנשאר"))

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>הביטוי '
        '$(A\\oplus B)\\oplus(B\\oplus C)\\oplus C$ שווה ל:</div>')
exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: למה שווה הביטוי בסוגריים $A$ קסור $B$, קסור בסוגריים $B$ קסור $C$, קסור $C$?",
      do=show("q-opts"),
      say="שאלה בסגנון מבחן: למה שווה הביטוי, בסוגריים אֵיי קְסוֹר בִּי, קְסוֹר, בסוגריים בִּי קְסוֹר סִי, קְסוֹר סִי?"),
    P("כל הפעולות כאן הן XOR, ולכן אפשר להוריד את הסוגריים ולקבל שרשרת אחת.", do=show("qc"),
      say="כל הפעולות כאן הן קְסוֹר, ולכן אפשר להוריד את הסוגריים ולקבל שרשרת אחת."),
    P("$B$ מופיע פעמיים: מתבטל.", do=show("qc-p-1", "qc-p-2", "qc-k-1", "qc-k-2"), say="בִּי מופיע פעמיים: מתבטל."),
    P("$C$ מופיע פעמיים: גם הוא מתבטל.", do=show("qc-p-3", "qc-p-4", "qc-k-3", "qc-k-4"), say="סִי מופיע פעמיים: גם הוא מתבטל."),
    P("נשאר רק $A$.", do=show("q-r", "q-ok-a"), say="נשאר רק אֵיי.", hold=0.4),
    P("האפשרות $A$ קסור $C$ שוכחת את ה-$C$ האחרון, שנמצא מחוץ לסוגריים.", do=show("q-x-b"),
      say="האפשרות אֵיי קְסוֹר סִי שוכחת את הסִי האחרון, שנמצא מחוץ לסוגריים."),
    P("אפס מתקבל אם מבטלים גם את $A$, אבל $A$ מופיע רק פעם אחת.", do=show("q-x-c"),
      say="אפס מתקבל אם מבטלים גם את אֵיי, אבל אֵיי מופיע רק פעם אחת."),
    P("ו-$\\bar A$ דורש מספר אי זוגי של אחדות בשרשרת, ואין כאן אף אחת.", do=show("q-x-d"),
      say="ואֵיי בָּר דורש מספר אי זוגי של אחדות בשרשרת, ואין כאן אף אחת.", hold=0.6),
], stage=f'<div class="bl-stack">{QT.replace("bl-terms", "bl-terms h", 1)}'
         '<div id="q-r" class="bl-big h">$=A$</div></div>',
   panel=STEM + st.options("q", OPTS))

recap = Scene("recap", "סיכום", [
    P("לסיכום: XOR שווה אחת כשהקלטים שונים, ובניגוד ל-OR, אחת קסור אחת זה אפס.", do=show("r-1"),
      say="לסיכום: קְסוֹר שווה אחת כשהקלטים שונים, ובניגוד לאוֹר, אחת קְסוֹר אחת זה אפס."),
    P("XOR של הרבה ביטים: סופרים אחדות. אי זוגי נותן אחת.", do=show("r-2"),
      say="קְסוֹר של הרבה ביטים: סופרים אחדות. אי זוגי נותן אחת."),
    P("בשרשרת: מסדרים מחדש, וזוג זהה מתבטל.", do=show("r-3")),
    P("וזכרו: משתנה עם המשלים שלו נותן אחת, והאחת הופכת את מה שנשאר. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage=f'<div class="bl-stack">{bl.tt("rt", "AB", [("x", "$A\\oplus B$", bl.col(r"A\oplus B", "AB"), False)], wo=[170])}</div>',
   panel=st.card("r-1", "rule", "🔑 $A\\oplus B=1$ כשהקלטים שונים; $1\\oplus 1=0$")
         + st.card("r-2", "rule", "🔑 מספר אי זוגי של $1$-ים נותן $1$")
         + st.card("r-3", "plain", "$X\\oplus X=0$ ו-$X\\oplus 0=X$")
         + st.card("r-4", "trap", "⚠️ $X\\oplus\\bar X=1$ ו-$X\\oplus 1=\\bar X$"))

VIDEO = Video("B02", "boolean", "XOR: ההגדרה והחוקים", [title, idea, ex1, laws, ex2, exam, recap], bank={})

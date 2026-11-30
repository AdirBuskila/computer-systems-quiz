# -*- coding: utf-8 -*-
"""B01 · AND, OR, NOT וטבלת אמת — video script (build: tools/video/vid.py B01).

Source: courses/boolean/C01.js (goal: evaluate an expression at an assignment, the order NOT > AND > OR, count rows).
Exam part: an original "בסגנון מבחן" question (bank={}): the bank's boolean items are all four-equation
"which is (not) correct" questions, left to B05..B08.
Avoided on purpose (the C01 quiz): A+BC at (1,0,0), Ā+BC at (1,1,0), AB̄C=1 at (1,0,1), the row count of four
variables (never said), the count of ones of A+BC. Worked examples: ĀB+C at (0,1,0) and (1,1,0), the precedence
trap at (1,0,1) against Ā(B+C), and the truth table of AB+B̄C. Every value is computed with the course checker's
parser (w_boolean -> bexpr) and asserted.
"""
from vid import P, Scene, Video, show, hide
import stage as st
import w_boolean as bl

V3 = "ABC"
# ---------------------------------------------------------------- values (verified)
X1 = r"\bar A B+C"
assert bl.val(X1, A=0, B=1, C=0) == 1 and bl.val(X1, A=1, B=1, C=0) == 0
assert bl.val(r"\bar A B", A=0, B=1, C=0) == 1 and bl.val(r"\bar A B", A=1, B=1, C=0) == 0
assert bl.val(X1, A=1, B=0, C=1) == 1 and bl.val(r"\bar A(B+C)", A=1, B=0, C=1) == 0        # the trap row
assert len(bl.rows("AB")) == 4 and len(bl.rows(V3)) == 8

OPS = bl.tt("op", "AB", [("n", "$\\bar A$", bl.col(r"\bar A", "AB"), True),
                         ("a", "$AB$", bl.col("AB", "AB"), True),
                         ("o", "$A+B$", bl.col("A+B", "AB"), True)], wo=[130, 130, 150])
assert bl.col("AB", "AB") == [0, 0, 0, 1] and bl.col("A+B", "AB") == [0, 1, 1, 1]

F = r"AB+\bar B C"
FA, FB, FF = bl.col("AB", V3), bl.col(r"\bar B C", V3), bl.col(F, V3)
assert FA == [0, 0, 0, 0, 0, 0, 1, 1] and FB == [0, 1, 0, 0, 0, 1, 0, 0] and FF == [0, 1, 0, 0, 0, 1, 1, 1]
assert sum(FF) == 4 and [i for i, v in enumerate(FF) if v] == [1, 5, 6, 7]
TT = bl.tt("tf", V3, [("a", "$AB$", FA, True), ("b", "$\\bar B C$", FB, True), ("f", "$AB+\\bar B C$", FF, True)],
           wo=[120, 130, 230])

# exam-style: at which assignment is Ā + BC̄ equal to 0?
QX = r"\bar A+B\bar C"
QO = [("a", (0, 1, 1)), ("b", (1, 1, 0)), ("c", (1, 0, 0)), ("d", (0, 0, 0))]
QV = {k: bl.val(QX, **dict(zip(V3, t))) for k, t in QO}
assert QV == {"a": 1, "b": 1, "c": 0, "d": 1}                                   # exactly one zero: (1,0,0)
QW = {k: bl.val(r"(\bar A+B)\bar C", **dict(zip(V3, t))) for k, t in QO}          # read against the precedence
assert [k for k in QW if QW[k] == 0] == ["a", "c"]                                # the misreading finds two "answers"
OPTS = [(k, f"$(A,B,C)=({','.join(map(str, t))})$") for k, t in QO]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכיר את שלוש הפעולות הבסיסיות של אלגברה בוליאנית."),
    P("נחשב ביטוי בהצבה, נלמד באיזה סדר מבצעים את הפעולות, ונבנה טבלת אמת."),
    P("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">B01 · אלגברה בוליאנית</div><h1>AND, OR, NOT וטבלת אמת</h1>'
         '<p>לחשב ערך של ביטוי בוליאני בהצבה, לדעת מה סדר הפעולות, ולספור שורות בטבלת אמת.</p>', layout="title")

idea = Scene("idea", "שלוש פעולות", [
    P("משתנה בוליאני הוא ביט אחד: אפס או אחת. ויש שלוש פעולות בסיס."),
    P("NOT, המשלים, הופך את הביט. מסמנים אותו בקו מעל המשתנה.", do=show("op-hd-n", *[f"op-v-n-{i}" for i in range(4)], "c-n"),
      say="נוֹט, המשלים, הופך את הביט. מסמנים אותו בקו מעל המשתנה."),
    P("AND הוא כפל: התוצאה אחת רק כששני הביטים אחת.", do=show("op-hd-a", *[f"op-v-a-{i}" for i in range(4)], "c-a")),
    P("כותבים אותו בנקודה, או פשוט צמוד, כמו $AB$.", say="כותבים אותו בנקודה, או פשוט צמוד, כמו אֵיי בִּי."),
    P("OR הוא חיבור: התוצאה אחת כשלפחות אחד מהם אחת.", do=show("op-hd-o", *[f"op-v-o-{i}" for i in range(4)], "c-o")),
    P("שימו לב לשורה האחרונה: אחת ועוד אחת זה אחת. אין כאן שתיים.", do=show("op-r-3", "op-m-o-3"), hold=0.4),
    P("זה לא חיבור של מספרים. התוצאה היא תמיד ביט.", do=show("c-1"), hold=0.3),
], stage=f'<div class="bl-stack">{OPS}</div>',
   panel=st.card("c-n", "plain", "<b>NOT</b>: $\\bar A$ הוא $1$ כש-$A=0$")
         + st.card("c-a", "plain", "<b>AND</b>: $A\\cdot B$ או $AB$, הוא $1$ כששניהם $1$")
         + st.card("c-o", "plain", "<b>OR</b>: $A+B$, הוא $1$ כשלפחות אחד $1$")
         + st.card("c-1", "trap", "⚠️ $1+1=1$ ב-OR"))

ex1 = Scene("ex1", "הצבה וסדר פעולות", [
    P("ניקח את הביטוי $\\bar A B+C$.", do=show("e-x"), say="ניקח את הביטוי אֵיי בָּר בִּי, ועוד סִי."),
    P("קודם כל, סדר הפעולות: קודם NOT, אחר כך AND, ובסוף OR.", do=show("e-r"),
      say="קודם כל, סדר הפעולות: קודם נוֹט, אחר כך אֶנְד, ובסוף אוֹר."),
    P("כלומר הביטוי הוא $\\bar A$ כפול $B$, ורק אחר כך ועוד $C$.", do=show("e-p"),
      say="כלומר הביטוי הוא אֵיי בָּר כפול בִּי, ורק אחר כך ועוד סִי."),
    P("הצבה ראשונה: $A$ אפס, $B$ אחת, $C$ אפס.", do=show("e-1"), say="הצבה ראשונה: אֵיי אפס, בִּי אחת, סִי אפס."),
    P("$\\bar A$ הוא אחת, כפול $B$ שהוא אחת, נותן אחת. ועוד אפס: התוצאה אחת.", do=show("e-1s"),
      say="אֵיי בָּר הוא אחת, כפול בִּי שהוא אחת, נותן אחת. ועוד אפס: התוצאה אחת."),
    P("הצבה שנייה: $A$ אחת, $B$ אחת, $C$ אפס.", do=show("e-2"), say="הצבה שנייה: אֵיי אחת, בִּי אחת, סִי אפס."),
    P("עכשיו $\\bar A$ הוא אפס, ולכן המכפלה אפס. ועוד אפס: התוצאה אפס.", do=show("e-2s"),
      say="עכשיו אֵיי בָּר הוא אפס, ולכן המכפלה אפס. ועוד אפס: התוצאה אפס.", hold=0.4),
    P("ומה קורה אם מתעלמים מסדר הפעולות, ומחברים קודם?", do=show("e-t")),
    P("הצבה שלישית: $A$ אחת, $B$ אפס, $C$ אחת.", say="הצבה שלישית: אֵיי אחת, בִּי אפס, סִי אחת."),
    P("לפי הסדר הנכון: $\\bar A B$ הוא אפס, ועוד $C$ שהוא אחת. התוצאה אחת.", do=show("e-3a"),
      say="לפי הסדר הנכון: אֵיי בָּר בִּי הוא אפס, ועוד סִי שהוא אחת. התוצאה אחת."),
    P("אבל אם קוראים $\\bar A$ כפול הסוגריים $B$ ועוד $C$, יוצא אפס כפול אחת, כלומר אפס.", do=show("e-3b"),
      say="אבל אם קוראים אֵיי בָּר כפול, בסוגריים, בִּי ועוד סִי, יוצא אפס כפול אחת, כלומר אפס."),
    P("שני ביטויים שונים. בלי סוגריים, AND תמיד קודם ל-OR.", do=show("e-k"), hold=0.4,
      say="שני ביטויים שונים. בלי סוגריים, אֶנְד תמיד קודם לאוֹר."),
], stage='<div class="bl-stack">'
         '<div id="e-x" class="bl-big h">$\\bar A B+C$</div>'
         '<div id="e-p" class="bl-mid h">$=(\\bar A\\cdot B)+C$</div>'
         '<div class="swap" style="--swap-h:330px">'
         '<div id="e-sw1">'
         '<div id="e-1" class="bl-mid h">$(A,B,C)=(0,1,0)$</div>'
         '<div id="e-1s" class="bl-mid h">$1\\cdot 1+0=1$</div>'
         '<div id="e-2" class="bl-mid h">$(A,B,C)=(1,1,0)$</div>'
         '<div id="e-2s" class="bl-mid h">$0\\cdot 1+0=0$</div></div>'
         '<div id="e-t" class="h">'
         '<div class="bl-mid">$(A,B,C)=(1,0,1)$</div>'
         '<div id="e-3a" class="bl-mid h">$\\bar A B+C=0\\cdot 0+1=1$</div>'
         '<div id="e-3b" class="bl-mid h">$\\bar A\\,(B+C)=0\\cdot(0+1)=0$</div></div>'
         '</div></div>',
   panel=st.card("e-r", "rule", "🔑 סדר פעולות: NOT, אחר כך AND, ובסוף OR")
         + st.card("e-k", "trap", "⚠️ $\\bar A B+C\\ne\\bar A\\,(B+C)$: הסוגריים משנים את הביטוי"))
# the third assignment replaces the first two on the stage
ex1.phrases[7].do += hide("e-sw1")

ex2 = Scene("ex2", "טבלת אמת", [
    P("טבלת אמת מונה את כל ההצבות האפשריות של המשתנים."),
    P("כל משתנה יכול להיות אפס או אחת, ולכן כל משתנה מכפיל את מספר השורות בשתיים.", do=show("t-r")),
    P("שני משתנים: ארבע שורות. שלושה משתנים: שמונה שורות. ובאופן כללי, שתיים בחזקת מספר המשתנים.",
      do=show("t-n")),
    P("השורות כתובות בסדר של ספירה בבינארי: אפס אפס אפס, אפס אפס אחת, וכך הלאה.", do=show("t-o")),
    P("נבנה טבלה לביטוי $AB+\\bar B C$. מחשבים כל מחובר בעמודה משלו.", do=show("t-x"),
      say="נבנה טבלה לביטוי אֵיי בִּי, ועוד בִּי בָּר סִי. מחשבים כל מחובר בעמודה משלו."),
    P("$AB$ הוא אחת רק כש-$A$ ו-$B$ שניהם אחת: שתי השורות האחרונות.",
      do=show("tf-hd-a", *[f"tf-v-a-{i}" for i in range(8)]),
      say="אֵיי בִּי הוא אחת רק כשאֵיי ובִּי שניהם אחת: שתי השורות האחרונות."),
    P("$\\bar B C$ הוא אחת כש-$B$ אפס ו-$C$ אחת: בדיוק שתי שורות.",
      do=show("tf-hd-b", *[f"tf-v-b-{i}" for i in range(8)]),
      say="בִּי בָּר סִי הוא אחת כשבִּי אפס וסִי אחת: בדיוק שתי שורות."),
    P("ועכשיו OR של שתי העמודות: אחת בכל שורה שיש בה לפחות אחת אחד.",
      do=show("tf-hd-f", *[f"tf-v-f-{i}" for i in range(8)]), say="ועכשיו אוֹר של שתי העמודות: אחת בכל שורה שיש בה לפחות אחת אחד."),
    P("הביטוי שווה אחת בארבע שורות מתוך שמונה.", do=show(*[f"tf-m-f-{i}" for i in (1, 5, 6, 7)]), hold=0.3),
    P("וכך גם משווים שני ביטויים: בונים לשניהם עמודות, ובודקים שורה אחר שורה.", do=show("t-c"), hold=0.4),
], stage=f'<div class="bl-stack">{TT}</div>',
   panel=st.card("t-r", "rule", "🔑 כל משתנה מכפיל ב-$2$ את מספר השורות")
         + st.card("t-n", "plain", "$2$ משתנים: $2^2=4$ שורות. $3$ משתנים: $2^3=8$")
         + st.card("t-o", "plain", "סדר השורות: ספירה בבינארי, $A$ הספרה השמאלית")
         + st.card("t-x", "ex", "$AB+\\bar B C$")
         + st.card("t-c", "rule", "🔑 שני ביטויים שווים רק אם העמודות שלהם זהות בכל השורות"))

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>באיזו מההצבות הבאות הביטוי '
        '$\\bar A+B\\bar C$ שווה $0$?</div>')
exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("שאלה בסגנון מבחן: באיזו הצבה הביטוי $\\bar A$ ועוד $B\\bar C$ שווה אפס?", do=show("q-opts"),
      say="שאלה בסגנון מבחן: באיזו הצבה הביטוי אֵיי בָּר, ועוד בִּי סִי בָּר, שווה אפס?"),
    P("קודם הסדר: זה $\\bar A$, ועוד המכפלה $B\\bar C$.", do=show("x-1"),
      say="קודם הסדר: זה אֵיי בָּר, ועוד המכפלה בִּי סִי בָּר."),
    P("OR שווה אפס רק כששני המחוברים אפס. אז צריך $\\bar A$ אפס, כלומר $A$ אחת.", do=show("x-2"),
      say="אוֹר שווה אפס רק כששני המחוברים אפס. אז צריך אֵיי בָּר אפס, כלומר אֵיי אחת."),
    P("זה פוסל מיד את שתי ההצבות שבהן $A$ אפס.", do=show("q-x-a", "q-x-d"),
      say="זה פוסל מיד את שתי ההצבות שבהן אֵיי אפס."),
    P("וגם המכפלה צריכה להיות אפס. כש-$B$ אחת ו-$C$ אפס, $\\bar C$ אחת והמכפלה אחת. נפסל.", do=show("x-3", "q-x-b"),
      say="וגם המכפלה צריכה להיות אפס. כשבִּי אחת וסִי אפס, סִי בָּר אחת והמכפלה אחת. נפסל."),
    P("נשארה ההצבה אחת, אפס, אפס: $\\bar A$ אפס, והמכפלה אפס כפול אחת, אפס.", do=show("x-4", "q-ok-c"),
      say="נשארה ההצבה אחת, אפס, אפס: אֵיי בָּר אפס, והמכפלה אפס כפול אחת, אפס.", hold=0.4),
    P("והמלכודת: מי שמחבר קודם, וקורא את הביטוי כסוגריים כפול $\\bar C$, מקבל אפס גם בהצבה אפס, אחת, אחת.",
      do=show("x-5"), say="והמלכודת: מי שמחבר קודם, וקורא את הביטוי כסוגריים כפול סִי בָּר, מקבל אפס גם בהצבה אפס, אחת, אחת."),
    P("שתי תשובות לשאלה אחת זה סימן טוב שקראתם את הביטוי לא נכון.", hold=0.6),
], stage='<div class="bl-stack">'
         '<div id="x-1" class="bl-mid h">$\\bar A+(B\\cdot\\bar C)=0$</div>'
         '<div id="x-2" class="bl-mid h">$\\bar A=0\\;\\Rightarrow\\;A=1$</div>'
         '<div id="x-3" class="bl-mid h">$(1,1,0):\\;\\; B\\bar C=1\\cdot 1=1$</div>'
         '<div id="x-4" class="bl-mid h">$(1,0,0):\\;\\; 0+0\\cdot 1=0$</div>'
         '<div id="x-5" class="bl-mid h">$(0,1,1):\\;\\; (\\bar A+B)\\,\\bar C=(1+1)\\cdot 0=0$</div>'
         '</div>',
   panel=STEM + st.options("q", OPTS))

recap = Scene("recap", "סיכום", [
    P("לסיכום: NOT הופך, AND אחת רק כשהכול אחת, ו-OR אחת כשלפחות אחד אחת.", do=show("r-1"),
      say="לסיכום: נוֹט הופך, אֶנְד אחת רק כשהכול אחת, ואוֹר אחת כשלפחות אחד אחת."),
    P("סדר הפעולות: קודם NOT, אחר כך AND, ובסוף OR.", do=show("r-2"),
      say="סדר הפעולות: קודם נוֹט, אחר כך אֶנְד, ובסוף אוֹר."),
    P("בטבלת אמת יש שתיים בחזקת מספר המשתנים שורות.", do=show("r-3")),
    P("ושני ביטויים שווים רק אם הם מסכימים בכל השורות. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage=f'<div class="bl-stack">{bl.tt("rt", "AB", [("a", "$AB$", bl.col("AB", "AB"), False), ("o", "$A+B$", bl.col("A+B", "AB"), False)], wo=[130, 150])}</div>',
   panel=st.card("r-1", "rule", "🔑 $\\bar A$ הופך; $AB$ דורש הכול $1$; $A+B$ דורש אחד $1$")
         + st.card("r-2", "rule", "🔑 NOT, אחר כך AND, ובסוף OR")
         + st.card("r-3", "plain", "$n$ משתנים: $2^n$ שורות")
         + st.card("r-4", "trap", "⚠️ שוויון בשורה אחת אינו שוויון של ביטויים"))

VIDEO = Video("B01", "boolean", "AND, OR, NOT וטבלת אמת", [title, idea, ex1, ex2, exam, recap], bank={})

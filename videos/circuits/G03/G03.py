# -*- coding: utf-8 -*-
"""G03 · מרבב שכניסותיו קבועים או D — video script (build: tools/video/vid.py G03).

Source: courses/circuits/C03.js (goal: expand the equation of a mux whose data inputs are 0, 1, D or not-D; pick the
right equation among several).
Exam part: bank 22A-A-Q14 (figure images/exams/22A-A-Q14.png; 8:1 mux ABC, inputs D,1,D,1,1,0,(D or not D),0; key
F = A C' + C' D + A' C). Its content twin 25A-A-Q14 stays unused. The wrong options are refuted by one assignment each
(computed from the mux, not copied from the explanation).
Avoided on purpose (C03 quiz): the 8:1 mux D,0,1,D',0,0,1,1 at ABCD=0111, the "an input 1 gives how many minterms"
count question, the 4:1 mux 0,C,C',1, and the quiz bank items 22B-B-Q14, 24A-A-Q14, 23A-B-Q14 (nor their twins 24B-A-Q14 =
23B-B-Q14). The lesson's own example (C,1,0,C') is not worked either. Worked instead: an 8:1 mux D',1,0,D,1,0,D,0 and a
4:1 mux C',C,1,0.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_boolean as bl
import w_circuits as cx

lit = lambda pfx, new, old=None: cx.lit(pfx, new, old, kind="sel")


def mux_out(ins, sel, **v):
    """ins: list of functions (dict env -> 0/1); sel: bits of the select lines"""
    return ins[int("".join(map(str, sel)), 2)](v)


# ---------------------------------------------------------------- numbers (verified)
ZERO, ONE = (lambda e: 0), (lambda e: 1)
Dv, Dn = (lambda e: e["D"]), (lambda e: 1 - e["D"])
I8 = [Dn, ONE, ZERO, Dv, ONE, ZERO, Dv, ZERO]
I8L = ["$\\bar D$", "1", "0", "$D$", "1", "0", "$D$", "0"]
assert mux_out(I8, (1, 1, 0), D=0) == 0 and mux_out(I8, (1, 1, 0), D=1) == 1          # ABC=110 -> I6 = D
assert mux_out(I8, (0, 0, 1), D=0) == 1 and mux_out(I8, (0, 0, 1), D=1) == 1          # ABC=001 -> I1 = 1
assert mux_out(I8, (0, 1, 1), D=0) == 0 and mux_out(I8, (0, 1, 1), D=1) == 1          # ABC=011 -> I3 = D

# worked example: 4:1 mux, AB select, I = C', C, 1, 0
I4 = [lambda e: 1 - e["C"], lambda e: e["C"], ONE, ZERO]
F4 = lambda a, b, c: mux_out(I4, (a, b), C=c)
FE = r"\bar A\bar B\bar C+\bar ABC+A\bar B"
import itertools
assert all(F4(a, b, c) == bl.val(FE, A=a, B=b, C=c) for a, b, c in itertools.product((0, 1), repeat=3))
assert bl.val(r"A\bar B", A=1, B=0, C=0) == 1 and bl.val(r"A\bar B", A=1, B=0, C=1) == 1
assert bl.equal(r"A\bar B", r"A\bar B\bar C+A\bar BC")
assert F4(0, 1, 0) == 0 and bl.val(FE, A=0, B=1, C=0) == 0
TT4 = [F4(a, b, c) for a, b, c in itertools.product((0, 1), repeat=3)]
assert [i for i, v in enumerate(TT4) if v] == [0, 3, 4, 5] and bl.minterms(FE, list("ABC")) == [0, 3, 4, 5]

# the exam part: 22A-A-Q14
Q = BANK["22A-A-Q14"]
QE = {o["id"]: o["value"] for o in Q["options"]}
IX = [Dv, ONE, Dv, ONE, ONE, ZERO, ONE, ZERO]                 # I6 = OR(D, not D) = 1
assert all(max(d, 1 - d) == 1 for d in (0, 1))
FX = lambda a, b, c, d: mux_out(IX, (a, b, c), D=d)
ok = [k for k, e in QE.items() if all(FX(*v) == bl.val(e.split("=")[1], A=v[0], B=v[1], C=v[2], D=v[3])
                                      for v in itertools.product((0, 1), repeat=4))]
assert ok == [Q["correctId"]] == ["a"]
assert bl.equal(r"A\bar C+\bar CD+\bar AC", r"\bar C(A+D)+\bar AC")
# one refuting assignment per wrong option (ABCD)
REF = {"b": (1, 0, 1, 0), "c": (1, 1, 1, 0), "d": (0, 1, 0, 0)}
for k, v in REF.items():
    e = QE[k].split("=")[1]
    assert FX(*v) == 0 and bl.val(e, A=v[0], B=v[1], C=v[2], D=v[3]) == 1, k
OPTS = [(o["id"], f'${o["value"]}$') for o in Q["options"]]

# ---------------------------------------------------------------- figures
M8 = cx.mux("m8", "ABC", I8L)
M4 = cx.mux("m4", "AB", ["$\\bar C$", "$C$", "1", "0"])
TT = bl.tt("tt", list("ABC"), [("f", "$F$", TT4, False)], idx=True, wi=60, wo=[110])

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נראה סוג שאלה שחוזר במבחנים: מרבב שחלק מהכניסות שלו הן $D$."),
    P("נלמד לפתח את המשוואה שלו, ולבחור את המשוואה הנכונה בין כמה."),
    P("ובסוף נפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">G03 · רכיבי צירוף</div><h1>מרבב שכניסותיו קבועים או D</h1>'
         '<p>לפתח את המשוואה של מרבב עם כניסות $0$, $1$, $D$ ו-$\\bar D$.</p>', layout="title")

idea = Scene("idea", "פונקציה של ארבעה משתנים", [
    P("במבחן מופיע מרבב עם שמונה כניסות, ושלושה קווי בחירה: $A$, $B$ ו-$C$.",
      say="במבחן מופיע מרבב עם שמונה כניסות, ושלושה קווי בחירה: אֵיי, בִּי וסִי."),
    P("אבל על הכניסות לא מחברים רק אפס ואחת. מחברים גם את $D$, או את $\\bar D$.", say="אבל על הכניסות לא מחברים רק אפס ואחת. מחברים גם את דִּי, או את דִּי בָּר.", do=show("k-1")),
    P("כך מרבב עם שלושה קווי בחירה מממש פונקציה של ארבעה משתנים.", do=show("k-2")),
    P("איך מחשבים את היציאה? קודם קווי הבחירה קובעים איזו כניסה נבחרת, ורק אחר כך מציבים את $D$.",
      say="איך מחשבים את היציאה? קודם קווי הבחירה קובעים איזו כניסה נבחרת, ורק אחר כך מציבים את דִּי."),
    P("נניח $ABC$ שווה אחת אחת אפס. זה המספר שש, ולכן נבחרת $I_6$, שהיא $D$.", say="נניח אֵיי בִּי סִי שווה אחת אחת אפס. זה המספר שש, ולכן נבחרת אַיי שש, שהיא דִּי.", do=lit("m8", 6)),
    P("אם $D$ שווה אפס, היציאה אפס. אם $D$ שווה אחת, היציאה אחת.", say="אם דִּי שווה אפס, היציאה אפס. אם דִּי שווה אחת, היציאה אחת.", do=show("k-3")),
    P("ועכשיו אפס אפס אחת: נבחרת $I_1$, והיא קבועה אחת. כאן $D$ לא משנה בכלל.", say="ועכשיו אפס אפס אחת: נבחרת אַיי אחת, והיא קבועה אחת. כאן דִּי לא משנה בכלל.", do=lit("m8", 1, 6) + show("k-4"), hold=0.4),
], stage=M8,
   panel=st.card("k-1", "plain", "כניסות: $0$, $1$, $D$ או $\\bar D$")
         + st.card("k-2", "rule", "🔑 3 קווי בחירה + $D$ = פונקציה של 4 משתנים")
         + st.card("k-3", "ex", "$ABC=110$ ← $I_6=D$")
         + st.card("k-4", "ex", "$ABC=001$ ← $I_1=1$, בלי קשר ל-$D$"))

expand = Scene("expand", "פיתוח המשוואה", [
    P("עכשיו נפתח משוואה. נבדוק מרבב קטן יותר: ארבע כניסות, וקווי הבחירה $A$ ו-$B$.", say="עכשיו נפתח משוואה. נבדוק מרבב קטן יותר: ארבע כניסות, וקווי הבחירה אֵיי ובִּי."),
    P("הכניסות הן $\\bar C$, $C$, אחת ואפס.", say="הכניסות הן סִי בָּר, סִי, אחת ואפס."),
    P("לכל שורה, מינטרם של $A$ ו-$B$ כפול הכניסה.", say="לכל שורה, מינטרם של אֵיי ובִּי כפול הכניסה.", do=show("e-0")),
    P("הכניסה הראשונה: $\\bar A\\bar B$ כפול $\\bar C$.", say="הכניסה הראשונה: אֵיי בָּר בִּי בָּר כפול סִי בָּר.", do=show("e-1") + lit("m4", 0)),
    P("השנייה: $\\bar A B$ כפול $C$.", say="השנייה: אֵיי בָּר בִּי כפול סִי.", do=show("e-2") + lit("m4", 1, 0)),
    P("השלישית היא אחת, ולכן נשאר רק $A\\bar B$.", say="השלישית היא אחת, ולכן נשאר רק אֵיי בִּי בָּר.", do=show("e-3") + lit("m4", 2, 1)),
    P("והרביעית היא אפס, ולכן נעלמת.", do=show("e-4") + lit("m4", 3, 2)),
    P("מחברים, ומקבלים את המשוואה של היציאה.", do=show("e-5")),
    P("בדיקה: $A$ אפס, $B$ אחת, $C$ אפס. נבחרת $I_1$, שהיא $C$, כלומר אפס.", say="בדיקה: אֵיי אפס, בִּי אחת, סִי אפס. נבחרת אַיי אחת, שהיא סִי, כלומר אפס.", do=show("e-6")),
    P("והמשוואה? $\\bar A\\bar B\\bar C$ אפס, $\\bar A B C$ אפס, $A\\bar B$ אפס. מסכים.",
      say="והמשוואה? אֵיי בָּר בִּי בָּר סִי בָּר אפס, אֵיי בָּר בִּי סִי אפס, אֵיי בִּי בָּר אפס. מסכים.", do=show("e-7"), hold=0.4),
], stage=M4,
   panel=bl.steps("e", [
       "$F=m_{00}I_0+m_{01}I_1+m_{10}I_2+m_{11}I_3$",
       "$\\bar A\\bar B\\cdot\\bar C$",
       "$+\\;\\bar AB\\cdot C$",
       "$+\\;A\\bar B\\cdot 1$",
       "$+\\;AB\\cdot 0$",
       "$F=\\bar A\\bar B\\bar C+\\bar ABC+A\\bar B$",
       "$ABC=010:\\;I_1=C=0$",
       "$0+0+0=0\\;\\checkmark$"], cls="sm"))

trap = Scene("trap", "הכניסה 1 היא לא חינם", [
    P("שימו לב לכניסה האחת, שהפכה ל-$A\\bar B$.", say="שימו לב לכניסה האחת, שהפכה לאֵיי בִּי בָּר."),
    P("במשוואה אין שם $C$. זה אומר שהיא פעילה בשני הערכים של $C$.", say="במשוואה אין שם סִי. זה אומר שהיא פעילה בשני הערכים של סִי.", do=show("t-1")),
    P("בטבלת האמת, אלה שתי שורות: אחת אפס אפס, ואחת אפס אחת.", do=show("tt-r-4", "tt-r-5", "t-2")),
    P("לעומת זאת $C$ או $\\bar C$ הן שורה אחת בלבד: בשורה שבה הכניסה שווה אחת.", say="לעומת זאת סִי או סִי בָּר הן שורה אחת בלבד: בשורה שבה הכניסה שווה אחת.", do=hide("tt-r-4", "tt-r-5") + show("tt-r-0", "t-3")),
    P("והכניסה אפס אינה תורמת כלום. לכן אצלנו $AB$ לא מופיע.", say="והכניסה אפס אינה תורמת כלום. לכן אצלנו אֵיי בִּי לא מופיע.", hold=0.4),
], stage='<div class="circ-stack">' + bl.steps("tr", ["$F=\\bar A\\bar B\\bar C+\\bar ABC+A\\bar B$"], cls="sm").replace('bl-step h', 'bl-step') + TT + "</div>",
   panel=st.card("t-1", "trap", "⚠️ כניסה $1$ ← בלי $C$ במחובר")
         + st.card("t-2", "plain", "$A\\bar B=A\\bar B\\bar C+A\\bar BC$")
         + st.card("t-3", "plain", "$\\bar C$ או $C$ ← שורה אחת"))

STEM = f'<div class="qstem"><span class="qid">{Q["id"]}</span>איזו מהמשוואות מתארת נכון את המעגל הבא?</div>'
exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: איזו משוואה מתארת נכון את המעגל? כך הוא נראה.", do=show("q-opts")),
    P("קווי הבחירה הם $A$, $B$ ו-$C$. הכניסות מסומנות בשורות, מאפס אפס אפס ועד אחת אחת אחת.", say="קווי הבחירה הם אֵיי, בִּי וסִי. הכניסות מסומנות בשורות, מאפס אפס אפס ועד אחת אחת אחת."),
    P("נקרא אותן: $D$, אחת, $D$, אחת, אחת, אפס, ואז השער.", say="נקרא אותן: דִּי, אחת, דִּי, אחת, אחת, אפס, ואז השער.", do=show("x-0")),
    P("בשער יש $D$ ו-$\\bar D$ יחד, ב-OR. אחד מהם תמיד אחת, ולכן הכניסה הזאת קבועה אחת.", say="בשער יש דִּי ודִּי בָּר יחד, באוֹר. אחד מהם תמיד אחת, ולכן הכניסה הזאת קבועה אחת.", do=show("x-1")),
    P("והכניסה האחרונה היא אפס.", do=show("x-2")),
    P("מי שחשב שהשער נותן $D$ או $\\bar D$ ייפול על זה.", say="מי שחשב שהשער נותן דִּי או דִּי בָּר ייפול על זה."),
    P("מאחדים לפי $C$. כש-$C$ אפס, מחוברים $D$, $D$, אחת ואחת, בשורות אפס, שתיים, ארבע ושש.", say="מאחדים לפי סִי. כשסִי אפס, מחוברים דִּי, דִּי, אחת ואחת, בשורות אפס, שתיים, ארבע ושש.", do=show("x-3")),
    P("זה $\\bar C$ כפול $D$ כש-$A$ אפס, ו-$\\bar C$ כפול אחת כש-$A$ אחת. כלומר $\\bar C$ כפול $A$ ועוד $D$.",
      say="זה סִי בָּר כפול דִּי כשאֵיי אפס, וסִי בָּר כפול אחת כשאֵיי אחת. כלומר סִי בָּר כפול, בסוגריים, אֵיי ועוד דִּי.", do=show("x-4")),
    P("וכש-$C$ אחת, רק השורות אפס אפס אחת ואפס אחת אחת הן אחת: $\\bar A C$.", say="וכשסִי אחת, רק השורות אפס אפס אחת ואפס אחת אחת הן אחת: אֵיי בָּר סִי.", do=show("x-5", "q-ok-a")),
    P("זו התשובה: $A\\bar C$ ועוד $\\bar C D$ ועוד $\\bar A C$.", say="זו התשובה: אֵיי סִי בָּר, ועוד סִי בָּר דִּי, ועוד אֵיי בָּר סִי."),
    P("ובמבחן אפשר גם לפסול בהצבה. תשובה אחת מכילה את $\\bar B C$. נציב $A$ אחת, $B$ אפס, $C$ אחת.", say="ובמבחן אפשר גם לפסול בהצבה. תשובה אחת מכילה את בִּי בָּר סִי. נציב אֵיי אחת, בִּי אפס, סִי אחת.", do=show("q-x-b", "x-6")),
    P("הכניסה שנבחרת היא אפס, אבל $\\bar B C$ הוא אחת. נפסלה.", say="הכניסה שנבחרת היא אפס, אבל בִּי בָּר סִי הוא אחת. נפסלה."),
    P("תשובה אחרת מכילה את $AB$, ובאחת אחת אחת הכניסה היא אפס. נפסלה.", say="תשובה אחרת מכילה את אֵיי בִּי, ובאחת אחת אחת הכניסה היא אפס. נפסלה.", do=show("q-x-c")),
    P("והאחרונה מכילה את $\\bar A B$, אבל באפס אחת אפס, עם $D$ אפס, היציאה אפס. נפסלה.", say="והאחרונה מכילה את אֵיי בָּר בִּי, אבל באפס אחת אפס, עם דִּי אפס, היציאה אפס. נפסלה.", do=show("q-x-d"), hold=0.4),
], stage='<div class="circ-row">' + st.raster("fig", "images/exams/22A-A-Q14.png", 520, (1840, 1270))
         + bl.steps("x", [
             "$I_0,I_2=D\\quad I_1,I_3=1$",
             "$I_6=D+\\bar D=1\\quad I_4=1$",
             "$I_5=I_7=0$",
             "$C=0:\\;\\bar C(\\bar AD+A)$",
             "$=\\bar C(A+D)$",
             "$C=1:\\;\\bar A C$",
             "$ABCD=1010:\\;I_5=0$"], cls="sm") + "</div>",
   panel=STEM + st.options("q", OPTS, notes={"b": "$I_5=0$", "c": "$I_7=0$", "d": "$I_2=D=0$"}))

recap = Scene("recap", "סיכום", [
    P("לסיכום: במרבב עם כניסות $D$, קודם קובעים איזו כניסה נבחרת, ואז מציבים.", say="לסיכום: במרבב עם כניסות דִּי, קודם קובעים איזו כניסה נבחרת, ואז מציבים.", do=show("r-1")),
    P("כל כניסה תורמת מינטרם של קווי הבחירה, כפול הכניסה.", do=show("r-2")),
    P("כניסה אחת תורמת מינטרם בלי $D$. כניסה $D$ או $\\bar D$ תורמת אותו עם $D$. אפס לא תורמת.", say="כניסה אחת תורמת מינטרם בלי דִּי. כניסה דִּי או דִּי בָּר תורמת אותו עם דִּי. אפס לא תורמת.", do=show("r-3")),
    P("ובמבחן: מאחדים, או פוסלים תשובות בהצבה אחת. נתראה.", do=show("r-4"), hold=0.6),
], stage=M8.replace('class="circ-mux"', 'class="circ-mux" style="transform:scale(.9)"'),
   panel=st.card("r-1", "rule", "🔑 קודם הכניסה הנבחרת, אחר כך $D$")
         + st.card("r-2", "plain", "$F=\\sum m_i\\cdot I_i$")
         + st.card("r-3", "plain", "$1$: בלי $D$. $D$ או $\\bar D$: עם $D$. $0$: כלום")
         + st.card("r-4", "rule", "🔑 לפסול בהצבה אחת"))

VIDEO = Video("G03", "circuits", "מרבב שכניסותיו קבועים או D", [title, idea, expand, trap, exam, recap], bank={"22A-A-Q14": "a"})
cx.check_says(VIDEO)

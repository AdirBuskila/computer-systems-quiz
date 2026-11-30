# -*- coding: utf-8 -*-
"""D06 · מ-Single Cycle לצנרת (Pipeline) — video script (build: tools/video/vid.py D06).

Source: courses/datapath/C06.js (goal: pipeline run time, why it is faster, the stall after lw). The bank has no pipeline
question, so the exam part is an original question in exam style (bank={}).
Exam part: 8 instructions, stage times IF 200, ID 150, EX 250, MEM 200, WB 100 ps, forwarding, exactly one lw-use pair:
cycle 250, (5 + 7 + 1) cycles = 13, time 3250 ps.
Avoided on purpose: the C06 quiz items are never answered: 10 instructions -> 14 cycles, the stage times 200/100/200/200/100,
1000 instructions, the time of one instruction (1000), the lw/add pair on $t0 and its addi fix. Worked examples use other
numbers (stage times 250/150/200/300/100; 4 and 100 instructions) and another lw/add/or sequence on $s registers.
Everything is computed here; the stall is found by w_datapath.schedule from the code (a load followed at once by its user).
"""
from vid import Scene, Video, show, hide
import stage as st
import w_datapath as dp
from w_datapath import Q, ltr
import w_mips_enc as mx

# ---------------------------------------------------------------- numbers (verified)
T = {"IF": 250, "ID": 150, "EX": 200, "MEM": 300, "WB": 100}
SINGLE, CYCLE = sum(T.values()), max(T.values())
assert (SINGLE, CYCLE) == (1000, 300)
assert 4 + 4 == 8 and 5 + (4 - 1) == 8
N = 100
T_SINGLE, T_PIPE = N * SINGLE, (5 + (N - 1)) * CYCLE
assert (T_SINGLE, T_PIPE) == (100000, 31200) and round(T_SINGLE / T_PIPE, 2) == 3.21 and T_SINGLE / T_PIPE < 5
assert 5 * CYCLE == 1500 > SINGLE


def stalls_of(code):
    """{i: 1} when instruction i uses the register that a load right before it writes (forwarding exists)"""
    out = {}
    for i in range(1, len(code)):
        a, b = code[i - 1], code[i]
        if a.startswith("lw "):
            dst = a.split()[1].rstrip(",")
            srcs = [t.strip(",") for t in b.split()[2:]]
            if dst in [t.split("(")[-1].rstrip(")") if "(" in t else t for t in srcs]:
                out[i] = 1
    return out


CODE = ["lw $s2, 0($a0)", "add $s3, $s2, $s1", "or $s5, $s6, $s7"]
FIXED = [CODE[0], CODE[2], CODE[1]]
assert stalls_of(CODE) == {1: 1} and stalls_of(FIXED) == {}
SCH0, TOT0 = dp.schedule(3, stalls_of(CODE))
SCH1, TOT1 = dp.schedule(3, stalls_of(FIXED))
assert TOT0 == 5 + 2 + 1 == 8 and TOT1 == 5 + 2 == 7

# exam
XT = {"IF": 200, "ID": 150, "EX": 250, "MEM": 200, "WB": 100}
XN = 8
XCYC = max(XT.values())
assert XCYC == 250 and sum(XT.values()) == 900
XSCH, XTOT = dp.schedule(XN, {5: 1})
assert XTOT == 5 + (XN - 1) + 1 == 13
ANS = XTOT * XCYC
assert ANS == 3250
OPT = {"a": ANS, "b": (5 + XN - 1) * XCYC, "c": XN * sum(XT.values()), "d": (XTOT + 1) * XCYC}
assert OPT == {"a": 3250, "b": 3000, "c": 7200, "d": 3500} and len(set(OPT.values())) == 4


def col(pfx, sch, c, upto=False):
    return [f"{pfx}-c-{i}-{n}" for i, cells in enumerate(sch) for n, (s, cc, b) in enumerate(cells) if (cc <= c if upto else cc == c)]


def lab(c):
    return c.replace("$", "&#36;")


def times_tbl(pfx, tm, total_rows=True):
    rows = [[k, f"{v}"] for k, v in tm.items()]
    return mx.table(pfx, ["שלב", "זמן (ps)"], rows)


PD1, SCH_P, TOT_P = dp.pipe("p", ["instr 1", "instr 2", "instr 3", "instr 4"])
assert TOT_P == 8
PD2, _, _ = dp.pipe("s", [lab(c) for c in CODE], stalls_of(CODE))
PD3, _, _ = dp.pipe("f", [lab(c) for c in FIXED], stalls_of(FIXED))

title = Scene("title", "", [
    Q("בסרטון הזה נעבור מהמעבד Single Cycle למעבד צנרת, ונחשב כמה זמן לוקחת ריצה של תוכנית."),
    Q("נראה למה צנרת מהירה יותר, ומה קורה כשפקודה צריכה נתון שנטען זה עתה."),
    Q("ובסוף נפתור שאלה בסגנון מבחן. שימו לב: במאגר המבחנים אין עדיין שאלות על צנרת, וזו שאלת תרגול.", hold=0.4),
], stage='<div class="kicker">D06 · נתיב נתונים ובקרה</div><h1>מ-Single Cycle לצנרת</h1>'
         '<p>לחשב זמן ריצה בצנרת, ולזהות עיכוב אחרי lw.</p>', layout="title")

idea = Scene("idea", "מחזור השעון", [
    Q("במעבד Single Cycle, מחזור השעון חייב להיות ארוך כמו הפקודה האיטית ביותר, כלומר כל השלבים ביחד."),
    Q("נניח שזמני השלבים הם: IF מאתיים וחמישים פיקו-שניות, ID מאה וחמישים, EX מאתיים, MEM שלוש מאות, ו-WB מאה.",
      do=show("t-row-0", "t-row-1", "t-row-2", "t-row-3", "t-row-4")),
    Q("הסכום הוא אלף. זה מחזור השעון של Single Cycle.", do=show("c-1")),
    Q("בצנרת מחלקים את הנתיב לחמישה שלבים, עם אוגרי צנרת ביניהם, ובכל מחזור נכנסת פקודה חדשה.", do=show("c-2")),
    Q("עכשיו המחזור צריך להספיק רק לשלב האיטי ביותר, כלומר שלוש מאות.", do=show("t-row-3", "c-3")),
    Q("כאן מתעלמים מהתקורה של אוגרי הצנרת.", do=show("c-4"), hold=0.4),
], stage=times_tbl("t", T).replace('class="me-tbl "', 'class="me-tbl"'),
   panel=st.card("c-1", "ex", f"Single Cycle: {T['IF']} + {T['ID']} + {T['EX']} + {T['MEM']} + {T['WB']} = {SINGLE}")
         + st.card("c-2", "plain", "צנרת: IF · ID · EX · MEM · WB")
         + st.card("c-3", "rule", f"🔑 מחזור צנרת = השלב האיטי = {CYCLE}")
         + st.card("c-4", "plain", "בלי תקורת אוגרי הצנרת"))

diag = Scene("diag", "חפיפה של פקודות", [
    Q("כך נראה הביצוע של ארבע פקודות. כל שורה היא פקודה, וכל עמודה היא מחזור שעון."),
    Q("הפקודה הראשונה נכנסת, וחמישה מחזורים אחר כך היא מסתיימת.", do=show(*col("p", SCH_P, 1), *col("p", SCH_P, 2), *col("p", SCH_P, 3), *col("p", SCH_P, 4), *col("p", SCH_P, 5))),
    Q("בכל מחזור נכנסת פקודה חדשה, ולכן כמה פקודות נמצאות בנתיב יחד, כל אחת בשלב אחר.", do=show(*col("p", SCH_P, 6, True))),
    Q("הפקודה האחרונה מסתיימת שלושה מחזורים אחרי הראשונה, וזה מחזור מספר שמונה.", do=show(*col("p", SCH_P, 8, True), "d-1")),
    Q("הכלל: חמישה מחזורים עד שהראשונה מסתיימת, ואחריה אחת בכל מחזור. לכן N פקודות לוקחות 5+(N-1).",
      say="הכלל: חמישה מחזורים עד שהראשונה מסתיימת, ואחריה אחת בכל מחזור. לכן אֶן פקודות לוקחות חמש ועוד אֶן מינוס אחת.", do=show("d-2"), hold=0.4),
], stage=PD1,
   panel=st.card("d-1", "ex", "4 פקודות: 5 + 3 = 8 מחזורים")
         + st.card("d-2", "rule", "🔑 $N$ פקודות: $5+(N-1)$ מחזורים"))

speed = Scene("speed", "זמן ריצה והאצה", [
    Q(f"נחשב זמן ריצה של מאה פקודות, עם אותם זמני שלבים. ב-Single Cycle: מאה פעמים אלף, מאה אלף פיקו-שניות.", do=show("s-1")),
    Q(f"בצנרת: חמש ועוד תשעים ותשע, מאה וארבעה מחזורים, כפול שלוש מאות. זה שלושים ואחד אלף ומאתיים.", do=show("s-2")),
    Q("היחס בין השניים הוא קצת יותר משלוש, כלומר פי שלוש בערך.", do=show("s-3")),
    Q("למה לא פי חמש? כי השלבים לא שווים. המחזור נקבע לפי השלב האיטי, ולא לפי הממוצע.", do=show("s-4")),
    Q("ושימו לב: פקודה אחת בצנרת לוקחת חמישה מחזורים של שלוש מאות, אלף וחמש מאות, יותר מאלף.", do=show("s-5")),
    Q("הצנרת משפרת את הקצב שבו פקודות מסתיימות, לא את הזמן של כל פקודה.", do=show("s-6"), hold=0.4),
], stage=times_tbl("u", T).replace(' h"', '"'),
   panel=st.card("s-1", "ex", f"Single: 100 · 1000 = {T_SINGLE:,}")
         + st.card("s-2", "ex", f"צנרת: (5 + 99) · 300 = {T_PIPE:,}")
         + st.card("s-3", "plain", f"{T_SINGLE:,} / {T_PIPE:,} ≈ 3.2")
         + st.card("s-4", "trap", "⚠️ 5 שלבים ≠ פי 5: המחזור לפי השלב האיטי")
         + st.card("s-5", "plain", "פקודה אחת בצנרת: 5 · 300 = 1500")
         + st.card("s-6", "rule", "🔑 צנרת משפרת קצב, לא זמן של פקודה"))

lw = Scene("lw", "עיכוב אחרי lw", [
    Q("עכשיו סכנת נתונים: פקודה שצריכה תוצאה של הפקודה שלפניה."),
    Q("אם הקודמת היא פקודת ALU, העברה, forwarding, מגיעה ישר מה-ALU לפקודה הבאה, בלי עיכוב.", do=show("w-1")),
    Q("אבל ב-lw הנתון מגיע רק בסוף שלב MEM. הנה קטע: lw אחת, ואחריה add שמשתמשת בנתון.",
      do=show(*col("s", SCH0, 1), *col("s", SCH0, 2), *col("s", SCH0, 3), *col("s", SCH0, 4))),
    Q("ה-add צריכה את הנתון בתחילת EX, מחזור אחד מוקדם מדי. היא מחכה מחזור אחד.", do=show(*col("s", SCH0, 5, True), "w-2")),
    Q("זה עיכוב, stall, של מחזור אחד, וגם עם העברה. כל הפקודות שאחריה מתעכבות איתה.", do=show(*col("s", SCH0, 8, True), "w-3"), hold=0.4),
], stage=PD2,
   panel=st.card("w-1", "plain", "אחרי פקודת ALU: העברה, בלי עיכוב")
         + st.card("w-2", "trap", "⚠️ אחרי lw: הנתון מוכן רק בסוף MEM")
         + st.card("w-3", "ex", f"עיכוב של מחזור אחד: {TOT0} מחזורים ל-3 פקודות"))

fix = Scene("fix", "מבטלים את העיכוב", [
    Q("אפשר לבטל את העיכוב בלי לשנות את התוצאה: מעבירים פקודה בלתי תלויה אל בין שתי הפקודות."),
    Q("הפקודה or לא נוגעת באוגרים של האחרות, ולכן אפשר להזיז אותה.", do=show("g-1")),
    Q("עכשיו בין lw לבין add יש פקודה אחת. היא ממלאת את המחזור שבו add חיכתה.",
      do=show(*col("f", SCH1, 8, True), "g-2")),
    Q("וכך שלוש הפקודות מסתיימות אחרי שבעה מחזורים, במקום שמונה.", do=show("g-3"), hold=0.4),
], stage=PD3,
   panel=st.card("g-1", "plain", "or בלתי תלויה ← אפשר להזיז")
         + st.card("g-2", "rule", "🔑 ממלאים את המחזור שאחרי lw")
         + st.card("g-3", "ex", f"{TOT1} מחזורים במקום {TOT0}"))

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>במעבד צנרת עם העברה (forwarding) מריצים 8 פקודות. '
        'בקטע יש בדיוק זוג אחד של lw ופקודה שמשתמשת בנתון מיד אחריה, ואין עוד תלויות. '
        'זמני השלבים בטבלה. כמה זמן לוקחת הריצה?</div>')
OPTS = [(k, f'<span class="dp-hex">{v:,}</span>') for k, v in OPT.items()]
exam = Scene("exam", "שאלה בסגנון מבחן: חישוב", [
    Q("שאלה בסגנון מבחן. שמונה פקודות בצנרת עם העברה, ובקטע יש זוג אחד של lw ושימוש מיידי בנתון. כמה זמן הריצה?",
      do=show("x-row-0", "x-row-1", "x-row-2", "x-row-3", "x-row-4", "y-1")),
    Q("קודם מחזור השעון: הוא נקבע לפי השלב האיטי ביותר, שהוא EX, מאתיים וחמישים.", do=show("y-2")),
    Q("אחר כך המחזורים: חמש ועוד שבע, שנים עשר, בלי עיכובים.", do=show("y-3")),
    Q("ועוד מחזור עיכוב אחד, כי יש lw ומיד שימוש. בסך הכול שלושה עשר מחזורים.", do=show("y-4")),
    Q("שלושה עשר כפול מאתיים וחמישים הם שלושת אלפים ומאתיים וחמישים פיקו-שניות.", do=show("y-5"), hold=0.4),
], stage=times_tbl("x", XT),
   panel=STEM.split("זמני השלבים")[0] + "</div>"
         + st.card("y-1", "plain", "8 פקודות, עיכוב אחד")
         + st.card("y-2", "rule", f"מחזור = {XCYC}")
         + st.card("y-3", "plain", "5 + (8 − 1) = 12")
         + st.card("y-4", "plain", "12 + 1 = 13 מחזורים")
         + st.card("y-5", "ex", f"13 · 250 = {ANS:,}"))

exam2 = Scene("exam2", "שאלה בסגנון מבחן: הטעויות", [
    Q("ועכשיו האפשרויות. הזמן הנכון הוא שלושת אלפים ומאתיים וחמישים.", do=show("q-opts", "q-ok-a")),
    Q("שלושת אלפים הוא מי ששכח את מחזור העיכוב, ועצר ב-12 מחזורים.", do=show("q-x-b")),
    Q("שבעת אלפים ומאתיים הוא הזמן של Single Cycle: שמונה פעמים תשע מאות.", do=show("q-x-c")),
    Q("ושלושת אלפים וחמש מאות סופר שני מחזורי עיכוב. העיכוב אחרי lw הוא מחזור אחד.", do=show("q-x-d"), hold=0.5),
], stage=times_tbl("v", XT).replace(' h"', '"'), panel=STEM.replace("זמני השלבים בטבלה. ", "זמני השלבים בטבלה. ") + st.options("q", OPTS))

recap = Scene("recap", "סיכום", [
    Q("לסיכום: מחזור הצנרת הוא זמן השלב האיטי, ו-N פקודות בלי עיכובים לוקחות 5+(N-1) מחזורים.",
      say="לסיכום: בצנרת מחזור השעון הוא זמן השלב האיטי, ואֶן פקודות בלי עיכובים לוקחות חמש ועוד אֶן מינוס אחת מחזורים.", do=show("r-1")),
    Q("הצנרת משפרת את הקצב, לא את הזמן של פקודה אחת, והשיפור קטן מפי חמש כשהשלבים לא שווים.", do=show("r-2")),
    Q("אחרי lw, שימוש מיידי בנתון עולה מחזור עיכוב אחד, וממלאים אותו בפקודה בלתי תלויה. נתראה בשלב הבא.", do=show("r-3"), hold=0.6),
], stage=dp.pipe("r", ["instr 1", "instr 2", "instr 3", "instr 4"])[0].replace(" h\"", "\""),
   panel=st.card("r-1", "rule", "🔑 מחזור = השלב האיטי · $5+(N-1)$ מחזורים")
         + st.card("r-2", "plain", "קצב משתפר, זמן פקודה לא")
         + st.card("r-3", "trap", "⚠️ lw ושימוש מיידי: מחזור עיכוב אחד"))

VIDEO = Video("D06", "datapath", "מ-Single Cycle לצנרת (Pipeline)", [title, idea, diag, speed, lw, fix, exam, exam2, recap], bank={})
dp.check_says(VIDEO)

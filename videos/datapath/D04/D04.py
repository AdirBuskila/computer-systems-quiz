# -*- coding: utf-8 -*-
"""D04 · אותות הבקרה: R, lw ו-sw — video script (build: tools/video/vid.py D04).

Source: courses/datapath/C04.js (goal: the control-signal combination of R-type, lw and sw, and which signals are X).
The table comes from w_datapath.CTRL, parsed from the level file's own table.
Exam part: an original question in exam style (bank={}): which combination is right for the R-type instruction `nor`,
asked on ALUOp / ALUSrc / MemtoReg / MemWrite (the bank items for add, slt, lw, sw ask other signals and are quiz items).
Avoided on purpose: the four bank items of C04 (add, slt, lw, sw combinations) and the C04-Q5 question (which signals
are X in sw) are never shown with their options; the rows are derived signal by signal from what each instruction does.
`sub` is not mentioned (it is a C05 quiz item); `and` is the R-type example of the derivation.
"""
from vid import Scene, Video, show, hide
import stage as st
import w_datapath as dp
from w_datapath import Q, ltr
import w_mips_enc as mx

C = dp.CTRL
assert C["R-type"] == {"RegDst": "1", "ALUSrc": "0", "MemtoReg": "0", "RegWrite": "1", "MemRead": "0", "MemWrite": "0",
                       "Branch": "0", "Jump": "0", "ALUOp": "10"}
assert C["lw"]["RegDst"] == "0" and C["lw"]["ALUSrc"] == "1" and C["lw"]["MemtoReg"] == "1" and C["lw"]["ALUOp"] == "00"
assert C["sw"]["RegWrite"] == "0" and C["sw"]["MemWrite"] == "1" and C["sw"]["RegDst"] == "X" and C["sw"]["MemtoReg"] == "X"
SIG = dp.SIGNALS


def hl(t, k, *js):
    return [("show", f"{t}-hl-{k}-{j}") for j in js]


def unhl(t, k, *js):
    return [("hide", f"{t}-hl-{k}-{j}") for j in js]


# exam: the R-type instruction nor, asked on four signals
OPTS_RAW = {
    "a": {"ALUOp": "10", "ALUSrc": "0", "MemtoReg": "0", "MemWrite": "0"},
    "b": {"ALUOp": "10", "ALUSrc": "1", "MemtoReg": "0", "MemWrite": "0"},
    "c": {"ALUOp": "00", "ALUSrc": "0", "MemtoReg": "0", "MemWrite": "0"},
    "d": {"ALUOp": "10", "ALUSrc": "0", "MemtoReg": "1", "MemWrite": "0"},
}
for k, o in OPTS_RAW.items():
    ok = all(C["R-type"][s] == v for s, v in o.items())
    assert ok == (k == "a"), k
ALUOP_TXT = {"10": "10 (func)", "00": "00 (add)"}
OPTS = [(k, ltr("; ".join(f"{s}={ALUOP_TXT[v] if s == 'ALUOp' else v}" for s, v in o.items()))) for k, o in OPTS_RAW.items()]

title = Scene("title", "", [
    Q("בסרטון הזה נלמד את אותות הבקרה של שלוש משפחות פקודות: פקודות R, טעינה וכתיבה לזיכרון."),
    Q("נבנה את הטבלה בעצמנו, אות אחרי אות, ונבין מתי אות הוא X."),
    Q("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">D04 · נתיב נתונים ובקרה</div><h1>אותות הבקרה: R, lw ו-sw</h1>'
         '<p>לזהות את צירוף האותות של כל משפחה, ולדעת אילו אותות הם X.</p>', layout="title")

SIGDP = dp.dpath("s", {"RegWrite": "RegWrite", "MemRead": "MemRead", "MemWrite": "MemWrite", "Branch": "Branch", "ALUOp": "ALUOp"})
meaning = Scene("meaning", "מה כל אות עושה", [
    Q("יחידת הבקרה מוציאה תשעה אותות. שלושה מהם כבר מוכרים: RegDst, ALUSrc ו-MemtoReg, שמכוונים מרבבים.", do=show("s-hb-regdst", "s-hb-alusrc", "s-hb-wb")),
    Q("RegWrite אומר אם לכתוב לקובץ האוגרים.", do=hide("s-hb-regdst", "s-hb-alusrc", "s-hb-wb") + show("s-hb-regs", "s-t-RegWrite")),
    Q("MemRead ו-MemWrite אומרים אם לקרוא מזיכרון הנתונים, או לכתוב אליו.", do=hide("s-hb-regs") + show("s-hb-dmem", "s-t-MemRead", "s-t-MemWrite")),
    Q("Branch אומר שהפקודה היא הסתעפות, ו-Jump אומר שהיא קפיצה.", do=hide("s-hb-dmem") + show("s-hb-and", "s-t-Branch")),
    Q("ו-ALUOp אומר ל-ALU מה לעשות: אפס אפס, חיבור. אפס אחת, חיסור. אחת אפס, לפי שדה funct.",
      do=hide("s-hb-and") + show("s-hb-alu", "s-t-ALUOp", "m-1"), hold=0.4),
], stage=SIGDP,
   panel=st.card("m-1", "rule", "🔑 ALUOp: 00 חיבור · 01 חיסור · 10 לפי funct"))

TR = dp.ctl_table("r", ["R-type"])
rrow = Scene("rrow", "פקודות R", [
    Q("נתחיל בפקודת R, למשל and. נבנה את השורה שלה אות אחרי אות.", do=show("r-row-0")),
    Q("RegDst: התוצאה נכתבת ל-rd, ולכן אחת.", do=hl("r", 0, 0)),
    Q("ALUSrc: שני האופרנדים הם אוגרים, ולכן אפס.", do=unhl("r", 0, 0) + hl("r", 0, 1)),
    Q("MemtoReg: נכתבת תוצאת ה-ALU, ולכן אפס.", do=unhl("r", 0, 1) + hl("r", 0, 2)),
    Q("RegWrite: התוצאה נכתבת לאוגר, ולכן אחת.", do=unhl("r", 0, 2) + hl("r", 0, 3)),
    Q("אין גישה לזיכרון הנתונים, ולכן MemRead ו-MemWrite הם אפס.", do=unhl("r", 0, 3) + hl("r", 0, 4, 5)),
    Q("אין הסתעפות ואין קפיצה, ולכן Branch ו-Jump הם אפס.", do=unhl("r", 0, 4, 5) + hl("r", 0, 6, 7)),
    Q("ו-ALUOp: בפקודות R הפעולה נקבעת לפי funct, והקוד הוא אחת אפס.",
      say="ו-ALUOp: בפקודות R הפעולה נקבעת לפי funct, והקוד הוא אחת אפס.", do=unhl("r", 0, 6, 7) + hl("r", 0, 8) + show("rc-1"), hold=0.4),
], stage=TR + st.card("rc-1", "rule", "🔑 כל פקודות R: ALUOp = 10, והפעולה לפי funct"), layout="full")

TL = dp.ctl_table("l", ["R-type", "lw"], hidden={1})
lrow = Scene("lrow", "טעינה מהזיכרון", [
    Q("עכשיו פקודת טעינה, lw. היא קוראת מילה מהזיכרון וכותבת אותה לאוגר.", do=show("l-row-1")),
    Q("RegDst: היעד הוא rt, כי זו פקודת I, ולכן אפס.", do=hl("l", 1, 0)),
    Q("ALUSrc: הכתובת היא אוגר ועוד immediate, ולכן אחת.", do=unhl("l", 1, 0) + hl("l", 1, 1)),
    Q("MemtoReg: הערך שנכתב בא מהזיכרון, ולכן אחת.", do=unhl("l", 1, 1) + hl("l", 1, 2)),
    Q("RegWrite אחת, כי כותבים לאוגר. MemRead אחת, כי קוראים מהזיכרון. MemWrite אפס.", do=unhl("l", 1, 2) + hl("l", 1, 3, 4, 5)),
    Q("Branch ו-Jump אפס. ו-ALUOp הוא אפס אפס, כי ה-ALU מחבר כדי לחשב כתובת.", do=unhl("l", 1, 3, 4, 5) + hl("l", 1, 6, 7, 8), hold=0.4),
], stage=TL, layout="full")

TS = dp.ctl_table("w", ["R-type", "lw", "sw"], hidden={2})
srow = Scene("srow", "כתיבה לזיכרון ו-X", [
    Q("ועכשיו פקודת כתיבה לזיכרון, sw. היא כותבת אוגר לזיכרון הנתונים.", do=show("w-row-2")),
    Q("ALUSrc אחת, כי הכתובת היא אוגר ועוד immediate. ALUOp אפס אפס, חיבור. MemWrite אחת.", do=hl("w", 2, 1, 5, 8)),
    Q("RegWrite אפס: הפקודה לא כותבת לשום אוגר. MemRead, Branch ו-Jump גם הם אפס.", do=unhl("w", 2, 1, 5, 8) + hl("w", 2, 3, 4, 6, 7)),
    Q("נשארו RegDst ו-MemtoReg. הם בוחרים לאיזה אוגר, ואיזה ערך, לכתוב.", do=unhl("w", 2, 3, 4, 6, 7) + hl("w", 2, 0, 2)),
    Q("אבל אין כתיבה לאוגר בכלל, ולכן לא משנה מה הם בוחרים. הם X: don't care.",
      say="אבל אין כתיבה לאוגר בכלל, ולכן לא משנה מה הם בוחרים. הם אִקְס: דוֹנְט קֵר.", do=show("sc-1")),
    Q("אות הוא X רק כשמה שהוא בוחר לא נכתב לשום מקום. כל אות אחר חייב ערך מדויק.", do=show("sc-2"), hold=0.4),
], stage=TS + st.card("sc-1", "rule", "🔑 אין RegWrite ← RegDst ו-MemtoReg הם X")
         + st.card("sc-2", "trap", "⚠️ X מתאים לכל ערך; אות אחר שגוי פוסל את התשובה"), layout="full")

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>במעבד Single Cycle, איזה צירוף של אותות בקרה '
        f'נכון לפקודה {mx.code("nor $t0, $t1, $t2")}?</div>')
exam = Scene("exam", "שאלה בסגנון מבחן: פירוק", [
    Q("שאלה בסגנון מבחן. איזה צירוף של אותות בקרה נכון לפקודה nor?", do=show("n-0")),
    Q("קודם, איזו משפחה? nor מחשבת בין אוגרים, ולכן היא פקודת R.", do=show("n-1")),
    Q("ALUOp בפקודות R הוא אחת אפס. ALUSrc אפס, כי שני האופרנדים אוגרים.", do=show("n-2")),
    Q("MemtoReg אפס, כי נכתבת תוצאת ה-ALU. ו-MemWrite אפס, כי אין כתיבה לזיכרון.", do=show("n-3"), hold=0.4),
], stage=st.card("n-0", "plain", mx.code("nor $t0, $t1, $t2")),
   panel=st.card("n-1", "ex", "משפחה: פקודת R")
         + st.card("n-2", "ex", "ALUOp = 10, ALUSrc = 0")
         + st.card("n-3", "ex", "MemtoReg = 0, MemWrite = 0"))

exam2 = Scene("exam2", "שאלה בסגנון מבחן: התשובה", [
    Q("ועכשיו האפשרויות. הצירוף הנכון: אחת אפס, אפס, אפס ואפס.", do=show("q-opts", "q-ok-a")),
    Q("מי שבחר ALUSrc אחת חשב על immediate. אבל בפקודת R אין immediate.", do=show("q-x-b")),
    Q("ALUOp אפס אפס הוא של חישוב כתובת בטעינה ובכתיבה, לא של פקודת R.", do=show("q-x-c")),
    Q("ו-MemtoReg אחת הוא של טעינה מהזיכרון. כאן נכתבת תוצאת ה-ALU.", do=show("q-x-d"), hold=0.5),
], stage='<div class="card plain">' + mx.code("nor $t0, $t1, $t2") + '</div>', panel=STEM + st.options("q", OPTS))

recap = Scene("recap", "סיכום", [
    Q("לסיכום: פקודת R, ALUOp אחת אפס, RegDst אחת, ושאר האותות לפי מה שהפקודה עושה.", do=show("c-1")),
    Q("טעינה: ALUSrc, MemtoReg, RegWrite ו-MemRead הם אחת. כתיבה: ALUSrc ו-MemWrite הם אחת.", do=show("c-2")),
    Q("ובכתיבה לזיכרון, RegDst ו-MemtoReg הם X. נתראה בשלב הבא.", do=show("c-3"), hold=0.6),
], stage=dp.ctl_table("z", ["R-type", "lw", "sw"])
         + st.card("c-1", "rule", "🔑 R: ALUOp = 10, RegDst = 1, RegWrite = 1")
         + st.card("c-2", "plain", "טעינה: ALUSrc, MemtoReg, RegWrite, MemRead = 1 · כתיבה: ALUSrc, MemWrite = 1")
         + st.card("c-3", "trap", "⚠️ בכתיבה לזיכרון: RegDst ו-MemtoReg הם X"), layout="full")

VIDEO = Video("D04", "datapath", "אותות הבקרה: R, lw ו-sw", [title, meaning, rrow, lrow, srow, exam, exam2, recap], bank={})
dp.check_says(VIDEO)

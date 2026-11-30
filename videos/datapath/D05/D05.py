# -*- coding: utf-8 -*-
"""D05 · הסתעפות וקפיצה בנתיב הנתונים — video script (build: tools/video/vid.py D05).

Source: courses/datapath/C05.js (goal: how beq and j update the PC, and their control signals).
Exam part: an original question in exam style (bank={}): the target of `j` placed at 0x1FFFFFFC, where PC+4 crosses into
0x2... (the top four bits come from PC+4, not from PC). The bank has no jump-target question.
Avoided on purpose: the C05 quiz items (beq with equal and with different values, the beq signal combination, the R-type
subtraction's ALUOp, the bne BranchNE condition, RegWrite/Jump of j) are not answered with their options. The mechanism is
shown with the AND gate and with an R-type instruction whose result is zero (Branch=0, so no branch); the ALUOp point is made
without naming the subtracting instruction; the j example is mine (0x00400008, field 0x100010).
Every address is computed by w_datapath.jtarget (top 4 bits of PC+4, 26-bit field, 00).
"""
from vid import Scene, Video, show, hide
import stage as st
import w_datapath as dp
from w_datapath import Q, ltr, hx, hs
import w_mips_enc as mx

# ---------------------------------------------------------------- numbers (verified)
J_PC, J_F = 0x00400008, 0x100010
J_T = dp.jtarget(J_PC, J_F)
assert J_T == 0x00400040 and (J_PC + 4) >> 28 == 0 and J_F << 2 == 0x00400040
X_PC, X_F = 0x1FFFFFFC, 0x0000100
X_T = dp.jtarget(X_PC, X_F)
assert (X_PC + 4) == 0x20000000 and X_T == 0x20000400 and X_F << 2 == 0x400
OPT = {"a": X_T, "b": (X_PC & 0xF0000000) | (X_F << 2), "c": ((X_PC + 4) & 0xF0000000) | X_F, "d": X_F << 2}
assert OPT["b"] == 0x10000400 and OPT["c"] == 0x20000100 and OPT["d"] == 0x00000400 and len(set(OPT.values())) == 4
assert dp.CTRL["beq"]["Branch"] == "1" and dp.CTRL["beq"]["ALUOp"] == "01" and dp.CTRL["R-type"]["ALUOp"] == "10"
assert dp.CTRL["beq"]["RegWrite"] == "0" and dp.CTRL["beq"]["MemWrite"] == "0" and dp.CTRL["beq"]["Jump"] == "0"
AND = {(b, z): b & z for b in (0, 1) for z in (0, 1)}
assert AND == {(0, 0): 0, (0, 1): 0, (1, 0): 0, (1, 1): 1}
ZERO_R = 5 - 5 == 0                                              # an R-type result of zero (trap example)
assert ZERO_R

DZ = dp.dpath("z", {})
DT = dp.dpath("t", {"Zero": "Zero=1", "Branch": "Branch=0", "PCSrc": "PCSrc=0"})

title = Scene("title", "", [
    Q("בסרטון הזה נראה איך הסתעפות וקפיצה משנות את ה-PC."),
    Q("נבין את הדגל Zero, את שער ה-AND, ואיך נבנית כתובת הקפיצה של j."),
    Q("ובסוף נפתור שאלה בסגנון מבחן על כתובת קפיצה.", hold=0.4),
], stage='<div class="kicker">D05 · נתיב נתונים ובקרה</div><h1>הסתעפות וקפיצה בנתיב הנתונים</h1>'
         '<p>איך beq ו-j מעדכנות את ה-PC, ואילו אותות בקרה יש להן.</p>', layout="title")

zero = Scene("zero", "הדגל Zero ושער AND", [
    Q("נתחיל בהסתעפות beq. היא צריכה להחליט אם שני האוגרים שווים."),
    Q("לכן ה-ALU מחסר את rt מ-rs. בשביל זה יחידת הבקרה קובעת ALUOp אפס אחת.", do=show("z-hb-alu", "z-hw-rd1", "z-hw-alusrc_alu")),
    Q("אם התוצאה אפס, היציאה Zero של ה-ALU היא אחת.", do=show("z-hw-zero")),
    Q("שער AND מחבר את Zero עם האות Branch, שהוא אחת רק בהסתעפות.", do=show("z-hb-and", "z-hw-branch")),
    Q("התוצאה היא PCSrc, והיא בוחרת את ה-PC הבא.", do=show("z-hw-and_mux", "z-hb-pcsrc")),
    Q("אם PCSrc הוא אחת, ה-PC מקבל את כתובת ההסתעפות. אם אפס, הוא מקבל PC+4.", do=show("z-hw-pc4_mux", "z-hw-badd_mux", "zc-1"), hold=0.4),
], stage=DZ,
   panel=st.card("zc-0", "plain", "PCSrc = Branch AND Zero").replace('card plain h', 'card plain')
         + st.card("zc-1", "rule", "🔑 PCSrc = 1 ← כתובת ההסתעפות<br>PCSrc = 0 ← PC+4"))

trap = Scene("trap", "מלכודת: Zero בלי Branch", [
    Q("שימו לב. Zero הוא אחת בכל פעם שתוצאת ה-ALU היא אפס, גם בפקודות שאינן הסתעפות."),
    Q("למשל פקודת R שמחשבת תוצאה אפס. ה-ALU מוציא Zero שווה אחת.", do=show("t-hw-zero", "t-t-Zero")),
    Q("אבל בפקודת R האות Branch הוא אפס, ולכן שער AND נותן אפס.", do=show("t-t-Branch", "t-hb-and")),
    Q("PCSrc הוא אפס, והתוכנית ממשיכה ל-PC+4. בלי Branch לא קופצים, גם אם Zero דולק.", do=show("t-t-PCSrc", "t-hw-pc4_mux", "tc-1"), hold=0.4),
], stage=DT,
   panel=st.card("tc-1", "trap", "⚠️ Zero לבדו לא מספיק: קופצים רק אם גם Branch = 1"))

alu = Scene("aluop", "ALUOp של חיסור", [
    Q("עוד מלכודת: גם הסתעפות וגם פקודת R מסוימת מבצעות חיסור, אבל ALUOp שונה."),
    Q("בפקודת R, יחידת הבקרה אומרת רק שהפעולה לפי funct, ו-ALUOp הוא אחת אפס.", do=show("o-1")),
    Q("ב-beq היא קובעת חיסור ישירות, בלי להסתכל ב-funct, ו-ALUOp הוא אפס אחת.", do=show("o-2")),
    Q("אז ALUOp אפס אחת שייך להסתעפות. לפקודת R, לא משנה איזו פעולה, תמיד אחת אפס.", do=show("o-3")),
    Q("וזה כל הצירוף של beq: Branch אחת, ALUOp אפס אחת, ו-RegWrite ו-MemWrite אפס.", do=show("o-4"), hold=0.4),
], stage=dp.ctl_table("o", ["R-type", "beq"]) + st.card("o-3", "rule", "🔑 R: תמיד 10 · beq: 01")
         + st.card("o-1", "plain", "R: הפעולה לפי funct") + st.card("o-2", "plain", "beq: חיסור ישיר")
         + st.card("o-4", "plain", "beq: Branch=1, RegWrite=0, MemWrite=0, Jump=0"), layout="full")

JB1 = dp.jbits("j", J_PC, J_F)
jump = Scene("jump", "כתובת הקפיצה של j", [
    Q("עכשיו הקפיצה j. אין בה השוואה ואין ALU. הכתובת נבנית משלושה חלקים."),
    Q(f"j נמצאת בכתובת {hx(J_PC)}, והשדה שלה, של עשרים ושישה ביטים, הוא {hx(J_F, 7)}.",
      say=f"j נמצאת בכתובת {hs(J_PC)}, והשדה שלה, של עשרים ושישה ביטים, הוא {hs(J_F)}.", do=show("u-1")),
    Q("החלק הראשון: ארבעת הביטים העליונים של PC+4. כאן הם אפס.", do=show("j-a", "u-2")),
    Q("החלק השני: עשרים ושישה הביטים של השדה, כמו שהם.", do=show("j-b", "u-3")),
    Q("והחלק השלישי: שני אפסים בסוף, כי כתובת של פקודה מתחלקת בארבע.", do=show("j-c", "u-4")),
    Q(f"מחברים את שלושת החלקים ומקבלים את הכתובת {hx(J_T)}.", say=f"מחברים את שלושת החלקים ומקבלים את הכתובת {hs(J_T)}.",
      do=show("j-r", "u-5")),
    Q("הפקודה j לא כותבת לאוגר ולא לזיכרון: RegWrite ו-MemWrite אפס, ו-Jump אחת.", do=show("u-6"), hold=0.4),
], stage=JB1,
   panel=st.card("u-1", "plain", f"j ב-{hx(J_PC)}, field = {hx(J_F, 7)}")
         + st.card("u-2", "rule", "🔑 4 ביטים עליונים של PC+4")
         + st.card("u-3", "plain", "26 ביטים מהפקודה")
         + st.card("u-4", "plain", "00 בסוף: כפול 4")
         + st.card("u-5", "ex", f"יעד = {hx(J_T)}")
         + st.card("u-6", "plain", "Jump = 1, RegWrite = 0, MemWrite = 0"))

JB2 = dp.jbits("k", X_PC, X_F)
exam = Scene("exam", "שאלה בסגנון מבחן: חישוב", [
    Q(f"שאלה בסגנון מבחן. j בכתובת {hx(X_PC)}, והשדה שלה הוא {hx(X_F, 7)}. מה כתובת הקפיצה?",
      say=f"שאלה בסגנון מבחן. j בכתובת {hs(X_PC)}, והשדה שלה הוא {hs(X_F)}. מה כתובת הקפיצה?", do=show("v-1")),
    Q(f"קודם PC+4, לא PC. {hx(X_PC)} ועוד ארבע הוא {hx(X_PC + 4)}, והספרה העליונה היא שתיים.",
      say=f"קודם PC+4, לא PC. {hs(X_PC)} ועוד ארבע הוא {hs(X_PC + 4)}, והספרה העליונה היא שתיים.", do=show("k-a", "v-2")),
    Q(f"את השדה מזיזים שני ביטים שמאלה, כלומר כופלים בארבע: {hx(X_F << 2)}.", say=f"את השדה מזיזים שני ביטים שמאלה, כלומר כופלים בארבע: {hs(X_F << 2)}.",
      do=show("k-b", "k-c", "v-3")),
    Q(f"חיבור שני החלקים נותן {hx(X_T)}.", say=f"חיבור שני החלקים נותן {hs(X_T)}.", do=show("k-r", "v-4"), hold=0.4),
], stage=JB2,
   panel=st.card("v-1", "plain", f"j ב-{hx(X_PC)}, field = {hx(X_F, 7)}")
         + st.card("v-2", "trap", f"⚠️ PC+4 = {hx(X_PC + 4)}: הספרה העליונה 2, לא 1")
         + st.card("v-3", "plain", f"{hx(X_F, 7)} · 4 = {hx(X_F << 2)}")
         + st.card("v-4", "ex", f"יעד = {hx(X_T)}"))

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>הפקודה '
        f'{mx.code("j")} נמצאת בכתובת {mx.code(hx(X_PC))}, והשדה שלה הוא {mx.code(hx(X_F, 7))}. מה כתובת הקפיצה?</div>')
OPTS = [(k, mx.code(hx(v))) for k, v in OPT.items()]
exam2 = Scene("exam2", "שאלה בסגנון מבחן: הטעויות", [
    Q(f"התשובה היא {hx(X_T)}.", say=f"התשובה היא {hs(X_T)}.", do=show("q-opts", "q-ok-a")),
    Q(f"מי שלקח את הספרה העליונה מ-PC קיבל {hx(OPT['b'])}. אבל נלקחים הביטים של PC+4.",
      say=f"מי שלקח את הספרה העליונה מ-PC קיבל {hs(OPT['b'])}. אבל נלקחים הביטים של PC+4.", do=show("q-x-b")),
    Q(f"מי ששכח להזיז את השדה בשני ביטים קיבל {hx(OPT['c'])}.", say=f"מי ששכח להזיז את השדה בשני ביטים קיבל {hs(OPT['c'])}.", do=show("q-x-c")),
    Q(f"ומי ששכח את החלק העליון לגמרי קיבל {hx(OPT['d'])}.", say=f"ומי ששכח את החלק העליון לגמרי קיבל {hs(OPT['d'])}.", do=show("q-x-d"), hold=0.5),
], stage=dp.jbits("m", X_PC, X_F).replace("dp-jp dp-ja h", "dp-jp dp-ja").replace("dp-jp dp-jb2 h", "dp-jp dp-jb2")
         .replace("dp-jp dp-jc h", "dp-jp dp-jc").replace('class="dp-jr h"', 'class="dp-jr"'),
   panel=STEM + st.options("q", OPTS))

recap = Scene("recap", "סיכום", [
    Q("לסיכום: beq מחסרת, ו-PCSrc הוא Branch AND Zero. אחת, כתובת ההסתעפות. אפס, PC+4.", do=show("r-1")),
    Q("ALUOp של beq הוא אפס אחת, ושל כל פקודות R אחת אפס.", do=show("r-2")),
    Q("וב-j: ארבעה ביטים מ-PC+4, השדה של עשרים ושישה, ושני אפסים. נתראה בשלב הבא.", do=show("r-3"), hold=0.6),
], stage=dp.dpath("w", {}),
   panel=st.card("r-1", "rule", "🔑 PCSrc = Branch AND Zero")
         + st.card("r-2", "plain", "beq: ALUOp = 01 · R: ALUOp = 10")
         + st.card("r-3", "rule", "🔑 j: 4 ביטים של PC+4 | 26 | 00"))

VIDEO = Video("D05", "datapath", "הסתעפות וקפיצה בנתיב הנתונים", [title, zero, trap, alu, jump, exam, exam2, recap], bank={})
dp.check_says(VIDEO)

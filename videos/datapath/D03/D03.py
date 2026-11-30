# -*- coding: utf-8 -*-
"""D03 · רכיבי נתיב הנתונים והמרבבים — video script (build: tools/video/vid.py D03).

Source: courses/datapath/C03.js (goal: what each multiplexer chooses, and the branch target address).
Exam part: an original question in exam style (bank={}): a branch with a NEGATIVE immediate, `beq` at 0x00400080 with
imm = 0xFFF6. The bank has no standalone branch-target question, and every datapath item is a quiz or boss item.
Avoided on purpose: the C03 quiz items are never answered: RegDst of lw, ALUSrc of addi, the instruction with
MemtoReg=1, the two branch targets (0x00400020 with imm 3, 0x00400040 with imm 0xFFFE). Worked examples: the muxes of
`and` and `sw`, and two branches of my own (0x00400100 with imm 7; 0x00400060 with imm 0xFFF8). The exam
numbers differ from every quiz target. Every address is computed by branch_target() below.
"""
from vid import Scene, Video, show, hide
import stage as st
import w_datapath as dp
from w_datapath import Q, ltr, hx, hs
import w_mips_enc as mx


def s16(v):
    v &= 0xFFFF
    return v - 0x10000 if v & 0x8000 else v


def branch_target(pc, imm16):
    return (pc + 4 + (s16(imm16) << 2)) & 0xFFFFFFFF


# ---------------------------------------------------------------- numbers (verified)
A_PC, A_IMM = 0x00400100, 7
A_T = branch_target(A_PC, A_IMM)
assert A_T == 0x00400120 and A_PC + 4 == 0x00400104 and 7 * 4 == 28 == 0x1C
assert (A_T - (A_PC + 4)) // 4 == 7
B_PC, B_IMM = 0x00400060, 0xFFF8
B_T = branch_target(B_PC, B_IMM)
assert s16(B_IMM) == -8 and B_T == 0x00400044 and B_PC + 4 == 0x00400064 and -8 * 4 == -32
X_PC, X_IMM = 0x00400080, 0xFFF6
X_T = branch_target(X_PC, X_IMM)
assert s16(X_IMM) == -10 and X_PC + 4 == 0x00400084 and X_T == 0x0040005C and -10 * 4 == -40
quiz_targets = {0x00400030, 0x0040003C, 0x0040002C, 0x00400027, 0x00400023, 0x00400038, 0x0044003C, 0x00400042}
OPT = {
    "a": X_T,                                             # right
    "b": (X_PC + (s16(X_IMM) << 2)) & 0xFFFFFFFF,         # from PC, not PC+4
    "c": (X_PC + 4 + s16(X_IMM)) & 0xFFFFFFFF,            # forgot the times 4
    "d": (X_PC + 4 + (X_IMM << 2)) & 0xFFFFFFFF,          # zero-extended instead of sign-extended
}
assert OPT["a"] == 0x0040005C and OPT["b"] == 0x00400058 and OPT["c"] == 0x0040007A and OPT["d"] == 0x0044005C
assert len(set(OPT.values())) == 4 and not (set(OPT.values()) & quiz_targets) and X_T not in quiz_targets
assert dp.CTRL["R-type"]["RegDst"] == "1" and dp.CTRL["sw"]["ALUSrc"] == "1" and dp.CTRL["R-type"]["MemtoReg"] == "0"
assert dp.CTRL["R-type"]["ALUSrc"] == "0" and dp.CTRL["R-type"]["Branch"] == "0"

DP = dp.dpath("d", {})
DPU = dp.dpath("u", {"RegDst": "RegDst=1", "ALUSrc": "ALUSrc=0", "MemtoReg": "MemtoReg=0", "PCSrc": "PCSrc=0"})
DP2 = dp.dpath("m", {"ALUSrc": "ALUSrc=1", "PCSrc": "PCSrc=0"})
DP3 = dp.dpath("c", {})


def H(*names):
    return show(*[f"d-hb-{n}" for n in names])


def Hd(*names):
    return hide(*[f"d-hb-{n}" for n in names])


def HU(*names):
    return show(*[f"u-hb-{n}" for n in names])


def HUd(*names):
    return hide(*[f"u-hb-{n}" for n in names])


title = Scene("title", "", [
    Q("בסרטון הזה נכיר את הרכיבים של נתיב הנתונים, ואת ארבעת המרבבים שבו."),
    Q("נלמד גם לחשב לאן קופצת פקודת הסתעפות."),
    Q("ובסוף נפתור שאלה בסגנון מבחן, עם מספר שלילי.", hold=0.4),
], stage='<div class="kicker">D03 · נתיב נתונים ובקרה</div><h1>רכיבי נתיב הנתונים והמרבבים</h1>'
         '<p>מה כל מרבב בוחר, ואיך מחשבים כתובת יעד של הסתעפות.</p>', layout="title")

comp = Scene("comp", "הרכיבים", [
    Q("זה נתיב הנתונים של ה-Single Cycle. נעבור על הרכיבים שלו, משמאל לימין."),
    Q("ה-PC מחזיק את כתובת הפקודה. זיכרון הפקודות מחזיר את הפקודה שבכתובת הזו.", do=H("pc", "imem")),
    Q("מחבר נפרד מוסיף ארבע, ומחשב את PC+4.", do=Hd("pc", "imem") + H("add4")),
    Q("קובץ האוגרים: שתי יציאות קריאה, לשני אוגרים, וכניסת כתיבה אחת.", do=Hd("add4") + H("regs")),
    Q("הרחבת סימן הופכת את ה-immediate, של שישה עשר ביטים, למספר של שלושים ושניים ביטים.",
      do=Hd("regs") + H("sext")),
    Q("ה-ALU מחשב, וזיכרון הנתונים קורא וכותב.", do=Hd("sext") + H("alu", "dmem")),
    Q("מחבר שני, גם הוא נפרד, מחשב את כתובת ההסתעפות. לפניו מזיזים את ה-immediate שני ביטים שמאלה.",
      do=Hd("alu", "dmem") + H("badd", "sl2")),
    Q("וארבעה מרבבים. כל מרבב הוא מתג שבוחר איזה ערך יעבור.", do=Hd("badd", "sl2") + H("regdst", "alusrc", "wb", "pcsrc")),
    Q("את המרבבים מכוונים אותות הבקרה, שמייצרת יחידת Control לפי הפקודה.",
      do=Hd("regdst", "alusrc", "wb", "pcsrc") + H("ctl"), hold=0.4),
], stage=DP,
   panel=st.card("k-1", "rule", "🔑 שני מחברים נפרדים: PC+4 והסתעפות")
         + st.card("k-2", "rule", "🔑 ארבעה מרבבים, ואות בקרה לכל אחד"))

mux = Scene("mux", "ארבעת המרבבים", [
    Q("בכל מרבב, אות בקרה שערכו אפס בוחר בכניסה העליונה, ואות שערכו אחת בוחר בתחתונה.", do=show("c-0")),
    Q("RegDst בוחר איזה אוגר יקבל את התוצאה: אפס, האוגר rt. אחת, האוגר rd.", do=HU("regdst") + show("u-t-RegDst")),
    Q("פקודת R כותבת ל-rd, ולכן בה RegDst הוא אחת. פקודת I כותבת ל-rt, ובה הוא אפס.",
      do=show("u-hw-bus_rd", "u-hw-regdst_regs")),
    Q("ALUSrc בוחר את הכניסה השנייה של ה-ALU: אפס, האוגר rt. אחת, ה-immediate אחרי הרחבת סימן.",
      do=HUd("regdst") + HU("alusrc") + show("u-t-ALUSrc", "u-hw-rd2", "u-hw-alusrc_alu")),
    Q("בפקודת R שני האופרנדים הם אוגרים, ולכן ALUSrc הוא אפס.", do=show("c-1")),
    Q("MemtoReg בוחר מה ייכתב לאוגר: אפס, תוצאת ה-ALU. אחת, הנתון שנקרא מזיכרון הנתונים.",
      do=HUd("alusrc") + HU("wb") + show("u-t-MemtoReg", "u-hw-alu_wb", "u-hw-wb_regs")),
    Q("כאן התוצאה באה מה-ALU, ולכן MemtoReg הוא אפס.", do=show("c-2")),
    Q("ו-PCSrc בוחר מה יהיה ה-PC הבא: אפס, PC+4. אחת, כתובת ההסתעפות.", do=HUd("wb") + HU("pcsrc") + show("u-t-PCSrc", "u-hw-pc4_mux")),
    Q("הוא שווה ל-Branch AND Zero. בלי הסתעפות שנלקחת, ממשיכים לפקודה הבאה.", do=show("c-3"), hold=0.4),
], stage=DPU,
   panel=st.card("c-0", "plain", f"{mx.code('and $t0, $t1, $t2')}")
         + st.card("c-1", "ex", "פקודת R: RegDst = 1, ALUSrc = 0")
         + st.card("c-2", "ex", "תוצאת ה-ALU נכתבת: MemtoReg = 0")
         + st.card("c-3", "rule", "🔑 PCSrc = Branch AND Zero"))

mux2 = Scene("mux2", "מרבב עם immediate", [
    Q("עכשיו פקודה שצריכה את ה-immediate: sw, שכותבת לזיכרון בכתובת, אוגר ועוד קבוע.", do=show("m-hb-alusrc", "x-0")),
    Q("ה-ALU מחבר את האוגר לקבוע, ולכן הכניסה השנייה שלו היא ה-immediate.", do=show("m-hw-sext_alusrc", "m-hw-alusrc_alu")),
    Q("כלומר ALUSrc הוא אחת. המרבב בוחר בכניסה התחתונה.", do=show("m-t-ALUSrc", "x-1")),
    Q("וגם כאן אין הסתעפות, ולכן PCSrc הוא אפס והפקודה הבאה היא PC+4.", do=show("m-t-PCSrc", "m-hw-pc4_mux", "x-2"), hold=0.4),
], stage=DP2,
   panel=st.card("x-0", "plain", mx.code("sw $t0, 8($t1)"))
         + st.card("x-1", "ex", "כתובת = אוגר + immediate: ALUSrc = 1")
         + st.card("x-2", "plain", "אין הסתעפות: PCSrc = 0"))

AL1 = dp.addr_list("a", A_PC, 9, rows={0: mx.code("beq $t0, $t1, label")}, marks={0: "PC", 1: "PC+4", 8: "יעד"})
bt1 = Scene("bt1", "כתובת הסתעפות", [
    Q(f"עכשיו כתובת היעד. beq נמצאת בכתובת {hx(A_PC)}, וה-immediate שלה הוא שבע.",
      say=f"עכשיו כתובת היעד. בִּי אִי קְיוּ נמצאת בכתובת {hs(A_PC)}, וה-immediate שלה הוא שבע.", do=show("a-m-0", "b-1")),
    Q("הכלל הראשון: מתחילים מ-PC+4, לא מ-PC. ה-immediate נמדד מהפקודה שאחרי ההסתעפות.", do=show("a-m-1", "b-2")),
    Q("הכלל השני: ה-immediate סופר פקודות, לא בתים. כל פקודה היא ארבעה בתים, ולכן מכפילים בארבע.", do=show("b-3")),
    Q("שבע כפול ארבע הוא עשרים ושמונה. בנתיב, ההכפלה בארבע היא הזזה שמאלה בשני ביטים.", do=show("b-4")),
    Q(f"מחברים: {hx(A_PC + 4)} ועוד עשרים ושמונה, שהם הקסה אחת סי, נותן {hx(A_T)}.",
      say=f"מחברים: {hs(A_PC + 4)} ועוד עשרים ושמונה, שהם הקסה אחת סִי, נותן {hs(A_T)}.", do=show("a-m-8", "b-5")),
    Q("בספירה: שבע פקודות אחרי PC+4. זה בדיוק שורה מספר שמונה ברשימה.", do=show("b-6"), hold=0.4),
], stage=AL1,
   panel=st.card("b-1", "plain", f"beq ב-{hx(A_PC)}, imm = 7")
         + st.card("b-2", "rule", "🔑 מתחילים מ-PC+4")
         + st.card("b-3", "rule", "🔑 imm סופר פקודות: כופלים ב-4")
         + st.card("b-4", "plain", "$7 \\cdot 4 = 28$")
         + st.card("b-5", "ex", f"{hx(A_PC + 4)} + 28 = {hx(A_T)}")
         + st.card("b-6", "plain", "7 פקודות אחרי PC+4"))
AL2 = dp.addr_list("n", B_T, 9, rows={7: mx.code("beq $t2, $t3, label")}, marks={0: "יעד", 7: "PC", 8: "PC+4"})
assert B_T + 4 * 7 == B_PC and B_T + 4 * 8 == B_PC + 4
bt2 = Scene("bt2", "immediate שלילי", [
    Q(f"עכשיו הסתעפות אחורה: beq בכתובת {hx(B_PC)}, עם immediate של {hx(B_IMM, 4)}.",
      say=f"עכשיו הסתעפות אחורה: בִּי אִי קְיוּ בכתובת {hs(B_PC)}, עם immediate של הקסה אֶף אֶף אֶף שמונה.", do=show("n-m-7", "e-1")),
    Q("שישה עשר ביטים שמתחילים באחת הם מספר שלילי. הרחבת סימן ממלאת באחדות, ולא באפסים.", do=show("e-2")),
    Q("הערך הוא מינוס שמונה. אם היו ממלאים באפסים, היה יוצא מספר חיובי גדול, וקפיצה רחוקה מאוד.", do=show("e-3")),
    Q(f"מינוס שמונה כפול ארבע הוא מינוס שלושים ושתיים. מתחילים מ-PC+4: {hx(B_PC + 4)}.",
      say=f"מינוס שמונה כפול ארבע הוא מינוס שלושים ושתיים. מתחילים מ-PC+4, שהוא {hs(B_PC + 4)}.", do=show("n-m-8", "e-4")),
    Q(f"מחסירים שלושים ושניים, שהם הקסה שתיים אפס: {hx(B_T)}.", say=f"מחסירים שלושים ושניים, שהם הקסה שתיים אפס. יוצא {hs(B_T)}.",
      do=show("n-m-0", "e-5"), hold=0.4),
], stage=AL2,
   panel=st.card("e-1", "plain", f"beq ב-{hx(B_PC)}, imm = {hx(B_IMM, 4)}")
         + st.card("e-2", "trap", "⚠️ הרחבה בסימן, לא באפסים")
         + st.card("e-3", "plain", f"{hx(B_IMM, 4)} = −8")
         + st.card("e-4", "plain", f"−8 · 4 = −32; PC+4 = {hx(B_PC + 4)}")
         + st.card("e-5", "ex", f"{hx(B_PC + 4)} − 32 = {hx(B_T)}"))
AL3 = dp.addr_list("x", X_T, 11, rows={9: mx.code("beq $s0, $s1, label")}, marks={0: "יעד", 9: "PC", 10: "PC+4"})
assert X_T + 4 * 9 == X_PC and X_T + 4 * 10 == X_PC + 4
STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>פקודת '
        f'{mx.code("beq")} נמצאת בכתובת {mx.code(hx(X_PC))}, וה-immediate שלה הוא {mx.code(hx(X_IMM, 4))}. '
        'מה כתובת היעד אם קופצים?</div>')
OPTS = [(k, mx.code(hx(v))) for k, v in OPT.items()]
STEM_S = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>beq בכתובת '
          f'{mx.code(hx(X_PC))}, immediate {mx.code(hx(X_IMM, 4))}. מה כתובת היעד?</div>')
exam = Scene("exam", "שאלה בסגנון מבחן: חישוב", [
    Q(f"שאלה בסגנון מבחן. beq בכתובת {hx(X_PC)}, ו-immediate של {hx(X_IMM, 4)}. מה כתובת היעד אם קופצים?",
      say=f"שאלה בסגנון מבחן. בִּי אִי קְיוּ בכתובת {hs(X_PC)}, ו-immediate של הקסה אֶף אֶף אֶף שש. מה כתובת היעד אם קופצים?",
      do=show("x-m-9")),
    Q("קודם, ה-immediate. הוא מתחיל באחדות, ולכן שלילי: הרחבת סימן נותנת מינוס עשר.", do=show("y-1")),
    Q("מכפילים בארבע: מינוס ארבעים, שהם מינוס הקסה שתיים שמונה.", do=show("y-2")),
    Q(f"מתחילים מ-PC+4, שהוא {hx(X_PC + 4)}, ומחסירים ארבעים: {hx(X_T)}.",
      say=f"מתחילים מ-PC+4, שהוא {hs(X_PC + 4)}, ומחסירים ארבעים. יוצא {hs(X_T)}.", do=show("x-m-10", "x-m-0", "y-3"), hold=0.4),
], stage=AL3,
   panel=STEM_S + st.card("y-1", "plain", f"{hx(X_IMM, 4)} = −10")
         + st.card("y-2", "plain", "−10 · 4 = −40")
         + st.card("y-3", "ex", f"{hx(X_PC + 4)} − 40 = {hx(X_T)}"))
AL3B = dp.addr_list("w", X_T, 11, rows={9: mx.code("beq $s0, $s1, label")}, marks={0: "יעד", 9: "PC", 10: "PC+4"})
exam2 = Scene("exam2", "שאלה בסגנון מבחן: הטעויות", [
    Q("עכשיו האפשרויות. התשובה היא הכתובת שחישבנו.", do=show("q-opts", "q-ok-a", "w-m-0", "w-m-9", "w-m-10")),
    Q(f"מי שהתחיל מ-PC קיבל {hx(OPT['b'])}. הוא שכח להוסיף ארבע.", say=f"מי שהתחיל מ-PC קיבל {hs(OPT['b'])}. הוא שכח להוסיף ארבע.", do=show("q-x-b")),
    Q(f"מי ששכח להכפיל בארבע קיבל {hx(OPT['c'])}.", say=f"מי ששכח להכפיל בארבע קיבל {hs(OPT['c'])}.", do=show("q-x-c")),
    Q(f"ומי שהרחיב באפסים קיבל {hx(OPT['d'])}, קפיצה רחוקה מאוד קדימה.",
      say=f"ומי שהרחיב באפסים קיבל {hs(OPT['d'])}, קפיצה רחוקה מאוד קדימה.", do=show("q-x-d")),
    Q(f"התשובה: {hx(X_T)}.", say=f"התשובה: {hs(X_T)}.", hold=0.5),
], stage=AL3B, panel=STEM + st.options("q", OPTS))

recap = Scene("recap", "סיכום", [
    Q("לסיכום: ארבעה מרבבים. RegDst בוחר את אוגר היעד, ALUSrc את הכניסה השנייה של ה-ALU.", do=show("r-1")),
    Q("MemtoReg בוחר בין תוצאת ה-ALU לנתון מהזיכרון, ו-PCSrc בין PC+4 לכתובת ההסתעפות.", do=show("r-2")),
    Q("וכתובת הסתעפות: PC+4 ועוד ה-immediate כפול ארבע, עם הרחבת סימן. נתראה בשלב הבא.", do=show("r-3"), hold=0.6),
], stage=DP3,
   panel=st.card("r-1", "rule", "🔑 RegDst: rt / rd · ALUSrc: rt / imm")
         + st.card("r-2", "rule", "🔑 MemtoReg: ALU / זיכרון · PCSrc: PC+4 / יעד")
         + st.card("r-3", "rule", "🔑 יעד = PC+4 + sext(imm) · 4"))

VIDEO = Video("D03", "datapath", "רכיבי נתיב הנתונים והמרבבים", [title, comp, mux, mux2, bt1, bt2, exam, exam2, recap], bank={})
dp.check_says(VIDEO)

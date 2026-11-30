# -*- coding: utf-8 -*-
"""D07 · בוס: שאלות מבחן אמיתיות — video script (build: tools/video/vid.py D07).

Source: courses/datapath/C07.js (boss: stages of a new instruction, control signals). Every real exam item of this topic
in questions.json (all 18 datapath_control ids) is a quiz or boss item of this course, or the jalr twin of one, so the
walkthrough uses three ORIGINAL questions in exam style (bank={}), one per boss skill:
  1. the stages of a new instruction: `st0 imm(rs)` (stores zero to memory at rs+imm): Fetch, Decode, ALU, Memory
  2. which control signals are X in beq: RegDst and MemtoReg
  3. a beq with equal registers and a negative immediate: Zero, PCSrc and the target address
Avoided on purpose: the five boss questions (sw / beq / xor combinations, blt, jalr) and every C01..C06 quiz item are
never shown with their options. beq's whole signal combination is not asked (that is the boss item); only its X signals.
Different from the earlier videos' exams: ldpc (D01), push (D02), the 0x00400080 branch (D03), nor (D04), the j of D05.
"""
from vid import Scene, Video, show, hide
import stage as st
import w_datapath as dp
from w_datapath import Q, ltr, hx, hs
import w_mips_enc as mx

# ---------------------------------------------------------------- question 1
ST0 = "st0 8($s1)"
OPTS1 = {"a": dp.stages_of(1, 1, 0), "b": dp.stages_of(1, 1, 1), "c": dp.stages_of(0, 1, 0), "d": dp.stages_of(1, 0, 1)}
assert OPTS1["a"] == ["Fetch", "Decode", "ALU", "Memory"] and len({tuple(v) for v in OPTS1.values()}) == 4

# ---------------------------------------------------------------- question 2
XS = sorted(s for s, v in dp.CTRL["beq"].items() if v == "X")
assert XS == ["MemtoReg", "RegDst"]
PAIRS = {"a": ("RegDst", "MemtoReg"), "b": ("RegWrite", "MemWrite"), "c": ("Branch", "ALUOp"), "d": ("ALUSrc", "Jump")}
for k, pr in PAIRS.items():
    assert (all(dp.CTRL["beq"][s] == "X" for s in pr)) == (k == "a"), k
OPTS2 = [(k, ltr(f"{a} ו-{b}")) for k, (a, b) in PAIRS.items()]

# ---------------------------------------------------------------- question 3
PC, IMM, RS, RT = 0x00400200, 0xFFFC, 17, 17


def s16(v):
    return v - 0x10000 if v & 0x8000 else v


assert RS - RT == 0                                              # Zero = 1; Branch = 1 in beq; so PCSrc = 1
assert s16(IMM) == -4 and s16(IMM) * 4 == -16 == -0x10
TARGET = PC + 4 + s16(IMM) * 4
assert TARGET == 0x004001F4 and PC + 4 == 0x00400204
OPT3 = {"a": TARGET, "b": PC + 4, "c": PC + s16(IMM) * 4, "d": (PC + 4 + (IMM << 2)) & 0xFFFFFFFF}
assert OPT3["c"] == 0x004001F0 and OPT3["d"] == 0x004401F4 and len(set(OPT3.values())) == 4
quiz_targets = {0x00400030, 0x0040003C, 0x0040002C, 0x00400027, 0x00400023, 0x00400038, 0x0044003C, 0x00400042}
assert not (set(OPT3.values()) & quiz_targets)

title = Scene("title", "", [
    Q("בסרטון הזה נעבור על שלוש שאלות בסגנון מבחן, בלי רמזים."),
    Q("אחת על שלבים של פקודה חדשה, אחת על אותות בקרה, ואחת על הסתעפות ועל כתובת היעד שלה."),
    Q("לכל שאלה נראה את דרך החשיבה, ואת הטעויות שהמבחן מנסה לגרום לכם.", hold=0.4),
], stage='<div class="kicker">D07 · נתיב נתונים ובקרה · בוס</div><h1>שאלות מבחן על נתיב הנתונים</h1>'
         '<p>שלבים, אותות בקרה והסתעפות: שלוש שאלות, שלוש דרכי חשיבה.</p>', layout="title")

STEM1 = ('<div class="qstem"><span class="qid">שאלה 1</span>הוספנו למעבד פקודה חדשה, '
         f'{mx.code(ST0)}, שכותבת את הערך אפס לזיכרון הנתונים, בכתובת שהיא האוגר ועוד הקבוע. אילו שלבים מתבצעים בה?</div>')
q1 = Scene("q1", "שאלה 1: שלבים", [
    Q("שאלה ראשונה. פקודה חדשה, st0, שכותבת אפס לזיכרון הנתונים, בכתובת אוגר ועוד קבוע.", do=show("a-ins", "q1-opts")),
    Q("Fetch ו-Decode: בכל פקודה, אז הם בפנים.", do=show("a-on-0", "a-on-1")),
    Q("ALU? הכתובת היא אוגר ועוד קבוע, וזה חישוב. כן.", do=show("a-on-2", "k-1")),
    Q("Memory? כותבים לזיכרון הנתונים. כן.", do=show("a-on-3", "k-2")),
    Q("Write-Back? הערך הולך לזיכרון, לא לאוגר כללי. לא.", do=show("a-no-4", "k-3")),
    Q("מי שהוסיף Write-Back חשב שכל פקודה כותבת תוצאה לאוגר. כאן אין אוגר יעד.", do=show("q1-x-b")),
    Q("ומי שוויתר על ה-ALU שכח שגם לכתובת צריך חישוב. מי שהוסיף Write-Back במקום Memory, פספס את הכתיבה לזיכרון.", do=show("q1-x-c", "q1-x-d")),
    Q("התשובה: Fetch, Decode, ALU ו-Memory.", do=show("q1-ok-a"), hold=0.5),
], stage=dp.strip("a", ins=mx.code(ST0))
         + st.card("k-1", "ex", "ALU: כתובת = אוגר + קבוע")
         + st.card("k-2", "ex", "Memory: כותבים אפס")
         + st.card("k-3", "trap", "⚠️ Write-Back: אין כתיבה לאוגר"),
   panel=STEM1 + st.options("q1", dp.stage_opts(list(OPTS1.items()))))

TB = dp.ctl_table("b", ["beq"])
q2a = Scene("q2a", "שאלה 2: אותות X", [
    Q("שאלה שנייה: אילו אותות הם X בפקודה beq? נבנה את השורה שלה."),
    Q("ב-beq משווים בין שני אוגרים, ולכן ALUSrc הוא אפס. ALUOp הוא אפס אחת, חיסור, ו-Branch הוא אחת.",
      do=show("b-hl-0-1", "b-hl-0-8", "b-hl-0-6")),
    Q("אין כתיבה לאוגר ולא לזיכרון, ולכן RegWrite, MemRead ו-MemWrite הם אפס, וגם Jump.",
      do=hide("b-hl-0-1", "b-hl-0-8", "b-hl-0-6") + show("b-hl-0-3", "b-hl-0-4", "b-hl-0-5", "b-hl-0-7")),
    Q("נשארו RegDst ו-MemtoReg. הם בוחרים לאן ומה לכתוב לאוגר, אבל אין כתיבה כזו. לכן שניהם X.",
      do=hide("b-hl-0-3", "b-hl-0-4", "b-hl-0-5", "b-hl-0-7") + show("b-hl-0-0", "b-hl-0-2", "bc-1"), hold=0.4),
], stage=TB + st.card("bc-1", "rule", "🔑 אין כתיבה לאוגר ← RegDst ו-MemtoReg הם X"), layout="full")

STEM2 = ('<div class="qstem"><span class="qid">שאלה 2</span>במעבד Single Cycle, אילו שני אותות בקרה הם '
         f'X (don\'t care) בפקודה {mx.code("beq")}?</div>')
q2b = Scene("q2b", "שאלה 2: התשובה", [
    Q("ועכשיו האפשרויות. הזוג שהוא X הוא RegDst ו-MemtoReg.", do=show("p-opts", "p-ok-a")),
    Q("RegWrite ו-MemWrite חייבים להיות אפס. אם אחד מהם היה אחת, הפקודה הייתה כותבת משהו.", do=show("p-x-b")),
    Q("Branch חייב להיות אחת, ו-ALUOp חייב להיות אפס אחת. הם לא X.", do=show("p-x-c")),
    Q("ו-ALUSrc חייב להיות אפס, כדי שה-ALU יחסר את שני האוגרים.", do=show("p-x-d"), hold=0.5),
], stage='<div class="card plain">' + mx.code("beq $s0, $s1, label") + '</div>',
   panel=STEM2 + st.options("p", OPTS2))

STEM3 = ('<div class="qstem"><span class="qid">שאלה 3</span>הפקודה '
         f'{mx.code("beq $s0, $s1, label")} נמצאת בכתובת {mx.code(hx(PC))}. באוגרים {mx.code("&#36;s0")} ו-{mx.code("&#36;s1")} '
         f'יש את אותו הערך, ו-immediate שלה הוא {mx.code(hx(IMM, 4))}. מה ה-PC אחרי הפקודה?</div>')
OPTS3 = [(k, mx.code(hx(v))) for k, v in OPT3.items()]
q3 = Scene("q3", "שאלה 3: הסתעפות", [
    Q(f"שאלה שלישית. beq בכתובת {hx(PC)}, באוגרים אותו ערך, ו-immediate של {hx(IMM, 4)}. מה ה-PC אחרי הפקודה?",
      say=f"שאלה שלישית. בִּי אִי קְיוּ בכתובת {hs(PC)}, באוגרים אותו ערך, ו-immediate של הקסה אֶף אֶף אֶף סִי. מה ה-PC אחרי הפקודה?",
      do=show("r3-opts")),
    Q("האוגרים שווים, ולכן החיסור נותן אפס, ו-Zero הוא אחת.", do=show("m-1")),
    Q("ב-beq האות Branch הוא אחת, ולכן PCSrc הוא אחת. הפקודה קופצת.", do=show("m-2")),
    Q("ה-immediate הוא הקסה אֶף אֶף אֶף סִי, כלומר מינוס ארבע. כפול ארבע: מינוס שש עשרה.", do=show("m-3")),
    Q(f"PC+4 הוא {hx(PC + 4)}. מחסירים שש עשרה, ומקבלים {hx(TARGET)}.",
      say=f"PC+4 הוא {hs(PC + 4)}. מחסירים שש עשרה, ומקבלים {hs(TARGET)}.", do=show("m-4", "r3-ok-a")),
    Q(f"מי שחשב שלא קופצים קיבל {hx(OPT3['b'])}. אבל Zero ו-Branch שניהם אחת.",
      say=f"מי שחשב שלא קופצים קיבל {hs(OPT3['b'])}. אבל Zero ו-Branch שניהם אחת.", do=show("r3-x-b")),
    Q(f"מי שהתחיל מ-PC קיבל {hx(OPT3['c'])}, ומי שהרחיב באפסים קיבל {hx(OPT3['d'])}.",
      say=f"מי שהתחיל מ-PC קיבל {hs(OPT3['c'])}, ומי שהרחיב באפסים קיבל {hs(OPT3['d'])}.", do=show("r3-x-c", "r3-x-d"), hold=0.5),
], stage=st.card("m-1", "ex", "החיסור = 0 ← Zero = 1")
         + st.card("m-2", "ex", "Branch = 1 ו-Zero = 1 ← PCSrc = 1")
         + st.card("m-3", "ex", f"{hx(IMM, 4)} = −4 ← −4 · 4 = −16")
         + st.card("m-4", "rule", f"🔑 {hx(PC + 4)} − 16 = {hx(TARGET)}"),
   panel=STEM3 + st.options("r3", OPTS3))

recap = Scene("recap", "סיכום", [
    Q("לסיכום: בשאלת שלבים, שואלים אם יש חישוב, זיכרון נתונים וכתיבה לאוגר כללי.", do=show("s-1")),
    Q("באותות בקרה משווים כל אות לטבלה. X מתאים לכל ערך, ואות אחד שגוי פוסל.", do=show("s-2")),
    Q("ובהסתעפות: Zero וגם Branch נותנים PCSrc, והיעד הוא PC+4 ועוד ה-immediate כפול ארבע. בהצלחה במבחן.", do=show("s-3"), hold=0.6),
], stage=dp.strip("s"),
   panel=st.card("s-1", "rule", "🔑 ALU? Memory? Write-Back לאוגר כללי?")
         + st.card("s-2", "rule", "🔑 מול הטבלה: X = כל ערך")
         + st.card("s-3", "rule", "🔑 PCSrc = Branch AND Zero · יעד = PC+4 + sext(imm)·4"))

VIDEO = Video("D07", "datapath", "בוס: שאלות מבחן אמיתיות", [title, q1, q2a, q2b, q3, recap], bank={})
dp.check_says(VIDEO)

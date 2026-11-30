# -*- coding: utf-8 -*-
"""D01 · חמשת השלבים של פקודה — video script (build: tools/video/vid.py D01).

Source: courses/datapath/C01.js (goal: which of the five stages each kind of instruction goes through).
Exam part: an original question in exam style (bank={}). Every datapath-stage question of the bank (bge, xori, jr, jal,
jalr, brifz, beqal, blt, ...) is a quiz or boss item of this course, so none is used; the new instruction `ldpc rt`
(rt = PC+4) is mine: no ALU (PC+4 comes from the separate adder), no Memory, Write-Back to rt.
Avoided on purpose: the C01 quiz items (the stage sets of lw, sw, add, j) are never stated for those instructions; the
worked examples are `ori` (an ALU instruction with an immediate) and `bne` (a branch). The memory and jump classes
are only named as "apply the same three questions". Every stage set below comes from w_datapath.stages_of, which is
asserted against the lesson table of C01.
"""
from vid import Scene, Video, show, hide
import stage as st
import w_datapath as dp
from w_datapath import Q, ltr
import w_mips_enc as mx

# ---------------------------------------------------------------- numbers (verified)
assert dp.STAGES == ["Fetch", "Decode", "ALU", "Memory", "Write-Back"]
ORI = "ori $t0, $t1, 0x0F"
assert 0x30 | 0x0F == 0x3F == 63 and 0x30 == 48 and 0x0F == 15
ORI_ST = dp.stages_of(alu=1, mem=0, wb=1)
BNE_ST = dp.stages_of(alu=1, mem=0, wb=0)
assert ORI_ST == ["Fetch", "Decode", "ALU", "Write-Back"] and BNE_ST == ["Fetch", "Decode", "ALU"]
assert 5 + 5 == 10 and 5 != 9                                    # bne example values: $s0 = 5, $s1 = 9 differ

LDPC = "ldpc rt"
LDPC_ST = dp.stages_of(alu=0, mem=0, wb=1)                       # PC+4 from the separate adder; rt is written
assert LDPC_ST == ["Fetch", "Decode", "Write-Back"]
OPTS = {"a": LDPC_ST, "b": dp.stages_of(1, 0, 1), "c": dp.stages_of(1, 0, 0), "d": dp.stages_of(0, 0, 0)}
assert len({tuple(v) for v in OPTS.values()}) == 4

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    Q("בסרטון הזה נכיר את חמשת השלבים שדרכם עוברת פקודה במעבד."),
    Q("נלמד שלוש שאלות שמסדרות לכל פקודה את השלבים שלה, ונתרגל על שתי פקודות."),
    Q("ובסוף נפתור שאלה בסגנון מבחן, עם המלכודת שלה.", hold=0.4),
], stage='<div class="kicker">D01 · נתיב נתונים ובקרה</div><h1>חמשת השלבים של פקודה</h1>'
         '<p>לדעת אילו שלבים כל פקודה עוברת במעבד Single Cycle.</p>', layout="title")

idea = Scene("idea", "חמישה שלבים", [
    Q("במעבד שבנינו, שנקרא Single Cycle, כל פקודה מתבצעת במחזור שעון אחד."),
    Q("בתוך המחזור הזה היא עוברת עד חמישה שלבים, תמיד באותו סדר.", do=show("i-d-0", "i-d-1", "i-d-2", "i-d-3", "i-d-4")),
    Q("שלב ראשון, Fetch: קוראים את הפקודה מזיכרון הפקודות, בכתובת שמחזיק ה-PC.", do=show("i-on-0")),
    Q("את הכתובת של הפקודה הבאה, PC+4, מחשב מחבר נפרד. הוא לא ה-ALU.", do=show("c-add")),
    Q("שלב שני, Decode: יחידת הבקרה מפענחת את ה-opcode, וקובץ האוגרים קורא את rs ואת rt.",
      do=hide("i-on-0") + show("i-on-1")),
    Q("שלב שלישי, ALU: מחשבים. פעולה אריתמטית או לוגית, חישוב כתובת, או השוואה.", do=hide("i-on-1") + show("i-on-2")),
    Q("שלב רביעי, Memory: קוראים מזיכרון הנתונים או כותבים אליו.", do=hide("i-on-2") + show("i-on-3")),
    Q("ושלב חמישי, Write-Back: כותבים את התוצאה לקובץ האוגרים.", do=hide("i-on-3") + show("i-on-4")),
    Q("שימו לב: Fetch ו-Decode מתבצעים בכל פקודה. ההבדל בין פקודות הוא בשלושת האחרונים.",
      do=hide("i-on-4") + show("i-on-0", "i-on-1", "c-all"), hold=0.4),
], stage=dp.strip("i"),
   panel=st.card("c-add", "plain", "PC+4 ← מחבר נפרד, לא ה-ALU")
         + st.card("c-all", "rule", "🔑 Fetch ו-Decode: בכל פקודה"))

three = Scene("three", "שלוש שאלות", [
    Q("איך קובעים את השלבים של פקודה? שואלים שלוש שאלות, לפי הסדר."),
    Q("שאלה ראשונה: האם צריך לחשב או להשוות משהו? אם כן, ALU.", do=show("t-1")),
    Q("אבל ערך שעובר כמו שהוא, בלי חישוב, לא צריך ALU. גם PC+4 לא, כי יש לו מחבר משלו.", do=show("t-1b")),
    Q("שאלה שנייה: האם ניגשים לזיכרון הנתונים, לקריאה או לכתיבה? אם כן, Memory.", do=show("t-2")),
    Q("ושאלה שלישית: האם נכתב ערך לאחד האוגרים הכלליים? אם כן, Write-Back.", do=show("t-3")),
    Q("וכאן המלכודת. כתיבה ל-PC איננה Write-Back, כי ה-PC אינו אחד האוגרים הכלליים.", do=show("t-trap"), hold=0.4),
], stage=dp.strip("th"),
   panel=st.card("t-1", "rule", "🔑 ① חישוב או השוואה? ← ALU")
         + st.card("t-1b", "plain", "ערך שעובר כמו שהוא, ו-PC+4: בלי ALU")
         + st.card("t-2", "rule", "🔑 ② גישה לזיכרון הנתונים? ← Memory")
         + st.card("t-3", "rule", "🔑 ③ כתיבה לאוגר כללי? ← Write-Back")
         + st.card("t-trap", "trap", "⚠️ כתיבה ל-PC אינה Write-Back"))

ex1 = Scene("ex1", "דוגמה: פקודה עם קבוע", [
    Q("נתחיל בפקודה ori, שמחשבת or בין אוגר לקבוע.", do=show("o-ins")),
    Q("שתי הראשונות תמיד: Fetch ו-Decode. קוראים את הפקודה, וקוראים את האוגר ואת הקבוע.",
      do=show("o-on-0", "o-on-1", "o-d-0", "o-d-1")),
    Q("האם צריך לחשב? כן. ה-ALU מבצע or בין האוגר לקבוע.", do=show("o-on-2", "x-1")),
    Q("למשל, האוגר מחזיק ארבעים ושמונה, והקבוע הוא חמש עשרה: התוצאה היא שישים ושלוש.",
      say="למשל, האוגר מחזיק ארבעים ושמונה, והקבוע הוא חמש עשרה: התוצאה היא שישים ושלוש.", do=show("x-2")),
    Q("האם ניגשים לזיכרון הנתונים? לא. אין כאן קריאה וכתיבה של זיכרון.", do=show("o-no-3", "x-3")),
    Q("והאם נכתב ערך לאוגר? כן. התוצאה נכתבת לאוגר היעד, וזה Write-Back.", do=show("o-on-4", "x-4")),
    Q("לכן ori עוברת: Fetch, Decode, ALU ו-Write-Back. ארבעה שלבים, בלי Memory.",
      say="לכן אוֹרִי עוברת: Fetch, Decode, ALU ו-Write-Back. ארבעה שלבים, בלי Memory.", do=show("x-5"), hold=0.4),
], stage=dp.strip("o", ins=mx.code(ORI)),
   panel=st.card("x-1", "ex", "ALU: חישוב ← כן")
         + st.card("x-2", "plain", "$48 \\;|\\; 15 = 63$")
         + st.card("x-3", "ex", "Memory: זיכרון נתונים ← לא")
         + st.card("x-4", "ex", "Write-Back: כתיבה לאוגר ← כן")
         + st.card("x-5", "rule", f"🔑 {ltr(dp.stages_text(ORI_ST))}"))

ex2 = Scene("ex2", "דוגמה: הסתעפות", [
    Q("עכשיו הסתעפות: bne, שקופצת אם שני האוגרים שונים.", do=show("b-ins")),
    Q("שוב, Fetch ו-Decode. קוראים את הפקודה ואת שני האוגרים.", do=show("b-on-0", "b-on-1", "b-d-0", "b-d-1")),
    Q("האם צריך להשוות? כן, כדי להחליט אם לקפוץ. ה-ALU מחסר, ובודק אם התוצאה אפס.", do=show("b-on-2", "y-1")),
    Q("אם למשל האוגרים מחזיקים חמש ותשע, ההפרש אינו אפס, ולכן קופצים.", do=show("y-2")),
    Q("האם ניגשים לזיכרון הנתונים? לא.", do=show("b-no-3", "y-3")),
    Q("והאם נכתב ערך לאוגר כללי? גם לא. הפקודה משנה רק את ה-PC.", do=show("b-no-4", "y-4")),
    Q("וכתיבה ל-PC אינה Write-Back. לכן: Fetch, Decode ו-ALU, ותו לא.", do=show("y-5"), hold=0.4),
], stage=dp.strip("b", ins=mx.code("bne $s0, $s1, label")),
   panel=st.card("y-1", "ex", "ALU: השוואה ← כן")
         + st.card("y-2", "plain", "$5 - 9 = -4 \\ne 0$")
         + st.card("y-3", "ex", "Memory ← לא")
         + st.card("y-4", "trap", "⚠️ Write-Back ← לא: כתיבה ל-PC אינה Write-Back")
         + st.card("y-5", "rule", f"🔑 {ltr(dp.stages_text(BNE_ST))}"))

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>הוספנו למעבד ה-Single Cycle פקודה חדשה, '
        f'{mx.code(LDPC)}, ששומרת באוגר rt את הערך PC+4. אילו שלבים מתבצעים בה?</div>')
exam = Scene("exam", "שאלה בסגנון מבחן", [
    Q("שאלה בסגנון מבחן. הוספנו פקודה חדשה, ldpc rt, ששומרת באוגר rt את PC+4. אילו שלבים היא עוברת?",
      do=show("q-opts", "e-ins")),
    Q("Fetch ו-Decode: בכל פקודה, אז הם בפנים.", do=show("e-on-0", "e-on-1")),
    Q("ALU: האם צריך לחשב? את PC+4 כבר חישב המחבר הנפרד, ב-Fetch. אין חישוב נוסף, ולכן אין ALU.",
      do=show("e-no-2", "z-1")),
    Q("Memory: הפקודה לא קוראת ולא כותבת בזיכרון הנתונים.", do=show("e-no-3", "z-2")),
    Q("Write-Back: הערך נכתב לאוגר rt, שהוא אוגר כללי. כן.", do=show("e-on-4", "z-3")),
    Q("מי שסימן ALU חשב שאת PC+4 מחשב ה-ALU. זו הטעות הנפוצה.", do=show("q-x-b")),
    Q("ומי שבחר רק ב-ALU, או רק ב-Fetch ו-Decode, שכח שהתוצאה נכתבת לאוגר.", do=show("q-x-c", "q-x-d")),
    Q("התשובה: Fetch, Decode ו-Write-Back.", do=show("q-ok-a"), hold=0.5),
], stage=dp.strip("e", ins=mx.code(LDPC))
         + st.card("z-1", "trap", "⚠️ PC+4 ← מחבר נפרד, לא ALU")
         + st.card("z-2", "plain", "Memory ← לא")
         + st.card("z-3", "ex", "Write-Back ← כן, ל-rt"),
   panel=STEM + st.options("q", dp.stage_opts(list(OPTS.items()))))

recap = Scene("recap", "סיכום", [
    Q("לסיכום: Fetch ו-Decode מתבצעים בכל פקודה.", do=show("r-1")),
    Q("ALU, אם מחשבים או משווים. Memory, אם ניגשים לזיכרון הנתונים. Write-Back, אם כותבים לאוגר כללי.", do=show("r-2")),
    Q("כתיבה ל-PC איננה Write-Back, ו-PC+4 לא עובר דרך ה-ALU. נתראה בשלב הבא.", do=show("r-3"), hold=0.6),
], stage=dp.strip("r"),
   panel=st.card("r-1", "rule", "🔑 Fetch + Decode: תמיד")
         + st.card("r-2", "plain", "ALU ← חישוב או השוואה<br>Memory ← זיכרון נתונים<br>Write-Back ← אוגר כללי")
         + st.card("r-3", "trap", "⚠️ כתיבה ל-PC ≠ Write-Back"))

VIDEO = Video("D01", "datapath", "חמשת השלבים של פקודה", [title, idea, three, ex1, ex2, exam, recap], bank={})
dp.check_says(VIDEO)

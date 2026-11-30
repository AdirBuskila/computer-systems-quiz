# -*- coding: utf-8 -*-
"""D02 · פקודה חדשה: אילו שלבים? — video script (build: tools/video/vid.py D02).

Source: courses/datapath/C02.js (goal: decide the stages of an instruction you have never seen, with three questions).
Exam part: an original question in exam style (bank={}): the new instruction `push rt` ($sp = $sp - 4, then rt is written
to memory at the new $sp). Every bank item on new-instruction stages (bge, xori, jr, jal, jalr, brifz, beqal, blt) is a
quiz or boss item of this course, so none is used.
Avoided on purpose: the C02 quiz instructions (slti, jr, jal, brifz, beqal) and the boss ones (blt, jalr, bge, xori) are
never worked; the lesson's own bltz example is not repeated either. Worked examples: `bgtz rs, label` (a branch that
compares with zero) and `swpc imm(rs)` (stores PC+4 into memory at rs+imm). The link rule is stated in general only.
Every stage set comes from w_datapath.stages_of (asserted against the C01 lesson table).
"""
from vid import Scene, Video, show, hide
import stage as st
import w_datapath as dp
from w_datapath import Q, ltr
import w_mips_enc as mx

BGTZ = "bgtz $s0, label"
BGTZ_ST = dp.stages_of(alu=1, mem=0, wb=0)
SWPC = "swpc 8($s1)"
SWPC_ST = dp.stages_of(alu=1, mem=1, wb=0)
assert BGTZ_ST == ["Fetch", "Decode", "ALU"] and SWPC_ST == ["Fetch", "Decode", "ALU", "Memory"]
assert 0x00400100 + 4 == 0x00400104                              # swpc at 0x00400100 stores 0x00400104
assert (0x10010000 + 8) == 0x10010008                            # the address: $s1 + 8

PUSH = "push rt"
OPTS = {"a": dp.stages_of(1, 1, 1), "b": dp.stages_of(1, 1, 0), "c": dp.stages_of(0, 1, 1), "d": dp.stages_of(1, 0, 1)}
assert len({tuple(v) for v in OPTS.values()}) == 4
# $sp = $sp - 4 needs the ALU; the same result is the memory address; $sp is a general register, so Write-Back
SP0 = 0x7FFFEFFC
assert SP0 - 4 == 0x7FFFEFF8

title = Scene("title", "", [
    Q("בסרטון הזה נלמד לקבוע את השלבים של פקודה שלא ראיתם אף פעם."),
    Q("במבחן מתארים פקודה חדשה במילים, ושואלים אילו שלבים היא עוברת. נראה איך עונים בשלוש שאלות."),
    Q("ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">D02 · נתיב נתונים ובקרה</div><h1>פקודה חדשה: אילו שלבים?</h1>'
         '<p>לקבוע אילו שלבים פקודה לא מוכרת צריכה, בשלוש שאלות.</p>', layout="title")

idea = Scene("idea", "שלוש שאלות", [
    Q("במבחן מתארים פקודה חדשה במילים. קודם כל, מה שמים לב אליו? ש-Fetch ו-Decode מתבצעים בכל פקודה.", do=show("i-on-0", "i-on-1")),
    Q("אחר כך שואלים שלוש שאלות על מה שהפקודה עושה. ראשונה: האם יש חישוב או השוואה?", do=show("c-1")),
    Q("ערך שעובר כמו שהוא, למשל כתובת שעוברת מאוגר ל-PC, לא צריך ALU. גם PC+4 לא, כי המחבר שלו נפרד.", do=show("c-1b")),
    Q("שנייה: האם הפקודה קוראת מזיכרון הנתונים או כותבת אליו?", do=show("c-2")),
    Q("שלישית: האם היא כותבת ערך לאחד האוגרים הכלליים?", do=show("c-3")),
    Q(f"אוגר כללי הוא כל אחד משלושים ושניים האוגרים, גם {mx.R('31')}, שמחזיק כתובת חזרה.",
      do=show("c-3b")),
    Q("וכתיבה ל-PC לא נחשבת. היא לא Write-Back.", do=show("c-4"), hold=0.4),
], stage=dp.strip("i"),
   panel=st.card("c-1", "rule", "🔑 ① חישוב או השוואה? ← ALU")
         + st.card("c-1b", "plain", "ערך שעובר כמו שהוא, ו-PC+4: בלי ALU")
         + st.card("c-2", "rule", "🔑 ② זיכרון נתונים? ← Memory")
         + st.card("c-3", "rule", "🔑 ③ כתיבה לאוגר כללי? ← Write-Back")
         + st.card("c-3b", "plain", f"גם כתיבה ל-{mx.r('31')} היא Write-Back")
         + st.card("c-4", "trap", "⚠️ כתיבה ל-PC אינה Write-Back"))

ex1 = Scene("ex1", "דוגמה: השוואה לאפס", [
    Q("נניח שהוסיפו פקודה, bgtz: אם האוגר גדול מאפס, קופצים לתווית. אחרת ממשיכים לפקודה הבאה.",
      do=show("a-ins")),
    Q("Fetch ו-Decode, כמו תמיד.", do=show("a-on-0", "a-on-1")),
    Q("שאלה ראשונה: האם יש השוואה? כן, צריך לבדוק אם האוגר גדול מאפס. זה ALU.", do=show("a-on-2", "p-1")),
    Q("שאלה שנייה: זיכרון נתונים? הפקודה לא נוגעת בו.", do=show("a-no-3", "p-2")),
    Q("שאלה שלישית: כותבים לאוגר כללי? לא. הפקודה רק בוחרת מה יהיה ה-PC הבא.", do=show("a-no-4", "p-3")),
    Q("לכן: Fetch, Decode ו-ALU.", do=show("p-4"), hold=0.4),
], stage=dp.strip("a", ins=mx.code(BGTZ)),
   panel=st.card("p-1", "ex", "① השוואה לאפס ← ALU")
         + st.card("p-2", "ex", "② זיכרון נתונים ← לא")
         + st.card("p-3", "trap", "⚠️ ③ אוגר כללי ← לא (רק ה-PC משתנה)")
         + st.card("p-4", "rule", f"🔑 {ltr(dp.stages_text(BGTZ_ST))}"))

ex2 = Scene("ex2", "דוגמה: כתיבה לזיכרון", [
    Q("פקודה חדשה נוספת: swpc, שכותבת לזיכרון הנתונים את הערך PC+4, בכתובת שהיא האוגר ועוד קבוע.",
      say="פקודה חדשה נוספת: אֶס דַּבְּלְיוּ פִּי סִי, שכותבת לזיכרון הנתונים את הערך פִּי סִי ועוד ארבע, בכתובת שהיא האוגר ועוד קבוע.",
      do=show("s-ins")),
    Q("Fetch ו-Decode. קוראים את האוגר ואת הקבוע.", do=show("s-on-0", "s-on-1")),
    Q("האם יש חישוב? כן. כדי לדעת לאן לכתוב, ה-ALU מחבר את האוגר לקבוע. את PC+4 עצמו מחשב המחבר הנפרד.",
      do=show("s-on-2", "q-1")),
    Q("האם ניגשים לזיכרון הנתונים? כן, כותבים אליו.", do=show("s-on-3", "q-2")),
    Q("והאם כותבים לאוגר כללי? לא. הערך הולך לזיכרון, לא לאוגר.", do=show("s-no-4", "q-3")),
    Q("לכן: Fetch, Decode, ALU ו-Memory. אין Write-Back.", do=show("q-4"), hold=0.4),
], stage=dp.strip("s", ins=mx.code(SWPC)),
   panel=st.card("q-1", "ex", "① כתובת = אוגר + קבוע ← ALU")
         + st.card("q-2", "ex", "② כתיבה לזיכרון ← Memory")
         + st.card("q-3", "ex", "③ אוגר כללי ← לא")
         + st.card("q-4", "rule", f"🔑 {ltr(dp.stages_text(SWPC_ST))}"))

trap = Scene("trap", "קופצת וגם שומרת", [
    Q("עוד מקרה שכדאי להכיר: פקודות link. הן קופצות, וגם שומרות כתובת חזרה באוגר."),
    Q("שימו לב לשני חלקים בנפרד. הקפיצה משנה את ה-PC, וזה לא Write-Back.", do=show("k-1")),
    Q(f"אבל שמירת PC+4 באוגר {mx.R('31')} היא כתיבה לאוגר כללי, וזה כן Write-Back.", do=show("k-2")),
    Q("ובדרך כלל אין צורך ב-ALU, כי PC+4 כבר מחושב, והיעד נלקח מהפקודה או מאוגר.", do=show("k-3")),
    Q("לכן פקודה שקופצת וגם שומרת מוסיפה Write-Back, ולא מוסיפה ALU, אם אין בה גם השוואה.", do=show("k-4"), hold=0.4),
], stage=dp.strip("k"),
   panel=st.card("k-1", "plain", "קפיצה ← כתיבה ל-PC ← לא Write-Back")
         + st.card("k-2", "ex", f"שמירת PC+4 ב-{mx.r('31')} ← Write-Back")
         + st.card("k-3", "plain", "PC+4 ויעד מוכנים ← בלי ALU")
         + st.card("k-4", "rule", "🔑 קפיצה + שמירה = Write-Back, בלי ALU (אם אין השוואה)"))

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>הוספנו למעבד פקודה חדשה, '
        f'{mx.code(PUSH)}. היא מקטינה את {mx.r("sp")} ב-4, ואז כותבת את rt לזיכרון הנתונים '
        f'בכתובת החדשה שב-{mx.r("sp")}. אילו שלבים מתבצעים בה?</div>')
exam = Scene("exam", "שאלה בסגנון מבחן", [
    Q(f"שאלה בסגנון מבחן. פקודה חדשה, push rt: מקטינה את {mx.R('sp')} בארבע, וכותבת את rt לזיכרון בכתובת החדשה.",
      do=show("q-opts", "e-ins")),
    Q("Fetch ו-Decode: בכל פקודה.", do=show("e-on-0", "e-on-1")),
    Q(f"ALU? כן. ההקטנה של {mx.R('sp')} בארבע היא חישוב, והתוצאה גם משמשת ככתובת.", do=show("e-on-2", "z-1")),
    Q("Memory? כן, כותבים את rt לזיכרון הנתונים.", do=show("e-on-3", "z-2")),
    Q(f"Write-Back? גם כן. {mx.R('sp')} הוא אוגר כללי, והערך החדש שלו נכתב אליו.", do=show("e-on-4", "z-3")),
    Q(f"מי שבחר בלי Write-Back חשב על כתיבה לזיכרון בלבד. הוא שכח ש{mx.R('sp')} עצמו משתנה.", do=show("q-x-b")),
    Q("ומי שוויתר על Memory או על ALU פספס חלק מהפקודה.", do=show("q-x-c", "q-x-d")),
    Q("התשובה: כל חמשת השלבים.", do=show("q-ok-a"), hold=0.5),
], stage=dp.strip("e", ins=mx.code(PUSH))
         + st.card("z-1", "ex", f"ALU: {mx.r('sp')} − 4, והתוצאה היא הכתובת")
         + st.card("z-2", "ex", "Memory: כותבים את rt")
         + st.card("z-3", "trap", f"⚠️ Write-Back: גם {mx.r('sp')} משתנה"),
   panel=STEM + st.options("q", dp.stage_opts(list(OPTS.items()))))

recap = Scene("recap", "סיכום", [
    Q("לסיכום: Fetch ו-Decode תמיד. אחר כך שלוש שאלות: חישוב או השוואה, זיכרון נתונים, כתיבה לאוגר כללי.", do=show("r-1")),
    Q("ערך שעובר כמו שהוא, ו-PC+4, לא צריכים ALU.", do=show("r-2")),
    Q("כתיבה ל-PC אינה Write-Back, אבל שמירת PC+4 באוגר היא כן. נתראה בשלב הבא.", do=show("r-3"), hold=0.6),
], stage=dp.strip("r"),
   panel=st.card("r-1", "rule", "🔑 ① חישוב/השוואה ② זיכרון נתונים ③ אוגר כללי")
         + st.card("r-2", "plain", "ערך שעובר כמו שהוא ← בלי ALU")
         + st.card("r-3", "trap", f"⚠️ PC ≠ Write-Back, אבל {mx.r('31')} = Write-Back"))

VIDEO = Video("D02", "datapath", "פקודה חדשה: אילו שלבים?", [title, idea, ex1, ex2, trap, exam, recap], bank={})
dp.check_says(VIDEO)

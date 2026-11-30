# -*- coding: utf-8 -*-
"""M07 · lui, ori ו-addi — video script (build: tools/video/vid.py M07).

Source: courses/mips_enc/C07.js (lesson + goal: what a register holds after a lui / ori / addi sequence).
Exam anchor: 22B-B-Q2 (lui $5,0x1818; addi 0x8181 twice -> 0x18170302), no guided quiz uses it; not a twin of the
quiz items 23B-B-Q2 (C07) or 24A-A-Q2 (boss); 24B-A-Q2 (= 23B-B-Q2) is avoided as the plan says.
Worked examples (constants apart from every C07 quiz/lesson constant; results checked fresh):
  lui $t1, 0x2A5C ; ori  $t1, $t1, 0xB07E -> 0x2A5CB07E   (and the same with addi -> 0x2A5BB07E)
  lui $s0, 0x0731 ; addi $s0, $s0, 0x9F40 -> 0x07309F40   (lui 0x0732 gives 0x07319F40)
Every register value is computed by running the course checker's executor (mips.run_asm) and asserted.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_mips_enc as mx

r, R, code = mx.r, mx.R, mx.code
run = mx.mips.run_asm

# ---------------------------------------------------------------- numbers (verified)
assert run(["lui $t1, 0x2A5C"])[9] == 0x2A5C0000
assert run(["lui $t1, 0x2A5C", "ori $t1, $t1, 0xB07E"])[9] == 0x2A5CB07E
assert run(["lui $t1, 0x2A5C", "addi $t1, $t1, 0xB07E"])[9] == 0x2A5BB07E
assert 0xB07E >> 15 == 1 and (0x2A5C0000 + 0xFFFFB07E) & mx.M32 == 0x2A5BB07E
assert run(["lui $s0, 0x0731", "addi $s0, $s0, 0x9F40"])[16] == 0x07309F40 == (0x07310000 + 0xFFFF9F40) & mx.M32
assert run(["lui $s0, 0x0732", "addi $s0, $s0, 0x9F40"])[16] == 0x07319F40
assert run(["addi $s0, $zero, 0x9F40"])[16] == 0xFFFF9F40
WORDS_SHOWN = [0x2A5C0000, 0x2A5CB07E, 0x2A5BB07E, 0x07310000, 0x07309F40, 0x07319F40, 0xFFFF9F40, 0xFFFFB07E]
mx.assert_fresh(*WORDS_SHOWN)

Q = BANK["22B-B-Q2"]
assert Q["correctId"] == "a" and "0x1818" in Q["question"] and Q["question"].count("0x8181") == 2
SEQ = ["lui $5, 0x1818", "addi $5, $5, 0x8181", "addi $5, $5, 0x8181"]
S1, S2, S3 = (run(SEQ[:k])[5] for k in (1, 2, 3))
assert (S1, S2, S3) == (0x18180000, 0x18178181, 0x18170302)
assert 0x8181 + 0x8181 == 0x10302 and (0x1818 - 2 + 1) == 0x1817                      # two -1's, one carry
OV = {o["id"]: int(o["value"], 16) for o in Q["options"]}
assert OV["a"] == S3 and OV["c"] == 0x17180302 and OV["d"] == 0x18170202
assert ((0x1818 - 2) << 16 | 0x0302) == 0x18160302 and ((0x1818 + 1) << 16 | 0x0302) == 0x18190302
assert not {0x18160302, 0x18190302} & set(OV.values())
OPTS = [(o["id"], mx.bank_opt(o["value"].replace("0X", "0x"))) for o in Q["options"]]

# ---------------------------------------------------------------- figures
mono = lambda s: f'<span class="mono">{s}</span>'
hv = lambda w: mono(f'0x<b>{w >> 16:04X}</b>{w & 0xFFFF:04X}')
T1 = mx.table("t1", ["פקודה", f"{r('t1')} אחרי"],
              [[code("lui $t1, 0x2A5C"), hv(0x2A5C0000)], [code("ori $t1, $t1, 0xB07E"), hv(0x2A5CB07E)]])
T2 = mx.table("t2", ["פקודה", f"{r('s0')} אחרי"],
              [[code("lui $s0, 0x0731"), hv(0x07310000)], [code("addi $s0, $s0, 0x9F40"), hv(0x07309F40)]])
TX = mx.table("tx", ["פקודה", f"{r('5')} אחרי"], [[code(s), hv(v)] for s, v in zip(SEQ, (S1, S2, S3))])

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נעקוב אחרי אוגר, בזמן שטוענים לתוכו קבוע של שלושים ושניים ביטים."),
    P("נראה מה עושות lui, ori ו-addi, ולמה addi לפעמים מקטינה את החצי העליון באחת.",
      say="נראה מה עושות אֶל יוּ אַיי, אוֹר אַיי ואַדִּי, ולמה אַדִּי לפעמים מקטינה את החצי העליון באחת."),
    P("ובסוף נפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">M07 · קידוד פקודות MIPS</div><h1>lui, ori ו-addi</h1>'
         '<p>לחשב מה נשאר באוגר אחרי רצף lui/ori/addi.</p>', layout="title")

idea = Scene("idea", "שלוש פקודות, שתי הרחבות", [
    P("ל-immediate יש רק שישה עשר ביטים, אבל אוגר הוא שלושים ושניים. לכן טוענים קבוע גדול בשני חלקים.",
      say="לאִימִידְיֵאט יש רק שישה עשר ביטים, אבל אוגר הוא שלושים ושניים. לכן טוענים קבוע גדול בשני חלקים."),
    P("lui שמה את הקבוע בחצי העליון של האוגר, ואפסים בחצי התחתון.",
      say="אֶל יוּ אַיי שמה את הקבוע בחצי העליון של האוגר, ואפסים בחצי התחתון.", do=show("i-1")),
    P("ori מרחיבה את הקבוע שלה באפסים, לשלושים ושניים ביטים, ואז עושה OR.",
      say="אוֹר אַיי מרחיבה את הקבוע שלה באפסים, לשלושים ושניים ביטים, ואז עושה אוֹר.", do=show("i-2")),
    P("addi מרחיבה בסימן. אם הביט העליון של הקבוע דולק, שישה עשר הביטים העליונים נהיים אחדות.",
      say="אַדִּי מרחיבה בסימן. אם הביט העליון של הקבוע דולק, שישה עשר הביטים העליונים נהיים אחדות.", do=show("i-3")),
    P("כלומר, addi עם קבוע שמתחיל בשמונה עד $\\mathtt{F}$ מוסיפה מספר שלילי.",
      say="כלומר, אַדִּי עם קבוע שמתחיל בשמונה עד אֶף מוסיפה מספר שלילי.", do=show("i-4")),
    P("ובחצי העליון זה נראה כך: הוא קטן באחת.", do=show("i-5"), hold=0.4),
], stage='<div class="me-stack">'
         + st.card("i-1", "plain", f"{code('lui')}: ‏imm ← חצי עליון, 0 ← חצי תחתון")
         + st.card("i-2", "plain", f"{code('ori')}: ‏$\\mathtt{{0x9F40}} \\to \\mathtt{{0x00009F40}}$")
         + st.card("i-3", "plain", f"{code('addi')}: ‏$\\mathtt{{0x9F40}} \\to \\mathtt{{0xFFFF9F40}}$")
         + "</div>",
   panel=st.card("i-4", "rule", "🔑 addi עם imm של 8 עד F: מוסיפה שלילי")
         + st.card("i-5", "trap", "⚠️ ואז החצי העליון קטן ב-1"))

ex1 = Scene("ex1", "lui ואחריה ori", [
    P(f"נתחיל: lui {R('t1')}, $\\mathtt{{0x2A5C}}$.",
      say="נתחיל: אֶל יוּ אַיי טִי אחת, הֶקְסָה שתיים אֵיי חמש סִי.", do=show("t1-row-0")),
    P("t אחת הוא עכשיו $\\mathtt{0x2A5C0000}$: הקבוע למעלה, אפסים למטה.",
      say="טִי אחת הוא עכשיו הֶקְסָה שתיים אֵיי חמש סִי ואחריו ארבעה אפסים: הקבוע למעלה, אפסים למטה."),
    P("ואז ori עם $\\mathtt{0xB07E}$. ori מרחיבה באפסים, אז החצי העליון של הקבוע הוא אפס.",
      say="ואז אוֹר אַיי עם הֶקְסָה בִּי אפס שבע אִי. אוֹר אַיי מרחיבה באפסים, אז החצי העליון של הקבוע הוא אפס.",
      do=show("a-1")),
    P("OR עם אפסים משאיר את החצי העליון כמו שהוא. והחצי התחתון היה אפס, אז הוא נהיה $\\mathtt{B07E}$.",
      say="אוֹר עם אפסים משאיר את החצי העליון כמו שהוא. והחצי התחתון היה אפס, אז הוא נהיה בִּי אפס שבע אִי.",
      do=show("t1-row-1")),
    P("התוצאה: $\\mathtt{0x2A5CB07E}$. בדיוק שני החצאים שכתבנו.", do=show("a-w"), hold=0.3),
    P("ומה אם היינו כותבים addi במקום ori? $\\mathtt{B07E}$ מתחיל ב-$\\mathtt{B}$, כלומר הביט העליון דולק.",
      say="ומה אם היינו כותבים אַדִּי במקום אוֹר אַיי? בִּי אפס שבע אִי מתחיל בבִּי, כלומר הביט העליון דולק.",
      do=show("a-2")),
    P("addi הייתה מוסיפה $\\mathtt{0xFFFFB07E}$, ומקבלים $\\mathtt{0x2A5BB07E}$. החצי העליון קטן באחת.",
      say="אַדִּי הייתה מוסיפה אֶף אֶף אֶף אֶף בִּי אפס שבע אִי, ומקבלים שתיים אֵיי חמש בִּי, בִּי אפס שבע אִי. החצי העליון קטן באחת.",
      do=show("a-3"), hold=0.5),
], stage='<div class="me-stack">' + T1 + "</div>",
   panel=st.card("a-1", "plain", "$\\mathtt{0xB07E} \\to \\mathtt{0x0000B07E}$")
         + st.card("a-w", "ex", "$\\mathtt{0x2A5CB07E}$")
         + st.card("a-2", "trap", "⚠️ עם addi: ‏$\\mathtt{0xB07E} \\to \\mathtt{0xFFFFB07E}$")
         + st.card("a-3", "plain", "$\\mathtt{0x2A5C0000} + \\mathtt{0xFFFFB07E}$<br>$= \\mathtt{0x2A5BB07E}$"))

ex2 = Scene("ex2", "lui ואחריה addi", [
    P(f"עכשיו addi באמת: lui {R('s0')}, $\\mathtt{{0x0731}}$, ואז addi עם $\\mathtt{{0x9F40}}$.",
      say="עכשיו אַדִּי באמת: אֶל יוּ אַיי אֶס אפס, הֶקְסָה אפס שבע שלוש אחת, ואז אַדִּי עם הֶקְסָה תשע אֶף ארבע אפס.",
      do=show("t2-row-0")),
    P("אחרי lui, s אפס הוא $\\mathtt{0x07310000}$.",
      say="אחרי אֶל יוּ אַיי, אֶס אפס הוא הֶקְסָה אפס שבע שלוש אחת ואחריו ארבעה אפסים."),
    P("$\\mathtt{9F40}$ מתחיל בתשע, אז addi מרחיבה אותו ל-$\\mathtt{0xFFFF9F40}$.",
      say="תשע אֶף ארבע אפס מתחיל בתשע, אז אַדִּי מרחיבה אותו לאֶף אֶף אֶף אֶף תשע אֶף ארבע אפס.", do=show("b-1")),
    P("מחברים. החצי התחתון: אפס ועוד $\\mathtt{9F40}$, אין נשא.",
      say="מחברים. החצי התחתון: אפס ועוד תשע אֶף ארבע אפס, אין נשא.", do=show("b-2")),
    P("החצי העליון: $\\mathtt{0731}$ ועוד $\\mathtt{FFFF}$. להוסיף $\\mathtt{FFFF}$ זה כמו להחסיר אחת: $\\mathtt{0730}$.",
      say="החצי העליון: אפס שבע שלוש אחת ועוד אֶף אֶף אֶף אֶף. להוסיף אֶף אֶף אֶף אֶף זה כמו להחסיר אחת: אפס שבע שלוש אפס.",
      do=show("b-3")),
    P("התוצאה: $\\mathtt{0x07309F40}$.", do=show("t2-row-1")),
    P("ואם רצינו לקבל בדיוק $\\mathtt{0x07319F40}$ עם addi? צריך lui גדולה באחת, $\\mathtt{0x0732}$, כדי לפצות.",
      say="ואם רצינו לקבל בדיוק אפס שבע שלוש אחת, תשע אֶף ארבע אפס, עם אַדִּי? צריך אֶל יוּ אַיי גדולה באחת, אפס שבע שלוש שתיים, כדי לפצות.",
      do=show("b-4"), hold=0.5),
], stage='<div class="me-stack">' + T2 + "</div>",
   panel=st.card("b-1", "plain", "$\\mathtt{0x9F40} \\to \\mathtt{0xFFFF9F40}$")
         + st.card("b-2", "plain", "תחתון: $\\mathtt{0x0000} + \\mathtt{0x9F40} = \\mathtt{0x9F40}$")
         + st.card("b-3", "rule", "🔑 עליון: $+\\mathtt{0xFFFF}$ = פחות 1")
         + st.card("b-4", "trap", "⚠️ כדי לקבל $\\mathtt{0x07319F40}$: ‏lui ‏$\\mathtt{0x0732}$"))

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>מה יהיה באוגר {r("5")} אחרי ביצוע הפקודות שבטבלה?</div>')
exam = Scene("exam", "שאלה ממבחן", [
    P(f"שאלה ממבחן: lui {R('5')}, $\\mathtt{{0x1818}}$, ואחריה פעמיים addi עם $\\mathtt{{0x8181}}$. מה נשאר באוגר?",
      say="שאלה ממבחן: אֶל יוּ אַיי לדוֹלָר חמש, הֶקְסָה אחת שמונה אחת שמונה, ואחריה פעמיים אַדִּי עם הֶקְסָה שמונה אחת שמונה אחת. מה נשאר באוגר?",
      do=show("q-opts")),
    P("אחרי lui: $\\mathtt{0x18180000}$.", say="אחרי אֶל יוּ אַיי: אחת שמונה אחת שמונה ואחריו ארבעה אפסים.",
      do=show("tx-row-0")),
    P("$\\mathtt{8181}$ מתחיל בשמונה, אז כל addi מוסיפה $\\mathtt{0xFFFF8181}$.",
      say="שמונה אחת שמונה אחת מתחיל בשמונה, אז כל אַדִּי מוסיפה אֶף אֶף אֶף אֶף שמונה אחת שמונה אחת.", do=show("x-1")),
    P("addi ראשונה: למטה $\\mathtt{8181}$, ולמעלה פחות אחת: $\\mathtt{0x18178181}$.",
      say="אַדִּי ראשונה: למטה שמונה אחת שמונה אחת, ולמעלה פחות אחת: אחת שמונה אחת שבע, שמונה אחת שמונה אחת.",
      do=show("tx-row-1")),
    P("addi שנייה. קודם החצי התחתון: $\\mathtt{8181}$ ועוד $\\mathtt{8181}$ זה $\\mathtt{10302}$.",
      say="אַדִּי שנייה. קודם החצי התחתון: שמונה אחת שמונה אחת ועוד שמונה אחת שמונה אחת זה אחת אפס שלוש אפס שתיים.",
      do=show("x-2")),
    P("נשארים $\\mathtt{0302}$, ויש נשא של אחת לחצי העליון.",
      say="נשארים אפס שלוש אפס שתיים, ויש נשא של אחת לחצי העליון.", do=show("x-3")),
    P("החצי העליון: פחות אחת בגלל ההרחבה, ועוד אחת בגלל הנשא. נשאר $\\mathtt{1817}$.",
      say="החצי העליון: פחות אחת בגלל ההרחבה, ועוד אחת בגלל הנשא. נשאר אחת שמונה אחת שבע.", do=show("x-4", "tx-row-2")),
    P("התשובה: $\\mathtt{0x18170302}$.", do=show("q-ok-a")),
    P("מי ששכח את הנשא קיבל $\\mathtt{1816}$ למעלה, ומי ששכח את ההרחבה קיבל $\\mathtt{1819}$. אף אחד מהם לא ברשימה, וזה סימן טוב.",
      say="מי ששכח את הנשא קיבל אחת שמונה אחת שש למעלה, ומי ששכח את ההרחבה קיבל אחת שמונה אחת תשע. אף אחד מהם לא ברשימה, וזה סימן טוב.",
      do=show(*[f"q-x-{k}" for k in "bcdef"]), hold=0.5),
], stage='<div class="me-stack">' + TX
         + st.card("x-1", "plain", "$\\mathtt{0x8181} \\to \\mathtt{0xFFFF8181}$")
         + st.card("x-2", "plain", "$\\mathtt{0x8181} + \\mathtt{0x8181} = \\mathtt{0x10302}$")
         + st.card("x-3", "plain", "תחתון $\\mathtt{0x0302}$, נשא 1")
         + st.card("x-4", "ex", "עליון: $\\mathtt{0x1817} - 1 + 1 = \\mathtt{0x1817}$") + "</div>",
   panel=STEM + st.options("q", OPTS))

recap = Scene("recap", "סיכום", [
    P("לסיכום: lui כותבת את החצי העליון ומאפסת את התחתון.",
      say="לסיכום: אֶל יוּ אַיי כותבת את החצי העליון ומאפסת את התחתון.", do=show("r-1")),
    P("ori מרחיבה באפסים, ולכן לא נוגעת בחצי העליון.",
      say="אוֹר אַיי מרחיבה באפסים, ולכן לא נוגעת בחצי העליון.", do=show("r-2")),
    P("addi מרחיבה בסימן: קבוע שמתחיל בשמונה עד $\\mathtt{F}$ מוריד אחת מהחצי העליון. ואל תשכחו נשא. נתראה בשלב הבא.",
      say="אַדִּי מרחיבה בסימן: קבוע שמתחיל בשמונה עד אֶף מוריד אחת מהחצי העליון. ואל תשכחו נשא. נתראה בשלב הבא.",
      do=show("r-3"), hold=0.6),
], stage='<div class="me-stack">' + T1.replace('id="t1', 'id="u1').replace('class="h"', 'class=""') + "</div>",
   panel=st.card("r-1", "rule", "🔑 lui: חצי עליון, תחתון = 0")
         + st.card("r-2", "plain", "ori: הרחבה באפסים")
         + st.card("r-3", "trap", "⚠️ addi עם 8 עד F: העליון פחות 1, ובודקים נשא"))

VIDEO = Video("M07", "mips_enc", "lui, ori ו-addi", [title, idea, ex1, ex2, exam, recap], bank={"22B-B-Q2": "a"})
mx.check_says(VIDEO)

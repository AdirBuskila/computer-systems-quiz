# -*- coding: utf-8 -*-
"""M05 · פענוח פקודות I — video script (build: tools/video/vid.py M05).

Source: courses/mips_enc/C05.js (lesson + goal: decode an I word by its op, and read the immediate right).
Exam anchor: 23A-A-Q19 (0x231CC024 -> addi $gp, $t8, 0xC024), no guided quiz uses it; no twin among the quiz items
(24A-A-Q19 is 0x22CBFDE1, 24B-A-Q19 / 23A-B-Q19 are ori words). Its options are written with the immediate in hex,
so the answer turns on op and on the rs/rt order; the signed value -16348 is mentioned, never needed.
Worked examples: 0x20B2FF9C (addi $s2, $a1, -100) and 0x360C9C40 (ori $t4, $s0, 40000), both fresh against every
quiz word/instruction. The op ranges of the lesson are taught as a rule; the quiz item C05-Q6 (which instruction
starts with 8F) is not worked: only the addi and ori ranges are shown. Every field is decoded by the course checker.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_mips_enc as mx

r, R, code = mx.r, mx.R, mx.code

# ---------------------------------------------------------------- numbers (verified)
W1 = 0x20B2FF9C
F1 = mx.fields(W1)
assert mx.nib(mx.bits(W1)) == "0010 0000 1011 0010 1111 1111 1001 1100"
assert {k: v[0] for k, v in F1.items()} == dict(op=8, rs=5, rt=18, imm=0xFF9C)
assert 0xFF9C >> 15 == 1 and (0xFFFF - 0xFF9C) + 1 == 0x64 == 100 and mx.s16(0xFF9C) == -100
assert mx.disassemble(W1)[2] == "addi $s2, $a1, -100"

W2 = 0x360C9C40
F2 = mx.fields(W2)
assert mx.nib(mx.bits(W2)) == "0011 0110 0000 1100 1001 1100 0100 0000"
assert {k: v[0] for k, v in F2.items()} == dict(op=13, rs=16, rt=12, imm=0x9C40)
assert 0x9C40 == 9 * 4096 + 12 * 256 + 4 * 16 == 40000 and mx.s16(0x9C40) == -25536
assert mx.disassemble(W2)[2] == "ori $t4, $s0, 40000"
mx.assert_fresh(W1, W2)
assert all(x >> 2 == 8 for x in (0x20, 0x21, 0x22, 0x23)) and all(x >> 2 == 13 for x in (0x34, 0x35, 0x36, 0x37))

Q = BANK["23A-A-Q19"]
WX = 0x231CC024
assert Q["correctId"] == "a" and "0x231CC024" in Q["question"]
FX = mx.fields(WX)
assert mx.nib(mx.bits(WX)) == "0010 0011 0001 1100 1100 0000 0010 0100"
assert {k: v[0] for k, v in FX.items()} == dict(op=8, rs=24, rt=28, imm=0xC024)
assert mx.disassemble(WX)[2] == f"addi $gp, $t8, {mx.s16(0xC024)}" and mx.s16(0xC024) == -16348
OV = {o["id"]: o["value"].strip("`") for o in Q["options"]}
assert OV["a"] == "addi $gp, $t8, 0xC024" and OV["d"] == "addi $t8, $gp, 0xC024"
assert all(OV[k].split()[0] in ("and", "sub", "add", "xor") for k in "bcef")
OPTS = [(o["id"], mx.bank_opt(o["value"])) for o in Q["options"]]

# ---------------------------------------------------------------- figures
NAMES = list(dict(mx.FMT["I"]))
NIB = lambda p: [f"{p}-n-{k}" for k in range(8)]
HEXD = lambda p: [f"{p}-h-{k}" for k in range(8)]
BAND = lambda p: [f"{p}-f-{n}" for n in NAMES] + [f"{p}-l-{n}" for n in NAMES]
OT = mx.table("ot", ["op", "פקודה", "imm", "שתי ספרות ראשונות"],
              [["8", code("addi"), "עם סימן", '<span class="mono">20 – 23</span>'],
               ["13", code("ori"), "בלי סימן", '<span class="mono">34 – 37</span>'],
               ["35", code("lw"), "עם סימן", "–"], ["43", code("sw"), "עם סימן", "–"]], hidden=False)

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נפענח פקודות I: ממילה בהקסה לפקודה עם מספר קבוע.",
      say="בסרטון הזה נפענח פקודות אַיי: ממילה בהקסה לפקודה עם מספר קבוע."),
    P("נראה איך op קובע את הפקודה, ואיך קוראים את ה-immediate: לפעמים עם סימן, ולפעמים בלי.",
      say="נראה איך האוֹפְּקוֹד קובע את הפקודה, ואיך קוראים את האִימִידְיֵאט: לפעמים עם סימן, ולפעמים בלי."),
    P("ובסוף נפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">M05 · קידוד פקודות MIPS</div><h1>פענוח פקודות I</h1>'
         '<p>לפענח מילת I לפי ה-op, ולקרוא את ה-immediate נכון.</p>', layout="title")

idea = Scene("idea", "op קובע", [
    P("בפקודת I, ששת הביטים הראשונים הם op, והוא לבדו קובע איזו פקודה זו.",
      say="בפקודת אַיי, ששת הביטים הראשונים הם האוֹפְּקוֹד, והוא לבדו קובע איזו פקודה זו.", do=show("i-1")),
    P("שתי ספרות הקסה הן שמונה ביטים: שישה של op, ועוד שניים שכבר שייכים ל-rs.",
      say="שתי ספרות הקסה הן שמונה ביטים: שישה של האוֹפְּקוֹד, ועוד שניים שכבר שייכים לאָר אֶס.", do=show("i-2")),
    P("לכן addi יכולה להתחיל בעשרים, עשרים ואחת, עשרים ושתיים או עשרים ושלוש. כולן op שמונה.",
      say="לכן אַדִּי יכולה להתחיל בשתיים אפס, שתיים אחת, שתיים שתיים או שתיים שלוש. כולן אוֹפְּקוֹד שמונה.",
      do=show("i-3")),
    P("אחרי op מפרקים לחמש, חמש ושש עשרה, וכותבים קודם את rt, היעד.",
      say="אחרי האוֹפְּקוֹד מפרקים לחמש, חמש ושש עשרה, וכותבים קודם את אָר טִי, היעד.", do=show("i-4")),
    P("וה-immediate: ב-addi, lw ו-sw הוא מספר עם סימן. אם הביט העליון שלו דולק, הוא שלילי.",
      say="והאִימִידְיֵאט: באַדִּי, לוֹד וֶורְד וסְטוֹר וֶורְד הוא מספר עם סימן. אם הביט העליון שלו דולק, הוא שלילי.",
      do=show("i-5")),
    P("ב-ori הוא בלי סימן, תמיד חיובי. אותם ביטים, ערך אחר.",
      say="באוֹר אַיי הוא בלי סימן, תמיד חיובי. אותם ביטים, ערך אחר.", do=show("i-6"), hold=0.4),
], stage=OT,
   panel=st.card("i-1", "rule", "🔑 op (6 ביטים) קובע את הפקודה")
         + st.card("i-2", "plain", "2 ספרות = 6 ביטי op + 2 ביטים של rs")
         + st.card("i-3", "plain", "op = 8 ← ספרות 20 עד 23")
         + st.card("i-4", "trap", "⚠️ 6/5/5/16, וכותבים rt ראשון")
         + st.card("i-5", "plain", "addi, lw, sw: עם סימן")
         + st.card("i-6", "plain", "ori: בלי סימן"))

ex1 = Scene("ex1", "addi עם immediate שלילי", [
    P("נפענח את $\\mathtt{0x20B2FF9C}$.", do=show(*HEXD("w1"))),
    P("שתיים אפס: אפס אפס אחת אפס, אפס אפס אפס אפס.", do=show("w1-n-0", "w1-n-1")),
    P("ששת הביטים הראשונים הם $001000$, שמונה. זו addi.",
      say="ששת הביטים הראשונים הם אפס אפס אחת אפס אפס אפס, שמונה. זו אַדִּי.",
      do=show(*NIB("w1"), *BAND("w1"), "w1-v-op", "a-1")),
    P("rs הוא $00101$, חמש, כלומר a אחת. rt הוא $10010$, שמונה עשרה, כלומר s שתיים.",
      say="אָר אֶס הוא אפס אפס אחת אפס אחת, חמש, כלומר אֵיי אחת. אָר טִי הוא אחת אפס אפס אחת אפס, שמונה עשרה, כלומר אֶס שתיים.",
      do=show("w1-v-rs", "w1-v-rt", "a-2")),
    P("ה-immediate הוא ארבע הספרות האחרונות: $\\mathtt{0xFF9C}$.",
      say="האִימִידְיֵאט הוא ארבע הספרות האחרונות: הֶקְסָה אֶף אֶף תשע סִי.", do=show("w1-r-imm")),
    P("הספרה הראשונה שלו היא $\\mathtt{F}$, כלומר הביט העליון דולק. ב-addi זה אומר: מספר שלילי.",
      say="הספרה הראשונה שלו היא אֶף, כלומר הביט העליון דולק. באַדִּי זה אומר: מספר שלילי.", do=show("a-3")),
    P("כדי לדעת איזה, עושים את אותו טריק: $\\mathtt{F}$ פחות כל ספרה, ועוד אחת.",
      say="כדי לדעת איזה, עושים את אותו טריק: אֶף פחות כל ספרה, ועוד אחת."),
    P("$\\mathtt{FF9C}$ הופך ל-$\\mathtt{0063}$, ועוד אחת $\\mathtt{0064}$, שזה מאה. אז ה-immediate הוא מינוס מאה.",
      say="אֶף אֶף תשע סִי הופך לאפס אפס שש שלוש, ועוד אחת אפס אפס שש ארבע, שזה מאה. אז האִימִידְיֵאט הוא מינוס מאה.",
      do=hide("w1-r-imm") + show("a-4", "w1-v-imm")),
    P(f"התשובה: addi {R('s2')}, {R('a1')}, מינוס מאה.", say="התשובה: אַדִּי אֶס שתיים, אֵיי אחת, מינוס מאה.",
      do=show("a-w"), hold=0.5),
], stage='<div class="me-stack">' + mx.word("w1", W1, "I", {"op": "8", "rs": "5", "rt": "18", "imm": "-100"}) + "</div>",
   panel=st.card("a-1", "plain", "op = 8 ← <b>addi</b>")
         + st.card("a-2", "plain", f'<span dir="ltr" style="unicode-bidi:isolate">' + f"rs = 5 → {r('a1')} · rt = 18 → {r('s2')}" + "</span>")
         + st.card("a-3", "rule", "🔑 imm מתחיל ב-8 עד F: שלילי (ב-addi)")
         + st.card("a-4", "plain", "$\\mathtt{0xFF9C} \\to \\mathtt{0x0063} \\to \\mathtt{0x0064} = 100$")
         + st.card("a-w", "ex", code("addi $s2, $a1, -100")))

ex2 = Scene("ex2", "ori: בלי סימן", [
    P("עכשיו $\\mathtt{0x360C9C40}$.", do=show(*HEXD("w2"))),
    P("שלוש שש: הביטים הראשונים $001101$, שלוש עשרה. זו ori.",
      say="שלוש שש: הביטים הראשונים אפס אפס אחת אחת אפס אחת, שלוש עשרה. זו אוֹר אַיי.",
      do=show(*NIB("w2"), *BAND("w2"), "w2-v-op", "b-1")),
    P("rs הוא $10000$, שש עשרה, s אפס. rt הוא $01100$, שתים עשרה, t ארבע.",
      say="אָר אֶס הוא אחת ואחריו ארבעה אפסים, שש עשרה, אֶס אפס. אָר טִי הוא אפס אחת אחת אפס אפס, שתים עשרה, טִי ארבע.",
      do=show("w2-v-rs", "w2-v-rt", "b-2")),
    P("ה-immediate הוא $\\mathtt{0x9C40}$. גם כאן הביט העליון דולק.",
      say="האִימִידְיֵאט הוא הֶקְסָה תשע סִי ארבע אפס. גם כאן הביט העליון דולק.", do=show("w2-r-imm")),
    P("אבל ori לא מתייחסת לסימן. לכן זה פשוט מספר חיובי.",
      say="אבל אוֹר אַיי לא מתייחסת לסימן. לכן זה פשוט מספר חיובי.", do=show("b-3")),
    P("תשע כפול ארבעת אלפים תשעים ושש, ועוד שתים עשרה כפול מאתיים חמישים ושש, ועוד ארבע כפול שש עשרה: ארבעים אלף.",
      do=hide("w2-r-imm") + show("b-4", "w2-v-imm")),
    P(f"התשובה: ori {R('t4')}, {R('s0')}, ארבעים אלף.", say="התשובה: אוֹר אַיי טִי ארבע, אֶס אפס, ארבעים אלף.",
      do=show("b-w")),
    P("מי שקרא את אותם ביטים עם סימן היה מקבל מספר שלילי, וטועה.", do=show("b-t"), hold=0.5),
], stage='<div class="me-stack">' + mx.word("w2", W2, "I", {"op": "13", "rs": "16", "rt": "12", "imm": "40000"}) + "</div>",
   panel=st.card("b-1", "plain", "op = 13 ← <b>ori</b>")
         + st.card("b-2", "plain", f'<span dir="ltr" style="unicode-bidi:isolate">' + f"rs = 16 → {r('s0')} · rt = 12 → {r('t4')}" + "</span>")
         + st.card("b-3", "rule", "🔑 ori: ה-imm תמיד חיובי")
         + st.card("b-4", "plain", "$9 \\cdot 4096 + 12 \\cdot 256 + 4 \\cdot 16 = 40000$")
         + st.card("b-w", "ex", code("ori $t4, $s0, 40000"))
         + st.card("b-t", "trap", "⚠️ עם סימן היה יוצא שלילי: לא ב-ori"))

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>'
        f'הפקודה {code("0x231CC024")} בשפת מכונה היא בעצם פקודת האסמבלי:</div>')
exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: איזו פקודה היא $\\mathtt{0x231CC024}$?", do=show("q-opts", *HEXD("wx"))),
    P("שתיים שלוש בהתחלה. זה בטווח של addi, ובאמת ששת הביטים הראשונים הם שמונה.",
      say="שתיים שלוש בהתחלה. זה בטווח של אַדִּי, ובאמת ששת הביטים הראשונים הם שמונה.",
      do=show(*NIB("wx"), *BAND("wx"), "wx-v-op")),
    P("זה פוסל מיד את and, sub, add ו-xor. כולן פקודות R, שמתחילות באפס.",
      say="זה פוסל מיד את אֶנְד, סַאבּ, אַד ואֶקְס אוֹר. כולן פקודות אָר, שמתחילות באפס.",
      do=show("q-x-b", "q-x-c", "q-x-e", "q-x-f")),
    P("נשארו שתי אפשרויות של addi, שנבדלות רק בסדר של האוגרים. אז נקרא את rs ואת rt.",
      say="נשארו שתי אפשרויות של אַדִּי, שנבדלות רק בסדר של האוגרים. אז נקרא את אָר אֶס ואת אָר טִי."),
    P("rs הוא $11000$, עשרים וארבע: t שמונה. rt הוא $11100$, עשרים ושמונה: gp.",
      say="אָר אֶס הוא אחת אחת אפס אפס אפס, עשרים וארבע: טִי שמונה. אָר טִי הוא אחת אחת אחת אפס אפס, עשרים ושמונה: גִ'י פִּי.",
      do=show("wx-v-rs", "wx-v-rt")),
    P("rt הוא היעד ונכתב ראשון. לכן: addi gp, t שמונה, והקבוע.",
      say="אָר טִי הוא היעד ונכתב ראשון. לכן: אַדִּי גִ'י פִּי, טִי שמונה, והקבוע.", do=show("q-ok-a", "q-x-d")),
    P("הקבוע כתוב באפשרויות בהקסה, $\\mathtt{0xC024}$. כי הביט העליון שלו דולק, ב-addi הוא בעצם שלילי.",
      say="הקבוע כתוב באפשרויות בהקסה, הֶקְסָה סִי אפס שתיים ארבע. כי הביט העליון שלו דולק, באַדִּי הוא בעצם שלילי.",
      do=show("wx-v-imm")),
    P("אבל כאן לא צריך את הערך שלו: כל ההבדל בין שתי האפשרויות הוא הסדר של gp ו-t שמונה.",
      say="אבל כאן לא צריך את הערך שלו: כל ההבדל בין שתי האפשרויות הוא הסדר של גִ'י פִּי וטִי שמונה.", hold=0.5),
], stage='<div class="me-stack">' + mx.word("wx", WX, "I", {"op": "8", "rs": "24", "rt": "28", "imm": "0xC024"}) + "</div>",
   panel=STEM + st.options("q", OPTS))

recap = Scene("recap", "סיכום", [
    P("לסיכום: op קובע את הפקודה. שתי הספרות הראשונות כבר מספיקות כדי לזהות אותו.",
      say="לסיכום: האוֹפְּקוֹד קובע את הפקודה. שתי הספרות הראשונות כבר מספיקות כדי לזהות אותו.", do=show("r-1")),
    P("אחר כך חמש, חמש, שש עשרה, ו-rt נכתב ראשון.",
      say="אחר כך חמש, חמש, שש עשרה, ואָר טִי נכתב ראשון.", do=show("r-2")),
    P("ב-addi, lw ו-sw ה-immediate עם סימן. ב-ori בלי. נתראה בשלב הבא.",
      say="באַדִּי, לוֹד וֶורְד וסְטוֹר וֶורְד האִימִידְיֵאט עם סימן. באוֹר אַיי בלי. נתראה בשלב הבא.",
      do=show("r-3"), hold=0.6),
], stage=OT.replace('id="ot"', 'id="ot2"'),
   panel=st.card("r-1", "rule", "🔑 op קובע את הפקודה")
         + st.card("r-2", "trap", "⚠️ 6/5/5/16, ‏rt נכתב ראשון")
         + st.card("r-3", "rule", "🔑 addi/lw/sw: עם סימן · ori: בלי"))

VIDEO = Video("M05", "mips_enc", "פענוח פקודות I", [title, idea, ex1, ex2, exam, recap], bank={"23A-A-Q19": "a"})
mx.check_says(VIDEO)

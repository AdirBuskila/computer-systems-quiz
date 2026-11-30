# -*- coding: utf-8 -*-
"""M08 · מבחן מסכם — boss walkthrough (build: tools/video/vid.py M08).

Source: courses/mips_enc/C08.js (boss: exam-size encode/decode questions). Three real exam questions, none a quiz or
boss item of this course:
  25A-A-Q17  sw $fp -> array[4] with $t6 = &array[0]  -> sw $fp, 16($t6) = 0xADDE0010
  23B-B-Q19  0x13DDF02A -> beq $fp, $sp, -4054
  23A-A-Q2   lui $3,0x1248; addi 0xFFFF; addi 0x1248; addi 0x8421 -> 0x12479668
VIDEO_PLAN.md proposed 25A-A-Q19 (0x1795FFBF), but that word is exactly the answer of the C06 quiz item 23A-B-Q17
(bne $gp,$s5,loop), so decoding it would answer a quiz question: replaced by 23B-B-Q19 (the plan's M06 alternative).
25A-A-Q17 is close in idea to mips_enc-C04-Q6 (array[5], answer 20($t6)) but asks a different element and the encoding;
it does not give that item's answer. Every word/value is computed by the course checker and asserted.
"""
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_mips_enc as mx

r, R, code = mx.r, mx.R, mx.code
run = mx.mips.run_asm
mono = lambda s: f'<span class="mono">{s}</span>'

# ---------------------------------------------------------------- Q1: 25A-A-Q17
Q1 = BANK["25A-A-Q17"]
A1 = "sw $fp, 16($t6)"
W1 = mx.assemble(A1)
assert Q1["correctId"] == "a" and "array[4]" in Q1["question"]
O1 = {o["id"]: int(o["value"], 16) for o in Q1["options"]}
assert O1["a"] == W1 == 0xADDE0010 and 4 * 4 == 16 == 0x10
assert {k: v[0] for k, v in mx.fields(W1).items()} == dict(op=43, rs=14, rt=30, imm=16)
assert mx.nib(mx.bits(W1)) == "1010 1101 1101 1110 0000 0000 0001 0000"
assert O1["e"] == mx.assemble("sw $fp, 4($t6)") and O1["c"] & 0xFFFF == 0x16                # index not x4 / "16" as hex
assert O1["f"] == mx.pack("I", op=43, rs=30, rt=14, imm=16) and O1["f"] >> 16 == 0xAFCE      # base and data swapped
OPT1 = [(o["id"], mx.bank_opt(o["value"])) for o in Q1["options"]]

# ---------------------------------------------------------------- Q2: 23B-B-Q19
Q2 = BANK["23B-B-Q19"]
W2 = 0x13DDF02A
assert Q2["correctId"] == "a" and "0x13DDF02A" in Q2["question"]
assert mx.nib(mx.bits(W2)) == "0001 0011 1101 1101 1111 0000 0010 1010"
assert {k: v[0] for k, v in mx.fields(W2).items()} == dict(op=4, rs=30, rt=29, imm=0xF02A)
assert mx.s16(0xF02A) == -4054 and (0xFFFF - 0xF02A) + 1 == 0x0FD6 == 15 * 256 + 13 * 16 + 6 == 4054
assert mx.disassemble(W2)[2] == "beq $fp, $sp, -4054"
O2 = {o["id"]: o["value"].strip("`") for o in Q2["options"]}
assert O2["a"] == "beq $fp, $sp, -4054" and O2["b"] == "beq $sp, $fp, 0xF02A" and O2["c"].startswith("bne")
assert O2["d"].startswith("slt") and O2["e"].startswith("slt") and O2["f"].startswith("ori")
OPT2 = [(o["id"], mx.bank_opt(o["value"])) for o in Q2["options"]]

# ---------------------------------------------------------------- Q3: 23A-A-Q2
Q3 = BANK["23A-A-Q2"]
SEQ = ["lui $3, 0x1248", "addi $3, $3, 0xFFFF", "addi $3, $3, 0x1248", "addi $3, $3, 0x8421"]
VALS = [run(SEQ[:k])[3] for k in range(1, 5)]
assert VALS == [0x12480000, 0x1247FFFF, 0x12481247, 0x12479668]
assert 0xFFFF + 0x1248 == 0x11247 and 0x1247 + 0x8421 == 0x9668 < 0x10000
assert Q3["correctId"] == "a" and {o["id"]: int(o["value"], 16) for o in Q3["options"]}["a"] == VALS[-1]
OPT3 = [(o["id"], mx.bank_opt(o["value"])) for o in Q3["options"]]
hv = lambda w: mono(f'0x<b>{w >> 16:04X}</b>{w & 0xFFFF:04X}')
T3 = mx.table("t3", ["פקודה", f"{r('3')} אחרי"], [[code(s), hv(v)] for s, v in zip(SEQ, VALS)])

LABI = lambda p: [f"{p}-f-{n}" for n in dict(mx.FMT["I"])] + [f"{p}-l-{n}" for n in dict(mx.FMT["I"])]


def stem(q, html):
    return f'<div class="qstem"><span class="qid">{q["id"]}</span>{html}</div>'


# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("זה המבחן המסכם של קידוד פקודות MIPS."),
    P("נפתור שלוש שאלות אמיתיות ממבחנים: קידוד של פקודת זיכרון, פענוח של הסתעפות, ומעקב אחרי אוגר."),
    P("בכל שאלה אותה שיטה: מפרקים לשדות, ממירים לבסיס אחד, ורק אז משווים לאפשרויות.", hold=0.4),
], stage='<div class="kicker">M08 · קידוד פקודות MIPS</div><h1>מבחן מסכם</h1>'
         '<p>לפתור שאלות קידוד ופענוח בגודל מבחן.</p>', layout="title")

q1 = Scene("q1", "שאלה 1: sw למערך", [
    P("שאלה ראשונה: רוצים לכתוב את fp לתוך האיבר הרביעי של מערך מילים. t שש מצביע על תחילת המערך.",
      say="שאלה ראשונה: רוצים לכתוב את אֶף פִּי לתוך האיבר מספר ארבע של מערך מילים. טִי שש מצביע על תחילת המערך.",
      do=show("q1-opts")),
    P("קודם כותבים את הפקודה. כל מילה היא ארבעה בתים, אז האיבר במקום ארבע נמצא ארבע כפול ארבע, שש עשרה בתים מההתחלה.",
      do=show("a-1")),
    P(f"הפקודה: sw {R('fp')}, שש עשרה בסוגריים {R('t6')}.",
      say="הפקודה: סְטוֹר וֶורְד אֶף פִּי, שש עשרה בסוגריים טִי שש.", do=show("a-2")),
    P("op של sw ארבעים ושלוש. הבסיס שבסוגריים, t שש, הוא rs: ארבע עשרה. fp הוא rt: שלושים.",
      say="האוֹפְּקוֹד של סְטוֹר וֶורְד ארבעים ושלוש. הבסיס שבסוגריים, טִי שש, הוא אָר אֶס: ארבע עשרה. אֶף פִּי הוא אָר טִי: שלושים.",
      do=show(*LABI("w1"), "w1-v-op", "w1-v-rs", "w1-v-rt", "w1-fb-op", "w1-fb-rs", "w1-fb-rt")),
    P("מקבצים: $\\mathtt{ADDE}$. זה פוסל את כל האפשרויות שמתחילות ב-$\\mathtt{AFCE}$, שבהן הבסיס והנתון התחלפו.",
      say="מקבצים: אֵיי דִּי דִּי אִי. זה פוסל את כל האפשרויות שמתחילות באֵיי אֶף סִי אִי, שבהן הבסיס והנתון התחלפו.",
      do=show("w1-ns", *[f"w1-h-{k}" for k in range(4)], "q1-x-b", "q1-x-d", "q1-x-f")),
    P("ה-immediate: שש עשרה בהקסה הוא $\\mathtt{0x0010}$.",
      say="האִימִידְיֵאט: שש עשרה בהקסה הוא הֶקְסָה אפס אפס אחת אפס.",
      do=show("w1-v-imm", "w1-fb-imm", *[f"w1-h-{k}" for k in range(4, 8)], "q1-ok-a")),
    P("שתי מלכודות: $\\mathtt{0004}$ שכח להכפיל בארבע, ו-$\\mathtt{0016}$ כתב שש עשרה עשרוני כאילו היה הקסה.",
      say="שתי מלכודות: אפס אפס אפס ארבע שכח להכפיל בארבע, ואפס אפס אחת שש כתב שש עשרה עשרוני כאילו היה הקסה.",
      do=show("q1-x-c", "q1-x-e"), hold=0.5),
], stage='<div class="me-stack">' + st.card("a-1", "plain", "array[4] ← $4 \\cdot 4 = 16$ בתים")
         + st.card("a-2", "ex", code(A1))
         + mx.word("w1", W1, "I", {"op": "43", "rs": "14", "rt": "30", "imm": "16 = 0x0010"}) + "</div>",
   panel=stem(Q1, f"{code('sw $fp, array[4]')}, ‏{r('t6')} = &amp;array[0]. מהו התרגום לשפת מכונה?")
         + st.options("q1", OPT1))

q2 = Scene("q2", "שאלה 2: פענוח הסתעפות", [
    P("שאלה שנייה: איזו פקודה היא $\\mathtt{0x13DDF02A}$?", do=show("q2-opts", *[f"w2-h-{k}" for k in range(8)])),
    P("אחת שלוש: $00010011$. ששת הביטים הראשונים הם ארבע, op של beq.",
      say="אחת שלוש: אפס אפס אפס אחת, אפס אפס אחת אחת. ששת הביטים הראשונים הם ארבע, האוֹפְּקוֹד של בִּי אִי קְיוּ.",
      do=show(*[f"w2-n-{k}" for k in range(8)], *LABI("w2"), "w2-v-op")),
    P("op אינו אפס, אז זו לא slt. ואינו חמש או שלוש עשרה, אז זו לא bne ולא ori.",
      say="האוֹפְּקוֹד אינו אפס, אז זו לא אֶס אֶל טִי. ואינו חמש או שלוש עשרה, אז זו לא בִּי אֶן אִי ולא אוֹר אַיי.",
      do=show("q2-x-c", "q2-x-d", "q2-x-e", "q2-x-f")),
    P("rs הוא $11110$, שלושים: fp. rt הוא $11101$, עשרים ותשע: sp.",
      say="אָר אֶס הוא אחת אחת אחת אחת אפס, שלושים: אֶף פִּי. אָר טִי הוא אחת אחת אחת אפס אחת, עשרים ותשע: אֶס פִּי.",
      do=show("w2-v-rs", "w2-v-rt")),
    P("בהסתעפות rs נכתב ראשון: beq fp, sp. האפשרות שמתחילה ב-sp הפכה את הסדר.",
      say="בהסתעפות אָר אֶס נכתב ראשון: בִּי אִי קְיוּ אֶף פִּי, אֶס פִּי. האפשרות שמתחילה באֶס פִּי הפכה את הסדר.",
      do=show("q2-x-b")),
    P("וה-immediate, $\\mathtt{F02A}$, עם סימן. $\\mathtt{F}$ פחות כל ספרה: $\\mathtt{0FD5}$, ועוד אחת: $\\mathtt{0FD6}$.",
      say="והאִימִידְיֵאט, אֶף אפס שתיים אֵיי, עם סימן. אֶף פחות כל ספרה: אפס אֶף דִּי חמש, ועוד אחת: אפס אֶף דִּי שש.",
      do=show("b-1")),
    P("זה ארבעת אלפים חמישים וארבע, אז ה-immediate מינוס ארבעת אלפים חמישים וארבע.",
      say="זה ארבעת אלפים חמישים וארבע, אז האִימִידְיֵאט מינוס ארבעת אלפים חמישים וארבע.",
      do=show("w2-v-imm", "q2-ok-a"), hold=0.5),
], stage='<div class="me-stack">' + mx.word("w2", W2, "I", {"op": "4", "rs": "30", "rt": "29", "imm": "-4054"})
         + st.card("b-1", "plain", "$\\mathtt{0xF02A} \\to \\mathtt{0x0FD5} \\to \\mathtt{0x0FD6} = 4054$") + "</div>",
   panel=stem(Q2, f"הפקודה {code('0x13DDF02A')} בשפת מכונה היא בעצם פקודת האסמבלי:") + st.options("q2", OPT2))

q3 = Scene("q3", "שאלה 3: מעקב אחרי אוגר", [
    P(f"שאלה שלישית: lui ואחריה שלוש פקודות addi על {R('3')}. מה נשאר באוגר?",
      say="שאלה שלישית: אֶל יוּ אַיי ואחריה שלוש פקודות אַדִּי על דוֹלָר שלוש. מה נשאר באוגר?", do=show("q3-opts")),
    P("אחרי lui: $\\mathtt{0x12480000}$.", say="אחרי אֶל יוּ אַיי: אחת שתיים ארבע שמונה ואחריו ארבעה אפסים.",
      do=show("t3-row-0")),
    P("addi עם $\\mathtt{0xFFFF}$: הביט העליון דולק, אז זה מינוס אחת. יוצא $\\mathtt{0x1247FFFF}$.",
      say="אַדִּי עם אֶף אֶף אֶף אֶף: הביט העליון דולק, אז זה מינוס אחת. יוצא אחת שתיים ארבע שבע, אֶף אֶף אֶף אֶף.",
      do=show("t3-row-1")),
    P("addi עם $\\mathtt{0x1248}$: חיובי. למטה $\\mathtt{FFFF}$ ועוד $\\mathtt{1248}$ זה $\\mathtt{11247}$: נשא אחת.",
      say="אַדִּי עם אחת שתיים ארבע שמונה: חיובי. למטה אֶף אֶף אֶף אֶף ועוד אחת שתיים ארבע שמונה זה אחת אחת שתיים ארבע שבע: נשא אחת.",
      do=show("c-1")),
    P("אז למעלה חוזרים ל-$\\mathtt{1248}$, ולמטה $\\mathtt{1247}$.",
      say="אז למעלה חוזרים לאחת שתיים ארבע שמונה, ולמטה אחת שתיים ארבע שבע.", do=show("t3-row-2")),
    P("ואחרונה, $\\mathtt{0x8421}$: מתחיל בשמונה, אז למעלה פחות אחת.",
      say="ואחרונה, שמונה ארבע שתיים אחת: מתחיל בשמונה, אז למעלה פחות אחת.", do=show("c-2")),
    P("למטה $\\mathtt{1247}$ ועוד $\\mathtt{8421}$ זה $\\mathtt{9668}$, בלי נשא. למעלה $\\mathtt{1247}$.",
      say="למטה אחת שתיים ארבע שבע ועוד שמונה ארבע שתיים אחת זה תשע שש שש שמונה, בלי נשא. למעלה אחת שתיים ארבע שבע.",
      do=show("c-3", "t3-row-3")),
    P("התשובה: $\\mathtt{0x12479668}$.", do=show("q3-ok-a"), hold=0.5),
], stage='<div class="me-stack">' + T3
         + st.card("c-1", "plain", "$\\mathtt{0xFFFF} + \\mathtt{0x1248} = \\mathtt{0x11247}$: נשא")
         + st.card("c-2", "plain", "$\\mathtt{0x8421} \\to \\mathtt{0xFFFF8421}$")
         + st.card("c-3", "ex", "$\\mathtt{0x1247} + \\mathtt{0x8421} = \\mathtt{0x9668}$") + "</div>",
   panel=stem(Q3, f"מה יהיה באוגר {r('3')} אחרי ביצוע הפקודות שבטבלה?")
         + st.options("q3", OPT3))

recap = Scene("recap", "סיכום", [
    P("לסיכום הקורס כולו."),
    P("קידוד: ממלאים שדות, ואז מקבצים לרביעיות. בכתיבה היעד ראשון, בקידוד rs ראשון.",
      say="קידוד: ממלאים שדות, ואז מקבצים לרביעיות. בכתיבה היעד ראשון, בקידוד אָר אֶס ראשון.", do=show("r-1")),
    P("פענוח: op קובע, ו-immediate של addi, lw, sw והסתעפויות נקרא עם סימן.",
      say="פענוח: האוֹפְּקוֹד קובע, ואִימִידְיֵאט של אַדִּי, לוֹד וֶורְד, סְטוֹר וֶורְד והסתעפויות נקרא עם סימן.",
      do=show("r-2")),
    P("הסתעפות: מרחק במילים מ-PC ועוד ארבע. ומערך: איבר במקום i נמצא ארבע כפול i בתים מההתחלה.",
      say="הסתעפות: מרחק במילים מפִּי סִי ועוד ארבע. ומערך: איבר במקום אַיי נמצא ארבע כפול אַיי בתים מההתחלה.",
      do=show("r-3")),
    P("וטעינת קבועים: lui למעלה, ori באפסים, addi בסימן ועם נשא. בהצלחה במבחן!",
      say="וטעינת קבועים: אֶל יוּ אַיי למעלה, אוֹר אַיי באפסים, אַדִּי בסימן ועם נשא. בהצלחה במבחן!",
      do=show("r-4"), hold=0.6),
], stage=mx.formats("fr", hidden=False),
   panel=st.card("r-1", "rule", "🔑 כתיבה: יעד ראשון · קידוד: rs, rt (, rd)")
         + st.card("r-2", "plain", "op קובע · imm עם סימן, חוץ מ-ori")
         + st.card("r-3", "plain", "imm = (יעד − (PC+4)) / 4 · array[i] = 4i")
         + st.card("r-4", "trap", "⚠️ addi עם 8 עד F: העליון פחות 1, ובודקים נשא"))

VIDEO = Video("M08", "mips_enc", "מבחן מסכם", [title, q1, q2, q3, recap],
              bank={"25A-A-Q17": "a", "23B-B-Q19": "a", "23A-A-Q2": "a"})
mx.check_says(VIDEO)

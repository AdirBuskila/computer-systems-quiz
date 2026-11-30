# -*- coding: utf-8 -*-
"""T09 · בוס: שאלות מבחן אמיתיות — walkthrough video (build: tools/video/vid.py T09).

Source: courses/mips_trace/C09.js (boss; goal: exam-type questions: trace, translation, missing code).
Exam anchors (none is a quiz/boss id; the boss quiz holds 23B-A-Q13, 23A-A-Q13, 23B-A-Q10, 25A-A-Q10, 22B-A-Q20,
23B-B-Q13, never shown here):
  22B-B-Q10  which translation of a = 5*b - 4*a is WRONG (a in $5, b in $4): every option evaluated symbolically
             (w_mips_trace.lin); only option a changes b. Not a twin of T02's 22A-A-Q10 (other line) or of C02 items.
  24S-A-Q13  which translation of if (b<a) b=2*b; else a=2*a; is WRONG. The question fixes no registers; the bank's
             solution names a and b per option. Checked here for BOTH mappings over a grid with equal values: options
             b, c, d each match the C code under one mapping, option a under neither, so the key does not depend on
             the mapping. Not a twin of 24B-A-Q13 / 22A-A-Q13 (if (a >= b) a=2a; else b=2b), which are quiz/twins.
  23A-A-Q20  missing lines of the pointer loop with (a < *ptr) && (*ptr odd): each option run in the skeleton on
             arrays of non-negative numbers (C's % of a negative odd number is -1, the and-mask says odd: the exam's
             own translation differs from C there, so the check stays on non-negative data); only option a matches.
"""
import itertools, random
from vid import Scene, Video, show, hide, BANK
import stage as st
import w_mips_trace as mt
from w_mips_trace import P, h, ic, lt


def code_of(v, tag="asm"):
    body = v.split(f"```{tag}\n")[1].split("```")[0].strip()
    return "\n".join(" ".join(l.replace(", ", ",").split()) for l in body.split("\n"))


# ---------------------------------------------------------------- Q1 22B-B-Q10: a = 5b - 4a, a in $5, b in $4
Q1 = BANK["22B-B-Q10"]
assert Q1["correctId"] == "a" and "a = 5*b - 4*a" in Q1["question"]
O1 = {o["id"]: code_of(o["value"]) for o in Q1["options"]}
F1 = {k: mt.lin(src, {5: "a", 4: "b"}) for k, src in O1.items()}
fin1 = {k: (mt.form(F[-1][5], ["b", "a"]), mt.form(F[-1][4], ["b", "a"])) for k, F in F1.items()}
assert fin1 == {"a": ("5b − 4a", "4b"), "b": ("5b − 4a", "b"), "c": ("5b − 4a", "b"), "d": ("5b − 4a", "b")}
NOTE1 = {i: mt.form(F1["a"][i + 1][d], ["b", "a"]) for i, d in enumerate((5, 5, 5, 4, 4, 5))}
assert NOTE1 == {0: "2a", 1: "4a", 2: "b − 4a", 3: "2b", 4: "4b", 5: "5b − 4a"}
NOTE1B = {i: mt.form(F1["b"][i + 1][5], ["b", "a"]) for i in range(4)}
assert NOTE1B == {0: "b − a", 1: "2b − 2a", 2: "4b − 4a", 3: "5b − 4a"}
G1 = mt.ogrid("g1", [("c", mt.code_html("g1-c-c", O1["c"], fs=22)),
                     ("a", mt.code_html("g1-c-a", O1["a"], fs=22, notes=NOTE1)),
                     ("b", mt.code_html("g1-c-b", O1["b"], fs=22, notes=NOTE1B)),
                     ("d", mt.code_html("g1-c-d", O1["d"], fs=22))], cols=2,
              notes={"a": h("§4 = b נהרס")})

# ---------------------------------------------------------------- Q2 24S-A-Q13: if (b<a) b=2b; else a=2a;
Q2 = BANK["24S-A-Q13"]
assert Q2["correctId"] == "a" and "if (b<a) b = 2*b;" in Q2["question"]
O2 = {o["id"]: code_of(o["value"]) for o in Q2["options"]}
GR = list(itertools.product((-3, 0, 2, 5), repeat=2))


def c2(a, b):
    return (a, 2 * b) if b < a else (2 * a, b)


def works(src, ra, rb):
    return all((lambda r: (r.R[ra], r.R[rb]))(mt.sim(src, {ra: a, rb: b})) == c2(a, b) for a, b in GR)


MAP = {k: [m for m in ((4, 3), (3, 4)) if works(src, *m)] for k, src in O2.items()}
assert MAP == {"a": [], "b": [(4, 3)], "c": [(3, 4)], "d": [(4, 3)]}
assert c2(5, 5) == (10, 5)
AEQ = mt.sim(O2["a"], {4: 5, 3: 5})                          # option a on a = b = 5 (a in $4): b doubled, wrong
assert (AEQ.R[4], AEQ.R[3]) == (5, 10)
ABIG = mt.sim(O2["a"], {4: 5, 3: 2})                          # b < a: C doubles b; option a doubles a
assert (ABIG.R[4], ABIG.R[3]) == (10, 2)
ABIG2 = mt.sim(O2["a"], {3: 5, 4: 2})                         # other mapping (a in $3): b < a, option a doubles a
assert (ABIG2.R[3], ABIG2.R[4]) == (10, 2)
G2 = mt.ogrid("g2", [(k, mt.code_html(f"g2-c-{k}", O2[k], fs=22)) for k in "dbca"], cols=2,
              notes={"b": "a ב-§4", "c": "a ב-§3", "d": "a ב-§4"})

# ---------------------------------------------------------------- Q3 23A-A-Q20: missing lines, && and odd
Q3 = BANK["23A-A-Q20"]
assert Q3["correctId"] == "a"
raw = Q3["question"].split("```asm\n")[1].split("```")[0]
SK = "\n".join(" ".join(l.split("#")[0].replace(", ", ",").split()) for l in raw.split("\n") if l.split("#")[0].strip())
SK = SK.replace("lp:\n", "lp: ").replace("lb2:", "lb2:")
assert SK.split("\n")[0] == "add $6,$4,$0" and "@@@@@@@" in SK
O3 = {o["id"]: code_of(o["value"]) for o in Q3["options"]}


def c3(arr):
    a = arr[0]
    for x in arr:
        if a < x and x % 2 == 1:
            a = x
    return a


random.seed(7)
TESTS = [[3], [4, 9, 2, 7], [5, 8, 6], [1, 3, 5, 7], [2, 10, 4], [6, 5, 11, 12, 13]] + \
        [[random.randrange(0, 40) for _ in range(random.randrange(1, 7))] for _ in range(60)]


def run3(src, arr):
    try:
        return mt.sim(SK.replace("@@@@@@@", src), {4: 2000, 5: len(arr)}, mt.core.words(2000, arr)).R[7]
    except AssertionError:
        return None


OK3 = [k for k, src in O3.items() if all(run3(src, t) == c3(t) for t in TESTS)]
assert OK3 == ["a"]
WHY3 = {k: next(t for t in TESTS if run3(O3[k], t) != c3(t)) for k in "bcde"}
assert run3(O3["a"], [4, 9, 2, 7]) == 9 and c3([4, 9, 2, 7]) == 9
assert run3(O3["b"], [4, 9, 2, 7]) == 2                        # bne twice: assigns exactly the small even ones
SKL = SK.split("\n")
NOTES3 = {0: "ptr", 1: "a = *ptr", 2: "i = 0", 3: "§9 = 1", 6: "§10 = *ptr", 7: "§11 = (a < *ptr)"}
G3 = mt.ogrid("g3", [(k, mt.code_html(f"g3-c-{k}", O3[k], fs=21)) for k in "cbaed"], cols=2,
              notes={"b": "תנאי הפוך", "c": "השמה הפוכה", "d": "bne ראשון", "e": "השמה הפוכה"})

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("זה השלב האחרון של הקורס: שלוש שאלות אמיתיות ממבחנים."),
    P("תרגום חשבון שגוי, תרגום תנאי שגוי, והשלמת קוד חסר עם שני תנאים."),
    P("בכל אחת נשתמש בשיטה מהשלבים הקודמים, ונבדוק כל אפשרות עד הסוף.", hold=0.4),
], stage='<div class="kicker">T09 · מעקב MIPS ואסמבלי↔C</div><h1>בוס: שאלות מבחן אמיתיות</h1>'
         '<p>מעקב, תרגום והשלמת קוד, בשאלות מהסוג שמופיע במבחן.</p>', layout="title")

STEM1 = (f'<div class="qstem"><span class="qid">{Q1["id"]}</span>מהו תרגום <b>שגוי</b> של '
         + lt("a = 5*b - 4*a;") + "?<br>" + lt("a: §5, b: §4") + '</div>')
q1 = Scene("q1", "תרגום שגוי של חשבון", [
    P("שאלה ראשונה: איזה תרגום של a שווה חמש b פחות ארבע a הוא שגוי? a ב-§5 ו-b ב-§4.",
      say="שאלה ראשונה: איזה תרגום של אֵיי שווה חמש בִּי פחות ארבע אֵיי הוא שגוי? אֵיי בדולר חמש ובִּי בדולר ארבע."),
    P("שימו לב: מחפשים את השגוי. אז מספיק למצוא פגם אחד, אבל צריך לוודא שבשאר אין.", do=show("p1-1")),
    P("הבדיקה המהירה: האם §4 מופיע כיעד? באחת האפשרויות כן, פעמיים, וזה חשוד.", do=show("g1-hl-a"),
      say="הבדיקה המהירה: האם דולר ארבע מופיע כיעד? באחת האפשרויות כן, פעמיים, וזה חשוד."),
    P("נעקוב בה: שתיים a, ארבע a, ואז b פחות ארבע a.", do=show("g1-c-a-n-0", "g1-c-a-n-1", "g1-c-a-n-2"),
      say="נעקוב בה: שתיים אֵיי, ארבע אֵיי, ואז בִּי פחות ארבע אֵיי."),
    P("ואז b מוכפל פעמיים, לארבע b, ומחובר: חמש b פחות ארבע a.", do=show("g1-c-a-n-3", "g1-c-a-n-4", "g1-c-a-n-5"),
      say="ואז בִּי מוכפל פעמיים, לארבע בִּי, ומחובר: חמש בִּי פחות ארבע אֵיי."),
    P("התוצאה ב-a נכונה, אבל b הפך לארבע b. התרגום משנה את b, ולכן הוא שגוי.", do=hide("g1-hl-a") + show("g1-n-a", "g1-ok-a"),
      say="התוצאה באֵיי נכונה, אבל בִּי הפך לארבע בִּי. התרגום משנה את בִּי, ולכן הוא שגוי."),
    P("ונוודא שהשאר נכונים. האפשרות שמתחילה בחיסור: b פחות a, הכפלה פעמיים, ועוד b. חמש b פחות ארבע a.",
      do=show("g1-c-b-n-0", "g1-c-b-n-1", "g1-c-b-n-2", "g1-c-b-n-3"),
      say="ונוודא שהשאר נכונים. האפשרות שמתחילה בחיסור: בִּי פחות אֵיי, הכפלה פעמיים, ועוד בִּי. חמש בִּי פחות ארבע אֵיי."),
    P("זה הטריק מהשלב השני: מחסרים לפני שמכפילים, בכוונה. ובשתי האחרות §4 רק נקרא, והתוצאה נכונה.", do=show("p1-2"),
      say="זה הטריק מהשלב השני: מחסרים לפני שמכפילים, בכוונה. ובשתי האחרות דולר ארבע רק נקרא, והתוצאה נכונה.",
      hold=0.5),
], stage=G1,
   panel=STEM1 + st.card("p1-1", "rule", "🔑 מחפשים שגוי: פגם אחד מספיק")
         + st.card("p1-2", "ex", lt("5b − 4a = 4(b − a) + b")))

STEM2 = (f'<div class="qstem"><span class="qid">{Q2["id"]}</span>איזה תרגום <b>אינו נכון</b>?</div>'
         + mt.cbox("q2c", "if (b < a) b = 2*b;\nelse      a = 2*a;", fs=28))
q2 = Scene("q2", "תרגום שגוי של תנאי", [
    P("שאלה שנייה: אם b קטן מ-a, b מוכפל, ואחרת a מוכפל. איזה תרגום אינו נכון?",
      say="שאלה שנייה: אם בִּי קטן מאֵיי, בִּי מוכפל, ואחרת אֵיי מוכפל. איזה תרגום אינו נכון?"),
    P("כאן השאלה לא אומרת איפה a ואיפה b. אז מתרגום לתרגום אפשר לקרוא את האוגרים אחרת.", do=show("p2-1"),
      say="כאן השאלה לא אומרת איפה אֵיי ואיפה בִּי. אז מתרגום לתרגום אפשר לקרוא את האוגרים אחרת."),
    P("השגוי הוא זה שלא נכון בשום קריאה. נבדוק כל אחד: מה קורה כשהתנאי מתקיים, ומה כשלא."),
    P("שלוש מהאפשרויות עובדות. למשל, עם a ב-§4: slt של §3 ו-§4 בודק b קטן מ-a, וקופצים לענף שמכפיל את b.",
      do=show("g2-n-b", "g2-n-d", "g2-n-c"),
      say="שלוש מהאפשרויות עובדות. למשל, עם אֵיי בדולר ארבע: אֶס אֶל טִי של דולר שלוש ודולר ארבע בודק בִּי קטן מאֵיי, וקופצים לענף שמכפיל את בִּי."),
    P("בשנייה slt הפוך, ולכן a ב-§3. גם היא עובדת, כולל מקרה השוויון.",
      say="בשנייה אֶס אֶל טִי הפוך, ולכן אֵיי בדולר שלוש. גם היא עובדת, כולל מקרה השוויון."),
    P("ועכשיו הרביעית. עם a ב-§4: כש-b קטן מ-a, beq לא קופצת, וממשיכים לשורה שמכפילה את a. הפוך.",
      do=show("g2-hl-a"),
      say="ועכשיו הרביעית. עם אֵיי בדולר ארבע: כשבִּי קטן מאֵיי, בִּי אִי קְיוּ לא קופצת, וממשיכים לשורה שמכפילה את אֵיי. הפוך."),
    P("ואם a ב-§3? אז slt בודק a קטן מ-b, ושוב כש-b קטן מ-a מוכפל a. היא שגויה בכל קריאה.",
      do=show("p2-2"),
      say="ואם אֵיי בדולר שלוש? אז אֶס אֶל טִי בודק אֵיי קטן מבִּי, ושוב כשבִּי קטן מאֵיי מוכפל אֵיי. היא שגויה בכל קריאה."),
    P("זה התרגום השגוי.", do=hide("g2-hl-a") + show("g2-ok-a"), hold=0.5),
], stage=G2,
   panel=STEM2 + st.card("p2-1", "trap", "⚠️ האוגרים לא נתונים: כל אפשרות נקראת לפי עצמה")
         + st.card("p2-2", "rule", "🔑 שגוי בשתי הקריאות ⇒ זה השגוי"))

STEM3 = (f'<div class="qstem"><span class="qid">{Q3["id"]}</span>'
         + lt("if ((a < *ptr) && ((*ptr)%2 == 1)) a = *ptr;") + " מהן הפקודות החסרות?</div>")
q3 = Scene("q3", "השלמת קוד עם שני תנאים", [
    P("שאלה שלישית: לולאה עם מצביע. a מקבל את האיבר, אם הוא גדול מ-a וגם אי זוגי.",
      say="שאלה שלישית: לולאה עם מצביע. אֵיי מקבל את האיבר, אם הוא גדול מאֵיי וגם אִי זוגי."),
    P("קודם תפקידים. §6 הוא המצביע, §7 הוא a, ו-§9 הוא אחת: מסכה לביט הנמוך.", do=show("xs-n-0", "xs-n-1", "xs-n-3"),
      say="קודם תפקידים. דולר שש הוא המצביע, דולר שבע הוא אֵיי, ודולר תשע הוא אחת: מסכה לביט הנמוך."),
    P("לפני החור: §10 הוא האיבר, ו-§11 הוא אחת אם a קטן מהאיבר.", do=show("xs-n-6", "xs-n-7"),
      say="לפני החור: דולר עשר הוא האיבר, ודולר אחת עשרה הוא אחת אם אֵיי קטן מהאיבר."),
    P("שני תנאים עם וגם: כל אחד שנכשל מדלג על ההשמה. התנאי הראשון נכשל כש-§11 אפס, אז beq.",
      do=show("g3-x-b", "g3-n-b", "g3-x-d", "g3-n-d"),
      say="שני תנאים עם וגם: כל אחד שנכשל מדלג על ההשמה. התנאי הראשון נכשל כשדולר אחת עשרה אפס, אז בִּי אִי קְיוּ."),
    P("אחר כך and עם המסכה בודק אי זוגי. אם התוצאה אפס, המספר זוגי, ושוב מדלגים עם beq.",
      say="אחר כך אֶנְד עם המסכה בודק אִי זוגי. אם התוצאה אפס, המספר זוגי, ושוב מדלגים עם בִּי אִי קְיוּ."),
    P("וההשמה: a מקבל את האיבר. היעד הוא §7, והמקור §10. שתי אפשרויות כותבות הפוך.",
      do=show("g3-x-c", "g3-n-c", "g3-x-e", "g3-n-e"),
      say="וההשמה: אֵיי מקבל את האיבר. היעד הוא דולר שבע, והמקור דולר עשר. שתי אפשרויות כותבות הפוך."),
    P("נשארה אחת. ובהרצה על ארבע, תשע, שתיים, שבע: a מגיע לתשע, כמו בסִי.", do=show("g3-ok-a", "p3-1"),
      say="נשארה אחת. ובהרצה על ארבע, תשע, שתיים, שבע: אֵיי מגיע לתשע, כמו בסִי."),
    P("ועם bne בשני המקומות? היא מדלגת בדיוק כשהתנאים מתקיימים, ו-a מקבל את שתיים, איבר קטן וזוגי.", do=show("p3-2"),
      say="ועם בִּי אֶן אִי בשני המקומות? היא מדלגת בדיוק כשהתנאים מתקיימים, ואֵיי מקבל את שתיים, איבר קטן וזוגי.", hold=0.5),
], stage=f'<div class="mt-row">{mt.code_html("xs", SK, fs=21, notes=NOTES3)}{G3}</div>',
   panel=STEM3 + st.card("p3-1", "ex", lt("4, 9, 2, 7 → a = 9") + " ✓")
         + st.card("p3-2", "trap", "⚠️ " + ic("bne") + " פעמיים: " + lt("a = 2")))

recap = Scene("recap", "סיכום הקורס", [
    P("לסיכום הקורס. במעקב: טבלה, שורה אחרי שורה, והסיבוב האחרון עד הסוף.", do=show("r-1")),
    P("בתרגום חשבון: מי היעדים? ואז מעקב סימבולי, שורה אחרי שורה.", do=show("r-2")),
    P("בתרגום תנאי: ההסתעפות הפוכה לתנאי, ותמיד בודקים שוויון.", do=show("r-3")),
    P("ובקוד חסר: תפקידי אוגרים, ופסילה לפי הסתעפות, היסט ויעד. בהצלחה במבחן!", do=show("r-4"), hold=0.6),
], stage=f'<div class="mt-row">{mt.code_html("rc", SK.replace("@@@@@@@", O3["a"]), fs=24)}</div>',
   panel=st.card("r-1", "rule", "🔑 מעקב: טבלה, עד הסוף")
         + st.card("r-2", "rule", "🔑 חשבון: יעדים, ואז מעקב סימבולי")
         + st.card("r-3", "rule", "🔑 תנאי: הסתעפות הפוכה, בודקים שוויון")
         + st.card("r-4", "rule", "🔑 קוד חסר: תפקידים, ואז פסילה"))

VIDEO = Video("T09", "mips_trace", "בוס: שאלות מבחן אמיתיות", [title, q1, q2, q3, recap],
              bank={"22B-B-Q10": "a", "24S-A-Q13": "a", "23A-A-Q20": "a"})

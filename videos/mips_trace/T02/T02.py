# -*- coding: utf-8 -*-
"""T02 · חשבון בלי פקודת כפל — video script (build: tools/video/vid.py T02).

Source: courses/mips_trace/C02.js (goal: translate a = 3*a - 2*b style lines into add/sub, without changing b).
Exam anchor: 22A-A-Q10 (a = 4*a - 3*b, "which translation is right"), not a quiz id and no content twin among the
quiz items (C02: 4a, 2a+b, 3a-b, 2a-2b, 5a; 24S-A-Q10 is 2a-2b). Every option is evaluated symbolically (w_mips_trace.lin:
runs on unit vectors, linearity checked on a third run): only the first keeps b and gives 4a-3b.
Bank doubt: the explanation says option c "gives 4a-12b"; with a in $4 and b in $6 (the mapping of the same
explanation) it leaves $4 = a and writes 4b-12a into $6. Wrong either way, so the key stands.
Avoided on purpose: the C02 quiz programs (a=5a with $1, a=3a-b, ...). Worked examples: a = 6a - b (the order of
the doublings; sub first would give 6a - 6b) and a = 2a + 3b with $1, b untouched.
"""
from vid import Scene, Video, show, hide, BANK
import stage as st
import w_mips_trace as mt
from w_mips_trace import P, h, ic, lt

AB = {4: "a", 5: "b"}

# ---------------------------------------------------------------- example 1: a = 6a - b
A = """add $4,$4,$4
add $1,$4,$4
add $4,$4,$1
sub $4,$4,$5"""
FA = mt.lin(A, AB)
assert [mt.form(FA[k + 1][d]) for k, d in enumerate((4, 1, 4, 4))] == ["2a", "4a", "6a", "6a − b"]
assert FA[-1][5] == {"a": 0, "b": 1}
BA = mt.Board("a", A, regs={4: 3, 5: 2}, show=(4, 5, 1), names={4: "a", 5: "b"},
              notes={i: mt.form(FA[i + 1][d]) for i, d in enumerate((4, 1, 4, 4))})
assert BA.run.R[4] == 6 * 3 - 2 == 16
A_BAD = "sub $4,$4,$5\n" + "\n".join(A.split("\n")[:3])
assert mt.form(mt.lin(A_BAD, AB)[-1][4]) == "6a − 6b"

# ---------------------------------------------------------------- example 2: a = 2a + 3b, b kept
B = """add $1,$5,$5
add $1,$1,$5
add $4,$4,$4
add $4,$4,$1"""
FB = mt.lin(B, AB)
assert [mt.form(FB[k + 1][d]) for k, d in enumerate((1, 1, 4, 4))] == ["2b", "3b", "2a", "2a + 3b"]
assert FB[-1][5] == {"a": 0, "b": 1}
BB = mt.Board("b", B, regs={4: 3, 5: 2}, show=(4, 5, 1), names={4: "a", 5: "b"},
              notes={i: mt.form(FB[i + 1][d]) for i, d in enumerate((1, 1, 4, 4))})
assert BB.run.R[4] == 12 and BB.run.R[5] == 2
B_BAD = "add $5,$5,$5\nadd $4,$4,$4\nadd $4,$4,$5\nadd $4,$4,$5\nsub $4,$4,$5"
assert mt.form(mt.lin(B_BAD, AB)[-1][4]) != "" and mt.lin(B_BAD, AB)[-1][5] == {"a": 0, "b": 2}

# ---------------------------------------------------------------- exam 22A-A-Q10: a = 4a - 3b, a in $4, b in $6
Q = BANK["22A-A-Q10"]
assert Q["correctId"] == "a" and "4*a - 3*b" in Q["question"]
OPT = {o["id"]: o["value"].split("```asm\n")[1].split("```")[0].replace(", ", ",") for o in Q["options"]}
V = {4: "a", 6: "b"}
F = {k: mt.lin(src, V) for k, src in OPT.items()}
fin = {k: (mt.form(F[k][-1][4]), mt.form(F[k][-1][6])) for k in OPT}
assert fin == {"a": ("4a − 3b", "b"), "b": ("4a − 3b", "2b"), "c": ("a", "−12a + 4b"), "d": ("2a", "−3a + 4b")}
good = [k for k, (fa, fb) in fin.items() if fa == "4a − 3b" and fb == "b"]
assert good == ["a"]
NOTE_A = {i: mt.form(F["a"][i + 1][4]) for i in range(4)}
assert list(NOTE_A.values()) == ["a − b", "2a − 2b", "4a − 4b", "4a − 3b"]
NOTE_B = {i: mt.form(F["b"][i + 1][d]) for i, d in enumerate((4, 4, 4, 6, 4))}
assert NOTE_B == {0: "2a", 1: "4a", 2: "4a − b", 3: "2b", 4: "4a − 3b"}
NOTE_D = {i: mt.form(F["d"][i + 1][d]) for i, d in enumerate((6, 6, 6, 4, 6))}
assert NOTE_D[2] == "−a + 4b" and NOTE_D[3] == "2a"
GRID = mt.ogrid("q", [("b", mt.code_html("q-c-b", OPT["b"], fs=26, notes={3: "b נהרס"})),
                      ("a", mt.code_html("q-c-a", OPT["a"], fs=26, notes=NOTE_A)),
                      ("c", mt.code_html("q-c-c", OPT["c"], fs=26)),
                      ("d", mt.code_html("q-c-d", OPT["d"], fs=26))], cols=2,
                 notes={"b": "משנה את b", "c": "a לא משתנה", "d": "התוצאה נכתבת ל-b"})

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נכפיל בלי פקודת כפל."),
    P("נראה איך מתרגמים שורה כמו a שווה שלוש a פחות שתיים b, רק עם add ו-sub.",
      say="נראה איך מתרגמים שורה כמו אֵיי שווה שלוש אֵיי פחות שתיים בִּי, רק עם אַד וסַאבּ."),
    P("ונפתור שאלה אמיתית ממבחן, שבה רוב התשובות נראות נכונות.", hold=0.4),
], stage='<div class="kicker">T02 · מעקב MIPS ואסמבלי↔C</div><h1>חשבון בלי פקודת כפל</h1>'
         '<p>לתרגם ביטוי כמו a = 3*a - 2*b לפקודות add ו-sub, בלי לשנות את b.</p>', layout="title")

idea = Scene("idea", "הכפלה בחיבור", [
    P("בפקודות שלנו אין כפל. אבל יש חיבור, וחיבור של אוגר לעצמו מכפיל אותו בשתיים.", do=show("i-1")),
    P("עוד פעם: פי ארבע. ועוד פעם: פי שמונה. כל הכפלה עצמית מכפילה פי שתיים.", do=show("i-2")),
    P("מקדם אחר מפרקים לסכום. למשל שש a הוא ארבע a ועוד שתיים a.", do=show("i-3"),
      say="מקדם אחר מפרקים לסכום. למשל שש אֵיי הוא ארבע אֵיי ועוד שתיים אֵיי."),
    P("ושני כללים. ראשון: הכפלה עצמית מכפילה את כל מה שכבר נמצא באוגר, כולל מה שחיסרנו קודם.", do=show("i-4")),
    P("שני: אסור לשנות את b. כפולה של b מחשבים באוגר עזר, §1.", do=show("i-5"),
      say="שני: אסור לשנות את בִּי. כפולה של בִּי מחשבים באוגר עזר, דולר אחת.", hold=0.3),
], stage='<div class="mt-col">' + mt.code_html("i-c", "add $4,$4,$4", fs=40, notes={0: "a → 2a"})
         + f'<div class="mt-big">{lt("2 · 2 · 2 = 8")}</div></div>',
   panel=st.card("i-1", "plain", f'{ic("add $4,$4,$4")}: פי 2')
         + st.card("i-2", "plain", "פעמיים: פי 4. שלוש פעמים: פי 8")
         + st.card("i-3", "plain", lt("6a = 4a + 2a"))
         + st.card("i-4", "rule", "🔑 הכפלה חלה על כל מה שכבר חושב")
         + st.card("i-5", "trap", h("⚠️ את b לא משנים: עובדים עם §1")))

ex1 = Scene("ex1", "a = 6a − b", [
    P("דוגמה ראשונה: a שווה שש a פחות b. a ב-§4 ו-b ב-§5.", do=show("a-1"),
      say="דוגמה ראשונה: אֵיי שווה שש אֵיי פחות בִּי. אֵיי בדולר ארבע ובִּי בדולר חמש."),
    P("נעקוב גם במספרים: a שווה שלוש ו-b שווה שתיים, אז התוצאה צריכה להיות שש עשרה.", do=show("a-2"),
      say="נעקוב גם במספרים: אֵיי שווה שלוש ובִּי שווה שתיים, אז התוצאה צריכה להיות שש עשרה."),
    P("שורה ראשונה מכפילה את a: שתיים a, כלומר שש.", do=BA.go(0) + show("a-n-0"),
      say="שורה ראשונה מכפילה את אֵיי: שתיים אֵיי, כלומר שש."),
    P("שורה שנייה שמה ב-§1 פעמיים §4: ארבע a, שתים עשרה.", do=BA.go(1) + show("a-n-1"),
      say="שורה שנייה שמה בדולר אחת פעמיים דולר ארבע: ארבע אֵיי, שתים עשרה."),
    P("שורה שלישית: שתיים a ועוד ארבע a, שש a. שמונה עשרה.", do=BA.go(2) + show("a-n-2"),
      say="שורה שלישית: שתיים אֵיי ועוד ארבע אֵיי, שש אֵיי. שמונה עשרה."),
    P("ורק בסוף מחסרים את b: שמונה עשרה פחות שתיים, שש עשרה. ו-b נשאר שתיים.", do=BA.go(3) + show("a-n-3"),
      say="ורק בסוף מחסרים את בִּי: שמונה עשרה פחות שתיים, שש עשרה. ובִּי נשאר שתיים."),
    P("למה בסוף? אם מחסרים את b בהתחלה, כל ההכפלות שאחר כך מכפילות גם אותו.", do=BA.off() + show("a-t"),
      say="למה בסוף? אם מחסרים את בִּי בהתחלה, כל ההכפלות שאחר כך מכפילות גם אותו."),
    P("ומקבלים שש a פחות שש b. הסדר קובע מה מוכפל.", hold=0.4,
      say="ומקבלים שש אֵיי פחות שש בִּי. הסדר קובע מה מוכפל."),
], stage=f'<div class="mt-row">{BA.code()}{BA.regs()}</div>',
   panel=st.card("a-1", "ex", lt("a = 6*a - b") + "<br>" + lt("a: §4, b: §5"))
         + st.card("a-2", "plain", "בדיקה: " + lt("a = 3, b = 2 → 16"))
         + st.card("a-t", "trap", "⚠️ " + ic("sub") + " לפני ההכפלות: " + lt("6a − 6b")))

ex2 = Scene("ex2", "a = 2a + 3b", [
    P("דוגמה שנייה: a שווה שתיים a ועוד שלוש b, ו-b חייב להישאר כמו שהוא.", do=show("b-1"),
      say="דוגמה שנייה: אֵיי שווה שתיים אֵיי ועוד שלוש בִּי, ובִּי חייב להישאר כמו שהוא."),
    P("את שלוש b בונים באוגר העזר. קודם §1 מקבל b ועוד b: שתיים b.", do=BB.go(0) + show("b-n-0"),
      say="את שלוש בִּי בונים באוגר העזר. קודם דולר אחת מקבל בִּי ועוד בִּי: שתיים בִּי."),
    P("ואז מוסיפים לו עוד b: שלוש b. במספרים, שש.", do=BB.go(1) + show("b-n-1"),
      say="ואז מוסיפים לו עוד בִּי: שלוש בִּי. במספרים, שש."),
    P("עכשיו מכפילים את a: שתיים a, שש.", do=BB.go(2) + show("b-n-2"),
      say="עכשיו מכפילים את אֵיי: שתיים אֵיי, שש."),
    P("ומחברים את העזר: שתיים a ועוד שלוש b, שתים עשרה.", do=BB.go(3) + show("b-n-3"),
      say="ומחברים את העזר: שתיים אֵיי ועוד שלוש בִּי, שתים עשרה."),
    P("בכל הקטע §5 רק נקרא, אף פעם לא היה יעד. לכן b נשאר שתיים.", do=BB.off() + show("b-r"),
      say="בכל הקטע דולר חמש רק נקרא, אף פעם לא היה יעד. לכן בִּי נשאר שתיים."),
    P("זו הבדיקה הראשונה בכל תרגום: מי היעדים? אם §5 מופיע כיעד, b נהרס.", do=show("b-t"), hold=0.4,
      say="זו הבדיקה הראשונה בכל תרגום: מי היעדים? אם דולר חמש מופיע כיעד, בִּי נהרס."),
], stage=f'<div class="mt-row">{BB.code()}{BB.regs()}</div>',
   panel=st.card("b-1", "ex", lt("a = 2*a + 3*b") + " ו-b לא משתנה")
         + st.card("b-r", "rule", h("🔑 §5 אף פעם לא יעד"))
         + st.card("b-t", "trap", h("⚠️ ") + ic("add $5,$5,$5") + " הורס את b"))

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>מהו תרגום נכון לשורה '
        + lt("a = 4*a - 3*b;") + "?<br>" + lt("a: §4, b: §6") + '</div>')
exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: מהו תרגום נכון של a שווה ארבע a פחות שלוש b? כאן a ב-§4 ו-b ב-§6.",
      say="שאלה ממבחן: מהו תרגום נכון של אֵיי שווה ארבע אֵיי פחות שלוש בִּי? כאן אֵיי בדולר ארבע ובִּי בדולר שש."),
    P("קודם הבדיקה המהירה: מי היעדים?", do=show("e-1")),
    P("באחת האפשרויות §4 לא מופיע כיעד בכלל. כל השורות כותבות ל-§6. אז a לא משתנה, והיא נפסלת.",
      do=show("q-hl-c"), say="באחת האפשרויות דולר ארבע לא מופיע כיעד בכלל. כל השורות כותבות לדולר שש. אז אֵיי לא משתנה, והיא נפסלת."),
    P("היא בעצם כותבת ל-b ארבע b פחות שתים עשרה a.", do=hide("q-hl-c") + show("q-x-c", "q-n-c"),
      say="היא בעצם כותבת לבִּי ארבע בִּי פחות שתים עשרה אֵיי."),
    P("באפשרות אחרת §6 מוכפל באמצע. נעקוב: ארבע a, פחות b, ואז b הופך לשתיים b.",
      do=show("q-hl-b", "q-c-b-n-3"), say="באפשרות אחרת דולר שש מוכפל באמצע. נעקוב: ארבע אֵיי, פחות בִּי, ואז בִּי הופך לשתיים בִּי."),
    P("התוצאה ב-a אפילו נכונה, ארבע a פחות שלוש b. אבל b נהרס, ולכן התרגום שגוי.",
      do=hide("q-hl-b") + show("q-x-b", "q-n-b"), say="התוצאה באֵיי אפילו נכונה, ארבע אֵיי פחות שלוש בִּי. אבל בִּי נהרס, ולכן התרגום שגוי."),
    P("באפשרות נוספת §6 הוא יעד כמעט בכל שורה: הצירוף נבנה ב-§6, ו-a רק מוכפל בשתיים.",
      do=show("q-x-d", "q-n-d"), say="באפשרות נוספת דולר שש הוא יעד כמעט בכל שורה: הצירוף נבנה בדולר שש, ואֵיי רק מוכפל בשתיים."),
    P("נשארה אפשרות אחת, וכדאי לוודא אותה. היא מתחילה בחיסור, ממש כמו המלכודת מקודם.", do=show("q-hl-a")),
    P("a פחות b. הכפלה: שתיים a פחות שתיים b. ועוד הכפלה: ארבע a פחות ארבע b.",
      do=show("q-c-a-n-0", "q-c-a-n-1", "q-c-a-n-2"),
      say="אֵיי פחות בִּי. הכפלה: שתיים אֵיי פחות שתיים בִּי. ועוד הכפלה: ארבע אֵיי פחות ארבע בִּי."),
    P("ובסוף מוסיפים b אחד: ארבע a פחות שלוש b. וכאן ההכפלה של b מקודם היא בדיוק מה שרצינו.",
      do=show("q-c-a-n-3", "e-2"), say="ובסוף מוסיפים בִּי אחד: ארבע אֵיי פחות שלוש בִּי. וכאן ההכפלה של בִּי מקודם היא בדיוק מה שרצינו."),
    P("ו-§6 אף פעם לא יעד. זה התרגום הנכון.", do=hide("q-hl-a") + show("q-ok-a"), hold=0.6,
      say="ודולר שש אף פעם לא יעד. זה התרגום הנכון."),
], stage=GRID,
   panel=STEM + st.card("e-1", "rule", "🔑 בדיקה 1: מי היעדים? בדיקה 2: מה יוצא")
         + st.card("e-2", "ex", lt("4a − 3b = 4(a − b) + b")))

recap = Scene("recap", "סיכום", [
    P("לסיכום: חיבור אוגר לעצמו מכפיל בשתיים. שתי הכפלות, פי ארבע. שלוש, פי שמונה.", do=show("r-1")),
    P("מקדם אחר מפרקים לסכום, ובונים חלקים באוגר עזר.", do=show("r-2")),
    P("הכפלה חלה על כל מה שכבר באוגר. לכן הסדר קובע, ולפעמים מחסרים לפני שמכפילים בכוונה.", do=show("r-3")),
    P("ואת b לא משנים: בודקים שהאוגר שלו אף פעם לא יעד. נתראה בשלב הבא.", do=show("r-4"), hold=0.6,
      say="ואת בִּי לא משנים: בודקים שהאוגר שלו אף פעם לא יעד. נתראה בשלב הבא."),
], stage=f'<div class="mt-row">{mt.code_html("rc", OPT["a"], fs=34, notes=NOTE_A).replace("mt-nt h", "mt-nt")}</div>',
   panel=st.card("r-1", "rule", "🔑 " + ic("add $4,$4,$4") + " = פי 2")
         + st.card("r-2", "plain", "מקדם אחר: סכום של חזקות 2, בעזרת " + h("§1"))
         + st.card("r-3", "rule", "🔑 הכפלה חלה על כל מה שכבר חושב")
         + st.card("r-4", "trap", "⚠️ האוגר של b אף פעם לא יעד"))

VIDEO = Video("T02", "mips_trace", "חשבון בלי פקודת כפל", [title, idea, ex1, ex2, exam, recap], bank={"22A-A-Q10": "a"})

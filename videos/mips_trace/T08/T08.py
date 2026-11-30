# -*- coding: utf-8 -*-
"""T08 · השלמת קוד חסר בלולאה על מערך — video script (build: tools/video/vid.py T08).

Source: courses/mips_trace/C08.js (goal: fill in the missing instructions of a loop over an array).
Exam anchor: 25A-A-Q20 (swap the pairs array[i-1], array[i] for i = 1, 3, 5, ...), not a quiz id and not a twin of
the C08 quiz items (count > 0, sum > 5, min with a pointer, array[i] += array[i-1], count evens; 24B-A-Q20 max, quiz).
Each option is put into the skeleton and run on arrays of size 0..7 against the C loop: only the first one passes.
Why each other one fails is computed too (8i address outside the array, array[i+1], array[i+1] written, tmp read from
array[i-1]... see FAIL below).
Avoided on purpose: the C08 quiz loops. Worked example: sum += array[i] with two missing lines, filled and run on
5, -1, 7 (= 11), and two wrong fillings run on the same array (the address added to the sum, the index used as an
address).
"""
from vid import Scene, Video, show, hide, BANK
import stage as st
import w_mips_trace as mt
from w_mips_trace import P, h, ic, lt


def put(skel, fill):
    return skel.replace("@@@@@@@", fill.strip("\n"))


def attempt(prog, regs, mem):
    try:
        return mt.sim(prog, regs, mem)
    except AssertionError as ex:
        return str(ex)


# ---------------------------------------------------------------- example: sum += array[i]
SK = """addi $6,$0,0
addi $2,$0,0
lp: slt $8,$6,$5
beq $8,$0,end
add $9,$6,$6
add $9,$9,$9
add $9,$9,$4
@@@@@@@
addi $6,$6,1
j lp
end:"""
GOOD = "lw $10,0($9)\nadd $2,$2,$10"
ARR = [5, -1, 7]
MEM = mt.core.words(800, ARR)
FULL = put(SK, GOOD)
for arr in ([], [3], [5, -1, 7], [4, 4, -9, 2, 0]):
    assert mt.sim(FULL, {4: 800, 5: len(arr)}, mt.core.words(800, arr)).R[2] == sum(arr)
BA = mt.Board("a", FULL, regs={4: 800, 5: 3}, mem=MEM, show=(6, 9, 10, 2), names={6: "i", 2: "sum"}, fs=27)
assert BA.run.R[2] == 11
W1 = attempt(put(SK, "lw $10,0($9)\nadd $2,$2,$9"), {4: 800, 5: 3}, MEM)
W2 = attempt(put(SK, "lw $10,0($6)\nadd $2,$2,$10"), {4: 800, 5: 3}, MEM)
assert W1.R[2] == 800 + 804 + 808 == 2412
assert isinstance(W2, str) and "not in memory" in W2                  # address 0: not the array at all
HOLE = SK.split("\n").index("@@@@@@@")
BE = mt.Board("e", FULL, regs={4: 800, 5: 3}, mem=MEM, notes={8: "i++", 1: "sum = 0", 6: "&array[i]"}, fs=27)
JL = FULL.split(chr(10)).index("j lp")
ENDS = [j for j, st_ in enumerate(BA.run.steps) if st_[0] == JL]
assert len(ENDS) == 3 and [BA.value(2, j) for j in ENDS] == [5, 4, 11]
WGRID = mt.ogrid("w", [("g", GOOD), ("w1", "lw $10,0($9)\nadd $2,$2,$9"), ("w2", "lw $10,0($6)\nadd $2,$2,$10")],
                 cols=1, fs=26, notes={"w1": "סוכם כתובות: 2412", "w2": "קורא מכתובת 0"})

# ---------------------------------------------------------------- exam 25A-A-Q20
Q = BANK["25A-A-Q20"]
assert Q["correctId"] == "a"
raw = Q["question"].split("```asm\n")[1].split("```")[0]
XS = "\n".join(" ".join(l.replace(", ", ",").split()) for l in raw.split("\n") if l.strip())
XS = XS.replace("lb1: add", "lb1: add").replace("lb2: slt", "lb2: slt")
assert XS.split("\n")[0] == "addi $6,$0,1" and "@@@@@@@" in XS
OPT = {o["id"]: "\n".join(" ".join(l.replace(", ", ",").split())
                          for l in o["value"].split("```asm\n")[1].split("```")[0].strip().split("\n"))
       for o in Q["options"]}


def ref(arr):
    a = list(arr)
    for i in range(1, len(a), 2):
        a[i], a[i - 1] = a[i - 1], a[i]
    return a


TESTS = [list(range(10, 10 + n)) for n in range(8)]
FAIL = {}
for k, src in OPT.items():
    for arr in TESTS:
        r = attempt(put(XS, src), {4: 1000, 5: len(arr)}, mt.core.words(1000, arr))
        got = r if isinstance(r, str) else mt.core.read_words(r.M, 1000, len(arr))
        if got != ref(arr):
            FAIL[k] = (arr, got)
            break
assert sorted(FAIL) == ["b", "c", "d", "e"]
FX = put(XS, OPT["a"])
BX = mt.Board("x", FX, regs={4: 1000, 5: 4}, mem=mt.core.words(1000, [10, 11, 12, 13]), show=(6, 7, 8, 9), fs=24)
assert mt.core.read_words(BX.run.M, 1000, 4) == [11, 10, 13, 12]
LAB = {1000 + 4 * i: f"[{i}]" for i in range(4)}
XHOLE = XS.split("\n").index("@@@@@@@")
XFILL = put(XS, OPT["a"])
NOTES_A = {0: "&array[i]", 1: "tmp = array[i]", 2: "array[i-1]", 3: "array[i] = array[i-1]"}
XGRID = mt.ogrid("q", [(k, mt.code_html(f"q-c-{k}", OPT[k], fs=23)) for k in "bdaec"], cols=2,
                 notes={"b": "4i מוכפל שוב: 8i", "c": "קורא את array[i+1]", "d": "array[i+1]",
                        "e": "tmp נקרא מ-array[i-1]"})
assert put(XS, OPT["e"]) and FAIL["e"][1] != ref(FAIL["e"][0])

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נשלים קוד חסר: שאלה שמופיעה כמעט בכל מבחן."),
    P("נתון קוד סִי, ותרגום שלו לאסמבלי, שחסרות בו כמה שורות. צריך לבחור מה נכנס במקום החסר."),
    P("נלמד שיטה: לזהות את תפקיד כל אוגר, לכתוב את השורות החסרות, ולפסול אפשרויות בבדיקה.", hold=0.4),
], stage='<div class="kicker">T08 · מעקב MIPS ואסמבלי↔C</div><h1>השלמת קוד חסר בלולאה על מערך</h1>'
         '<p>להשלים את הפקודות החסרות בתרגום של לולאה מ-C לאסמבלי.</p>', layout="title")

ex1 = Scene("ex1", "תפקידי האוגרים", [
    P("הקוד בסִי: סכום של כל איברי המערך. הבסיס ב-§4 והגודל ב-§5.", do=show("a-c")),
    P("לפני שמסתכלים על התשובות, מזהים מה כל אוגר עושה, מהשורות שכבר כתובות.", do=show("a-1")),
    P("§6 מתחיל באפס, משווים אותו לגודל, ומקדמים אותו באחת: זה i.", do=BE.pc(8) + show("e-n-8"),
      say="דולר שש מתחיל באפס, משווים אותו לגודל, ומקדמים אותו באחת: זה אַיי."),
    P("§2 מתאפס בהתחלה ולא נוגעים בו יותר: זה הסכום, וחסרה השורה שמוסיפה לו.", do=BE.pc(1) + show("e-n-1")),
    P("שלוש השורות לפני החור בונות ב-§9 את ארבע כפול i ועוד הבסיס: הכתובת של האיבר.", do=BE.pc(6) + show("e-n-6"),
      say="שלוש השורות לפני החור בונות בדולר תשע את ארבע כפול אַיי ועוד הבסיס: הכתובת של האיבר."),
    P("אז מה חסר? לקרוא את האיבר מהכתובת שב-§9, ולהוסיף אותו לסכום. שתי שורות.", do=BE.off() + show("a-2")),
    P("lw מ-§9 לאוגר פנוי, ו-add לסכום.", do=hide("e-hole") + show(f"e-l-{HOLE}", f"e-l-{HOLE + 1}"), hold=0.4),
], stage=f'<div class="mt-row">{mt.cbox("a-c", "sum = 0;\nfor (i=0; i<size; i++)\n  sum += array[i];", fs=26).replace("mt-cbox", "mt-cbox h", 1)}'
         f'{BE.code(fill=(HOLE, 2))}</div>',
   panel=st.card("a-1", "rule", "🔑 קודם תפקידים: מונה, כתובת, ערך, צובר")
         + st.card("a-2", "plain", "חסר: " + ic("lw") + " מהכתובת, ו-" + ic("add") + " לסכום"))

ex2 = Scene("ex2", "בודקים בהרצה", [
    P("עכשיו בודקים בהרצה. המערך חמש, מינוס אחת, שבע, בכתובת שמונה מאות.", do=show("b-0")),
    P("סיבוב ראשון: הכתובת שמונה מאות, נקרא חמש, והסכום חמש.", do=BA.go(ENDS[0])),
    P("סיבוב שני: שמונה מאות וארבע, מינוס אחת. הסכום ארבע.", do=BA.go(ENDS[1])),
    P("סיבוב שלישי: שבע. ובסוף הסכום אחת עשרה, כמו בסִי.", do=BA.end() + show("w-ok-g")),
    P("ומה עם השלמות שגויות? מי שמוסיף לסכום את §9 סוכם כתובות, ומקבל אלפיים ארבע מאות ושתים עשרה.",
      do=BA.off() + show("w-x-w1", "w-n-w1")),
    P("ומי שקורא מ-§6 משתמש באינדקס כאילו היה כתובת. כבר בסיבוב הראשון הוא קורא מכתובת אפס, ולא מהמערך.",
      do=show("w-x-w2", "w-n-w2"), hold=0.4),
], stage=f'<div class="mt-row">{BA.code()}<div class="mt-col">{BA.regs(cols=2, title="")}{WGRID}</div></div>',
   panel=st.card("b-0", "ex", "מערך: " + lt("5, −1, 7") + " בכתובת " + lt("800"))
         + st.card("b-r", "rule", "🔑 הכתובת ב-" + ic("lw") + ", הערך ב-" + ic("add")))

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>'
        + lt("for (i=1; i<size; i+=2)") + " מחליפה כל זוג: " + lt("array[i] ↔ array[i−1]")
        + h(". בסיס ב-§4, size ב-§5. מהן הפקודות החסרות?") + '</div>')
exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: הלולאה מחליפה זוגות. בכל סיבוב, האיבר i והאיבר שלפניו מתחלפים, ו-i קופץ בשתיים.",
      say="שאלה ממבחן: הלולאה מחליפה זוגות. בכל סיבוב, האיבר אַיי והאיבר שלפניו מתחלפים, ואַיי קופץ בשתיים."),
    P("תפקידים: §6 הוא i. שתי השורות שאחרי התווית שמות ב-§7 ארבע כפול i. בלי הבסיס.", do=show("s-1"),
      say="תפקידים: דולר שש הוא אַיי. שתי השורות שאחרי התווית שמות בדולר שבע ארבע כפול אַיי. בלי הבסיס."),
    P("ואחרי החור כתוב sw של §8 להיסט מינוס ארבע: האיבר שלפני. אז §8 הוא tmp, הערך הישן של האיבר i.",
      do=show("s-2"),
      say="ואחרי החור כתוב סְטוֹר וֶורְד של דולר שמונה להיסט מינוס ארבע: האיבר שלפני. אז דולר שמונה הוא טֶמְפּ, הערך הישן של האיבר אַיי."),
    P("אחת האפשרויות מכפילה את §7 עוד פעם: שמונה כפול i. זו כבר לא הכתובת.", do=show("q-x-b", "q-n-b"),
      say="אחת האפשרויות מכפילה את דולר שבע עוד פעם: שמונה כפול אַיי. זו כבר לא הכתובת."),
    P("בכל השאר, השורה הראשונה מוסיפה את הבסיס. עכשיו §7 הוא הכתובת של האיבר i.", do=show("q-hl-a"),
      say="בכל השאר, השורה הראשונה מוסיפה את הבסיס. עכשיו דולר שבע הוא הכתובת של האיבר אַיי."),
    P("tmp חייב להיות האיבר i עצמו, כלומר היסט אפס. אפשרות שקוראת אותו מהיסט מינוס ארבע נפסלת.",
      do=show("q-x-e", "q-n-e"), say="טֶמְפּ חייב להיות האיבר אַיי עצמו, כלומר היסט אפס. אפשרות שקוראת אותו מהיסט מינוס ארבע נפסלת."),
    P("ואפשרות שעובדת בהיסט ארבע נוגעת באיבר שאחרי, ולא בזה שלפני. שתיים כאלה נפסלות.",
      do=show("q-x-c", "q-n-c", "q-x-d", "q-n-d")),
    P("נשארה אחת: tmp מהיסט אפס, האיבר הקודם מהיסט מינוס ארבע, וכתיבה שלו למקום של i.",
      do=hide("q-hl-a") + show("q-ok-a"), say="נשארה אחת: טֶמְפּ מהיסט אפס, האיבר הקודם מהיסט מינוס ארבע, וכתיבה שלו למקום של אַיי."),
    P("ובדיקה בהרצה, על עשר, אחת עשרה, שתים עשרה, שלוש עשרה: מתקבל אחת עשרה, עשר, שלוש עשרה, שתים עשרה.",
      do=show("s-3")),
    P("כל זוג התחלף. זו התשובה.", hold=0.6),
], stage=f'<div class="mt-row">{mt.code_html("xs", XS, fs=24)}{XGRID}</div>',
   panel=STEM + st.card("s-1", "plain", lt("§6 = i, §7 = 4i"))
         + st.card("s-2", "plain", ic("sw $8,-4($7)") + ": " + lt("§8 = tmp"))
         + st.card("s-3", "ex", lt("10, 11, 12, 13 → 11, 10, 13, 12") + " ✓"))

recap = Scene("recap", "סיכום", [
    P("לסיכום: לפני שקוראים את האפשרויות, מזהים תפקידים: מונה, כתובת, ערך שנקרא, וצובר.", do=show("r-1")),
    P("השורות שאחרי החור מגלות מה החור צריך להכין, כמו tmp בשאלה האחרונה.", do=show("r-2"),
      say="השורות שאחרי החור מגלות מה החור צריך להכין, כמו טֶמְפּ בשאלה האחרונה."),
    P("פוסלים לפי פרטים: כמה פעמים מכפילים, איזה היסט, ומי היעד.", do=show("r-3")),
    P("ובסוף מריצים על מערך קטן, ומשווים לקוד הסִי. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage=f'<div class="mt-row">{mt.code_html("rc", XFILL, fs=30)}</div>',
   panel=st.card("r-1", "rule", "🔑 קודם תפקידי האוגרים")
         + st.card("r-2", "plain", "השורות אחרי החור: מה צריך להיות מוכן")
         + st.card("r-3", "rule", "🔑 פוסלים: הכפלות, היסט, יעד")
         + st.card("r-4", "trap", "⚠️ מריצים על מערך קטן לפני שבוחרים"))

VIDEO = Video("T08", "mips_trace", "השלמת קוד חסר בלולאה על מערך", [title, ex1, ex2, exam, recap],
              bank={"25A-A-Q20": "a"})

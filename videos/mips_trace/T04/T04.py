# -*- coding: utf-8 -*-
"""T04 · if ו-else בין C לאסמבלי — video script (build: tools/video/vid.py T04).

Source: courses/mips_trace/C04.js (goal: translate if and if/else from C to assembly and back).
Exam anchor: 23A-B-Q13 (asm -> C: slt/bne/sub/j/add on $2, $3), not a quiz id. Its structure is close to the C04
quiz item C04-Q3 (other registers, other bodies: there b-a / a-b, here b-a / b+a), so this is not a content twin;
24B-A-Q13 / 22B-B-Q13 (quiz) and their twins 22A-A-Q13 / 22B-A-Q13 are not used. The question does not say which
register is a; with $2 = a and $3 = b (the bank's solution) exactly one option matches the simulated block on a grid
of inputs (equal values included), and with the opposite mapping none does, so the mapping is forced.
Avoided on purpose: C04 quiz translations (a==b, a>b a=0, a<=b c=a+b/a-b). Worked examples: if (a < b) c = b - a;
and the max if/else (a >= b), both checked against C semantics on inputs with a < b, a > b and a == b.
"""
import itertools
from vid import Scene, Video, show, hide, BANK
import stage as st
import w_mips_trace as mt
from w_mips_trace import P, h, ic, lt

GRID = [(a, b) for a, b in itertools.product((-4, 0, 3, 5, 8), repeat=2)]

# ---------------------------------------------------------------- example 1: if (a < b) c = b - a;
A = """slt $1,$4,$5
beq $1,$0,end
sub $6,$5,$4
end:"""
for a, b in GRID:
    assert mt.sim(A, {4: a, 5: b, 6: 100}).R[6] == (b - a if a < b else 100)
BA = mt.Board("a", A, regs={4: 3, 5: 8, 6: 0}, show=(4, 5, 6, 1), names={4: "a", 5: "b", 6: "c"})
assert BA.run.R[6] == 5 and BA.run.n == 3
EQ = mt.sim(A, {4: 5, 5: 5, 6: 0})
assert EQ.R[1] == 0 and EQ.n == 2 and EQ.R[6] == 0
BAD = A.replace("beq", "bne")                                       # branch with the C condition, not its opposite
assert mt.sim(BAD, {4: 3, 5: 8, 6: 0}).R[6] == 0 and mt.sim(BAD, {4: 8, 5: 3, 6: 0}).R[6] == -5

# ---------------------------------------------------------------- example 2: if (a >= b) c = a; else c = b;
B = """slt $1,$4,$5
bne $1,$0,else
add $6,$4,$0
beq $0,$0,end
else: add $6,$5,$0
end:"""
for a, b in GRID:
    assert mt.sim(B, {4: a, 5: b}).R[6] == (a if a >= b else b)
BB = mt.Board("b", B, regs={4: 7, 5: 7}, show=(4, 5, 6, 1), names={4: "a", 5: "b", 6: "c"})
assert BB.run.R[6] == 7 and BB.run.executed == [0, 1, 2, 3]
NOJ = B.replace("beq $0,$0,end", "add $0,$0,$0")                    # the then-part without its jump
assert mt.sim(NOJ, {4: 9, 5: 2}).R[6] == 2                          # the else ran too: c = b, wrong

# ---------------------------------------------------------------- exam 23A-B-Q13
Q = BANK["23A-B-Q13"]
assert Q["correctId"] == "a"
X = """slt $1,$2,$3
bne $1,$0,lab1
sub $3,$3,$2
j cont
lab1: add $3,$3,$2
cont:"""
assert [l.strip().split()[0] for l in Q["question"].split("```asm")[1].split("```")[0].strip().split("\n")] == \
       ["slt", "bne", "sub", "j", "lab1:", "cont:"]
CF = {"a": lambda a, b: (a, b - a) if a >= b else (a, b + a),
      "b": lambda a, b: (a, b - a) if a < b else (a, b + a),
      "c": lambda a, b: (a - b, b) if a >= b else (a + b, b),
      "d": lambda a, b: (a - b, b) if a < b else (a + b, b)}
COPT = {o["id"]: o["value"].split("```c\n")[1].split("```")[0].strip() for o in Q["options"]}
assert COPT["a"].replace(" ", "") == "if(a>=b)b=b-a;\nelseb=b+a;"


def asm(a, b, ra, rb):
    r = mt.sim(X, {ra: a, rb: b})
    return r.R[ra], r.R[rb]


ok = [k for k, f in CF.items() if all(f(a, b) == asm(a, b, 2, 3) for a, b in GRID)]
assert ok == ["a"]
assert not [k for k, f in CF.items() if all(f(a, b) == asm(a, b, 3, 2) for a, b in GRID)]
fails = {k: next((a, b) for a, b in GRID if CF[k](a, b) != asm(a, b, 2, 3)) for k in "bcd"}
BX = mt.Board("x", X, regs={2: 5, 3: 5}, show=(2, 3, 1), names={2: "a", 3: "b"}, fs=30)
assert BX.run.R[3] == 0 and BX.run.executed == [0, 1, 2, 3]
GRIDX = mt.ogrid("q", [(k, mt.cbox(f"q-cb-{k}", COPT[k], fs=27)) for k in "bdac"], cols=2,
                 notes={"b": "התנאי הפוך", "c": "משנה את a", "d": "משנה את a"})

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בסרטון הזה נתרגם תנאים משפת סִי לאסמבלי, ובחזרה."),
    P("נראה למה ההסתעפות תמיד הפוכה לתנאי, איך בונים if ו-else, ואיך לא נופלים במקרה של שוויון.",
      say="נראה למה ההסתעפות תמיד הפוכה לתנאי, איך בונים אִיף ואֶלְס, ואיך לא נופלים במקרה של שוויון."),
    P("ובסוף נקרא קוד אסמבלי ממבחן, ונמצא את קוד הסִי שלו.", hold=0.4),
], stage='<div class="kicker">T04 · מעקב MIPS ואסמבלי↔C</div><h1>if ו-else בין C לאסמבלי</h1>'
         '<p>לתרגם if ו-if/else מ-C לאסמבלי ובחזרה.</p>', layout="title")

idea = Scene("idea", "ההסתעפות ההפוכה", [
    P("ב-סִי כותבים: אם התנאי מתקיים, בצע את הגוף.", say="בסִי כותבים: אם התנאי מתקיים, בצע את הגוף."),
    P("באסמבלי אין בלוק של אם. יש רק קפיצה. אז קופצים מעל הגוף כשהתנאי לא מתקיים.", do=show("i-1")),
    P("ולכן ההסתעפות היא תמיד ההפך של התנאי שכתוב בסִי.", do=show("i-2")),
    P("קטן מ: slt לאוגר עזר, ומדלגים כשהוא אפס, כלומר עם beq.", do=show("i-t1"),
      say="קטן מ: אֶס אֶל טִי לאוגר עזר, ומדלגים כשהוא אפס, כלומר עם בִּי אִי קְיוּ."),
    P("גדול או שווה: אותו slt בדיוק, אבל מדלגים כשהוא אחת, עם bne.", do=show("i-t2"),
      say="גדול או שווה: אותו אֶס אֶל טִי בדיוק, אבל מדלגים כשהוא אחת, עם בִּי אֶן אִי."),
    P("גדול מ: מחליפים את סדר האוגרים ב-slt. ושוויון בודקים ישירות, בלי slt.", do=show("i-t3", "i-t4"),
      say="גדול מ: מחליפים את סדר האוגרים באֶס אֶל טִי. ושוויון בודקים ישירות, בלי אֶס אֶל טִי.", hold=0.3),
], stage=mt.table("i-t", ["C", "בדיקה", "מדלגים עם"],
                  [["a < b", h("slt §1,a,b"), h("beq §1,§0")], ["a >= b", h("slt §1,a,b"), h("bne §1,§0")],
                   ["a > b", h("slt §1,b,a"), h("beq §1,§0")], ["a == b", "—", "bne a,b"]], fs=34)
         .replace('id="i-t-r-0"', 'id="i-t1"').replace('id="i-t-r-1"', 'id="i-t2"')
         .replace('id="i-t-r-2"', 'id="i-t3"').replace('id="i-t-r-3"', 'id="i-t4"'),
   panel=st.card("i-1", "plain", "באסמבלי: קופצים <b>מעל</b> הגוף כשהתנאי לא מתקיים")
         + st.card("i-2", "rule", "🔑 ההסתעפות הפוכה לתנאי של C"))

ex1 = Scene("ex1", "if בלי else", [
    P("דוגמה: אם a קטן מ-b, אז c מקבל b פחות a. ‏a ב-§4, b ב-§5 ו-c ב-§6.", do=show("a-c"),
      say="דוגמה: אם אֵיי קטן מבִּי, אז סִי מקבל בִּי פחות אֵיי. אֵיי בדולר ארבע, בִּי בדולר חמש וסִי בדולר שש."),
    P("slt שם ב-§1 אחת כש-a קטן מ-b. מדלגים כשהתנאי לא מתקיים, כלומר כש-§1 אפס: beq.", do=BA.pc(1),
      say="אֶס אֶל טִי שם בדולר אחת אחת כשאֵיי קטן מבִּי. מדלגים כשהתנאי לא מתקיים, כלומר כשדולר אחת אפס: בִּי אִי קְיוּ."),
    P("נבדוק: a שווה שלוש ו-b שמונה. §1 מקבל אחת.", do=BA.go(0),
      say="נבדוק: אֵיי שווה שלוש ובִּי שמונה. דולר אחת מקבל אחת."),
    P("אחת לא שווה לאפס, אין קפיצה, והגוף מתבצע: c שווה חמש. נכון.", do=BA.go(1) + show("a-ok1"),
      say="אחת לא שווה לאפס, אין קפיצה, והגוף מתבצע: סִי שווה חמש. נכון."),
    P("ובמקרה של שוויון, חמש וחמש? §1 אפס, קופצים, והגוף לא מתבצע. גם נכון, כי חמש לא קטן מחמש.",
      do=BA.off() + show("a-ok2")),
    P("הטעות הנפוצה: להסתעף לפי התנאי עצמו, bne במקום beq. אז הגוף רץ בדיוק כשלא צריך.", do=show("a-t"),
      hold=0.4),
], stage=f'<div class="mt-row"><div class="mt-col">{mt.cbox("a-c", "if (a < b) c = b - a;", fs=30).replace("mt-cbox", "mt-cbox h", 1)}'
         f'{BA.code()}</div>{BA.regs()}</div>',
   panel=st.card("a-ok1", "plain", lt("a = 3, b = 8 → c = 5") + " ✓")
         + st.card("a-ok2", "plain", lt("a = b = 5 → §1 = 0") + ": מדלגים ✓")
         + st.card("a-t", "trap", "⚠️ " + ic("bne") + " כאן מריץ את הגוף כש-" + lt("a ≥ b")))

ex2 = Scene("ex2", "if ו-else", [
    P("עכשיו עם else: אם a גדול או שווה ל-b, c מקבל a, ואחרת c מקבל b. כלומר המקסימום.", do=show("b-c"),
      say="עכשיו עם אֶלְס: אם אֵיי גדול או שווה לבִּי, סִי מקבל אֵיי, ואחרת סִי מקבל בִּי. כלומר המקסימום."),
    P("גדול או שווה: slt של a ו-b, וקופצים לענף השני כש-§1 אחת, עם bne.", do=BB.pc(1),
      say="גדול או שווה: אֶס אֶל טִי של אֵיי ובִּי, וקופצים לענף השני כשדולר אחת אחת, עם בִּי אֶן אִי."),
    P("אחרי הענף הראשון יש קפיצה בלתי מותנית: beq של §0 עם עצמו. היא מדלגת מעל הענף השני.", do=BB.pc(3) + show("b-r")),
    P("נבדוק את מקרה השוויון, a ו-b שניהם שבע. §1 אפס, אין קפיצה.", do=BB.go(1),
      say="נבדוק את מקרה השוויון, אֵיי ובִּי שניהם שבע. דולר אחת אפס, אין קפיצה."),
    P("c מקבל a, שבע, ואז קופצים לסוף. הענף השני מדולג.", do=BB.go(3) + BB.dim([4]),
      say="סִי מקבל אֵיי, שבע, ואז קופצים לסוף. הענף השני מדולג."),
    P("ובלי הקפיצה? כש-a גדול, נבצע את שני הענפים, ו-c יקבל בסוף את b. זו הטעות השנייה.", do=BB.off() + show("b-t"),
      say="ובלי הקפיצה? כשאֵיי גדול, נבצע את שני הענפים, וסִי יקבל בסוף את בִּי. זו הטעות השנייה.", hold=0.4),
], stage=f'<div class="mt-row"><div class="mt-col">'
         f'{mt.cbox("b-c", "if (a >= b) c = a;\nelse        c = b;", fs=28).replace("mt-cbox", "mt-cbox h", 1)}'
         f'{BB.code()}</div>{BB.regs()}</div>',
   panel=st.card("b-r", "rule", "🔑 מבנה: בדיקה · ענף ראשון · קפיצה לסוף · ענף שני")
         + st.card("b-t", "trap", "⚠️ בלי " + ic("beq $0,$0,end") + " גם ה-else מתבצע"))

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>הקטע הוא תרגום של קטע ב-C. מהו?<br>'
        + lt("a: §2, b: §3") + '</div>')
exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן, בכיוון ההפוך: נתון קוד אסמבלי, ומחפשים את קוד הסִי. a ב-§2 ו-b ב-§3.",
      say="שאלה ממבחן, בכיוון ההפוך: נתון קוד אסמבלי, ומחפשים את קוד הסִי. אֵיי בדולר שתיים ובִּי בדולר שלוש."),
    P("קודם האוגרים. §3 הוא היעד בשני הענפים, אז רק b משתנה.", do=BX.pc(2),
      say="קודם האוגרים. דולר שלוש הוא היעד בשני הענפים, אז רק בִּי משתנה."),
    P("שתי אפשרויות משנות את a. הן נפסלות.", do=BX.off() + show("q-x-c", "q-n-c", "q-x-d", "q-n-d"),
      say="שתי אפשרויות משנות את אֵיי. הן נפסלות."),
    P("עכשיו התנאי. slt שם ב-§1 אחת כש-a קטן מ-b, ו-bne קופצת כש-§1 אחת.", do=BX.pc(1),
      say="עכשיו התנאי. אֶס אֶל טִי שם בדולר אחת אחת כשאֵיי קטן מבִּי, ובִּי אֶן אִי קופצת כשדולר אחת אחת."),
    P("כלומר כש-a קטן מ-b קופצים לתווית, ושם b מקבל b ועוד a. זה הענף של else.", do=BX.pc(4) + show("q-1"),
      say="כלומר כשאֵיי קטן מבִּי קופצים לתווית, ושם בִּי מקבל בִּי ועוד אֵיי. זה הענף של אֶלְס."),
    P("והענף שממשיכים אליו, בלי קפיצה, רץ כש-a גדול או שווה ל-b: b מקבל b פחות a.", do=BX.pc(2) + show("q-2"),
      say="והענף שממשיכים אליו, בלי קפיצה, רץ כשאֵיי גדול או שווה לבִּי: בִּי מקבל בִּי פחות אֵיי."),
    P("נוודא על שוויון: חמש וחמש. §1 אפס, אין קפיצה, ו-b מקבל חמש פחות חמש, אפס.", do=BX.go(2),
      say="נוודא על שוויון: חמש וחמש. דולר אחת אפס, אין קפיצה, ובִּי מקבל חמש פחות חמש, אפס."),
    P("האפשרות עם קטן מ הפוכה: היא מחסרת בדיוק כשהאסמבלי מוסיף.", do=BX.off() + show("q-x-b", "q-n-b")),
    P("התשובה: אם a גדול או שווה ל-b, אז b פחות a, ואחרת b ועוד a.", do=show("q-ok-a"), hold=0.6,
      say="התשובה: אם אֵיי גדול או שווה לבִּי, אז בִּי פחות אֵיי, ואחרת בִּי ועוד אֵיי."),
], stage=f'<div class="mt-row"><div class="mt-col">{BX.code(fs=28)}{BX.regs(cols=1, title="")}</div>{GRIDX}</div>',
   panel=STEM + st.card("q-1", "plain", lt("a < b") + " ⇒ קופצים ⇒ " + lt("b = b + a"))
         + st.card("q-2", "plain", lt("a ≥ b") + " ⇒ ממשיכים ⇒ " + lt("b = b − a")))

recap = Scene("recap", "סיכום", [
    P("לסיכום: ההסתעפות קופצת מעל הגוף, ולכן היא תמיד הפוכה לתנאי.", do=show("r-1")),
    P("קטן מ ו-גדול או שווה: אותו slt, ההבדל הוא beq או bne. גדול מ: מחליפים את סדר האוגרים.", do=show("r-2"),
      say="קטן מ, וגדול או שווה: אותו אֶס אֶל טִי, ההבדל הוא בִּי אִי קְיוּ או בִּי אֶן אִי. גדול מ: מחליפים את סדר האוגרים."),
    P("ב-if ו-else, בסוף הענף הראשון קופצים מעל השני.", do=show("r-3"),
      say="באִיף ואֶלְס, בסוף הענף הראשון קופצים מעל השני."),
    P("ותמיד בודקים את מקרה השוויון. נתראה בשלב הבא.", do=show("r-4"), hold=0.6),
], stage=f'<div class="mt-row">{mt.code_html("rc", B, fs=34)}</div>',
   panel=st.card("r-1", "rule", "🔑 ההסתעפות הפוכה לתנאי")
         + st.card("r-2", "plain", lt("< / ≥") + ": " + ic("slt") + " + " + ic("beq") + " / " + ic("bne"))
         + st.card("r-3", "rule", "🔑 קפיצה לסוף אחרי הענף הראשון")
         + st.card("r-4", "trap", "⚠️ בודקים תמיד a = b"))

VIDEO = Video("T04", "mips_trace", "if ו-else בין C לאסמבלי", [title, idea, ex1, ex2, exam, recap],
              bank={"23A-B-Q13": "a"})

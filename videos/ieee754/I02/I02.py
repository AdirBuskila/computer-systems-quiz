# -*- coding: utf-8 -*-
"""I02 · פענוח מספר נורמלי — video script (build: tools/video/vid.py I02).

Source: courses/ieee754/C02.js (lesson + goal: the value of a word with 0 < E < 255, hidden 1 and bias 127).
Exam part: an original question "בסגנון מבחן" (bank={}): the only decode item in the bank, 22B-B-Q3, is a boss item.
The question copies its shape (a word, four values built from the usual mistakes) with a fresh word, 0xC1A54000.
Avoided on purpose: every word of the ieee754 levels (0x41200000 of the lesson, 0x40400000, 0xC0A00000, 0x3F000000,
0x41580000, 0x3E200000, 0x425D4000 of the boss, …) and E = 100 (C02-Q6). Worked examples: 0x41340000 (11.25),
0xC0E00000 (-7), 0x3E600000 (7/32, a negative real exponent).
Every field and value below is computed from the word and asserted against the hardware float32 (fp.hw).
"""
from fractions import Fraction as Fr
from vid import P, Scene, Video, show, hide
import stage as st
import w_ieee754 as fp


def man(w):
    """the significand 1.F as an exact Fraction"""
    return 1 + Fr(fp.fields(w)[2], 2 ** 23)


# ---------------------------------------------------------------- numbers (verified)
W1 = 0x41340000
S1, E1, F1 = fp.fields(W1)
assert (S1, E1) == (0, 130) and fp.bits(W1)[1:9] == "10000010" and fp.bits(W1)[9:14] == "01101" and F1 == 0b01101 << 18
assert man(W1) == 1 + Fr(1, 4) + Fr(1, 8) + Fr(1, 32) == Fr(45, 32)
assert fp.value(W1) == man(W1) * 2 ** 3 == Fr(45, 4) == fp.hw(W1) == 8 + 2 + 1 + Fr(1, 4)      # 1011.01_2 = 11.25

W2 = 0xC0E00000
S2, E2, F2 = fp.fields(W2)
assert (S2, E2) == (1, 129) and fp.bits(W2)[9:12] == "110" and F2 == 0b11 << 21
assert man(W2) == Fr(7, 4) and fp.value(W2) == -7 == fp.hw(W2)                                 # -111_2

W3 = 0x3E600000
S3, E3, F3 = fp.fields(W3)
assert (S3, E3) == (0, 124) and E3 - 127 == -3 and fp.bits(W3)[9:12] == "110"
assert fp.value(W3) == Fr(7, 4) / 8 == Fr(7, 32) == fp.hw(W3) == 0.21875
assert Fr(F3, 2 ** 23) * 2 ** -3 == Fr(3, 32)                                                  # the 0.F mistake

# the original exam question: 0xC1A54000
WQ = 0xC1A54000
SQ, EQ, FQ = fp.fields(WQ)
assert (SQ, EQ) == (1, 131) and fp.bits(WQ)[1:9] == "10000011" and fp.bits(WQ)[9:20] == "01001010100"
assert set(fp.bits(WQ)[20:]) == {"0"}
assert man(WQ) * 16 == 20 + Fr(21, 32) and fp.value(WQ) == -(20 + Fr(21, 32)) == fp.hw(WQ)   # 10100.10101_2
assert int("10100", 2) == 20 and Fr(int("10101", 2), 32) == Fr(21, 32)
OPT = {"a": -(20 + Fr(21, 32)), "b": 20 + Fr(21, 32),
       "c": -(Fr(FQ, 2 ** 23) * 16),            # forgot the hidden 1
       "d": -(man(WQ) * 8)}                     # bias 128 instead of 127
assert OPT["c"] == -(4 + Fr(21, 32)) and OPT["d"] == -(10 + Fr(21, 64))
assert [k for k, v in OPT.items() if v == fp.value(WQ)] == ["a"]
OPTS = [("c", "$-4\\frac{21}{32}$"), ("a", "$-20\\frac{21}{32}$"), ("d", "$-10\\frac{21}{64}$"), ("b", "$20\\frac{21}{32}$")]

# ---------------------------------------------------------------- figures
WA = fp.word("wa", W1)
WB = fp.word("wb", W2)
WQW = fp.word("wq", WQ)
ALL = lambda p: [f"{p}-n-{k}" for k in range(8)] + [f"{p}-{n}" for n in "sef"] + [f"{p}-l{n}" for n in "sef"]

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("בשלב הקודם פירקנו מילה לשלושה שדות. היום נהפוך את השדות למספר."),
    P("נכיר את הנוסחה של מספר נורמלי: האחת הסמויה וההטיה של מאה עשרים ושבע."),
    P("נפענח שלוש מילים, ובסוף נפתור שאלה בסגנון מבחן.", hold=0.4),
], stage='<div class="kicker">I02 · נקודה צפה IEEE-754</div><h1>פענוח מספר נורמלי</h1>'
         '<p>לחשב את הערך של מילה כשהאקספוננט אינו 0 ואינו 255.</p>', layout="title")

idea = Scene("idea", "הנוסחה", [
    P("כשהשדה $E$ אינו אפס ואינו מאתיים חמישים וחמש, המספר נקרא נורמלי.", do=show("f-0"),
      say="כשהשדה אִי אינו אפס ואינו מאתיים חמישים וחמש, המספר נקרא נורמלי."),
    P("והערך שלו נתון בנוסחה הזאת.", do=show("f-1")),
    P("הגורם הראשון הוא הסימן: מינוס אחת בחזקת $S$. אפס נותן פלוס, אחת נותן מינוס.", do=show("f-s", "c-s"),
      say="הגורם הראשון הוא הסימן: מינוס אחת בחזקת אֶס. אפס נותן פלוס, אחת נותן מינוס."),
    P("הגורם השני הוא חזקה של שתיים. המעריך הוא $E$ פחות מאה עשרים ושבע.", do=show("f-e", "c-e"),
      say="הגורם השני הוא חזקה של שתיים. המעריך הוא אִי פחות מאה עשרים ושבע."),
    P("המספר מאה עשרים ושבע נקרא ההטיה. ההפרש נקרא האקספוננט האמיתי, ואפשר שיהיה שלילי.", hold=0.2),
    P("הגורם השלישי הוא המנטיסה: אחת, נקודה, ואחריה עשרים ושלושה הביטים של $F$.", do=show("f-m", "c-m"),
      say="הגורם השלישי הוא המנטיסה: אחת, נקודה, ואחריה עשרים ושלושה הביטים של אֶף."),
    P("את האחת הזאת לא שומרים במילה. היא תמיד שם, ולכן קוראים לה האחת הסמויה.", do=show("c-1")),
    P("ביטי השבר הם ביטים אחרי נקודה בינארית: הראשון שווה חצי, השני רבע, השלישי שמינית.", do=show("f-p")),
    P("המתכון: מפרקים לשדות, מחשבים את האקספוננט האמיתי, ומזיזים את הנקודה במנטיסה.", do=show("c-r"), hold=0.4),
], stage='<div class="fp-stack">'
         '<div id="f-0" class="fp-mid h">$0 < E < 255$</div>'
         '<div id="f-1" class="fp-big h" style="font-size:58px">$X=(-1)^S\\cdot 2^{E-127}\\cdot 1.F$</div>'
         '<div class="fp-stack" style="flex-direction:row;justify-content:center;gap:40px">'
         '<span id="f-s" class="fp-g fp-s h" style="font-size:30px">$(-1)^S$</span>'
         '<span id="f-e" class="fp-g fp-e h" style="font-size:30px">$2^{E-127}$</span>'
         '<span id="f-m" class="fp-g fp-f h" style="font-size:30px">$1.F$</span></div>'
         '<div id="f-p" class="fp-mid h">$0.b_{22}b_{21}b_{20}\\ldots \\;\\to\\; '
         '\\tfrac12,\\ \\tfrac14,\\ \\tfrac18,\\ \\ldots$</div></div>',
   panel=st.card("c-s", "plain", "<b>סימן</b>: $S=0$ פלוס, $S=1$ מינוס")
         + st.card("c-e", "plain", "<b>חזקה</b>: $E-127$, ההטיה היא $127$")
         + st.card("c-m", "plain", "<b>מנטיסה</b>: $1.F$ בבינארי")
         + st.card("c-1", "rule", "🔑 האחת שלפני הנקודה סמויה: לא נשמרת במילה")
         + st.card("c-r", "rule", "🔑 שדות ← $E-127$ ← $1.F$ ← מזיזים את הנקודה"))

ex1 = Scene("ex1", "מילה חיובית", [
    P("נתחיל במילה $\\mathtt{0x41340000}$. קודם פותחים לביטים ומחלקים לשדות.", do=show("a-1", *ALL("wa"))),
    P("הסימן אפס, כלומר המספר חיובי.", do=show("a-s")),
    P("האקספוננט: אחת, חמישה אפסים, אחת, אפס. זה מאה עשרים ושמונה ועוד שתיים, מאה שלושים.", do=show("a-e")),
    P("נחסר את ההטיה: מאה שלושים פחות מאה עשרים ושבע זה שלוש.", do=show("x-1")),
    P("השבר מתחיל באפס אחת אחת אפס אחת, ואחריו רק אפסים.", do=show("a-f")),
    P("אז המנטיסה היא אחת, נקודה, אפס אחת אחת אפס אחת.", do=show("x-2")),
    P("עכשיו כופלים בשתיים בחזקת שלוש. בבינארי זה פשוט: מזיזים את הנקודה שלושה מקומות ימינה.", do=show("x-3")),
    P("מקבלים אחת אפס אחת אחת, נקודה, אפס אחת.", hold=0.2),
    P("החלק השלם הוא שמונה ועוד שתיים ועוד אחת, אחת עשרה. ואחרי הנקודה: אפס חצאים ורבע אחד.", do=show("x-4")),
    P("הערך הוא אחת עשרה ורבע.", do=show("a-v"), hold=0.4),
], stage=f'<div class="fp-stack" style="gap:18px">{WA}'
         '<div id="x-1" class="fp-mid h">$E-127=130-127=3$</div>'
         '<div id="x-2" class="fp-mid h">$1.F=1.01101_2$</div>'
         '<div id="x-3" class="fp-mid h">$1.01101_2\\cdot 2^3=1011.01_2$</div>'
         '<div id="x-4" class="fp-mid h">$=8+2+1+\\tfrac14=11.25$</div></div>',
   panel=st.card("a-1", "ex", "$\\mathtt{0x41340000}$")
         + st.card("a-s", "plain", "$S=0$: חיובי")
         + st.card("a-e", "plain", "$E=10000010_2=130$")
         + st.card("a-f", "plain", "$F=\\mathtt{01101}000\\ldots$")
         + st.card("a-v", "rule", "🔑 $X=11.25$"))

ex2 = Scene("ex2", "שלילי, ואקספוננט שלילי", [
    P("מילה שנייה: $\\mathtt{0xC0E00000}$.", do=show("b-1", *ALL("wb"))),
    P("הספרה הראשונה היא $\\mathtt{C}$, ולכן הסימן אחת: המספר שלילי.", do=show("b-s"),
      say="הספרה הראשונה היא סִי, ולכן הסימן אחת: המספר שלילי."),
    P("האקספוננט: אחת, שישה אפסים, אחת. מאה עשרים ותשע, והאקספוננט האמיתי שתיים.", do=show("b-e")),
    P("השבר מתחיל באחת אחת. המנטיסה: אחת נקודה אחת אחת.", do=show("b-f")),
    P("מזיזים את הנקודה שני מקומות: אחת אחת אחת, כלומר שבע. ועם הסימן: מינוס שבע.", do=show("b-v"), hold=0.3),
    P("עכשיו מילה שהאקספוננט שלה קטן ממאה עשרים ושבע: $\\mathtt{0x3E600000}$.",
      do=hide("b-sw1", "b-1", "b-s") + show("b-sw2", "m-1", "b-2")),
    P("השדה $E$ הוא מאה עשרים וארבע. פחות מאה עשרים ושבע, זה מינוס שלוש.", do=show("m-2"),
      say="השדה אִי הוא מאה עשרים וארבע. פחות מאה עשרים ושבע, זה מינוס שלוש."),
    P("המנטיסה שוב אחת נקודה אחת אחת, כלומר אחת ושלושה רבעים.", do=show("m-3")),
    P("וכשהחזקה שלילית, מזיזים את הנקודה שמאלה: שלושה מקומות. מקבלים שבע חלקי שלושים ושתיים.", do=show("m-4")),
    P("המלכודת: לשכוח את האחת הסמויה ולקחת רק אפס נקודה אחת אחת. זה נותן שלוש חלקי שלושים ושתיים.",
      do=show("b-t")),
    P("זכרו: במספר נורמלי המנטיסה תמיד בין אחת לשתיים.", hold=0.4),
], stage='<div class="swap" style="--swap-h:600px">'
         f'<div id="b-sw1"><div class="fp-stack" style="gap:18px">{WB}'
         '<div id="b-e" class="fp-mid h">$E=129,\\quad E-127=2$</div>'
         '<div id="b-f" class="fp-mid h">$1.F=1.11_2$</div>'
         '<div id="b-v" class="fp-mid h">$-1.11_2\\cdot 2^2=-111_2=-7$</div></div></div>'
         '<div id="b-sw2" class="h"><div class="fp-stack" style="gap:22px">'
         f'<div id="m-1" class="h">{fp.split("cs", W3).replace(" h", "")}</div>'
         '<div id="m-2" class="fp-mid h">$E=01111100_2=124,\\quad E-127=-3$</div>'
         '<div id="m-3" class="fp-mid h">$1.F=1.11_2=1\\tfrac34$</div>'
         '<div id="m-4" class="fp-mid h">$1.11_2\\cdot 2^{-3}=0.00111_2=\\tfrac{7}{32}$</div></div></div></div>',
   panel=st.card("b-1", "ex", "$\\mathtt{0xC0E00000}$")
         + st.card("b-s", "plain", "$S=1$: שלילי")
         + st.card("b-2", "ex", "$\\mathtt{0x3E600000}$")
         + st.card("b-t", "trap", "⚠️ המנטיסה היא $1.F$, לא $0.F$: בלי האחת יוצא $\\tfrac{3}{32}$ במקום $\\tfrac{7}{32}$"))

STEM = ('<div class="qstem"><span class="qid">בסגנון מבחן</span>מה ערכו בבסיס 10 של המספר '
        '<span dir="ltr">$\\mathtt{0xC1A54000}$</span> המיוצג ב-Single Precision?</div>')
exam = Scene("exam", "שאלה בסגנון מבחן", [
    P("ועכשיו שאלה בסגנון מבחן: מה הערך של המילה $\\mathtt{0xC1A54000}$? יש ארבע תשובות.", do=show("q-opts")),
    P("לפני שמסתכלים על התשובות, מחשבים בעצמנו. מפרקים לשדות.", do=show(*ALL("wq"))),
    P("הספרה הראשונה $\\mathtt{C}$, אז הסימן אחת: המספר שלילי. זה פוסל את התשובה החיובית.",
      say="הספרה הראשונה סִי, אז הסימן אחת: המספר שלילי. זה פוסל את התשובה החיובית.", do=show("q-x-b")),
    P("האקספוננט: אחת, ארבעה אפסים, אחת אחת. מאה שלושים ואחת, והאקספוננט האמיתי ארבע.", do=show("y-1")),
    P("השבר: אפס אחת אפס אפס אחת אפס אחת אפס אחת, ואחריו אפסים.", do=show("y-2")),
    P("מזיזים את הנקודה ארבעה מקומות ימינה: אחת אפס אחת אפס אפס, נקודה, אחת אפס אחת אפס אחת.", do=show("y-3")),
    P("החלק השלם הוא שש עשרה ועוד ארבע, עשרים.", do=show("y-4")),
    P("ואחרי הנקודה: חצי ועוד שמינית ועוד אחד חלקי שלושים ושתיים, כלומר עשרים ואחת חלקי שלושים ושתיים.",
      do=show("y-5")),
    P("התשובה: מינוס עשרים ועשרים ואחת חלקי שלושים ושתיים.", do=show("q-ok-a"), hold=0.3),
    P("ומאיפה באו המסיחים? מי ששכח את האחת הסמויה מקבל מינוס ארבע ועשרים ואחת חלקי שלושים ושתיים.",
      do=show("q-x-c", "q-n-c")),
    P("ומי שחיסר מאה עשרים ושמונה במקום מאה עשרים ושבע, הזיז את הנקודה רק שלושה מקומות.",
      do=show("q-x-d", "q-n-d"), hold=0.5),
], stage=f'<div class="fp-stack" style="gap:16px">{WQW}'
         '<div id="y-1" class="fp-mid h">$E=10000011_2=131,\\quad E-127=4$</div>'
         '<div id="y-2" class="fp-mid h">$1.F=1.0100101010_2$</div>'
         '<div id="y-3" class="fp-mid h">$1.0100101010_2\\cdot 2^4=10100.101010_2$</div>'
         '<div id="y-4" class="fp-mid h">$10100_2=16+4=20$</div>'
         '<div id="y-5" class="fp-mid h">$0.10101_2=\\tfrac12+\\tfrac18+\\tfrac1{32}=\\tfrac{21}{32}$</div></div>',
   panel=STEM + st.options("q", OPTS, notes={"c": "בלי 1 סמוי", "d": "הטיה 128"}))

recap = Scene("recap", "סיכום", [
    P("לסיכום: מספר נורמלי הוא מינוס אחת בחזקת הסימן, כפול שתיים בחזקת האקספוננט האמיתי, כפול המנטיסה.",
      do=show("r-1")),
    P("האקספוננט האמיתי הוא השדה פחות מאה עשרים ושבע, והוא יכול להיות שלילי.", do=show("r-2")),
    P("המנטיסה היא אחת נקודה השבר. את האחת לא רואים במילה, אבל היא תמיד שם.", do=show("r-3")),
    P("ובבינארי, כפל בחזקה של שתיים הוא הזזת נקודה: ימינה לחזקה חיובית, שמאלה לשלילית.", do=show("r-4")),
    P("בשלב הבא נראה מה קורה בשני המקרים שהנוסחה לא מכסה: אקספוננט אפס ומאתיים חמישים וחמש.", hold=0.6),
], stage='<div class="fp-stack"><div class="fp-big" style="font-size:58px">$X=(-1)^S\\cdot 2^{E-127}\\cdot 1.F$</div>'
         '<div class="fp-cap">רק כאשר $0<E<255$</div></div>',
   panel=st.card("r-1", "rule", "🔑 $X=(-1)^S\\cdot 2^{E-127}\\cdot 1.F$")
         + st.card("r-2", "plain", "$E-127$: ההטיה היא $127$, החזקה יכולה להיות שלילית")
         + st.card("r-3", "trap", "⚠️ $1.F$ ולא $0.F$: האחת סמויה")
         + st.card("r-4", "rule", "🔑 כפל ב-$2^k$ = הזזת הנקודה $k$ מקומות"))

VIDEO = Video("I02", "ieee754", "פענוח מספר נורמלי", [title, idea, ex1, ex2, exam, recap], bank={})

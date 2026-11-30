# -*- coding: utf-8 -*-
"""I05 · שברים מחזוריים ועיגול — video script (build: tools/video/vid.py I05).

Source: courses/ieee754/C05.js (lesson + goal: encode a number whose binary form never ends, round the 23 fraction
bits to nearest, ties to even).
Exam anchor: 24B-A-Q3 (1000 2/3), which no guided quiz uses (vid.py refuses quiz ids) and which has no content twin
(25A-A-Q3 is 333 1/3, 23B-B-Q3 333 2/9, 23A-B-Q3 -31 1/5: other numbers). Solved by building the word: the exponent
and the first fraction bits keep two options, the cut bits (1010…, more than half) pick the rounded-up one.
Avoided on purpose: every number of the C05 quiz and lesson (1/3 itself = 0x3EAAAAAB, 0.1, 1/12, 1+2^-24,
1+3·2^-24) and of the boss (-1/384). The tie rule is shown on bit patterns only, with no number, since C05-Q4/Q5
are ties. Worked examples: 5 1/3 -> 0x40AAAAAB (round up), 4 1/5 -> 0x40866666 (round down).
Every word below is rounded exactly here (Fractions, ties to even) and asserted against the hardware (fp.encode).
"""
from fractions import Fraction as Fr
from vid import P, Scene, Video, show, hide, BANK
import stage as st
import w_ieee754 as fp


def norm(a):
    """a > 0 -> (e, m) with a = m·2^e, 1 <= m < 2"""
    e = 0
    while a >= 2:
        a, e = a / 2, e + 1
    while a < 1:
        a, e = a * 2, e - 1
    return e, a


def bits_after(m, n):
    """the first n binary digits of m - 1 (m in [1,2))"""
    r, out = m - 1, ""
    for _ in range(n):
        r *= 2
        out += str(int(r))
        r -= int(r)
    return out


def rne(x):
    """the float32 word nearest to x (x > 0, normal range), ties to even, and the cut part in units of the last bit"""
    e, m = norm(x)
    q, cut = divmod((m - 1) * 2 ** 23, 1)
    up = cut > Fr(1, 2) or (cut == Fr(1, 2) and q % 2 == 1)
    return ((e + 127) << 23) + int(q) + up, cut, up


# ---------------------------------------------------------------- numbers (verified)
X1 = 5 + Fr(1, 3)
e1, m1 = norm(X1)
W1, cut1, up1 = rne(X1)
assert f"{5:b}" == "101" and e1 == 2 and e1 + 127 == 129
assert bits_after(m1, 30) == "01" + "01" * 14                      # 1.01|0101… : 5 = 101, 1/3 = 0.0101…
assert bits_after(m1, 23).endswith("010") and bits_after(m1, 27)[23:] == "1010"
assert Fr(1, 2) < cut1 == Fr(2, 3) and up1 and W1 == 0x40AAAAAB == fp.encode(float(X1))
assert fp.bits(W1)[9:] == bits_after(m1, 20) + "011"
assert abs(fp.value(W1) - X1) < abs(fp.value(W1 - 1) - X1)          # rounded up is nearer than cut

X2 = 4 + Fr(1, 5)
e2, m2 = norm(X2)
W2, cut2, up2 = rne(X2)
assert f"{4:b}" == "100" and e2 == 2 and bits_after(m2, 30) == "00" + "0011" * 7
assert bits_after(m2, 27)[23:] == "0110" and cut2 < Fr(1, 2) and not up2
assert W2 == 0x40866666 == fp.encode(float(X2)) and fp.bits(W2)[9:] == bits_after(m2, 23)
assert abs(fp.value(W2) - X2) < abs(fp.value(W2 + 1) - X2)

# exam 24B-A-Q3: 1000 2/3
Q = BANK["24B-A-Q3"]
assert Q["correctId"] == "a" and "1000\\frac{2}{3}" in Q["question"]
OW = {o["id"]: int(o["value"], 16) for o in Q["options"]}
XQ = 1000 + Fr(2, 3)
eQ, mQ = norm(XQ)
WQ, cutQ, upQ = rne(XQ)
assert f"{1000:b}" == "1111101000" == "1" + "111101000" and 1000 == 512 + 256 + 128 + 64 + 32 + 8
assert eQ == 9 and eQ + 127 == 136 == 0b10001000
assert bits_after(mQ, 23) == "111101000" + "10" * 7 and bits_after(mQ, 27)[23:] == "1010"
assert cutQ == Fr(2, 3) and upQ and WQ == OW["a"] == 0x447A2AAB == fp.encode(float(XQ))
assert OW["b"] == WQ - 1                                             # the cut without rounding
assert all(fp.fields(w)[:2] == (0, 136) for w in OW.values())        # sign and E decide nothing
assert {i for i in OW if fp.bits(OW[i])[9:18] == "111101000"} == {"a", "b"}   # the bits of 1000 keep two
OPTS = [(o["id"], f'<span class="nobr" dir="ltr" style="font-family:Consolas">{o["value"]}</span>') for o in Q["options"]]

# ---------------------------------------------------------------- figures
WA = fp.word("wa", W1)
WB = fp.word("wb", W2)
CUT = lambda pfx, keep, cut: (f'<div class="fp-mid" id="{pfx}" dir="ltr" style="font-family:Consolas">'
                              f'<span class="fp-g fp-f">{keep}</span> | <span style="color:var(--warn)">{cut}…</span></div>')

# ---------------------------------------------------------------- scenes
title = Scene("title", "", [
    P("יש מספרים שהכתיב הבינארי שלהם לא נגמר, כמו שליש או חמישית."),
    P("לשבר יש רק עשרים ושלושה ביטים, אז חייבים לחתוך. היום נלמד לחתוך נכון: לעגל לקרוב."),
    P("נקודד שני מספרים, אחד מעוגל למעלה ואחד למטה, ונפתור שאלה אמיתית ממבחן.", hold=0.4),
], stage='<div class="kicker">I05 · נקודה צפה IEEE-754</div><h1>שברים מחזוריים ועיגול</h1>'
         '<p>לקודד מספר שהכתיב הבינארי שלו אינסופי, ולעגל נכון את 23 ביטי השבר.</p>', layout="title")

idea = Scene("idea", "עיגול לקרוב", [
    P("אחרי הנירמול לוקחים עשרים ושלושה ביטים לשבר. מה שאחריהם נחתך.", do=show("k-0")),
    P("הביט העשרים ושלושה הוא היחידה האחרונה. את החלק החתוך משווים לחצי יחידה.", do=show("k-1")),
    P("אם הביט החתוך הראשון הוא אפס, החתוך קטן מחצי. משאירים את הביטים כמו שהם: עיגול למטה.",
      do=show("k-2", "c-1")),
    P("אם הוא אחת, ואחריו יש עוד אחת כלשהי, החתוך גדול מחצי. מוסיפים אחת לביט האחרון: עיגול למעלה.",
      do=show("k-3", "c-2")),
    P("ואם הוא אחת ואחריו רק אפסים, זה בדיוק חצי: תיקו.", do=show("k-4")),
    P("בתיקו בוחרים מבין שני השכנים את זה שהביט האחרון שלו אפס. קוראים לזה עיגול לזוגי.", do=show("c-3")),
    P("בשברים מחזוריים כמעט אין תיקו, כי החזרה לא נגמרת. אבל אחרי חיבור, כמו שנראה בהמשך, הוא כן קורה.",
      hold=0.4),
], stage='<div class="fp-stack" style="gap:26px">'
         '<div id="k-0" class="fp-mid h" style="font-family:Consolas">1.<span class="fp-g fp-f">'
         'b₁ b₂ … b₂₃</span> | <span style="color:var(--warn)">b₂₄ b₂₅ …</span></div>'
         '<div id="k-1" class="fp-cap h">היחידה האחרונה = הביט ה-23 · החתוך נמדד ביחידות שלו</div>'
         '<div id="k-2" class="fp-mid h" style="font-family:Consolas">…<span class="fp-g fp-f">x</span> | '
         '<span style="color:var(--warn)">0…</span> → למטה</div>'
         '<div id="k-3" class="fp-mid h" style="font-family:Consolas">…<span class="fp-g fp-f">x</span> | '
         '<span style="color:var(--warn)">1…1…</span> → למעלה</div>'
         '<div id="k-4" class="fp-mid h" style="font-family:Consolas">…<span class="fp-g fp-f">x</span> | '
         '<span style="color:var(--warn)">1000…</span> → תיקו</div></div>',
   panel=st.card("c-1", "plain", "חתוך $<\\tfrac12$: עיגול למטה")
         + st.card("c-2", "plain", "חתוך $>\\tfrac12$: מוסיפים 1 לביט האחרון")
         + st.card("c-3", "rule", "🔑 בדיוק $\\tfrac12$: לשכן שהביט האחרון שלו $0$"))

ex1 = Scene("ex1", "עיגול למעלה", [
    P("נקודד חמש ושליש. חמש זה אחת אפס אחת, ושליש בבינארי הוא אפס נקודה אפס אחת אפס אחת, וחוזר.",
      do=show("a-1", "x-1")),
    P("ביחד: אחת אפס אחת, נקודה, אפס אחת אפס אחת, בלי סוף.", do=show("x-2")),
    P("מנרמלים: הנקודה זזה שני מקומות שמאלה. החזקה שתיים, והשדה $E$ מאה עשרים ותשע.", do=show("x-3", "a-e"),
      say="מנרמלים: הנקודה זזה שני מקומות שמאלה. החזקה שתיים, והשדה אִי מאה עשרים ותשע."),
    P("השבר: אפס אחת, ואחריו אפס אחת שוב ושוב. עשרים ושלושה ביטים נגמרים בדיוק באפס.", do=show("x-4")),
    P("החתוך מתחיל באחת אפס אחת אפס. הביט הראשון אחת, ויש עוד אחדות אחריו: יותר מחצי.", do=show("a-c")),
    P("למעשה החתוך הוא שני שלישים מהיחידה האחרונה. לכן מעגלים למעלה: הסוף אפס אחת אפס הופך לאפס אחת אחת.",
      do=show("x-5")),
    P("מציבים במילה, וקוראים בארבעות.", do=show(*[f"wa-n-{k}" for k in range(8)], "wa-s", "wa-e", "wa-f")),
    P("המילה היא $\\mathtt{0x40AAAAAB}$. בלי העיגול היה יוצא $\\mathtt{A}$ בסוף, ולא $\\mathtt{B}$.",
      do=show("a-v"), say="המילה היא הֶקְסָה ארבע אפס, ואחריו חמש פעמים אֵיי, ובסוף בִּי. בלי העיגול היה יוצא אֵיי בסוף, ולא בִּי."),
    P("והעיגול נכון גם בערכים: המילה המעוגלת קרובה יותר לחמש ושליש מהמילה החתוכה.", hold=0.4),
], stage=f'<div class="fp-stack" style="gap:18px">'
         '<div id="x-1" class="fp-mid h">$5=101_2,\\quad \\tfrac13=0.0101\\ldots_2$</div>'
         '<div id="x-2" class="fp-mid h">$5\\tfrac13=101.010101\\ldots_2$</div>'
         '<div id="x-3" class="fp-mid h">$=1.01\\,0101\\ldots_2\\cdot 2^{2}$</div>'
         f'<div id="x-4" class="h">{CUT("x-4i", bits_after(m1, 23), bits_after(m1, 27)[23:])}</div>'
         f'<div id="x-5" class="h">{CUT("x-5i", fp.bits(W1)[9:], "")}</div>'
         f'{WA}</div>',
   panel=st.card("a-1", "ex", "$5\\tfrac13$")
         + st.card("a-e", "plain", "$E=2+127=129$")
         + st.card("a-c", "plain", "חתוך $1010\\ldots=\\tfrac23$ יחידה $>\\tfrac12$: למעלה")
         + st.card("a-v", "rule", "🔑 $5\\tfrac13\\approx\\mathtt{0x40AAAAAB}$"))

ex2 = Scene("ex2", "עיגול למטה", [
    P("עכשיו ארבע וחמישית. חמישית בבינארי היא אפס נקודה אפס אפס אחת אחת, וחוזר.", do=show("b-1", "y-1")),
    P("ארבע זה אחת אפס אפס. ביחד: אחת אפס אפס, נקודה, אפס אפס אחת אחת שוב ושוב.", do=show("y-2")),
    P("גם כאן הנקודה זזה שני מקומות, והשדה $E$ שוב מאה עשרים ותשע.", do=show("y-3"),
      say="גם כאן הנקודה זזה שני מקומות, והשדה אִי שוב מאה עשרים ותשע."),
    P("השבר מתחיל באפס אפס, ואחריו אפס אפס אחת אחת שוב ושוב. עשרים ושלושה ביטים נגמרים באחת אחת אפס.",
      do=show("y-4")),
    P("והחתוך מתחיל באפס. כלומר פחות מחצי, ומעגלים למטה: פשוט חותכים.", do=show("b-c")),
    P("המילה: $\\mathtt{0x40866666}$.", do=show(*[f"wb-n-{k}" for k in range(8)], "wb-s", "wb-e", "wb-f", "b-v"),
      say="המילה: הֶקְסָה ארבע אפס שמונה, ואחריו חמש פעמים שש."),
    P("המלכודת: לראות את האחדות שחוזרות ולעגל למעלה מתוך הרגל. מה שקובע הוא רק הביט החתוך הראשון, והביטים שאחריו.",
      do=show("b-t"), hold=0.4),
], stage=f'<div class="fp-stack" style="gap:18px">'
         '<div id="y-1" class="fp-mid h">$\\tfrac15=0.0011\\,0011\\ldots_2$</div>'
         '<div id="y-2" class="fp-mid h">$4\\tfrac15=100.0011\\,0011\\ldots_2$</div>'
         '<div id="y-3" class="fp-mid h">$=1.00\\,0011\\,0011\\ldots_2\\cdot 2^{2},\\quad E=129$</div>'
         f'<div id="y-4" class="h">{CUT("y-4i", bits_after(m2, 23), bits_after(m2, 27)[23:])}</div>'
         f'{WB}</div>',
   panel=st.card("b-1", "ex", "$4\\tfrac15$")
         + st.card("b-c", "plain", "חתוך $0110\\ldots<\\tfrac12$: למטה")
         + st.card("b-v", "rule", "🔑 $4\\tfrac15\\approx\\mathtt{0x40866666}$")
         + st.card("b-t", "trap", "⚠️ מעגלים לפי הביטים החתוכים, לא לפי מה שנראה בסוף"))

STEM = (f'<div class="qstem"><span class="qid">{Q["id"]}</span>כיצד ייוצג $1000\\frac{{2}}{{3}}$ ב-Single Precision? '
        'נתון: $\\frac23=[0.10\\,10\\,10\\ldots]_2$</div>')
exam = Scene("exam", "שאלה ממבחן", [
    P("שאלה ממבחן: איך ייוצג אלף ושני שלישים? נתון ששני שלישים בבינארי הם אחת אפס שחוזר.", do=show("q-opts")),
    P("כל שש המילים מתחילות ב-$\\mathtt{447}$, כלומר סימן אפס ואותו אקספוננט. ההכרעה בשבר.",
      say="כל שש המילים מתחילות בארבע ארבע שבע, כלומר סימן אפס ואותו אקספוננט. ההכרעה בשבר."),
    P("אלף בבינארי: חמש מאות שתים עשרה, מאתיים חמישים ושש, מאה עשרים ושמונה, שישים וארבע, שלושים ושתיים, ושמונה.",
      do=show("z-1")),
    P("כלומר חמש אחדות, אפס, אחת, ושלושה אפסים. עשר ספרות, ולכן החזקה תשע.", do=show("z-2")),
    P("השדה $E$ הוא תשע ועוד מאה עשרים ושבע, מאה שלושים ושש. זה מתאים לכל האפשרויות.", do=show("z-3"),
      say="השדה אִי הוא תשע ועוד מאה עשרים ושבע, מאה שלושים ושש. זה מתאים לכל האפשרויות."),
    P("השבר מתחיל בתשעת הביטים של אלף שאחרי האחת המובילה. רק בשתי מילים הם נכונים.", do=show("z-4"),
      say="השבר מתחיל בתשעת הביטים של אלף שאחרי האחת המובילה. רק בשתי מילים הם נכונים."),
    P("זה פוסל את המילים שמתחילות ב-$\\mathtt{447B}$ וב-$\\mathtt{447D}$.",
      do=show("q-x-c", "q-x-d", "q-x-e", "q-x-f"),
      say="זה פוסל את המילים שמתחילות בארבע ארבע שבע בִּי ובארבע ארבע שבע דִּי."),
    P("נשארו ארבעה עשר ביטים, ושני השלישים ממלאים אותם: אחת אפס, שבע פעמים. הסוף הוא אחת אפס.", do=show("z-5")),
    P("והחתוך? שוב אחת אפס אחת אפס, כלומר שני שלישים מהיחידה. יותר מחצי: עיגול למעלה.", do=show("z-6")),
    P("אחת אפס בסוף הופך לאחת אחת, והספרה האחרונה היא $\\mathtt{B}$. התשובה: $\\mathtt{0x447A2AAB}$.",
      do=show("q-ok-a", "q-x-b", "q-n-b"),
      say="אחת אפס בסוף הופך לאחת אחת, והספרה האחרונה היא בִּי. התשובה: הֶקְסָה ארבע ארבע שבע אֵיי שתיים אֵיי אֵיי בִּי."),
    P("והמילה שנגמרת ב-$\\mathtt{A}$ היא בדיוק המלכודת: חיתוך בלי עיגול.", hold=0.5,
      say="והמילה שנגמרת באֵיי היא בדיוק המלכודת: חיתוך בלי עיגול."),
], stage='<div class="fp-stack" style="gap:16px">'
         '<div id="z-1" class="fp-mid h">$1000=512+256+128+64+32+8$</div>'
         '<div id="z-2" class="fp-mid h">$=1111101000_2=1.111101000_2\\cdot 2^{9}$</div>'
         '<div id="z-3" class="fp-mid h">$E=9+127=136=10001000_2$</div>'
         '<div id="z-4" class="fp-mid h" style="font-family:Consolas"><span class="fp-g fp-f">111101000</span>'
         '<span style="color:var(--muted)">??????????????</span></div>'
         f'<div id="z-5" class="h">{CUT("z-5i", bits_after(mQ, 23), bits_after(mQ, 27)[23:])}</div>'
         f'<div id="z-6" class="h">{CUT("z-6i", fp.bits(WQ)[9:], "")}</div></div>',
   panel=STEM + st.options("q", OPTS, notes={"b": "בלי עיגול"}))

recap = Scene("recap", "סיכום", [
    P("לסיכום: כשהשבר אינסופי, כותבים עשרים ושלושה ביטים ובודקים את מה שנחתך.", do=show("r-1")),
    P("ביט חתוך ראשון אפס: למטה. אחת ועוד אחדות אחריו: למעלה. אחת ואחריו רק אפסים: תיקו, לזוגי.", do=show("r-2")),
    P("וכשהאפשרויות במבחן נבדלות רק בספרה האחרונה, ההכרעה תמיד בעיגול.", do=show("r-3")),
    P("בשלב הבא נשאל כמה רחוקים זה מזה שני מספרים סמוכים. נתראה.", hold=0.6),
], stage='<div class="fp-stack">'
         + CUT("r-c", "…x", "b₂₄ b₂₅ …") + '</div>',
   panel=st.card("r-1", "rule", "🔑 23 ביטים, ואז בודקים את החתוך")
         + st.card("r-2", "plain", "$0\\ldots$ למטה · $1\\ldots1\\ldots$ למעלה · $1000\\ldots$ לזוגי")
         + st.card("r-3", "trap", "⚠️ אפשרויות שנבדלות בספרה האחרונה: בדקו את העיגול"))

VIDEO = Video("I05", "ieee754", "שברים מחזוריים ועיגול", [title, idea, ex1, ex2, exam, recap], bank={"24B-A-Q3": "a"})

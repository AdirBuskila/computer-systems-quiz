# Video plan: מבוא למערכות מחשב

One narrated video per guided level (presenter Shosh), built with `tools/video/vid.py <ID>`.
Video id = course letter + level number: **I** = ieee754, **B** = boolean, **M** = mips_enc, **T** = mips_trace
(course order as in course.config.json `needHelp`). Scripts: `videos/<course>/<ID>/<ID>.py`.

Exam anchors: a bank id that no guided quiz uses (`app_config.quiz_ids()`, 36 ids, all from the boss levels and
from the mips_enc / mips_trace level quizzes) and that is not a content twin of one. The anchors below are
candidates: the script author re-checks twins against every level file of the course (the level quizzes of
ieee754, boolean and mips_trace C01..C08 also contain original items, not only bank ids). Known twins in the
bank (same content under two ids): 23B-B-Q3 = 24A-A-Q3, 23B-B-Q1 = 24A-A-Q1, 22B-A-Q1 ≈ 24B-A-Q1,
23B-B-Q17 = 24A-A-Q17, 23B-B-Q7 ≈ 24A-A-Q7, 23B-B-Q10 = 24A-A-Q10. Twins of quiz items, never to be used:
24B-A-Q2 (= 23B-B-Q2, M07 quiz), 25B-A-Q7 (≈ 25A-A-Q7, I08 boss), 22A-A-Q13 / 22B-A-Q13 (= 24B-A-Q13, T04 quiz),
24A-A-Q13 (= 23B-B-Q13, T09 boss), 25B-A-Q19 (near 22B-A-Q19, M03 quiz: same registers, other funct),
24S-A-Q7 / 22A-A-Q7 (same counting idea as 24B-A-Q7, I08 boss: check before use).
Each anchor is used by one video only.

## ieee754 — נקודה צפה IEEE-754 (8 levels, boss: C08)

| Video | Level | Title | Goal | Boss | Worked examples (planned) | Exam anchor |
|---|---|---|---|---|---|---|
| I01 | C01 | מבנה 32 הביטים | לפרק מילה של 32 ביטים (הקסה) לשלושת השדות | – | 0x40B00000 (S=0, E=129), 0xC2F50000 (S=1, E=133: E straddles hex digits) | **23A-A-Q3** (-17 1/7: eliminate options by their fields) — written |
| I02 | C02 | פענוח מספר נורמלי | ערך של מילה עם 0<E<255: 1 סמוי והטיה | – | decode two fresh words (one positive with F≠0, one negative), e.g. 0x41340000, 0xC0E00000 | original בסגנון מבחן (the only decode item, 22B-B-Q3, is in the boss) |
| I03 | C03 | אפס, דנורמלים, אינסוף ו-NaN | לזהות E=0 / E=255 ולחשב ערכים קיצוניים | – | ±0, a denormal word, 0x7F800000 vs a NaN word; largest finite | original בסגנון מבחן (23B-A-Q7 and 24S-A-Q3 are boss items) |
| I04 | C04 | קידוד מספר פשוט | עשרוני עם כתיב בינארי סופי → הקסה | – | 6.75, -0.15625 (finite binary) | original בסגנון מבחן |
| I05 | C05 | שברים מחזוריים ועיגול | קידוד עם שבר מחזורי ועיגול נכון | – | 5 1/3 (round up), 2 1/5 (round down) | **24B-A-Q3** (1000 2/3; alt 23A-B-Q3, 25A-A-Q3) |
| I06 | C06 | מרווחים, יחסים וספירה | מרחק בין מספרים סמוכים, יחס, ספירה | – | gap at E=130 and at E=150; count of numbers with gap 1/2 | **22B-A-Q7** (which interval has more numbers; alt 22B-B-Q7) |
| I07 | C07 | חיבור, שגיאת עיגול ודנורמלים | מתי חיבור מדויק / מעוגל / אינסוף / דנורמל | – | 1 + 2^-23 exact vs 1 + 2^-24 rounded; overflow to ∞ | **23A-B-Q7** (exponents differ by 1; alt 22A-A-Q3) |
| I08 | C08 | בוס: שאלות מבחן אמיתיות | שאלות נקודה צפה כמו במבחן | ✔ | walkthrough of 3 exam questions | **23B-B-Q3** (333 2/9), **22B-B-Q7**, **23A-A-Q7** |

## boolean — אלגברה בוליאנית ושקילויות (8 levels, boss: C08)

All boolean exam items are "which equation is (not) correct" with four equations; the free ones (not quiz, twins
merged) are 22B-A-Q1, 22B-B-Q1, 23A-B-Q1, 23B-B-Q1, 25A-A-Q1. Every equation verdict must be checked by a full
truth table (tools/verify/needhelp/boolean/bexpr.py).

| Video | Level | Title | Goal | Boss | Worked examples (planned) | Exam anchor |
|---|---|---|---|---|---|---|
| B01 | C01 | AND, OR, NOT וטבלת אמת | הצבה, סדר פעולות, מספר שורות | – | $\bar A B + C$ at two assignments; truth table of 3 variables | original בסגנון מבחן |
| B02 | C02 | XOR: ההגדרה והחוקים | XOR של כמה ביטים, צמצום שרשרת | – | parity of 1011; $A\oplus B\oplus A\oplus C$ | original בסגנון מבחן |
| B03 | C03 | דה מורגן, בליעה ופישוט | דה מורגן ובליעה לפישוט | – | $\overline{A+\bar B C}$; $X+XY$, $X+\bar X Y$ on new expressions | original בסגנון מבחן |
| B04 | C04 | משלים של XOR (XNOR) | קווים על XOR, פתיחת XOR | – | $\overline{A\oplus B}=\bar A\oplus B$; $\overline{\bar A\oplus\bar B}$ | original בסגנון מבחן |
| B05 | C05 | בדיקת שקילות והצבה פוסלת | לפסול בהצבה אחת או לאשר בטבלה | – | one false identity refuted by one assignment, one true identity by a full table | **25A-A-Q1** |
| B06 | C06 | מינטרמים וסכום מכפלות | סכום מינטרמים ואינדקסים | – | minterms of a 3-variable majority function | **22B-B-Q1** (3-variable XOR as minterm sums) |
| B07 | C07 | משוואות ארוכות כמו במבחן | שרשראות XOR ו-$X+\bar X Y$ ארוכות | – | a 4-variable XOR chain; a long absorption chain | **23A-B-Q1** |
| B08 | C08 | מבחן גמר: שאלות מהמבחנים | שאלות "איזו משוואה נכונה" בלי רמזים | ✔ | walkthrough of 2 exam questions | **22B-A-Q1**, **23B-B-Q1** |

## mips_enc — קידוד פקודות MIPS (8 levels, boss: C08)

Every level quiz C02..C07 holds one bank id (see quiz_ids); the checker is tools/verify/needhelp/mips_enc/mips.py.

| Video | Level | Title | Goal | Boss | Worked examples (planned) | Exam anchor |
|---|---|---|---|---|---|---|
| M01 | C01 | שלושה פורמטים ושדות | הפורמטים, רוחב השדות, מספרי אוגרים | – | R/I/J field widths; $t3, $s5, $sp → numbers | original בסגנון מבחן |
| M02 | C02 | קידוד פקודות R | add/sub/and/or/xor/slt → הקסה | – | `sub $t1,$s2,$t0`, `or $v0,$a1,$s7` | **23B-B-Q17** (slt $v1,$t8,$s4; twin 24A-A-Q17 then unused) |
| M03 | C03 | פענוח פקודות R | מילת R → אסמבלי | – | two fresh R words (funct 0x20, 0x24) | **22B-B-Q19** (0x038BC024; alt 23B-A-Q19) |
| M04 | C04 | קידוד פקודות I | addi, ori, lw, sw כולל immediate שלילי | – | `addi $t2,$s1,-20`, `lw $t0,12($sp)` | **22A-A-Q17** (addi -333; alt 22B-B-Q17) |
| M05 | C05 | פענוח פקודות I | מילת I לפי op, immediate נכון | – | an addi word with negative immediate, an ori word | **23A-A-Q19** (0x231CC024; alt 24S-A-Q19, 22A-A-Q19) |
| M06 | C06 | הסתעפויות וקפיצות | offset של beq/bne, קידוד ופענוח j | – | forward and backward beq; a j target | **22B-A-Q17** (bne offset; alt 23B-B-Q19, 25A-A-Q19) |
| M07 | C07 | lui, ori ו-addi | מה נשאר באוגר אחרי lui/ori/addi | – | lui+ori, lui+addi with a sign-extended immediate | **22B-B-Q2** (alt 24S-A-Q2, 23A-B-Q2; never 24B-A-Q2) |
| M08 | C08 | מבחן מסכם | שאלות קידוד ופענוח בגודל מבחן | ✔ | walkthrough of 3 exam questions | **25A-A-Q17** (sw array[4]), **25A-A-Q19** (bne decode), **23A-A-Q2** |

## mips_trace — מעקב MIPS ואסמבלי↔C (9 levels, boss: C09)

Level files are generated (JSON-quoted keys, multi-line); the simulator is tools/verify/needhelp/mips_trace/core.py.

| Video | Level | Title | Goal | Boss | Worked examples (planned) | Exam anchor |
|---|---|---|---|---|---|---|
| T01 | C01 | קוראים פקודות ועוקבים אחרי אוגרים | מעקב add/sub/addi | – | a 4-line trace with a register reused as source and destination | original בסגנון מבחן |
| T02 | C02 | חשבון בלי פקודת כפל | a = 3a − 2b ב-add/sub | – | a = 5a − b, a = 2a + 3b, without changing b | **22A-A-Q10** (a = 4a − 3b; alt 24B-A-Q10, 22B-B-Q10) |
| T03 | C03 | השוואה והסתעפות | slt, beq, bne, j: אילו שורות מתבצעות | – | a slt/beq skip taken and not taken | original בסגנון מבחן |
| T04 | C04 | if ו-else בין C לאסמבלי | תרגום if / if-else בשני הכיוונים | – | if (a < b) and if (a >= b) with else | **23A-B-Q13** (alt 25A-A-Q13, 24S-A-Q13) |
| T05 | C05 | לולאות: מעקב וספירה | כמה פעמים הגוף רץ, כמה פקודות | – | a count-down loop; instruction count | **23A-B-Q10** (doubling loop) |
| T06 | C06 | מערכים ומצביעים | כתובת איבר, lw/sw, קידום מצביע | – | address of array[5]; pointer += 4 | original בסגנון מבחן |
| T07 | C07 | מסכות וביטים | לולאת מסכה, מה היא סופרת, ערך התחלתי | – | count the 1s of 0x2C with a shifting mask | original בסגנון מבחן (both bank mask loops are quiz/boss) |
| T08 | C08 | השלמת קוד חסר בלולאה על מערך | השלמת פקודות בתרגום לולאה | – | a sum loop with two missing lines | **25A-A-Q20** (alt 24S-A-Q20, 23A-B-Q20) |
| T09 | C09 | בוס: שאלות מבחן אמיתיות | מעקב, תרגום והשלמת קוד | ✔ | walkthrough of 3 exam questions | **22B-B-Q10**, **24S-A-Q13**, **23A-A-Q20** |

Totals: 33 videos (ieee754 8, boolean 8, mips_enc 8, mips_trace 9), 4 of them boss walkthroughs.

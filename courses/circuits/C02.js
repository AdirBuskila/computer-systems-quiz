/* Circuits course, level 2: the multiplexer: select lines, the sum-of-products equation, a function from constants */
COURSE_LEVEL("circuits", {
  id: "C02", order: 2, icon: "🔀", title: "מרבב (MUX)",
  goal: "לדעת איזו כניסה מרבב בוחר, לכתוב את המשוואה שלו, ולממש פונקציה במרבב.",
  source: "ai-verified",
  lesson: { html: String.raw`
<p>למרבב $2^k:1$ יש $2^k$ כניסות נתונים $I_0, I_1, \ldots$ ועוד $k$ קווי בחירה. היציאה שווה לכניסה שמספרה הוא ערך קווי הבחירה כמספר בינארי.</p>
<div class="lesson-formula">מרבב $2:1$: $F=\bar S\,I_0+S\,I_1$</div>
<div class="lesson-formula">מרבב $4:1$ עם $S_1S_0$: $F=\bar S_1\bar S_0 I_0+\bar S_1 S_0 I_1+S_1\bar S_0 I_2+S_1 S_0 I_3$</div>
<div class="lesson-rule">🔑 כל מחובר הוא מינטרם של קווי הבחירה כפול הכניסה שהוא בוחר. מרבב עם $k$ קווי בחירה מממש כל פונקציה של $k$ משתנים: מחברים לקווי הבחירה את המשתנים, ולכל כניסה $I_i$ את ערך הפונקציה ($0$ או $1$) בשורה $i$ של טבלת האמת.</div>
<div class="lesson-ex">דוגמה: מרבב $2:1$ עם $S=B$, $I_0=A$ ו-$I_1=\bar A$. $F=\bar B A+B\bar A=A\oplus B$.</div>
<div class="lesson-trap">⚠️ <strong>סדר קווי הבחירה.</strong> $S_1$ הוא ה-MSB. עם $S_1S_0=10$ נבחרת $I_2$, ולא $I_1$.</div>
` },
  questions: [
    { id: "C02-Q1", question: String.raw`במרבב $4:1$ קווי הבחירה הם $S_1S_0=10$. איזו כניסה מגיעה ליציאה?`,
      options: [{ id: "a", type: "math", value: "I_2" }, { id: "b", type: "math", value: "I_1" }, { id: "c", type: "math", value: "I_0" }, { id: "d", type: "math", value: "I_3" }],
      correctId: "a",
      explanation: String.raw`$[10]_2=2$, ולכן $I_2$. $I_1$ מתקבל מקריאת קווי הבחירה בסדר הפוך.`,
      recap: String.raw`קווי הבחירה כמספר בינארי, $S_1$ הוא ה-MSB` },
    { id: "C02-Q2", question: String.raw`כמה קווי בחירה יש למרבב $16:1$?`,
      options: [{ id: "a", value: "4" }, { id: "b", value: "16" }, { id: "c", value: "8" }, { id: "d", value: "2" }],
      correctId: "a",
      explanation: String.raw`$2^4=16$, ולכן $4$ קווי בחירה. $16$ הוא מספר כניסות הנתונים, לא מספר קווי הבחירה.`,
      recap: String.raw`$2^k$ כניסות: $k$ קווי בחירה` },
    { id: "C02-Q3", question: String.raw`במרבב $2:1$ מחברים $S=A$, $I_0=0$ ו-$I_1=B$. למה שווה היציאה?`,
      options: [{ id: "a", type: "math", value: "AB" }, { id: "b", type: "math", value: "A+B" }, { id: "c", type: "math", value: String.raw`\bar A B` }, { id: "d", type: "math", value: String.raw`A\oplus B` }],
      correctId: "a",
      explanation: String.raw`$F=\bar A\cdot0+A\cdot B=AB$. $\bar AB$ מתקבל אם מחליפים בין $I_0$ ל-$I_1$. $A+B$ דורש $I_0=B$ ו-$I_1=1$.`,
      recap: String.raw`$F=\bar S I_0+S I_1$` },
    { id: "C02-Q4", question: String.raw`במרבב $4:1$ קווי הבחירה הם $AB$ ($A$ הוא ה-MSB), והכניסות הן $I_0=0$, $I_1=1$, $I_2=1$, $I_3=0$. למה שווה היציאה?`,
      options: [{ id: "a", type: "math", value: String.raw`A\oplus B` }, { id: "b", type: "math", value: String.raw`\overline{A\oplus B}` }, { id: "c", type: "math", value: "A+B" }, { id: "d", type: "math", value: "AB" }],
      correctId: "a",
      explanation: String.raw`היציאה $1$ רק ב-$AB=01$ וב-$AB=10$: $\bar AB+A\bar B=A\oplus B$. $\overline{A\oplus B}$ דורש $1$ ב-$I_0$ וב-$I_3$. $A+B$ דורש גם $I_3=1$. $AB$ דורש רק $I_3=1$.`,
      recap: String.raw`הכניסות הן עמודת טבלת האמת` },
    { id: "C02-Q5", question: String.raw`במרבב $8:1$ קווי הבחירה הם $ABC$ ($A$ הוא ה-MSB), והכניסות $I_0$ עד $I_7$ הן $0,0,0,1,0,1,1,1$ לפי הסדר. למה שווה היציאה?`,
      options: [{ id: "a", type: "math", value: "AB+AC+BC" }, { id: "b", type: "math", value: String.raw`A\oplus B\oplus C` }, { id: "c", type: "math", value: "A+B+C" }, { id: "d", type: "math", value: "ABC" }],
      correctId: "a",
      explanation: String.raw`הפונקציה $1$ במינטרמים $3, 5, 6, 7$ ($011, 101, 110, 111$): לפחות שתי אחדות, וזו פונקציית הרוב $AB+AC+BC$. $A\oplus B\oplus C$ הוא $1$ במינטרמים $1, 2, 4, 7$. $A+B+C$ בכולם מלבד $0$. $ABC$ רק ב-$7$.`,
      recap: String.raw`$I_i=1$ פירושו שהמינטרם $i$ בפונקציה` },
  ],
});

/* Circuits course, level 3: a multiplexer whose data inputs are 0, 1, D or not-D: expanding and simplifying (exam type) */
COURSE_LEVEL("circuits", {
  id: "C03", order: 3, icon: "🧩", title: "מרבב שכניסותיו קבועים או D",
  goal: "לפתח את המשוואה של מרבב שכניסותיו הן קבועים או משתנה נוסף, ולבחור את המשוואה הנכונה מבין כמה.",
  source: "ai-verified",
  lesson: { html: String.raw`
<p>במבחן מופיע מרבב $8:1$ שקווי הבחירה שלו הם $ABC$, והכניסות שלו הן $0$, $1$, $D$ או $\bar D$. כך מממשים פונקציה של <b>ארבעה</b> משתנים במרבב עם שלושה קווי בחירה.</p>
<ul>
<li>כל שורה $ABC=i$ תורמת את המינטרם של $ABC$ כפול $I_i$.</li>
<li>$I_i=1$: שני המינטרמים ($D=0$ וגם $D=1$). $I_i=D$: רק עם $D$. $I_i=\bar D$: רק עם $\bar D$. $I_i=0$: כלום.</li>
<li>אחר כך מפשטים (מאחדים מינטרמים שנבדלים במשתנה אחד), או בודקים כל תשובה בהצבות.</li>
</ul>
<div class="lesson-ex">דוגמה: מרבב $4:1$ עם קווי בחירה $AB$ וכניסות $I_0=C$, $I_1=1$, $I_2=0$, $I_3=\bar C$.<br>
$F=\bar A\bar B C+\bar A B+AB\bar C$.<br>
$\bar A\bar BC+\bar AB=\bar A(B+C)$, ובנוסף $\bar AB+AB\bar C=B(\bar A+\bar C)$.<br>
התוצאה: $F=\bar AC+B\bar C$. בדיקה בהצבה $ABC=010$: המרבב בוחר את $I_1=1$, ואכן $B\bar C=1$.</div>
<div class="lesson-rule">🔑 <strong>כדי לפסול תשובה מספיקה הצבה אחת:</strong> בוחרים $ABCD$, קובעים איזו כניסה נבחרת ומה ערכה, ומשווים לביטוי.</div>
<div class="lesson-trap">⚠️ <strong>כניסה $1$ אינה "בחינם".</strong> היא תורמת את המינטרם של $ABC$ בלי $D$, כלומר מינטרם של שלושה משתנים, וזה שני מינטרמים של ארבעה משתנים.</div>
` },
  questions: [
    { id: "C03-Q1", question: String.raw`במרבב $8:1$ קווי הבחירה הם $ABC$ ($A$ הוא ה-MSB), והכניסות $I_0$ עד $I_7$ הן $D, 0, 1, \bar D, 0, 0, 1, 1$ לפי הסדר. מה היציאה כש-$ABCD=0111$?`,
    options: [{ id: "a", value: "0" }, { id: "b", value: "1" }],
      correctId: "a",
      explanation: String.raw`$ABC=011$, ולכן נבחרת $I_3=\bar D$. עם $D=1$ מתקבל $\bar D=0$. התשובה $1$ מתקבלת מבחירת $I_6$ (קריאת $ABC$ בסדר הפוך, $110$) או משכחת הקו על $D$.`,
      recap: String.raw`קודם איזו כניסה נבחרת, ורק אז מציבים $D$` },
    { id: "C03-Q2", question: String.raw`במרבב $8:1$ על $ABC$ אחת הכניסות מחוברת ל-$1$. כמה מינטרמים של ארבעת המשתנים $ABCD$ היא תורמת ל-$F$?`,
      options: [{ id: "a", value: "2" }, { id: "b", value: "1" }, { id: "c", value: "4" }, { id: "d", value: "0" }],
      correctId: "a",
      explanation: String.raw`הכניסה תורמת את המינטרם של $ABC$ לבדו, וזה מכסה גם את $D=0$ וגם את $D=1$: שני מינטרמים. כניסה $D$ או $\bar D$ תורמת מינטרם אחד, וכניסה $0$ אינה תורמת.`,
      recap: String.raw`כניסה $1$: שני מינטרמים. $D$ או $\bar D$: אחד` },
    { id: "C03-Q3", question: String.raw`מרבב $4:1$ עם קווי בחירה $AB$ ($A$ הוא ה-MSB) והכניסות $I_0=0$, $I_1=C$, $I_2=\bar C$, $I_3=1$. איזו משוואה מתארת את היציאה?`,
      options: [{ id: "a", type: "math", value: String.raw`BC+A\bar C` }, { id: "b", type: "math", value: String.raw`AB+\bar BC` }, { id: "c", type: "math", value: String.raw`A\bar C+\bar AC` }, { id: "d", type: "math", value: String.raw`BC+\bar A\bar C` }],
      correctId: "a",
      explanation: String.raw`$F=\bar ABC+A\bar B\bar C+AB$. $AB+\bar ABC=B(A+C)$, ובנוסף $AB+A\bar B\bar C=A(B+\bar C)$, ולכן $F=AB+BC+A\bar C=BC+A\bar C$ (המחובר $AB$ מכוסה). הצבות פוסלות: $AB+\bar BC$ שווה $1$ ב-$ABC=001$, אבל המרבב בוחר שם את $I_0=0$. $A\bar C+\bar AC$ שווה $1$ ב-$001$. $BC+\bar A\bar C$ שווה $1$ ב-$000$.`,
      recap: String.raw`מפתחים לפי הכניסות, ופוסלים בהצבה` },
    { bankId: "22B-B-Q14", recap: String.raw`$F=D(\bar AC+B)+A\bar B=BD+CD+A\bar B$` },
    { bankId: "24A-A-Q14", recap: String.raw`מקבצים: $A\bar B$ מהכניסות $1$, ו-$BD$ מהכניסות $D$` },
    { bankId: "23A-B-Q14", recap: String.raw`ארבע כניסות $D$ נאספות ל-$CD$` },
  ],
});

/* Circuits course, level 1: the decoder: one output per minterm, a function as an OR of decoder outputs, enable */
COURSE_LEVEL("circuits", {
  id: "C01", order: 1, icon: "🔓", title: "מפענח (Decoder)",
  goal: "לדעת איזו יציאה של מפענח דולקת לכל קלט, ולבנות פונקציה כ-OR של יציאות המפענח.",
  source: "ai-verified",
  lesson: { html: String.raw`
<p>למפענח $n\to2^n$ יש $n$ כניסות ו-$2^n$ יציאות. היציאה $D_i$ דולקת ($1$) רק כשהכניסות, כמספר בינארי, שוות $i$. כל שאר היציאות $0$.</p>
<p>במפענח $2\to4$ עם הכניסות $A$ (הסיבית השמאלית, MSB) ו-$B$:</p>
<table>
<thead><tr><th>$AB$</th><th>היציאה הדולקת</th><th>הביטוי</th></tr></thead>
<tbody>
<tr><td>$00$</td><td>$D_0$</td><td>$\bar A\bar B$</td></tr>
<tr><td>$01$</td><td>$D_1$</td><td>$\bar A B$</td></tr>
<tr><td>$10$</td><td>$D_2$</td><td>$A\bar B$</td></tr>
<tr><td>$11$</td><td>$D_3$</td><td>$AB$</td></tr>
</tbody></table>
<div class="lesson-rule">🔑 כל יציאה של מפענח היא מינטרם. לכן OR של כמה יציאות מממש כל פונקציה: לוקחים את היציאות של המינטרמים שבהם הפונקציה שווה $1$.</div>
<p><b>כניסת Enable:</b> כש-$E=0$ כל היציאות $0$, בלי קשר לכניסות. כש-$E=1$ המפענח עובד כרגיל.</p>
<div class="lesson-ex">דוגמה: במפענח $2\to4$ על $AB$, הביטוי $D_2+D_3$ שווה $A\bar B+AB=A$.</div>
<div class="lesson-trap">⚠️ <strong>סדר הכניסות.</strong> כש-$A$ היא ה-MSB, הקלט $ABC=110$ מדליק את $D_6$. מי שקורא את הסיביות הפוך מקבל בטעות $D_3$.</div>
` },
  questions: [
    { id: "C01-Q1", question: String.raw`למפענח $3\to8$ נכנסים $ABC=110$ ($A$ היא ה-MSB). איזו יציאה דולקת?`,
      options: [{ id: "a", type: "math", value: String.raw`D_6` }, { id: "b", type: "math", value: String.raw`D_3` }, { id: "c", type: "math", value: String.raw`D_2` }, { id: "d", type: "math", value: String.raw`D_4` }],
      correctId: "a",
      explanation: String.raw`$[110]_2=6$, ולכן $D_6$. $D_3$ מתקבל מקריאת הסיביות בסדר הפוך ($011$). $D_2$ ו-$D_4$ מתאימים לקלטים $010$ ו-$100$, כלומר רק לחלק מהסיביות הדולקות.`,
      recap: String.raw`הקלט כמספר בינארי הוא מספר היציאה` },
    { id: "C01-Q2", question: String.raw`כמה יציאות יש למפענח עם $4$ כניסות (בלי Enable)?`,
      options: [{ id: "a", value: "16" }, { id: "b", value: "8" }, { id: "c", value: "4" }, { id: "d", value: "2" }],
      correctId: "a",
      explanation: String.raw`$2^4=16$ יציאות, אחת לכל צירוף של $4$ הכניסות. $8$ הוא מספר היציאות של מפענח עם $3$ כניסות.`,
      recap: String.raw`$n$ כניסות: $2^n$ יציאות` },
    { id: "C01-Q3", question: String.raw`במפענח $3\to8$ על $ABC$ ($A$ היא ה-MSB) מחברים את $D_1, D_2, D_4, D_7$ לשער OR. איזו פונקציה מתקבלת?`,
      options: [{ id: "a", type: "math", value: String.raw`A\oplus B\oplus C` }, { id: "b", type: "math", value: String.raw`\overline{A\oplus B\oplus C}` }, { id: "c", type: "math", value: String.raw`A+B+C` }, { id: "d", type: "math", value: String.raw`AB+AC+BC` }],
      correctId: "a",
      explanation: String.raw`המינטרמים $1, 2, 4, 7$ הם $001, 010, 100, 111$: בכל אחד מספר אי זוגי של אחדות, וזו בדיוק $A\oplus B\oplus C$. המשלים שלה מכיל את $0, 3, 5, 6$. $A+B+C$ מכיל את כל המינטרמים מלבד $0$. $AB+AC+BC$ (פונקציית הרוב) מכיל את $3, 5, 6, 7$.`,
      recap: String.raw`OR של יציאות = סכום המינטרמים שלהן` },
    { id: "C01-Q4", question: String.raw`במפענח $2\to4$ על $AB$ ($A$ היא ה-MSB) מגדירים $X=D_1+D_3$. למה שווה $X$?`,
      options: [{ id: "a", type: "math", value: "B" }, { id: "b", type: "math", value: "A" }, { id: "c", type: "math", value: String.raw`A\oplus B` }, { id: "d", type: "math", value: String.raw`\bar A` }],
      correctId: "a",
      explanation: String.raw`$D_1+D_3=\bar AB+AB=B$: אלה בדיוק השורות שבהן $B=1$. $A$ הוא $D_2+D_3$. $A\oplus B$ הוא $D_1+D_2$. $\bar A$ הוא $D_0+D_1$.`,
      recap: String.raw`מאחדים מינטרמים שנבדלים במשתנה אחד` },
    { id: "C01-Q5", question: String.raw`למפענח $2\to4$ עם כניסת Enable נכנסים $E=0$ ו-$AB=11$. מה ביציאות?`,
      options: [{ id: "a", value: String.raw`כל היציאות $0$` }, { id: "b", value: String.raw`רק $D_3$ דולקת` }, { id: "c", value: String.raw`רק $D_0$ דולקת` }, { id: "d", value: String.raw`כל היציאות $1$` }],
      correctId: "a",
      explanation: String.raw`כש-$E=0$ המפענח כבוי וכל היציאות $0$, בלי קשר ל-$AB$. רק $D_3$ הייתה דולקת אילו $E=1$.`,
      recap: String.raw`$E=0$: כל היציאות $0$` },
  ],
});

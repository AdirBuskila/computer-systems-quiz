/* Circuits course, level 4: a decoder (with OR gates) driving the select lines of a multiplexer (exam type) */
COURSE_LEVEL("circuits", {
  id: "C04", order: 4, icon: "🔗", title: "מפענח שמזין מרבב",
  goal: "לבנות טבלה של AB אל XY אל הכניסה הנבחרת, ולכתוב ממנה את משוואת היציאה.",
  source: "ai-verified",
  lesson: { html: String.raw`
<p>במעגל הזה מפענח $2\to4$ על $AB$ ושערי OR בונים שני אותות $X$ ו-$Y$, והם קווי הבחירה של מרבב $4:1$ ($X$ הוא ה-MSB). כניסות המרבב הן ביטויים ב-$C$ וב-$D$.</p>
<div class="lesson-rule">🔑 בונים טבלה של ארבע שורות: לכל $AB$ מחשבים את $X$ ואת $Y$, קובעים איזו כניסה נבחרת, ורושמים את ערכה. אחר כך:
$F=\bar A\bar B\cdot(\ldots)+\bar AB\cdot(\ldots)+A\bar B\cdot(\ldots)+AB\cdot(\ldots)$</div>
<div class="lesson-ex">דוגמה: $X=D_1$ ו-$Y=D_2+D_3$.<br>
$AB=00$: $XY=00$, נבחרת $I_0$.<br>
$AB=01$: $XY=10$, נבחרת $I_2$.<br>
$AB=10$: $XY=01$, נבחרת $I_1$.<br>
$AB=11$: $XY=01$, נבחרת $I_1$.<br>
לכן $F=\bar A\bar B\,I_0+\bar AB\,I_2+A\,I_1$, והכניסה $I_3$ לא נבחרת אף פעם.</div>
<div class="lesson-trap">⚠️ <strong>כניסה שלא נבחרת לא משפיעה.</strong> אם צירוף של $XY$ לא מופיע בטבלה, מה שמחובר לכניסה שלו לא נכנס למשוואה, גם אם הוא נראה מסובך בציור.</div>
` },
  questions: [
    { id: "C04-Q1", question: String.raw`מפענח $2\to4$ על $AB$ ($A$ הוא ה-MSB). $X=D_2+D_3$ ו-$Y=D_1+D_3$ הם קווי הבחירה של מרבב $4:1$ ($X$ הוא ה-MSB). איזו כניסה נבחרת כש-$AB=10$?`,
      options: [{ id: "a", type: "math", value: "I_2" }, { id: "b", type: "math", value: "I_1" }, { id: "c", type: "math", value: "I_0" }, { id: "d", type: "math", value: "I_3" }],
      correctId: "a",
      explanation: String.raw`$AB=10$ מדליק את $D_2$, ולכן $X=1$ ו-$Y=0$: $XY=10$, כלומר $I_2$. למעשה $X=A$ ו-$Y=B$. $I_1$ מתקבל מהחלפת התפקידים של $X$ ו-$Y$.`,
      recap: String.raw`$AB$ אל יציאת המפענח, אחר כך $X$ ו-$Y$, ובסוף הכניסה` },
    { id: "C04-Q2", question: String.raw`מפענח $2\to4$ על $AB$. $X=D_1$ ו-$Y=D_1+D_2$ הם קווי הבחירה של מרבב $4:1$ ($X$ הוא ה-MSB). איזו כניסה של המרבב לא נבחרת אף פעם?`,
      options: [{ id: "a", type: "math", value: "I_2" }, { id: "b", type: "math", value: "I_0" }, { id: "c", type: "math", value: "I_1" }, { id: "d", type: "math", value: "I_3" }],
      correctId: "a",
      explanation: String.raw`$AB=00$ נותן $XY=00$, $AB=01$ נותן $11$, $AB=10$ נותן $01$, ו-$AB=11$ נותן $00$. הצירוף $XY=10$ לא מופיע, ולכן $I_2$ לא נבחרת. $I_0$ נבחרת פעמיים.`,
      recap: String.raw`צירוף $XY$ שחסר בטבלה: הכניסה שלו לא משפיעה` },
    { id: "C04-Q3", question: String.raw`מפענח $2\to4$ על $AB$. $X=D_3$ ו-$Y=D_0$ הם קווי הבחירה של מרבב $4:1$ ($X$ הוא ה-MSB), והכניסות הן $I_0=C$, $I_1=D$, $I_2=\bar C$, $I_3=1$. איזו משוואה מתארת את היציאה?`,
      options: [{ id: "a", type: "math", value: String.raw`\bar A\bar BD+(A\oplus B)C+AB\bar C` }, { id: "b", type: "math", value: String.raw`\bar A\bar BC+(A\oplus B)D+AB\bar C` }, { id: "c", type: "math", value: String.raw`\bar A\bar BD+(A\oplus B)C+ABC` }, { id: "d", type: "math", value: String.raw`ABD+(A\oplus B)C+\bar A\bar B\bar C` }],
      correctId: "a",
      explanation: String.raw`$AB=00$: $XY=01$, נבחרת $I_1=D$. $AB=01$ ו-$AB=10$: $XY=00$, נבחרת $I_0=C$. $AB=11$: $XY=10$, נבחרת $I_2=\bar C$. כניסה $I_3$ לא נבחרת. התשובה השנייה מחליפה בין $I_0$ ל-$I_1$. השלישית שוכחת את הקו על $C$. הרביעית מחליפה בין $X$ ל-$Y$.`,
      recap: String.raw`טבלה של ארבע שורות, ואז סכום של $m(AB)$ כפול הכניסה` },
    { bankId: "23A-A-Q15", recap: String.raw`$AB=00$ ו-$11$ בוחרים את $D$, ו-$01$ ו-$10$ בוחרים כניסות שונות` },
    { bankId: "24B-A-Q15", recap: String.raw`$AB=00$ ו-$01$ בוחרים את אותה כניסה, ולכן $\bar A\,C$` },
  ],
});

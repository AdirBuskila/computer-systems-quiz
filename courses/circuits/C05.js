/* Circuits course, level 5: half adder, full adder, ripple-carry adder, subtraction with XOR and carry-in */
COURSE_LEVEL("circuits", {
  id: "C05", order: 5, icon: "➕", title: "חצי מחבר, מחבר מלא ומחבר שרשרת",
  goal: "לחשב את היציאות של HA ושל FA, לבנות מחבר של כמה סיביות, ולהפוך אותו למחסר.",
  source: "ai-verified",
  lesson: { html: String.raw`
<table>
<thead><tr><th>רכיב</th><th>כניסות</th><th>סכום</th><th>נשא</th></tr></thead>
<tbody>
<tr><td>חצי מחבר (HA)</td><td>$A, B$</td><td>$S=A\oplus B$</td><td>$C=AB$</td></tr>
<tr><td>מחבר מלא (FA)</td><td>$A, B, C_{in}$</td><td>$S=A\oplus B\oplus C_{in}$</td><td>$C_{out}=AB+C_{in}(A\oplus B)$</td></tr>
</tbody></table>
<ul>
<li>FA סופר כמה מהכניסות שלו הן $1$: הסכום הוא הסיבית הימנית של הספירה, והנשא הוא השמאלית.</li>
<li>FA בנוי משני HA ושער OR: HA ראשון על $A, B$, השני על הסכום ועל $C_{in}$, וה-OR מאחד את שני הנשאים.</li>
<li><b>מחבר שרשרת (Ripple Carry) של $n$ סיביות:</b> $n$ רכיבי FA, והנשא של כל אחד נכנס לבא אחריו. אם אין נשא נכנס לסיבית הימנית, מספיק בה HA.</li>
<li><b>מחסר:</b> $A-B=A+\bar B+1$. מעבירים כל סיבית של $B$ דרך XOR עם אות $SUB=1$ (שהופך אותה), ומכניסים $C_{in}=1$ לסיבית הימנית. עם $SUB=0$ אותו מעגל מחבר. זה הבסיס של ה-ALU.</li>
</ul>
<div class="lesson-ex">דוגמה: FA עם $A=1$, $B=0$ ו-$C_{in}=1$. יש שתי אחדות, ו-$2=[10]_2$, ולכן $S=0$ ו-$C_{out}=1$.</div>
<div class="lesson-trap">⚠️ <strong>הנשא אינו XOR.</strong> כששלוש הכניסות $1$ גם $S=1$ וגם $C_{out}=1$, כי $3=[11]_2$.</div>
` },
  questions: [
    { id: "C05-Q1", question: String.raw`מה היציאות של מחבר מלא כש-$A=1$, $B=1$ ו-$C_{in}=1$?`,
      options: [{ id: "a", value: String.raw`$S=1$ וגם $C_{out}=1$` }, { id: "b", value: String.raw`$S=0$ וגם $C_{out}=1$` }, { id: "c", value: String.raw`$S=1$ וגם $C_{out}=0$` }, { id: "d", value: String.raw`$S=0$ וגם $C_{out}=0$` }],
      correctId: "a",
      explanation: String.raw`שלוש אחדות: $3=[11]_2$, ולכן $S=1$ ו-$C_{out}=1$. $S=0$ עם $C_{out}=1$ היא התוצאה של שתי אחדות בלבד.`,
      recap: String.raw`FA סופר אחדות: $S$ היא הסיבית הימנית, $C_{out}$ השמאלית` },
    { id: "C05-Q2", question: String.raw`ממה בונים מחבר מלא אחד, אם יש רק חצאי מחברים ושער אחד נוסף?`,
      options: [{ id: "a", value: String.raw`שני HA ושער OR` }, { id: "b", value: String.raw`שני HA ושער AND` }, { id: "c", value: String.raw`שלושה HA בלי שער נוסף` }, { id: "d", value: String.raw`HA אחד ושער XOR` }],
      correctId: "a",
      explanation: String.raw`HA ראשון מחבר את $A$ ו-$B$, השני מחבר את הסכום עם $C_{in}$ ונותן את $S$. שני הנשאים לא יכולים להיות $1$ יחד, ולכן OR שלהם הוא $C_{out}$. שער AND היה מפספס נשא שמגיע רק מאחד מהם.`,
      recap: String.raw`FA $=$ שני HA ועוד OR על הנשאים` },
    { id: "C05-Q3", question: "מחבר שרשרת של $4$ סיביות (unsigned) מחבר את `0111` ואת `0101`. מה התוצאה ומה הנשא היוצא?",
      options: [{ id: "a", value: "`1100`, נשא יוצא $0$" }, { id: "b", value: "`0010`, נשא יוצא $1$" }, { id: "c", value: "`1100`, נשא יוצא $1$" }, { id: "d", value: "`0010`, נשא יוצא $0$" }],
      correctId: "a",
      explanation: String.raw`$7+5=12=[1100]_2$, וזה נכנס ב-$4$ סיביות, ולכן הנשא היוצא $0$. התשובות עם `+"`0010`"+String.raw` הן XOR של הסיביות בלי נשאים.`,
      recap: String.raw`נשא יוצא $1$ רק כשהסכום גדול מ-$15$` },
    { id: "C05-Q4", question: String.raw`מחבר של $n$ סיביות צריך לחשב $A-B$. מה מחברים לכניסות?`,
      options: [{ id: "a", value: String.raw`כל סיבית של $B$ דרך XOR עם $1$, ו-$C_{in}=1$` }, { id: "b", value: String.raw`כל סיבית של $B$ דרך XOR עם $1$, ו-$C_{in}=0$` }, { id: "c", value: String.raw`כל סיבית של $B$ דרך XOR עם $0$, ו-$C_{in}=1$` }, { id: "d", value: String.raw`כל סיבית של $B$ דרך AND עם $1$, ו-$C_{in}=1$` }],
      correctId: "a",
      explanation: String.raw`$A-B=A+\bar B+1$. XOR עם $1$ הופך את הסיבית ($\bar B$), ו-$C_{in}=1$ מוסיף את ה-$1$. עם $C_{in}=0$ מתקבל $A-B-1$. XOR עם $0$ ו-AND עם $1$ משאירים את $B$ כמו שהוא, ואז מתקבל $A+B+1$.`,
      recap: String.raw`מחסר: $\bar B$ דרך XOR, ועוד $C_{in}=1$` },
    { id: "C05-Q5", question: String.raw`איזה ביטוי שווה ל-$C_{out}$ של מחבר מלא?`,
      options: [{ id: "a", type: "math", value: String.raw`AB+C_{in}(A\oplus B)` }, { id: "b", type: "math", value: String.raw`A\oplus B\oplus C_{in}` }, { id: "c", type: "math", value: String.raw`AB\,C_{in}` }, { id: "d", type: "math", value: String.raw`(A+B)\oplus C_{in}` }],
      correctId: "a",
      explanation: String.raw`יש נשא כששתי כניסות לפחות הן $1$: או $A=B=1$, או שאחת מהן $1$ וגם $C_{in}=1$. $A\oplus B\oplus C_{in}$ הוא הסכום $S$. $ABC_{in}$ מפספס את המקרה של שתי אחדות בדיוק. $(A+B)\oplus C_{in}$ שווה $0$ כשכל הכניסות $1$, אבל אז יש נשא.`,
      recap: String.raw`$C_{out}$ היא פונקציית הרוב של שלוש הכניסות` },
  ],
});

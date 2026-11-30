/* Integer representation course, level 3: fractions in base b and repeating fractions (period / (b^k - 1)) */
COURSE_LEVEL("ints", {
  id: "C03", order: 3, icon: "🔁", title: "שברים ושברים מחזוריים",
  goal: "לחשב ערך של שבר בבסיס כלשהו, להמיר שבר עשרוני לבינארי, ולמצוא את ערכו של שבר מחזורי.",
  source: "ai-verified",
  lesson: { html: String.raw`
<p>מימין לנקודה המשקלים הם $b^{-1}, b^{-2}, \ldots$:</p>
<div class="lesson-formula">$[0.d_1 d_2 d_3]_b=\frac{d_1}{b}+\frac{d_2}{b^2}+\frac{d_3}{b^3}$</div>
<p><b>משבר עשרוני לבסיס $b$:</b> כופלים ב-$b$ שוב ושוב. החלק השלם של כל מכפלה הוא הספרה הבאה, וממשיכים עם החלק השברי.</p>
<h3>שבר מחזורי</h3>
<p>אם המחזור $p$ באורך $k$ ספרות מתחיל מיד אחרי הנקודה, אז $b^k X-X=[p]_b$, כלומר:</p>
<div class="lesson-formula">$X=\frac{[p]_b}{b^k-1}$</div>
<div class="lesson-ex">דוגמה: $[0.121212\ldots]_3$. המחזור הוא $[12]_3=5$ באורך $2$, ולכן $X=\frac{5}{3^2-1}=\frac58$.</div>
<p>כשיש ספרות לפני שהמחזור מתחיל, מפרקים לשני חלקים: החלק שלפני המחזור, ועוד המחזור מוזז ימינה (מחולק ב-$b$ לכל מקום של הזזה).</p>
<div class="lesson-ex">דוגמה: $[0.2111\ldots]_4=[0.2]_4+[0.0111\ldots]_4$. $[0.111\ldots]_4=\frac{1}{3}$, ולאחר הזזה במקום אחד $\frac{1}{12}$. סך הכול $\frac12+\frac1{12}=\frac{7}{12}$.</div>
<div class="lesson-trap">⚠️ <strong>מחלקים ב-$b^k-1$, לא ב-$b^k$.</strong> $\frac{[p]_b}{b^k}$ הוא רק המחזור הראשון, בלי ההמשך האינסופי.</div>
<div class="lesson-trap">⚠️ <strong>ספרה $b-1$ במחזור.</strong> $[0.555\ldots]_6=\frac{5}{5}=1$, בדיוק כמו $0.999\ldots=1$ בעשרוני.</div>
` },
  questions: [
    { id: "C03-Q1", question: String.raw`מהו הערך של $[0.31]_4$?`,
      options: [{ id: "a", value: String.raw`$\frac{13}{16}$` }, { id: "b", value: String.raw`$\frac{31}{100}$` }, { id: "c", value: String.raw`$\frac{7}{16}$` }, { id: "d", value: String.raw`$\frac{13}{64}$` }],
      correctId: "a",
      explanation: String.raw`$\frac34+\frac{1}{16}=\frac{12+1}{16}=\frac{13}{16}$. $\frac{31}{100}$ קורא את הספרות כשבר עשרוני. $\frac{7}{16}$ מחליף בין המשקלים של שתי הספרות. $\frac{13}{64}$ מזיז את השבר מקום אחד יותר מדי ימינה, כלומר מתאים ל-$[0.031]_4$.`,
      recap: String.raw`הספרה הראשונה אחרי הנקודה שווה $\frac{d_1}{b}$` },
    { id: "C03-Q2", question: String.raw`מהו $0.375$ בבינארי?`,
      options: [{ id: "a", value: String.raw`$[0.011]_2$` }, { id: "b", value: String.raw`$[0.110]_2$` }, { id: "c", value: String.raw`$[0.0111]_2$` }, { id: "d", value: String.raw`$[0.101]_2$` }],
      correctId: "a",
      explanation: String.raw`$0.375\cdot2=0.75$ (ספרה $0$), אחר כך $0.75\cdot2=1.5$ (ספרה $1$), אחר כך $0.5\cdot2=1.0$ (ספרה $1$) והשבר נגמר. לכן $[0.011]_2=\frac14+\frac18$. $[0.110]_2=0.75$ כותב את הספרות בסדר הפוך. $[0.0111]_2=0.4375$ ו-$[0.101]_2=0.625$.`,
      recap: String.raw`כפל ב-$2$: החלק השלם הוא הספרה הבאה, מהראשונה לאחרונה` },
    { id: "C03-Q3", question: String.raw`מהו הערך של השבר המחזורי $[0.212121\ldots]_3$?`,
      options: [{ id: "a", value: String.raw`$\frac{7}{8}$` }, { id: "b", value: String.raw`$\frac{7}{9}$` }, { id: "c", value: String.raw`$\frac{21}{99}$` }, { id: "d", value: String.raw`$\frac{5}{8}$` }],
      correctId: "a",
      explanation: String.raw`המחזור הוא $[21]_3=7$ באורך $2$, ולכן $X=\frac{7}{3^2-1}=\frac78$. $\frac79$ מחלק ב-$3^2$ במקום ב-$3^2-1$. $\frac{21}{99}$ מתייחס למחזור כאילו היה עשרוני. $\frac58$ הוא הערך של $[0.1212\ldots]_3$, כלומר מחזור $[12]_3$ ולא $[21]_3$.`,
      recap: String.raw`$X=\frac{[p]_b}{b^k-1}$` },
    { id: "C03-Q4", question: String.raw`מהו הערך של $[0.1333\ldots]_5$ (הספרה $3$ חוזרת לנצח)?`,
      options: [{ id: "a", value: String.raw`$\frac{7}{20}$` }, { id: "b", value: String.raw`$\frac{1}{3}$` }, { id: "c", value: String.raw`$\frac{19}{20}$` }, { id: "d", value: String.raw`$\frac{8}{25}$` }],
      correctId: "a",
      explanation: String.raw`מפרקים: $[0.1]_5+[0.0333\ldots]_5$. $[0.333\ldots]_5=\frac{3}{5-1}=\frac34$, ולאחר הזזה במקום אחד $\frac{3}{20}$. סך הכול $\frac15+\frac{3}{20}=\frac{7}{20}$. $\frac13$ מתקבל מהנחה שהמחזור הוא $[13]_5$. $\frac{19}{20}=\frac15+\frac34$ שוכח את ההזזה. $\frac{8}{25}=[0.13]_5$ מתעלם מההמשך המחזורי.`,
      recap: String.raw`ספרות לפני המחזור: מפרקים, ואת המחזור מזיזים (מחלקים ב-$b$)` },
    { bankId: "24S-A-Q4", recap: String.raw`מחזור $[123]_5=38$ באורך $3$: $\frac{38}{124}$` },
    { bankId: "24B-A-Q8", recap: String.raw`$[0.444\ldots]_7=\frac46$ וגם $[0.444\ldots]_9=\frac48$` },
  ],
});

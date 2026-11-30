/* Integer representation course, level 4: unsigned integers and unsigned fixed point [n.m]: range, LSB, truncation vs rounding */
COURSE_LEVEL("ints", {
  id: "C04", order: 4, icon: "📏", title: "Unsigned: טווח, נקודה קבועה ועיגול",
  goal: "לחשב טווח של מספר unsigned עם סיביות שבר, ולדעת מה השגיאה בקיצוץ ובעיגול.",
  source: "ai-verified",
  lesson: { html: String.raw`
<p>ב-$n$ סיביות unsigned אפשר להציג את $0$ עד $2^n-1$. כדי להציג מספר $N$ צריך את ה-$n$ הקטן ביותר שבו $2^n-1\ge N$.</p>
<h3>נקודה קבועה $[n.m]$</h3>
<p>$n$ סיביות לחלק השלם ו-$m$ סיביות לשבר. הסיבית הימנית (LSB) שווה $2^{-m}$, וזה גם המרווח בין שני ערכים סמוכים.</p>
<div class="lesson-formula">טווח unsigned: מ-$0$ עד $2^n-2^{-m}$</div>
<div class="lesson-ex">דוגמה: $[4.3]$. ה-LSB הוא $\frac18$, והערך הגדול ביותר הוא $[1111.111]_2=16-\frac18=15.875$.</div>
<h3>קיצוץ ועיגול</h3>
<ul>
<li><b>קיצוץ:</b> זורקים את כל מה שמימין ל-LSB. השגיאה בין $0$ ל-LSB (לא כולל LSB).</li>
<li><b>עיגול:</b> מוסיפים חצי LSB, כלומר $2^{-(m+1)}$, ואחר כך מקצצים. השגיאה בערכה המוחלט היא לכל היותר חצי LSB.</li>
</ul>
<div class="lesson-trap">⚠️ <strong>הטווח לא מגיע ל-$2^n$.</strong> הערך הגדול ביותר קטן מ-$2^n$ בדיוק ב-LSB אחד: $2^n-2^{-m}$.</div>
` },
  questions: [
    { id: "C04-Q1", question: String.raw`מה הטווח של מספר unsigned בן $8$ סיביות?`,
      options: [{ id: "a", value: String.raw`$0$ עד $255$` }, { id: "b", value: String.raw`$0$ עד $256$` }, { id: "c", value: String.raw`$-128$ עד $127$` }, { id: "d", value: String.raw`$1$ עד $256$` }],
      correctId: "a",
      explanation: String.raw`$2^8-1=255$, כשכל הסיביות $1$. $256=2^8$ דורש סיבית תשיעית. $-128$ עד $127$ הוא הטווח של signed (משלים ל-2) באותן $8$ סיביות.`,
      recap: String.raw`$n$ סיביות unsigned: $0$ עד $2^n-1$` },
    { id: "C04-Q2", question: String.raw`מהו מספר הסיביות הקטן ביותר שמספיק כדי להציג את $1000$ כ-unsigned?`,
      options: [{ id: "a", value: "10" }, { id: "b", value: "9" }, { id: "c", value: "11" }, { id: "d", value: "32" }],
      correctId: "a",
      explanation: String.raw`ב-$9$ סיביות מגיעים רק עד $2^9-1=511$. ב-$10$ סיביות מגיעים עד $1023\ge1000$. $11$ ו-$32$ מספיקים, אבל אינם הקטנים ביותר.`,
      recap: String.raw`ה-$n$ הקטן שבו $2^n-1\ge N$` },
    { id: "C04-Q3", question: String.raw`מהו הערך הגדול ביותר במספר unsigned עם $5$ סיביות לחלק השלם ו-$3$ סיביות לשבר?`,
      options: [{ id: "a", type: "math", value: String.raw`2^5-2^{-3}` }, { id: "b", type: "math", value: String.raw`2^5` }, { id: "c", type: "math", value: String.raw`2^5-1` }, { id: "d", type: "math", value: String.raw`2^8-1` }],
      correctId: "a",
      explanation: String.raw`כל $8$ הסיביות $1$: $[11111.111]_2=32-\frac18$. $2^5$ אינו ניתן להצגה. $2^5-1=31$ מתעלם מסיביות השבר. $2^8-1=255$ מתעלם מהנקודה (קורא את $8$ הסיביות כמספר שלם).`,
      recap: String.raw`$[n.m]$ unsigned: עד $2^n-2^{-m}$` },
    { id: "C04-Q4", question: String.raw`מהו הערך של $[101.11]_2$ (unsigned)?`,
      options: [{ id: "a", value: "5.75" }, { id: "b", value: "5.3" }, { id: "c", value: "5.11" }, { id: "d", value: "23" }],
      correctId: "a",
      explanation: String.raw`$4+1+\frac12+\frac14=5.75$. $5.3$ קורא את $[11]_2=3$ כאילו היה ספרה עשרונית אחרי הנקודה. $5.11$ מעתיק את הספרות. $23=[10111]_2$ מתעלם מהנקודה.`,
      recap: String.raw`אחרי הנקודה: $\frac12, \frac14, \frac18, \ldots$` },
    { bankId: "24A-A-Q6", recap: String.raw`עיגול: מוסיפים חצי LSB ($\frac{1}{256}$) ומקצצים` },
    { bankId: "23B-B-Q6", recap: String.raw`עיגול: שגיאה עד חצי LSB. קיצוץ: שגיאה קטנה מ-LSB` },
  ],
});

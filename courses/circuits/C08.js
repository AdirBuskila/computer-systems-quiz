/* Circuits course, level 8 (boss): real exam questions */
COURSE_LEVEL("circuits", {
  id: "C08", order: 8, icon: "🏆", title: "בוס: שאלות מבחן אמיתיות",
  goal: "לפתור בלי רמזים שאלות מבחן על מרבבים, מפענחים, מכפלים ואוגרי הזזה.",
  source: "ai-verified",
  boss: true,
  lesson: { html: String.raw`
<p>אלה שש שאלות אמיתיות מהמבחנים. רשימת בדיקה:</p>
<ul>
<li><b>מרבב $8:1$:</b> מפתחים לפי $ABC$, ופוסלים תשובות בהצבה אחת.</li>
<li><b>מפענח שמזין מרבב:</b> טבלה של $AB$ אל $XY$ אל הכניסה הנבחרת.</li>
<li><b>מכפל בקבוע:</b> יציאות לפי $K\cdot(2^n-1)$, ומספר ה-FA הוא סיביות שנכנסות פחות יציאות.</li>
<li><b>אוגר הזזה:</b> טבלת מצבים, מציאת המחזור, ומספר העליות מודולו המחזור.</li>
</ul>
` },
  questions: [
    { bankId: "25B-A-Q14", recap: String.raw`$F=\bar C\bar D+B\bar D+AD$` },
    { bankId: "25B-A-Q15", recap: String.raw`$AB$ אל $XY$, ואז הכניסה הנבחרת לכל שורה` },
    { bankId: "24S-A-Q15", recap: String.raw`הכניסה $00$ היא $B+\bar A\bar B=\bar A+B$` },
    { bankId: "25B-A-Q16", recap: String.raw`$27=[11011]_2$: $16$ סיביות, $9$ יציאות, $7$ FA` },
    { bankId: "25A-A-Q9", recap: String.raw`מחזור באורך $5$: אחרי $36$ עליות כמו אחרי עלייה אחת` },
    { bankId: "25B-A-Q9", recap: String.raw`$D_3=Q_3\oplus Q_2\oplus Q_0$, חמש עליות קדימה` },
  ],
});

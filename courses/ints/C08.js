/* Integer representation course, level 8 (boss): real exam questions */
COURSE_LEVEL("ints", {
  id: "C08", order: 8, icon: "🏆", title: "בוס: שאלות מבחן אמיתיות",
  goal: "לפתור בלי רמזים שאלות מבחן על בסיסים, שברים מחזוריים, טווחים וגלישה.",
  source: "ai-verified",
  boss: true,
  lesson: { html: String.raw`
<p>אלה שש שאלות אמיתיות מהמבחנים. רשימת בדיקה:</p>
<ul>
<li><b>בסיסים:</b> בין חזקות של אותו בסיס מקבצים ספרות מהנקודה החוצה. אחרת עוברים דרך העשרוני.</li>
<li><b>שבר מחזורי:</b> $\frac{[p]_b}{b^k-1}$, וספרות שלפני המחזור מפרקים בנפרד.</li>
<li><b>טווחים $[n.m]$:</b> unsigned עד $2^n-2^{-m}$. signed מ-$-2^{n-1}$ עד $2^{n-1}-2^{-m}$.</li>
<li><b>סיביות של מספר שלילי:</b> היפוך ועוד LSB, ורק אז בודקים.</li>
<li><b>גלישה:</b> ממירים לעשרוני ובודקים את הטווח.</li>
</ul>
<div class="lesson-rule">🔑 שימו לב אם השאלה מבקשת את מה ש<b>נכון</b> או את מה ש<b>אינו נכון</b>.</div>
` },
  questions: [
    { bankId: "25B-A-Q11", recap: String.raw`בודקים כל שוויון דרך הבינארי` },
    { bankId: "25B-A-Q4", recap: String.raw`$[0.22\,21\,21\ldots]_5=[0.01]_5+[0.2121\ldots]_5$` },
    { bankId: "25A-A-Q6", recap: String.raw`$[n.8]$: unsigned עד $2^n-2^{-8}$, signed מ-$-2^{n-1}$` },
    { bankId: "25B-A-Q6", recap: String.raw`$-2^{14}$: $15$ סיביות שלם, ו-$\frac1{64}$: $6$ סיביות שבר` },
    { bankId: "25B-A-Q5", recap: String.raw`כותבים כל ערך בבינארי ובודקים את $X_4$, $X_2$ ו-$X_{-2}$` },
    { bankId: "25B-A-Q12", recap: String.raw`רק $(-93)-25=-118$ נשאר בטווח` },
  ],
});

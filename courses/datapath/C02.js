/* Datapath course, level 2: deciding the stages of a NEW instruction (exam type): ALU? Memory? GPR write? */
COURSE_LEVEL("datapath", {
  id: "C02", order: 2, icon: "🆕", title: "פקודה חדשה: אילו שלבים?",
  goal: "לקבוע אילו שלבים פקודה שלא הכרתם צריכה, בשלוש שאלות.",
  source: "ai-verified",
  lesson: { html: String.raw`
<p>Fetch ו-Decode מתבצעים בכל פקודה. לשאר שואלים שלוש שאלות:</p>
<ul>
<li><b>ALU:</b> האם צריך לחשב משהו? פעולה אריתמטית או לוגית, כתובת, או <b>השוואה</b> כדי להחליט על קפיצה. ערך שעובר כמו שהוא (כתובת מאוגר ל-PC, כתובת קפיצה מהפקודה) אינו צריך ALU, ו-PC+4 מחושב במחבר נפרד.</li>
<li><b>Memory:</b> האם קוראים מזיכרון הנתונים או כותבים אליו?</li>
<li><b>Write-Back:</b> האם נכתב ערך לאוגר כללי? גם שמירת PC+4 ב-<code>&#36;31</code> היא Write-Back. כתיבה ל-PC איננה.</li>
</ul>
<div class="lesson-ex">דוגמה: פקודה חדשה <code>bltz rs, label</code> שקופצת אם rs שלילי. צריך השוואה של rs לאפס, ולכן ALU. אין זיכרון ואין כתיבה לאוגר: Fetch, Decode, ALU.</div>
<div class="lesson-trap">⚠️ <strong>"קופצת וגם שומרת" מוסיפה Write-Back.</strong> פקודות link (כמו jal) כותבות PC+4 לאוגר, ולכן יש להן Write-Back, גם בלי ALU.</div>
` },
  questions: [
    { id: "C02-Q1", question: "אילו שלבים מתבצעים בפקודה `slti rt, rs, imm` (rt מקבל $1$ אם rs קטן מ-imm, אחרת $0$)?",
      options: [{ id: "a", value: "Fetch, Decode, ALU, Write-Back" }, { id: "b", value: "Fetch, Decode, ALU" }, { id: "c", value: "Fetch, Decode, ALU, Memory, Write-Back" }, { id: "d", value: "Fetch, Decode, Write-Back" }],
      correctId: "a",
      explanation: String.raw`ההשוואה מתבצעת ב-ALU, והתוצאה ($0$ או $1$) נכתבת ל-rt ב-Write-Back. אין גישה לזיכרון. בלי Write-Back התוצאה הייתה הולכת לאיבוד, ובלי ALU אין השוואה.`,
      recap: "חישוב שנכתב לאוגר: ALU ו-Write-Back" },
    { bankId: "23A-A-Q8", recap: "jr: הכתובת עוברת מהאוגר ל-PC, בלי ALU ובלי Write-Back" },
    { bankId: "22B-B-Q8", recap: "jal: בלי ALU, אבל PC+4 נכתב ל-\\$31 (Write-Back)" },
    { bankId: "23B-B-Q8", recap: "קפיצה מותנית: ALU לבדיקה, וכתיבה ל-PC אינה Write-Back" },
    { bankId: "25A-A-Q8", recap: "beq ועוד link: ALU להשוואה ו-Write-Back ל-\\$31" },
  ],
});

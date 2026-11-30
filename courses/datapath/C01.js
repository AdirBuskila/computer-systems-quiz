/* Datapath course, level 1: the five stages of the single-cycle MIPS and which instruction classes use which */
COURSE_LEVEL("datapath", {
  id: "C01", order: 1, icon: "🪜", title: "חמשת השלבים של פקודה",
  goal: "לדעת אילו מחמשת השלבים כל סוג פקודה עובר במעבד Single Cycle.",
  source: "ai-verified",
  lesson: { html: String.raw`
<p>במעבד ה-MIPS שבנינו (Single Cycle) כל פקודה מתבצעת במחזור שעון אחד ארוך, ועוברת עד חמישה שלבים:</p>
<ul>
<li><b>Fetch:</b> קוראים את הפקודה מזיכרון הפקודות בכתובת PC. מחבר נפרד (לא ה-ALU) מחשב PC+4.</li>
<li><b>Decode:</b> יחידת הבקרה מפענחת את ה-opcode, קובץ האוגרים קורא את rs ואת rt, וה-immediate עובר הרחבת סימן.</li>
<li><b>ALU:</b> חישוב: פעולה אריתמטית או לוגית, חישוב כתובת ל-lw ול-sw, או השוואה (חיסור) להסתעפות.</li>
<li><b>Memory:</b> קריאה מזיכרון הנתונים (lw) או כתיבה אליו (sw).</li>
<li><b>Write-Back:</b> כתיבת תוצאה לקובץ האוגרים.</li>
</ul>
<table>
<thead><tr><th>פקודה</th><th>השלבים</th></tr></thead>
<tbody>
<tr><td>R-type (add, sub, slt...)</td><td>Fetch, Decode, ALU, Write-Back</td></tr>
<tr><td>addi, ori, slti</td><td>Fetch, Decode, ALU, Write-Back</td></tr>
<tr><td>lw</td><td>Fetch, Decode, ALU, Memory, Write-Back</td></tr>
<tr><td>sw</td><td>Fetch, Decode, ALU, Memory</td></tr>
<tr><td>beq, bne</td><td>Fetch, Decode, ALU</td></tr>
<tr><td>j</td><td>Fetch, Decode</td></tr>
</tbody></table>
<div class="lesson-trap">⚠️ <strong>כתיבה ל-PC אינה Write-Back.</strong> Write-Back פירושו כתיבה לקובץ האוגרים (GPR). קפיצה או הסתעפות משנות רק את ה-PC, ולכן אין בהן Write-Back.</div>
` },
  questions: [
    { id: "C01-Q1", question: "אילו שלבים מתבצעים בפקודה `lw`?",
      options: [{ id: "a", value: "Fetch, Decode, ALU, Memory, Write-Back" }, { id: "b", value: "Fetch, Decode, Memory, Write-Back" }, { id: "c", value: "Fetch, Decode, ALU, Write-Back" }, { id: "d", value: "Fetch, Decode, ALU, Memory" }],
      correctId: "a",
      explanation: String.raw`ה-ALU מחשב את הכתובת (rs ועוד ה-immediate), Memory קורא את המילה, ו-Write-Back כותב אותה ל-rt. בלי ALU אין כתובת. בלי Memory אין נתון. בלי Write-Back הערך לא מגיע לאוגר.`,
      recap: "lw עוברת את כל חמשת השלבים" },
    { id: "C01-Q2", question: "אילו שלבים מתבצעים בפקודה `sw`?",
      options: [{ id: "a", value: "Fetch, Decode, ALU, Memory" }, { id: "b", value: "Fetch, Decode, ALU, Memory, Write-Back" }, { id: "c", value: "Fetch, Decode, Memory" }, { id: "d", value: "Fetch, Decode, ALU, Write-Back" }],
      correctId: "a",
      explanation: String.raw`ה-ALU מחשב את הכתובת, ו-Memory כותב לזיכרון הנתונים. sw לא כותבת לאף אוגר, ולכן אין Write-Back.`,
      recap: "sw: כתיבה לזיכרון, בלי Write-Back" },
    { id: "C01-Q3", question: "אילו שלבים מתבצעים בפקודה `add`?",
      options: [{ id: "a", value: "Fetch, Decode, ALU, Write-Back" }, { id: "b", value: "Fetch, Decode, ALU, Memory, Write-Back" }, { id: "c", value: "Fetch, Decode, ALU" }, { id: "d", value: "Fetch, Decode, Write-Back" }],
      correctId: "a",
      explanation: String.raw`ה-ALU מחבר את rs ו-rt, והתוצאה נכתבת ל-rd ב-Write-Back. אין גישה לזיכרון הנתונים.`,
      recap: "R-type: בלי Memory" },
    { id: "C01-Q4", question: "אילו שלבים מתבצעים בפקודה `j`?",
      options: [{ id: "a", value: "Fetch, Decode" }, { id: "b", value: "Fetch, Decode, ALU" }, { id: "c", value: "Fetch, Decode, Write-Back" }, { id: "d", value: "Fetch, Decode, ALU, Write-Back" }],
      correctId: "a",
      explanation: String.raw`כתובת הקפיצה נבנית מהפקודה עצמה ומ-PC+4, בלי ALU, ונכתבת ל-PC. כתיבה ל-PC אינה Write-Back.`,
      recap: "j: רק Fetch ו-Decode" },
    { bankId: "22B-A-Q8", recap: "xori: חישוב ב-ALU ו-Write-Back ל-rt, בלי זיכרון" },
    { bankId: "22A-A-Q8", recap: "הסתעפות: ALU להשוואה, בלי Memory ובלי Write-Back" },
  ],
});

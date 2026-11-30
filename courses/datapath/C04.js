/* Datapath course, level 4: the control signals table for R-type, lw and sw (don't-care values) */
COURSE_LEVEL("datapath", {
  id: "C04", order: 4, icon: "🎛️", title: "אותות הבקרה: R, lw ו-sw",
  goal: "לזהות את צירוף אותות הבקרה הנכון לפקודות R, lw ו-sw, ולדעת אילו אותות הם X.",
  source: "ai-verified",
  lesson: { html: String.raw`
<table>
<thead><tr><th>פקודה</th><th>RegDst</th><th>ALUSrc</th><th>MemtoReg</th><th>RegWrite</th><th>MemRead</th><th>MemWrite</th><th>Branch</th><th>Jump</th><th>ALUOp</th></tr></thead>
<tbody>
<tr><td>R-type</td><td>1</td><td>0</td><td>0</td><td>1</td><td>0</td><td>0</td><td>0</td><td>0</td><td>10</td></tr>
<tr><td>lw</td><td>0</td><td>1</td><td>1</td><td>1</td><td>1</td><td>0</td><td>0</td><td>0</td><td>00</td></tr>
<tr><td>sw</td><td>X</td><td>1</td><td>X</td><td>0</td><td>0</td><td>1</td><td>0</td><td>0</td><td>00</td></tr>
<tr><td>beq</td><td>X</td><td>0</td><td>X</td><td>0</td><td>0</td><td>0</td><td>1</td><td>0</td><td>01</td></tr>
</tbody></table>
<ul>
<li><b>ALUOp:</b> $00$ חיבור (חישוב כתובת ב-lw וב-sw), $01$ חיסור (השוואה ב-beq), $10$ הפעולה נקבעת לפי שדה ה-funct (כל פקודות R, גם sub).</li>
<li><b>X</b> (don't care): האות לא משפיע, כי מה שהוא בוחר לא נכתב לשום מקום. ב-sw לא כותבים לאוגר, ולכן RegDst ו-MemtoReg הם X.</li>
</ul>
<div class="lesson-rule">🔑 בשאלת "איזה צירוף נכון" בודקים כל אות שמופיע בתשובה מול הטבלה. אות שהוא X מתאים לכל ערך. מספיק אות אחד שגוי כדי לפסול תשובה.</div>
<div class="lesson-trap">⚠️ <strong>ALUOp=01 (sub) אינו של הפקודה sub.</strong> הוא שייך ל-beq. הפקודה sub היא R-type, ולכן ALUOp=10.</div>
` },
  questions: [
    { bankId: "23B-B-Q18", recap: "add: R-type, כלומר ALUOp=10, RegDst=1, RegWrite=1, MemtoReg=0" },
    { bankId: "22A-A-Q18", recap: "slt היא R-type: ALUOp=10 ו-Branch=0" },
    { bankId: "23B-A-Q18", recap: "lw: ALUOp=00, MemRead=1, RegWrite=1, RegDst=0" },
    { bankId: "23A-A-Q18", recap: "sw: ALUOp=00, MemWrite=1, RegWrite=0" },
    { id: "C04-Q5", question: "אילו מאותות הבקרה הם X (don't care) בפקודה `sw`?",
      options: [{ id: "a", value: "RegDst ו-MemtoReg" }, { id: "b", value: "RegWrite ו-MemWrite" }, { id: "c", value: "ALUSrc ו-ALUOp" }, { id: "d", value: "Branch ו-Jump" }],
      correctId: "a",
      explanation: String.raw`sw לא כותבת לאוגר (RegWrite=0), ולכן לא משנה איזה אוגר יעד נבחר (RegDst) ואיזה ערך נבחר לכתיבה (MemtoReg). RegWrite=0 ו-MemWrite=1 חייבים להיות בדיוק כך. ALUSrc=1 ו-ALUOp=00 נדרשים לחישוב הכתובת. Branch=0 ו-Jump=0 נדרשים כדי להמשיך ל-PC+4.`,
      recap: "אין כתיבה לאוגר: RegDst ו-MemtoReg הם X" },
  ],
});

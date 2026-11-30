/* Datapath course, level 7 (boss): real exam questions */
COURSE_LEVEL("datapath", {
  id: "C07", order: 7, icon: "🏆", title: "בוס: שאלות מבחן אמיתיות",
  goal: "לפתור בלי רמזים שאלות מבחן על השלבים של פקודה ועל אותות הבקרה.",
  source: "ai-verified",
  boss: true,
  lesson: { html: String.raw`
<p>אלה חמש שאלות אמיתיות מהמבחנים. רשימת בדיקה:</p>
<ul>
<li><b>שלבים של פקודה חדשה:</b> ALU רק אם מחשבים או משווים. Memory רק אם ניגשים לזיכרון הנתונים. Write-Back רק אם כותבים לאוגר (כולל <code>&#36;31</code>), וכתיבה ל-PC אינה Write-Back.</li>
<li><b>אותות בקרה:</b> משווים כל אות לטבלה. X מתאים לכל ערך, ואות אחד שגוי פוסל.</li>
<li><b>ALUOp:</b> $00$ ב-lw וב-sw, $01$ ב-beq, $10$ בכל פקודות R.</li>
</ul>
` },
  questions: [
    { bankId: "25A-A-Q18", recap: "sw: ALUOp=00, MemWrite=1, RegWrite=0, ו-RegDst ו-MemToReg הם X" },
    { bankId: "25B-A-Q18", recap: "beq: ALUOp=01, ALUSrc=0, RegWrite=0, Jump=0" },
    { bankId: "22B-A-Q18", recap: "xor היא R-type: ALUOp=10, MemtoReg=0, Branch=0" },
    { bankId: "25B-A-Q8", recap: "blt כמו beq: Fetch, Decode, ALU" },
    { bankId: "23B-A-Q8", recap: "jalr: בלי ALU, ו-Write-Back של PC+4" },
  ],
});

/* Datapath course, level 5: beq and j in the datapath: Zero flag, PCSrc, Jump; sub vs beq ALUOp */
COURSE_LEVEL("datapath", {
  id: "C05", order: 5, icon: "↪️", title: "הסתעפות וקפיצה בנתיב הנתונים",
  goal: "להבין איך beq ו-j מעדכנות את ה-PC, ואילו אותות בקרה יש להן.",
  source: "ai-verified",
  lesson: { html: String.raw`
<ul>
<li><b>beq:</b> ה-ALU מחסר את rt מ-rs (ALUOp=01). אם התוצאה אפס, היציאה Zero של ה-ALU היא $1$. שער AND מחשב PCSrc $=$ Branch AND Zero: אם שניהם $1$ ה-PC מקבל את כתובת ההסתעפות, אחרת PC+4.</li>
<li><b>j:</b> Jump=1 בוחר במרבב האחרון את כתובת הקפיצה: $4$ הסיביות העליונות של PC+4, אחריהן $26$ הסיביות של השדה, ובסוף $00$. אין שימוש ב-ALU.</li>
<li>בשתיהן RegWrite=0 ו-MemWrite=0: הן משנות רק את ה-PC.</li>
<li><b>bne:</b> הנתיב הבסיסי לא תומך בה. מוסיפים אות בקרה שמשתמש ב-NOT Zero במקום Zero.</li>
</ul>
<div class="lesson-trap">⚠️ <strong>גם הפקודה sub וגם beq מחסרות, אבל ALUOp שונה.</strong> sub היא R-type (ALUOp=10, והפעולה לפי funct), ואילו ב-beq יחידת הבקרה קובעת חיסור ישירות (ALUOp=01).</div>
` },
  questions: [
    { id: "C05-Q1", question: "בפקודה `beq` הערכים ב-rs וב-rt שווים. מה ערכי Zero ו-PCSrc?",
      options: [{ id: "a", value: "Zero=1 וגם PCSrc=1" }, { id: "b", value: "Zero=0 וגם PCSrc=1" }, { id: "c", value: "Zero=1 וגם PCSrc=0" }, { id: "d", value: "Zero=0 וגם PCSrc=0" }],
      correctId: "a",
      explanation: String.raw`החיסור נותן $0$, ולכן Zero=1. Branch=1 ב-beq, ולכן PCSrc $=1\cdot1=1$ וה-PC מקבל את כתובת ההסתעפות. Zero=0 היה מתקבל רק אילו הערכים היו שונים.`,
      recap: "PCSrc = Branch AND Zero" },
    { id: "C05-Q2", question: "בפקודה `beq` הערכים ב-rs וב-rt שונים. לאן ממשיכים?",
      options: [{ id: "a", value: "לפקודה הבאה, PC+4" }, { id: "b", value: "לכתובת ההסתעפות" }, { id: "c", value: "לכתובת שבאוגר rs" }, { id: "d", value: "לכתובת PC ועוד imm" }],
      correctId: "a",
      explanation: String.raw`החיסור אינו אפס, ולכן Zero=0 ו-PCSrc=0: נבחר PC+4. כתובת ההסתעפות נבחרת רק כש-Zero=1. beq לא קופצת לכתובת שבאוגר.`,
      recap: "Zero=0: ממשיכים ל-PC+4" },
    { bankId: "22B-B-Q18", recap: "beq: ALUOp=01, Branch=1, RegWrite=0, MemWrite=0, Jump=0" },
    { bankId: "23A-B-Q18", recap: "הפקודה sub היא R-type: ALUOp=10, ולא 01" },
    { id: "C05-Q5", question: "מוסיפים לנתיב הנתונים את הפקודה `bne` עם אות בקרה חדש BranchNE. מתי ה-PC יקבל את כתובת ההסתעפות?",
      options: [{ id: "a", value: "כש-BranchNE=1 וגם Zero=0" }, { id: "b", value: "כש-BranchNE=1 וגם Zero=1" }, { id: "c", value: "כש-Zero=0, בלי קשר ל-BranchNE" }, { id: "d", value: "כש-BranchNE=0 וגם Zero=0" }],
      correctId: "a",
      explanation: String.raw`bne קופצת כשהערכים שונים, כלומר כשהחיסור אינו אפס (Zero=0), ורק בפקודת bne (BranchNE=1). Zero=1 הוא התנאי של beq. בלי BranchNE כל פקודה עם תוצאה שאינה אפס הייתה קופצת.`,
      recap: "bne: BranchNE AND NOT Zero" },
    { id: "C05-Q6", question: "מה ערכי RegWrite ו-Jump בפקודה `j`?",
      options: [{ id: "a", value: "RegWrite=0 וגם Jump=1" }, { id: "b", value: "RegWrite=1 וגם Jump=1" }, { id: "c", value: "RegWrite=0 וגם Jump=0" }, { id: "d", value: "RegWrite=1 וגם Jump=0" }],
      correctId: "a",
      explanation: String.raw`j משנה רק את ה-PC: Jump=1 בוחר את כתובת הקפיצה, ואין כתיבה לאוגר (RegWrite=0). RegWrite=1 נדרש רק בפקודה ששומרת ערך, כמו jal.`,
      recap: "j: Jump=1 ו-RegWrite=0" },
  ],
});

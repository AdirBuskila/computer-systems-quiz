/* Datapath course, level 3: components of the single-cycle datapath, its multiplexers, and the branch target */
COURSE_LEVEL("datapath", {
  id: "C03", order: 3, icon: "🧭", title: "רכיבי נתיב הנתונים והמרבבים",
  goal: "לדעת מה כל מרבב בנתיב הנתונים בוחר, ולחשב כתובת יעד של הסתעפות.",
  source: "ai-verified",
  lesson: { html: String.raw`
<p>הרכיבים: PC, זיכרון פקודות, קובץ אוגרים (שתי יציאות קריאה וכניסת כתיבה אחת), הרחבת סימן, ALU, זיכרון נתונים, ושני מחברים נפרדים: אחד ל-PC+4 ואחד לכתובת ההסתעפות. ביניהם ארבעה מרבבים שאותות הבקרה בוחרים בהם:</p>
<table>
<thead><tr><th>אות</th><th>ערך 0</th><th>ערך 1</th></tr></thead>
<tbody>
<tr><td>RegDst</td><td>האוגר שנכתב הוא rt</td><td>האוגר שנכתב הוא rd</td></tr>
<tr><td>ALUSrc</td><td>הכניסה השנייה של ה-ALU היא האוגר rt</td><td>היא ה-immediate אחרי הרחבת סימן</td></tr>
<tr><td>MemtoReg</td><td>נכתבת תוצאת ה-ALU</td><td>נכתב הנתון מהזיכרון</td></tr>
<tr><td>PCSrc (Branch AND Zero)</td><td>PC+4</td><td>כתובת ההסתעפות</td></tr>
</tbody></table>
<div class="lesson-formula">כתובת הסתעפות $=(PC+4)+\text{sext}(imm)\cdot4$</div>
<div class="lesson-ex">דוגמה: <code>beq</code> בכתובת <code>0x00400010</code> עם $imm=5$. היעד: <code>0x00400014</code> ועוד $20$, כלומר <code>0x00400028</code>.</div>
<div class="lesson-trap">⚠️ <strong>מתחילים מ-PC+4, ומכפילים ב-4.</strong> ה-immediate סופר פקודות, לא בתים, והוא נמדד מהפקודה שאחרי ההסתעפות. immediate שלילי עובר הרחבת <b>סימן</b>.</div>
` },
  questions: [
    { id: "C03-Q1", question: "בפקודה `lw`, לאיזה אוגר נכתבת התוצאה, ומה ערך RegDst?",
      options: [{ id: "a", value: "ל-rt, ו-RegDst=0" }, { id: "b", value: "ל-rd, ו-RegDst=1" }, { id: "c", value: "ל-rs, ו-RegDst=0" }, { id: "d", value: "ל-rt, ו-RegDst=1" }],
      correctId: "a",
      explanation: String.raw`ב-lw (פקודת I) היעד הוא rt, ו-RegDst=0 בוחר את rt. rd קיים רק בפקודות R, ושם RegDst=1. rs הוא אוגר הבסיס של הכתובת.`,
      recap: "RegDst: 0 בוחר rt, 1 בוחר rd" },
    { id: "C03-Q2", question: "מה ערך ALUSrc בפקודה `addi`, ולמה?",
      options: [{ id: "a", value: "1, כי הכניסה השנייה של ה-ALU היא ה-immediate" }, { id: "b", value: "0, כי הכניסה השנייה של ה-ALU היא rt" }, { id: "c", value: "1, כי התוצאה נכתבת לזיכרון" }, { id: "d", value: "0, כי addi היא פקודת R" }],
      correctId: "a",
      explanation: String.raw`addi מחברת את rs עם ה-immediate אחרי הרחבת סימן, ו-ALUSrc=1 בוחר אותו. ALUSrc=0 שייך לפקודות R ול-beq, שמשתמשות ב-rt. addi היא פקודת I, ואינה כותבת לזיכרון.`,
      recap: "ALUSrc=1: immediate. ALUSrc=0: rt" },
    { id: "C03-Q3", question: "באיזו פקודה חייבים MemtoReg=1?",
      options: [{ id: "a", value: "`lw`" }, { id: "b", value: "`sw`" }, { id: "c", value: "`add`" }, { id: "d", value: "`beq`" }],
      correctId: "a",
      explanation: String.raw`רק lw כותבת לאוגר ערך שנקרא מהזיכרון. ב-add נכתבת תוצאת ה-ALU (MemtoReg=0). ב-sw וב-beq אין כתיבה לאוגר, ולכן MemtoReg לא משנה (X).`,
      recap: "MemtoReg=1 רק ב-lw" },
    { id: "C03-Q4", question: "פקודת `beq` נמצאת בכתובת `0x00400020`, וה-immediate שלה הוא $3$. מה כתובת היעד אם קופצים?",
      options: [{ id: "a", value: "`0x00400030`" }, { id: "b", value: "`0x0040002C`" }, { id: "c", value: "`0x00400027`" }, { id: "d", value: "`0x00400023`" }],
      correctId: "a",
      explanation: String.raw`$PC+4=$ `+"`0x00400024`"+String.raw`, ועוד $3\cdot4=12$ נותן `+"`0x00400030`"+String.raw`. `+"`0x0040002C`"+String.raw` מוסיף $12$ ל-PC בלי ה-$4$. `+"`0x00400027`"+String.raw` שוכח להכפיל ב-$4$. `+"`0x00400023`"+String.raw` שוכח גם את ה-$4$ וגם את ההכפלה.`,
      recap: "יעד = PC+4 ועוד imm כפול 4" },
    { id: "C03-Q5", question: "פקודת `beq` נמצאת בכתובת `0x00400040`, וה-immediate שלה הוא `0xFFFE` (כלומר $-2$). מה כתובת היעד אם קופצים?",
      options: [{ id: "a", value: "`0x0040003C`" }, { id: "b", value: "`0x00400038`" }, { id: "c", value: "`0x0044003C`" }, { id: "d", value: "`0x00400042`" }],
      correctId: "a",
      explanation: String.raw`$PC+4=$ `+"`0x00400044`"+String.raw`, ועוד $-2\cdot4=-8$ נותן `+"`0x0040003C`"+String.raw`. `+"`0x00400038`"+String.raw` מתחיל מ-PC ולא מ-PC+4. `+"`0x0044003C`"+String.raw` מרחיב באפסים ולא בסימן, כלומר מוסיף $65534\cdot4$. `+"`0x00400042`"+String.raw` מתחיל מ-PC ושוכח להכפיל ב-$4$.`,
      recap: "immediate שלילי: הרחבת סימן" },
  ],
});

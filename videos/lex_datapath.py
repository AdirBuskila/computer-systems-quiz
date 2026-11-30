# -*- coding: utf-8 -*-
"""Spoken forms for the datapath videos (D01..D07), merged into the app lexicon. Longest keys win.
The stage names, the control-signal names and the pipeline stages, read the way they are said in class.
Short instruction names that are also common letters (or, nor, and, j, jr) are not here: the scripts use say=."""

WORDS = {
    "Write-Back": "רַייט בֶּק", "Fetch": "פֶצ'", "Decode": "דִּיקוֹד", "Memory": "מֶמוֹרִי",
    "ALUOp": "אֵי אֶל יוּ אוֹפּ", "ALUSrc": "אֵי אֶל יוּ אֶס אָר סִי", "ALU": "אֵי אֶל יוּ",
    "PCSrc": "פִּי סִי אֶס אָר סִי", "PC+4": "פִּי סִי ועוד ארבע", "PC": "פִּי סִי",
    "RegDst": "רֶג דִּי אֶס טִי", "RegWrite": "רֶג רַייט", "MemtoReg": "מֶם טוּ רֶג", "MemToReg": "מֶם טוּ רֶג",
    "MemRead": "מֶם רִיד", "MemWrite": "מֶם רַייט", "BranchNE": "בְּרָאנְץ' אֶן אִי", "Branch": "בְּרָאנְץ'",
    "Jump": "גֶ'אמְפּ", "Zero": "זִירוֹ", "Single Cycle": "סִינְגֶל סַייקֶל", "Control": "קוֹנְטְרוֹל",
    "forwarding": "פוֹרְוֶורְדִינְג", "stall": "סְטוֹל", "pipeline": "פַּייפְּלַייְן", "Pipeline": "פַּייפְּלַייְן",
    "immediate": "אִימִידְיֵאט", "opcode": "אוֹפְּקוֹד", "funct": "פַאנְקְט", "NOT": "נוֹט",
    "jalr": "גֶ'יי אֵיי אֶל אָר", "jal": "גֶ'יי אֵיי אֶל", "beqal": "בִּי אִי קְיוּ אֵיי אֶל",
    "link": "לִינְק", "label": "לֵייבֶּל",
    "IF": "אַיי אֶף", "ID": "אַיי דִּי", "EX": "אִי אִקְס", "MEM": "מֶם", "WB": "דַּבְּלְיוּ בִּי",
}

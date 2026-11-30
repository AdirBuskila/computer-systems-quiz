"""Machine check of every stored answer in courses/datapath: a small model of the single-cycle MIPS
(stages from three attributes, the control table with X = don't care, branch-target arithmetic) and of a
5-stage pipeline (cycle counts, load-use stall with forwarding). Also re-checks the bank keys of the
control-signal questions the course uses against the same table. Run:
  PYTHONUTF8=1 py tools/verify/needhelp/datapath/check.py"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from common import APP, check  # noqa: E402


def stages(alu, mem, wb):
    return ", ".join(["Fetch", "Decode"] + (["ALU"] if alu else []) + (["Memory"] if mem else []) + (["Write-Back"] if wb else []))


INS = {  # alu (compute/compare/address), data memory, writes a GPR
    "lw": (1, 1, 1), "sw": (1, 1, 0), "add": (1, 0, 1), "j": (0, 0, 0), "slti": (1, 0, 1), "beq": (1, 0, 0),
    "jr": (0, 0, 0), "jal": (0, 0, 1), "jalr": (0, 0, 1), "blt": (1, 0, 0), "xor": (1, 0, 1),
}
X = None
CTRL = {  # RegDst ALUSrc MemtoReg RegWrite MemRead MemWrite Branch Jump ALUOp
    "R": dict(RegDst=1, ALUSrc=0, MemtoReg=0, RegWrite=1, MemRead=0, MemWrite=0, Branch=0, Jump=0, ALUOp="10"),
    "lw": dict(RegDst=0, ALUSrc=1, MemtoReg=1, RegWrite=1, MemRead=1, MemWrite=0, Branch=0, Jump=0, ALUOp="00"),
    "sw": dict(RegDst=X, ALUSrc=1, MemtoReg=X, RegWrite=0, MemRead=0, MemWrite=1, Branch=0, Jump=0, ALUOp="00"),
    "beq": dict(RegDst=X, ALUSrc=0, MemtoReg=X, RegWrite=0, MemRead=0, MemWrite=0, Branch=1, Jump=0, ALUOp="01"),
    "j": dict(RegDst=X, ALUSrc=X, MemtoReg=X, RegWrite=0, MemRead=0, MemWrite=0, Branch=0, Jump=1, ALUOp=X),
}


def fits(ins, text):  # "ALUOp=10 (func); RegDst=1; ..." against the table
    for k, v in re.findall(r"(\w+)\s*=\s*(\d+)", text):
        k = {"MemToReg": "MemtoReg", "jump": "Jump"}.get(k, k)
        want = CTRL[ins][k]
        if want is not X and str(want) != v:
            return False
    return True


def target(pc, imm16):
    imm = imm16 - 0x10000 if imm16 & 0x8000 else imm16
    return (pc + 4 + imm * 4) & 0xFFFFFFFF


def h(v):
    return "`0x%08X`" % v


def pipe_cycles(n, k=5):
    return k + n - 1


def stalls(prog):  # prog: list of (op, dest, srcs); forwarding: only load-use costs 1 cycle
    return sum(1 for a, b in zip(prog, prog[1:]) if a[0] == "lw" and a[1] in b[2])


# ---- lesson examples
assert target(0x00400010, 5) == 0x00400028
S = {}
for qid, ins in (("C01-Q1", "lw"), ("C01-Q2", "sw"), ("C01-Q3", "add"), ("C01-Q4", "j"), ("C02-Q1", "slti")):
    q_opts = {"C01-Q1": ["Fetch, Decode, ALU, Memory, Write-Back", "Fetch, Decode, Memory, Write-Back", "Fetch, Decode, ALU, Write-Back", "Fetch, Decode, ALU, Memory"],
              "C01-Q2": ["Fetch, Decode, ALU, Memory", "Fetch, Decode, ALU, Memory, Write-Back", "Fetch, Decode, Memory", "Fetch, Decode, ALU, Write-Back"],
              "C01-Q3": ["Fetch, Decode, ALU, Write-Back", "Fetch, Decode, ALU, Memory, Write-Back", "Fetch, Decode, ALU", "Fetch, Decode, Write-Back"],
              "C01-Q4": ["Fetch, Decode", "Fetch, Decode, ALU", "Fetch, Decode, Write-Back", "Fetch, Decode, ALU, Write-Back"],
              "C02-Q1": ["Fetch, Decode, ALU, Write-Back", "Fetch, Decode, ALU", "Fetch, Decode, ALU, Memory, Write-Back", "Fetch, Decode, Write-Back"]}[qid]
    S[qid] = [(o, o == stages(*INS[ins])) for o in q_opts]
S["C03-Q1"] = [("ל-rt, ו-RegDst=0", CTRL["lw"]["RegDst"] == 0), ("ל-rd", False), ("ל-rs", False), ("ל-rt, ו-RegDst=1", CTRL["lw"]["RegDst"] == 1)]
S["C03-Q2"] = [("1, כי הכניסה השנייה של ה-ALU היא ה-immediate", True), ("0, כי הכניסה", False), ("לזיכרון", False), ("פקודת R", False)]
S["C03-Q3"] = [(f"`{i}`", CTRL["R" if i == "add" else i]["MemtoReg"] == 1) for i in ("lw", "sw", "add", "beq")]
S["C03-Q4"] = [(h(v), v == target(0x00400020, 3)) for v in (0x00400030, 0x0040002C, 0x00400027, 0x00400023)]
S["C03-Q5"] = [(h(v), v == target(0x00400040, 0xFFFE)) for v in (0x0040003C, 0x00400038, 0x0044003C, 0x00400042)]
assert 0x00400044 + 0xFFFE * 4 == 0x0044003C  # the zero-extension distractor
S["C04-Q5"] = [(t, set(t.split(" ו-")) == {k for k, v in CTRL["sw"].items() if v is X})
               for t in ("RegDst ו-MemtoReg", "RegWrite ו-MemWrite", "ALUSrc ו-ALUOp", "Branch ו-Jump")]
pcsrc = lambda br, z: br & z  # noqa: E731
S["C05-Q1"] = [(f"Zero={z} וגם PCSrc={p}", (z, p) == (1, pcsrc(1, 1))) for z, p in ((1, 1), (0, 1), (1, 0), (0, 0))]
S["C05-Q2"] = [("PC+4", pcsrc(1, 0) == 0), ("לכתובת ההסתעפות", pcsrc(1, 0) == 1), ("rs", False), ("PC ועוד imm", False)]
bne = lambda b, z: b & (1 - z)  # noqa: E731
S["C05-Q5"] = [("כש-BranchNE=1 וגם Zero=0", bne(1, 0) == 1 and bne(1, 1) == 0 and bne(0, 0) == 0), ("כש-BranchNE=1 וגם Zero=1", False),
               ("בלי קשר", False), ("כש-BranchNE=0", False)]
S["C05-Q6"] = [(f"RegWrite={r} וגם Jump={j}", (r, j) == (CTRL["j"]["RegWrite"], CTRL["j"]["Jump"])) for r, j in ((0, 1), (1, 1), (0, 0), (1, 0))]
T = [200, 100, 200, 200, 100]
S["C06-Q1"] = [(str(k), k == pipe_cycles(10)) for k in (14, 50, 10, 15)]
S["C06-Q2"] = [(str(k), k == max(T)) for k in (200, 160, 800, 100)]
sp = 1000 * sum(T) / (pipe_cycles(1000) * max(T))
assert abs(sp - 3.98) < 0.01
S["C06-Q3"] = [("פי 4 בערך", round(sp) == 4), ("פי 5", False), ("אין שיפור", False), ("פי 8", False)]
S["C06-Q4"] = [(str(k), k == 5 * max(T)) for k in (1000, 800, 200, 160)]
P = [("lw", "t0", ("s0",)), ("add", "t1", ("t0", "t2"))]
S["C06-Q5"] = [(str(k), k == stalls(P)) for k in (1, 0, 2, 3)]
ADDI = ("addi", "s1", ("s1",))
orig = P + [ADDI]
moves = {"להעביר את addi אל בין": [P[0], ADDI, P[1]], "להעביר את add לפני": [P[1], P[0], ADDI], "להעביר את addi לפני": [ADDI] + P}


def same_result(a, b):  # a reorder keeps the result iff every read sees the same producer
    def producers(p):
        last, out = {}, []
        for op, d, srcs in p:
            out.append((op, tuple(last.get(s) for s in srcs)))
            last[d] = op
        return sorted(out)
    return producers(a) == producers(b)


S["C06-Q6"] = [(k, stalls(v) == 0 and same_result(orig, v)) for k, v in moves.items()] + [("אי אפשר", False)]
assert stalls(orig) == 1
check("datapath", S)

# ---- bank control-signal keys used by the course, against the same table
BANK = {q["id"]: q for q in json.load(open(os.path.join(APP, "questions.json"), encoding="utf8"))["questions"]}
for bid, ins in (("23B-B-Q18", "R"), ("22A-A-Q18", "R"), ("23B-A-Q18", "lw"), ("23A-A-Q18", "sw"), ("22B-B-Q18", "beq"),
                 ("23A-B-Q18", "R"), ("25A-A-Q18", "sw"), ("25B-A-Q18", "beq"), ("22B-A-Q18", "R")):
    q = BANK[bid]
    ok = [o["id"] for o in q["options"] if fits(ins, o["value"])]
    assert ok == [q["correctId"]], (bid, ok, q["correctId"])
for bid, ins in (("22B-A-Q8", "xor"), ("22A-A-Q8", "beq"), ("23A-A-Q8", "jr"), ("22B-B-Q8", "jal"), ("23B-B-Q8", "beq"),
                 ("25B-A-Q8", "blt"), ("23B-A-Q8", "jalr")):
    q = BANK[bid]
    ok = [o["id"] for o in q["options"] if o["value"].replace("Memory Write-Back", "Memory, Write-Back").strip() == stages(*INS[ins])]
    assert ok == [q["correctId"]], (bid, ok, q["correctId"])
q = BANK["25A-A-Q8"]  # beq-and-link when taken: compare + link
assert [o["id"] for o in q["options"] if o["value"] == stages(1, 0, 1)] == [q["correctId"]]
print("datapath bank keys re-derived: 17")

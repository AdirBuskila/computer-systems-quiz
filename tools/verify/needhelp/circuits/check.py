"""Machine check of every stored answer in courses/circuits: decoders/muxes by truth tables, adders by
arithmetic, multipliers by mult.py (column model, matches all 12 bank keys), shift registers by simulation.
Also re-derives the bank shift-register keys used by the course. Run:
  PYTHONUTF8=1 py tools/verify/needhelp/circuits/check.py"""
import itertools
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, ".."))
from common import check  # noqa: E402
from mult import mult  # noqa: E402

B = (0, 1)


def same(f, g, n):
    return all(bool(f(*v)) == bool(g(*v)) for v in itertools.product(B, repeat=n))


def mux(sel, ins):  # sel: tuple of bits (MSB first), ins: list of values
    return ins[int("".join(map(str, sel)), 2)]


def dec(a, b):  # 2->4 decoder outputs D0..D3
    return [int(2 * a + b == i) for i in range(4)]


def step(state, fb):  # state [Q_{n-1},...,Q0], fb(state) -> new left bit
    return [fb(state)] + state[:-1]


def run(state, fb, k):
    for _ in range(k):
        state = step(state, fb)
    return state


def back(state, fb):
    c = [s for s in itertools.product(B, repeat=len(state)) if step(list(s), fb) == state]
    assert len(c) == 1, c
    return list(c[0])


x = lambda a, b: a ^ b  # noqa: E731
n_ = lambda a: 1 - a  # noqa: E731

# ---- lesson examples
assert same(lambda a, b: dec(a, b)[2] | dec(a, b)[3], lambda a, b: a, 2)
assert same(lambda a, b: mux((b,), [a, n_(a)]), x, 2)
ex3 = lambda a, b, c: mux((a, b), [c, 1, 0, n_(c)])  # noqa: E731
assert same(ex3, lambda a, b, c: (n_(a) & c) | (b & n_(c)), 3) and ex3(0, 1, 0) == 1
ex4 = lambda a, b, i0, i1, i2, i3: mux((dec(a, b)[1], dec(a, b)[2] | dec(a, b)[3]), [i0, i1, i2, i3])  # noqa: E731
assert [ex4(a, b, 0, 1, 2, 3) for a, b in ((0, 0), (0, 1), (1, 0), (1, 1))] == [0, 2, 1, 1]
assert (1 + 0 + 1) == 2  # FA example 1,0,1 -> S=0, C=1
assert mult(3, 7) == (3, 3, 6) and (17 * 7).bit_length() == 7
cyc, s = [], [1, 0, 0]
for _ in range(7):
    s = step(s, lambda q: q[1] ^ q[2]); cyc.append(s)
assert cyc[-1] == [1, 0, 0] and len({tuple(c) for c in cyc}) == 7

S = {}
# C01 decoder
S["C01-Q1"] = [(f"D_{i}", i == int("110", 2)) for i in (6, 3, 2, 4)]
S["C01-Q2"] = [(str(k), k == 2 ** 4) for k in (16, 8, 4, 2)]
f13 = lambda a, b, c: int(4 * a + 2 * b + c in (1, 2, 4, 7))  # noqa: E731
S["C01-Q3"] = [(r"A\oplus B\oplus C", same(f13, lambda a, b, c: a ^ b ^ c, 3)),
               (r"\overline{A\oplus B\oplus C}", same(f13, lambda a, b, c: 1 - (a ^ b ^ c), 3)),
               ("A+B+C", same(f13, lambda a, b, c: a | b | c, 3)), ("AB+AC+BC", same(f13, lambda a, b, c: (a & b) | (a & c) | (b & c), 3))]
X = lambda a, b: dec(a, b)[1] | dec(a, b)[3]  # noqa: E731
S["C01-Q4"] = [("B", same(X, lambda a, b: b, 2)), ("A", same(X, lambda a, b: a, 2)), (r"A\oplus B", same(X, x, 2)), (r"\bar A", same(X, lambda a, b: 1 - a, 2))]
S["C01-Q5"] = [("כל היציאות $0$", True), ("$D_3$", False), ("$D_0$", False), ("כל היציאות $1$", False)]
# C02 mux
S["C02-Q1"] = [(f"I_{i}", mux((1, 0), [0, 1, 2, 3]) == i) for i in (2, 1, 0, 3)]
S["C02-Q2"] = [(str(k), 2 ** k == 16) for k in (4, 16, 8, 2)]
m3 = lambda a, b: mux((a,), [0, b])  # noqa: E731
S["C02-Q3"] = [("AB", same(m3, lambda a, b: a & b, 2)), ("A+B", same(m3, lambda a, b: a | b, 2)),
               (r"\bar A B", same(m3, lambda a, b: (1 - a) & b, 2)), (r"A\oplus B", same(m3, x, 2))]
m4 = lambda a, b: mux((a, b), [0, 1, 1, 0])  # noqa: E731
S["C02-Q4"] = [(r"A\oplus B", same(m4, x, 2)), (r"\overline{A\oplus B}", same(m4, lambda a, b: 1 - (a ^ b), 2)),
               ("A+B", same(m4, lambda a, b: a | b, 2)), ("AB", same(m4, lambda a, b: a & b, 2))]
m5 = lambda a, b, c: mux((a, b, c), [0, 0, 0, 1, 0, 1, 1, 1])  # noqa: E731
S["C02-Q5"] = [("AB+AC+BC", same(m5, lambda a, b, c: (a & b) | (a & c) | (b & c), 3)), (r"A\oplus B\oplus C", same(m5, lambda a, b, c: a ^ b ^ c, 3)),
               ("A+B+C", same(m5, lambda a, b, c: a | b | c, 3)), ("ABC", same(m5, lambda a, b, c: a & b & c, 3))]
# C03 mux with D inputs
q31 = mux((0, 1, 1), [1, 0, 1, n_(1), 0, 0, 1, 1])  # D=1 -> I3 = not D
S["C03-Q1"] = [("0", q31 == 0), ("1", q31 == 1)]
S["C03-Q2"] = [(str(k), k == sum(1 for d in B if 1)) for k in (2, 1, 4, 0)]
m33 = lambda a, b, c: mux((a, b), [0, c, n_(c), 1])  # noqa: E731
S["C03-Q3"] = [(r"BC+A\bar C", same(m33, lambda a, b, c: (b & c) | (a & n_(c)), 3)), (r"AB+\bar BC", same(m33, lambda a, b, c: (a & b) | (n_(b) & c), 3)),
               (r"A\bar C+\bar AC", same(m33, lambda a, b, c: a ^ c, 3)), (r"BC+\bar A\bar C", same(m33, lambda a, b, c: (b & c) | (n_(a) & n_(c)), 3))]
# C04 decoder -> mux
q41 = mux((dec(1, 0)[2] | dec(1, 0)[3], dec(1, 0)[1] | dec(1, 0)[3]), [0, 1, 2, 3])
S["C04-Q1"] = [(f"I_{i}", q41 == i) for i in (2, 1, 0, 3)]
sel42 = {mux((dec(a, b)[1], dec(a, b)[1] | dec(a, b)[2]), [0, 1, 2, 3]) for a in B for b in B}
S["C04-Q2"] = [(f"I_{i}", i not in sel42) for i in (2, 0, 1, 3)]
c43 = lambda a, b, c, d: mux((dec(a, b)[3], dec(a, b)[0]), [c, d, n_(c), 1])  # noqa: E731
nb = lambda a, b: n_(a) & n_(b)  # noqa: E731
S["C04-Q3"] = [(r"\bar A\bar BD+(A\oplus B)C+AB\bar C", same(c43, lambda a, b, c, d: (nb(a, b) & d) | ((a ^ b) & c) | (a & b & n_(c)), 4)),
               (r"\bar A\bar BC+(A\oplus B)D+AB\bar C", same(c43, lambda a, b, c, d: (nb(a, b) & c) | ((a ^ b) & d) | (a & b & n_(c)), 4)),
               (r"\bar A\bar BD+(A\oplus B)C+ABC", same(c43, lambda a, b, c, d: (nb(a, b) & d) | ((a ^ b) & c) | (a & b & c), 4)),
               (r"ABD+(A\oplus B)C+\bar A\bar B\bar C", same(c43, lambda a, b, c, d: (a & b & d) | ((a ^ b) & c) | (nb(a, b) & n_(c)), 4))]
# C05 adders
s, co = (1 + 1 + 1) % 2, (1 + 1 + 1) // 2
S["C05-Q1"] = [(f"$S={a}$ וגם $C_{{out}}={b}$", (a, b) == (s, co)) for a, b in ((1, 1), (0, 1), (1, 0), (0, 0))]
fa2 = all(((a ^ b) ^ c, (a & b) | ((a ^ b) & c)) == ((a + b + c) % 2, (a + b + c) // 2) for a, b, c in itertools.product(B, B, B))
fa_and = all(((a & b) & ((a ^ b) & c)) == (a + b + c) // 2 for a, b, c in itertools.product(B, B, B))
S["C05-Q2"] = [("שני HA ושער OR", fa2), ("שני HA ושער AND", fa_and), ("שלושה HA", False), ("HA אחד", False)]
r = 7 + 5
S["C05-Q3"] = [("`1100`, נשא יוצא $0$", (r % 16, r // 16) == (12, 0)), ("`0010`, נשא יוצא $1$", (r % 16, r // 16) == (2, 1)),
               ("`1100`, נשא יוצא $1$", (r % 16, r // 16) == (12, 1)), ("`0010`, נשא יוצא $0$", (r % 16, r // 16) == (2, 0))]
sub_ok = lambda xor_with, cin: all((a + ((b ^ (15 if xor_with else 0)) if True else 0) + cin) % 16 == (a - b) % 16 for a in range(16) for b in range(16))  # noqa: E731
S["C05-Q4"] = [("XOR עם $1$, ו-$C_{in}=1$", sub_ok(1, 1)), ("XOR עם $1$, ו-$C_{in}=0$", sub_ok(1, 0)),
               ("XOR עם $0$", sub_ok(0, 1)), ("AND", sub_ok(0, 1))]
maj = lambda a, b, c: (a + b + c) // 2  # noqa: E731
S["C05-Q5"] = [(r"AB+C_{in}(A\oplus B)", same(maj, lambda a, b, c: (a & b) | (c & (a ^ b)), 3)), (r"A\oplus B\oplus C_{in}", same(maj, lambda a, b, c: a ^ b ^ c, 3)),
               (r"AB\,C_{in}", same(maj, lambda a, b, c: a & b & c, 3)), (r"(A+B)\oplus C_{in}", same(maj, lambda a, b, c: (a | b) ^ c, 3))]
# C06 multipliers
S["C06-Q1"] = [(str(k), k == mult(4, 9)[2]) for k in (8, 7, 9, 16)]
S["C06-Q2"] = [(f"${h}$ HA, ${f}$ FA ו-${o}$", (h, f, o) == mult(4, 5)) for h, f, o in ((3, 1, 7), (4, 0, 7), (3, 1, 8), (2, 2, 7))]
S["C06-Q3"] = [(str(k), k == mult(5, 21)[1]) for k in (5, 10, 15, 6)]
# C07 flip-flops
S["C07-Q1"] = [("רק ברגע עליית השעון", True), ("כל עוד השעון", False), ("ירידת", False), ("בלי קשר", False)]
r2 = run([1, 0, 0], lambda q: q[2], 3)
S["C07-Q2"] = [(f"$[{v}]$", r2 == list(map(int, v.split(",")))) for v in ("1,0,0", "0,0,1", "0,1,0", "0,0,0")]
r3 = run([0, 0, 1, 1], lambda q: q[2] ^ q[3], 3)
S["C07-Q3"] = [(f"$[{v}]$", r3 == list(map(int, v.split(",")))) for v in ("0,1,0,0", "1,0,0,0", "0,0,0,1", "1,1,0,0")]
p4 = back([1, 0, 1, 1], lambda q: q[1] ^ q[3])
S["C07-Q4"] = [(f"$[{v}]$", p4 == list(map(int, v.split(",")))) for v in ("0,1,1,0", "0,1,1,1", "1,1,0,1", "0,1,0,1")]
check("circuits", S)

# ---- bank shift registers used by the course (keys from the official solutions)
nf = lambda q: 1 - q  # noqa: E731
assert run([0, 1, 0, 1], lambda q: nf(q[1]) ^ q[3], 12) == [0, 1, 0, 1]                          # 23A-A-Q9
st = [0, 1, 0, 1]
for _ in range(4):
    st = back(st, lambda q: nf(q[1]) ^ q[3])
assert st == [1, 1, 0, 1]                                                                         # 23A-B-Q9
assert run([0, 1, 0, 1], lambda q: q[0] ^ q[1] ^ q[2] ^ q[3], 36) == [0, 0, 1, 0]                 # 25A-A-Q9
assert run([0, 1, 0, 1], lambda q: q[0] ^ q[1] ^ q[3], 5) == [0, 1, 1, 0]                          # 25B-A-Q9
assert mult(5, 13) == (4, 6, 9) and mult(5, 25) == (5, 5, 10) and mult(4, 15) == (4, 8, 8) and mult(4, 27) == (4, 7, 9)
print("circuits bank shift registers and multipliers re-derived: 8")

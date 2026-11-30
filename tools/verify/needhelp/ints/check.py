"""Machine check of every stored answer in courses/ints (python arithmetic), plus the lesson examples.
Run:  PYTHONUTF8=1 py tools/verify/needhelp/ints/check.py"""
import os
import sys
from fractions import Fraction as F

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from common import check  # noqa: E402


def to_base(n, b):
    s = ""
    while n:
        s = "0123456789ABCDEF"[n % b] + s
        n //= b
    return s or "0"


def val(s, b):  # "[101.11]" style digits with optional point, base b
    if "." in s:
        i, f = s.split(".")
    else:
        i, f = s, ""
    v = F(int(i, b) if i else 0)
    for k, d in enumerate(f, 1):
        v += F(int(d, b), b ** k)
    return v


def rep(p, b, k):  # repeating period p (string) of k digits right after the point
    return F(int(p, b), b ** k - 1)


def tc(bits):  # two's complement value of a bit string (may contain a point)
    i, f = (bits.split(".") + [""])[:2]
    n = len(i)
    v = val(bits.replace(".", ""), 2) / (2 ** len(f))
    return v - (2 ** (n) if i[0] == "1" else 0)


def tc_bits(x, n, m):  # x as [n.m] two's complement string
    u = int(x * 2 ** m) % 2 ** (n + m)
    s = format(u, "0%db" % (n + m))
    return s[:n] + ("." + s[n:] if m else "")


def ovf(a, b, op, n=8):
    x, y = tc(a), tc(b)
    r = x + y if op == "+" else x - y
    return not (-(2 ** (n - 1)) <= r <= 2 ** (n - 1) - 1)


# ---- lesson examples
assert val("254", 6) == 106 and to_base(106, 4) == "1222" and val("2221", 4) == 169
assert val("3A7", 16) == 935 and to_base(935, 8) == "1647" and val("0.B", 16) == val("0.54", 8)
assert val("0.11", 2) == val("0.C", 16) and val("0.3", 16) != val("0.11", 2)
assert rep("12", 3, 2) == F(5, 8) and F(2, 4) + rep("1", 4, 1) / 4 == F(7, 12) and rep("5", 6, 1) == 1
assert 16 - F(1, 8) == F(127, 8)
assert tc_bits(-20, 8, 0) == "11101100" and tc_bits(F(-11, 4), 4, 2) == "1101.01" and tc("10000101") == -123
assert tc("01100100") + tc("00110010") == 150 and tc("10010110") == -106

S = {
    "C01-Q1": [("39", val("213", 4) == 39), ("24", val("213", 4) == 24), ("58", val("213", 4) == 58), ("213", False)],
    "C01-Q2": [("[1200]", to_base(45, 3) == "1200"), ("[0021]", to_base(45, 3) == "0021"), ("[1020]", val("1020", 3) == 45), ("[2100]", val("2100", 3) == 45)],
    "C01-Q3": [(f"[{s}]", any(int(c) >= 5 for c in s)) for s in ("2405", "4431", "1000", "3214")],
    "C01-Q4": [("2400", 7 ** 4 - 1 == 2400), ("2401", 7 ** 4 - 1 == 2401), ("6666", False), ("342", 7 ** 4 - 1 == 342)],
    "C02-Q1": [(f"[{s}]", int(s, 2) == 0x2F) for s in ("101111", "11110010", "10001111", "101101")],
    "C02-Q2": [(f"[{s}]", int(s, 16) == 0o756) for s in ("1EE", "F70", "756", "1DE")],
    "C02-Q3": [(f"[{s}]", val(s, 16) == val("0.11", 2)) for s in ("0.C", "0.3", "0.11", "0.6")],
    "C02-Q4": [(f"[{s}]", val(s, 9) == val("12012", 3)) for s in ("165", "516", "1212", "156")],
    "C03-Q1": [("13}{16", val("0.31", 4) == F(13, 16)), ("31}{100", val("0.31", 4) == F(31, 100)), ("7}{16", val("0.31", 4) == F(7, 16)), ("13}{64", val("0.31", 4) == F(13, 64))],
    "C03-Q2": [(f"[{s}]", val(s, 2) == F(3, 8)) for s in ("0.011", "0.110", "0.0111", "0.101")],
    "C03-Q3": [("7}{8", rep("21", 3, 2) == F(7, 8)), ("7}{9", rep("21", 3, 2) == F(7, 9)), ("21}{99", rep("21", 3, 2) == F(21, 99)), ("5}{8", rep("21", 3, 2) == F(5, 8))],
    "C03-Q4": [(f"{a}}}{{{b}", F(1, 5) + rep("3", 5, 1) / 5 == F(a, b)) for a, b in ((7, 20), (1, 3), (19, 20), (8, 25))],
    "C04-Q1": [("$255$", 2 ** 8 - 1 == 255), ("$0$ עד $256$", False), ("$-128$", False), ("$1$ עד", False)],
    "C04-Q2": [(str(n), n == min(k for k in range(1, 40) if 2 ** k - 1 >= 1000)) for n in (10, 9, 11, 32)],
    "C04-Q3": [("2^5-2^{-3}", True), ("2^5-1", False), ("2^8-1", False)] + [("2^5", False)],
    "C04-Q4": [(s, F(s) == val("101.11", 2)) for s in ("5.75", "5.3", "5.11")] + [("23", val("101.11", 2) == 23)],
    "C05-Q1": [(s, tc("11111011") == int(s)) for s in ("-5", "251", "-123", "-4")],
    "C05-Q2": [(s, tc(s) == -37) for s in ("11011011", "11011010", "10100101", "00100101")],
    "C05-Q3": [("$-32$ עד $31$", True), ("$-31$", False), ("$32$", False), ("$63$", False)],
    "C05-Q4": [(s, tc(s) == tc("1010")) for s in ("11111010", "00001010", "10001010", "10100000")],
    "C05-Q5": [(s, s == tc_bits(-tc("10000000"), 8, 0)) for s in ("10000000", "01111111", "10000001", "00000000")],
    "C05-Q6": [(s, int(s) == tc(format(200, "08b"))) for s in ("-56", "-72", "56", "-55")],
    "C06-Q1": [("$-2^{3}$ עד $2^{3}-2^{-2}$", tc("1000.00") == -8 and tc("0111.11") == 8 - F(1, 4)), ("$-2^{4}$", False), ("$2^{3}-1$", False), ("$0$ עד", False)],
    "C06-Q2": [(s, tc("1101.10") == F(s)) for s in ("-2.5", "13.5", "-5.5", "-2.25")],
    "C06-Q3": [(s, tc(s) == F(-13, 4)) for s in ("1100.11", "1100.10", "1011.01", "0011.01")],
    "C07-Q1": [("אין גלישה: התוצאה היא $-32$", not ovf("11110000", "11110000", "+") and tc("11100000") == -32), ("נשא יוצא", False), ("$480$", False), ("$224$", False)],
    "C07-Q2": [(f"{a} + {b}", ovf(a, b, "+")) for a, b in (("01111111", "00000001"), ("10000000", "01111111"), ("11111111", "11111111"), ("00111111", "00111111"))],
    "C07-Q3": [(f"{a} - {b}", ovf(a, b, "-")) for a, b in (("10000000", "00000001"), ("00000000", "01111111"), ("11111111", "10000000"), ("01111111", "01111111"))],
}
u = int("11001000", 2) + int("01100100", 2)
uo, so = u > 255, ovf("11001000", "01100100", "+")
S["C07-Q4"] = [("כ-unsigned יש גלישה, וכ-signed אין", uo and not so), ("כ-signed יש גלישה, וכ-unsigned אין", so and not uo),
               ("בשתי", uo and so), ("באף", not uo and not so)]
check("ints", S)

"""Constant multiplier (unsigned n-bit A times constant K) built from HA/FA, column by column.
Each column: while >=3 bits -> FA (3 in, sum stays, carry to next column); if 2 bits -> HA; 1 bit -> output.
Invariant: #FA = (input bits) - (outputs), HA does not change the bit count."""


def mult(n, K):
    shifts = [i for i in range(K.bit_length()) if K >> i & 1]
    cols = {}
    for s in shifts:
        for j in range(s, s + n):
            cols[j] = cols.get(j, 0) + 1
    ha = fa = 0
    j = 0
    carry = 0
    outs = 0
    while j in cols or carry:
        h = cols.get(j, 0) + carry
        carry = 0
        while h >= 3:
            fa += 1; h -= 2; carry += 1
        if h == 2:
            ha += 1; h = 1; carry += 1
        outs += h
        j += 1
    assert outs == (K * (2 ** n - 1)).bit_length(), (n, K, outs)
    assert fa == len(shifts) * n - outs
    return ha, fa, outs


if __name__ == "__main__":
    BANK = {  # id: (n, K, HA, FA, outputs) from the official keys
        "22A-A-Q16": (5, 13, 4, 6, 9), "22B-A-Q16": (4, 29, 3, 7, 9), "22B-B-Q16": (5, 11, 4, 6, 9),
        "23A-A-Q16": (4, 23, 4, 7, 9), "23A-B-Q16": (5, 25, 5, 5, 10), "23B-A-Q16": (4, 29, 3, 7, 9),
        "23B-B-Q16": (5, 23, 5, 10, 10), "24A-A-Q16": (5, 19, 5, 5, 10), "24B-A-Q16": (5, 23, 5, 10, 10),
        "24S-A-Q16": (4, 15, 4, 8, 8), "25A-A-Q16": (5, 19, 5, 5, 10), "25B-A-Q16": (4, 27, 4, 7, 9)}
    for k, (n, K, h, f, o) in BANK.items():
        got = mult(n, K)
        print(k, got, (h, f, o), "OK" if got == (h, f, o) else "MISMATCH")

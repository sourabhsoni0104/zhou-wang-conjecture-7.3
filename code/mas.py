"""
Modified ascent sequences (Bousquet-Melou, Claesson, Dukes, Kitaev 2010), in the
characterization of Cerbai and Claesson: Cayley permutations x with Nub(x) = Asctop(x), where
    Asctop(x) = {1} u {i : 2 <= i <= n, x_{i-1} < x_i}.
A_n denotes the set of modified ascent sequences of length n; |A_n| = Fishburn(n).
`gen_mas(n, pats)` lists those avoiding all patterns in `pats` (same left-to-right scheme as ras.py).
"""
from itertools import product
from ras import _ends_with, is_cayley


def is_mas(x):
    n = len(x)
    if not is_cayley(x):
        return False
    seen, nub = set(), set()
    for i, v in enumerate(x):
        if v not in seen:
            nub.add(i)
            seen.add(v)
    top = {0} | {i for i in range(1, n) if x[i - 1] < x[i]}
    return top == nub


def gen_mas(n, pats=()):
    pats = [tuple(p) for p in pats]
    out = []
    if n <= 0:
        return [()]

    def rec(w, d):
        if len(w) == n:
            out.append(tuple(w))
            return
        last = w[-1]
        for v in range(1, d + 1):                 # repeated value: must not be an ascent top
            if v <= last:
                w2 = w + [v]
                if not any(_ends_with(w2, p) for p in pats):
                    rec(w2, d)
        for g in range(1, d + 2):                 # new value in gap g: must be an ascent top
            w2 = [u + 1 if u >= g else u for u in w] + [g]
            if w2[-2] < g and not any(_ends_with(w2, p) for p in pats):
                rec(w2, d + 1)

    rec([1], 1)
    return out


if __name__ == "__main__":
    for n in range(1, 8):
        brute = sorted(x for x in product(range(1, n + 1), repeat=n) if is_mas(x))
        assert brute == sorted(gen_mas(n)), n
        print(f"n={n}: |A_n| = {len(brute)}  (generator agrees with brute force)")

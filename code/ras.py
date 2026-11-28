"""
Revised ascent sequences (Zhou, Discrete Math. 348 (2025); arXiv:2505.05171).

A Cayley permutation x = x_1...x_n (every value 1..max(x) occurs) is a *revised ascent
sequence* if Ascbot(x) = Nub(x), where
    Ascbot(x) = {1} u {i : 1 <= i <= n-1, x_i < x_{i+1}}   (ascent bottoms)
    Nub(x)    = {positions of leftmost occurrences}.
B_n denotes the set of revised ascent sequences of length n; |B_n| = Fishburn(n-1).

`gen(n, pats)` lists all x in B_n avoiding every pattern in `pats`.  Words are built from
left to right on standardized values: a new letter may be inserted into any gap between the
current distinct values (the relative order of the old letters never changes), and x_1 must
remain the maximum.  A prefix that already contains a forbidden pattern is discarded, since
every extension would contain it too.

Run this file to cross-check `gen` against brute force for n <= 7.
"""
from itertools import combinations, product


def std(w):
    vals = sorted(set(w))
    rank = {v: i + 1 for i, v in enumerate(vals)}
    return tuple(rank[v] for v in w)


def contains(w, p):
    """does the word w contain the pattern p (classical pattern containment)?"""
    p = tuple(p)
    return any(std([w[i] for i in idx]) == p for idx in combinations(range(len(w)), len(p)))


def is_cayley(x):
    return len(x) == 0 or set(x) == set(range(1, max(x) + 1))


def is_ras(x):
    """direct test of the definition Ascbot(x) = Nub(x)"""
    n = len(x)
    if not is_cayley(x):
        return False
    seen, nub = set(), set()
    for i, v in enumerate(x):
        if v not in seen:
            nub.add(i)
            seen.add(v)
    asc = {0} | {i for i in range(n - 1) if x[i] < x[i + 1]}
    return asc == nub


def _ends_with(w, p):
    """does w contain an occurrence of p that uses the last letter of w?"""
    last = len(w) - 1
    for idx in combinations(range(last), len(p) - 1):
        if std([w[i] for i in idx] + [w[last]]) == p:
            return True
    return False


def gen(n, pats=()):
    pats = [tuple(p) for p in pats]
    out = []
    if n <= 0:
        return out

    def rec(w, new, d):
        i = len(w)
        if i == n:
            if n == 1 or not new[-1]:          # the last letter of x (n >= 2) is never a first occurrence
                out.append(tuple(w))
            return
        last, lastnew, top = w[-1], new[-1], w[0]
        # (a) repeat an existing value v
        for v in range(1, d + 1):
            if i - 1 >= 1:                       # position i-1 (0-based) >= 1 is 2nd position or later
                if lastnew and not last < v:     # a first occurrence must be an ascent bottom
                    continue
                if not lastnew and not v <= last:  # a repeated letter must not be an ascent bottom
                    continue
            w2 = w + [v]
            if any(_ends_with(w2, p) for p in pats):
                continue
            rec(w2, new + [False], d)
        # (b) a new value, inserted into gap g (it gets value g; old values >= g move up).
        #     It must lie below x_1, which has to stay the maximum: g in 1..top.
        for g in range(1, top + 1):
            w2 = [u + 1 if u >= g else u for u in w] + [g]
            last2 = w2[-2]
            if i - 1 >= 1:
                if lastnew and not last2 < g:
                    continue
                if not lastnew and not g <= last2:
                    continue
            if any(_ends_with(w2, p) for p in pats):
                continue
            rec(w2, new + [True], d + 1)

    rec([1], [True], 1)
    return out


if __name__ == "__main__":
    for n in range(1, 8):
        brute = sorted(x for x in product(range(1, n + 1), repeat=n) if is_ras(x))
        assert brute == sorted(gen(n)), n
        print(f"n={n}: |B_n| = {len(brute)}  (generator agrees with brute force)")
    print("B_4 =", sorted(gen(4)))

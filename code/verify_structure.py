"""
Exhaustive checks (small lengths) of the structural statements in Section 2 of proof/proof.pdf.

Lemma 7 : for x in B_N with maximum m, x contains 3121 <=> y := (x with all m's deleted) contains 121.
Lemma 8 : a Cayley word x with x_1 = max(x) = m, written x = m^{r_0} y_1 m^{r_1} ... y_L m^{r_L},
            is a revised ascent sequence iff for every j in [L]:
              y_j a first occurrence      ->  r_j >= 1  or  (j < L and y_j < y_{j+1})
              y_j not a first occurrence  ->  r_j = 0   and (j = L or y_j >= y_{j+1}).
Prop. 10 : x -> (y, r) is a bijection from {x in B_N(3121): max(x) >= 2} onto pairs with
            y in V_{m-1}  (Cayley, 121-avoiding, every ascent bottom is a letter occurring once)
            r_0 >= 1;  r_j >= 0 at ascent bottoms;  r_j >= 1 at other first occurrences;  r_j = 0 otherwise.
            Counting such pairs directly reproduces |B_N(3121)|.
"""
import itertools
from math import comb
from collections import Counter
from ras import gen, contains, is_ras

NMAX = 9


def decompose(x):
    m = x[0]
    y, r = [], [0]
    for v in x:
        if v == m:
            r[-1] += 1
        else:
            y.append(v)
            r.append(0)
    return tuple(y), tuple(r)


def in_V(y, d):
    if set(y) != set(range(1, d + 1)) or contains(y, (1, 2, 1)):
        return False
    cnt = Counter(y)
    return all(not (y[i] < y[i + 1] and cnt[y[i]] > 1) for i in range(len(y) - 1))


def runs_ok(y, r):
    L, seen = len(y), set()
    if r[0] < 1:
        return False
    for j in range(1, L + 1):
        v = y[j - 1]
        first = v not in seen
        seen.add(v)
        ascb = j < L and y[j - 1] < y[j]
        if ascb:
            if not first:
                return False
        elif first:
            if r[j] < 1:
                return False
        elif r[j] != 0:
            return False
    return True


def count_pairs(N):
    total = 1                                    # x = 1^N  (m = 1, y empty)
    for d in range(1, N):
        for L in range(d, N):
            for y in itertools.product(range(1, d + 1), repeat=L):
                if not in_V(y, d):
                    continue
                asc = sum(1 for i in range(L - 1) if y[i] < y[i + 1])
                forced = 1 + (d - asc)           # r_0 and each non-ascent first occurrence need >= 1
                slots = 1 + d                    # r_0, ascent bottoms, non-ascent first occurrences
                extra = N - L - forced
                if extra >= 0:
                    total += comb(extra + slots - 1, slots - 1)
    return total


okC = okD = okB = True
for N in range(1, NMAX + 1):
    allR = gen(N)
    for x in allR:
        y, _ = decompose(x)
        if contains(x, (3, 1, 2, 1)) != contains(y, (1, 2, 1)):
            okC = False
    if N <= 6:
        for x in itertools.product(range(1, N + 1), repeat=N):
            m = max(x)
            if set(x) != set(range(1, m + 1)) or x[0] != m:
                continue
            y, r = decompose(x)
            L, seen, cond = len(y), set(), True
            for j in range(1, L + 1):
                v = y[j - 1]
                first = v not in seen
                seen.add(v)
                if first:
                    cond &= r[j] >= 1 or (j < L and y[j - 1] < y[j])
                else:
                    cond &= r[j] == 0 and (j == L or y[j - 1] >= y[j])
            if cond != is_ras(x):
                okD = False
    av = [x for x in allR if not contains(x, (3, 1, 2, 1))]
    images = set()
    for x in av:
        if x[0] == 1:
            continue
        y, r = decompose(x)
        if not (in_V(y, x[0] - 1) and runs_ok(y, r)):
            okB = False
        images.add((y, r))
    okB &= (len(images) + 1 == len(av))          # injective (+1 for 1^N)
    cp = count_pairs(N)
    okB &= (cp == len(av))                       # onto: the admissible pairs are counted exactly
    print(f"N={N}: |B_N(3121)| = {len(av):5d}   admissible pairs (y, r) = {cp:5d}")
print("Lemma 7 verified:", okC, "| Lemma 8 verified (N<=6, all Cayley words):", okD,
      "| Proposition 10 bijection verified:", okB)

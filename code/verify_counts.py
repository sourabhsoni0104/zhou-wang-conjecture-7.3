"""
Check the statement of Conjecture 7.3 numerically, with three independent computations:
  (1) |B_{n+1}(3121)| by generating revised ascent sequences,
  (2) |A_n(221)|      by generating modified ascent sequences,
  (3) Cerbai's formula  a(n) = sum_{k=1..n} sum_{i=1..k} S(k-1,i-1) C(n-1-k+i, i-1),  a(0) = 1.
Also prints the data behind Conjectures 7.2 and 7.4 of Zhou-Wang for context.
Usage: python3 verify_counts.py [NMAX]   (default 9; NMAX = 10 takes about a minute)
"""
import sys
from math import comb
from functools import lru_cache
from ras import gen
from mas import gen_mas

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 9


@lru_cache(None)
def S2(n, k):
    if n == 0 and k == 0:
        return 1
    if n == 0 or k == 0:
        return 0
    return k * S2(n - 1, k) + S2(n - 1, k - 1)


def cerbai(n):
    if n == 0:
        return 1
    return sum(S2(k - 1, i - 1) * comb(n - 1 - k + i, i - 1)
               for k in range(1, n + 1) for i in range(1, k + 1))


ok = True
print(" n | |B_{n+1}(3121)| | |A_n(221)| | Cerbai formula")
for n in range(0, NMAX + 1):
    b = len(gen(n + 1, [(3, 1, 2, 1)]))
    a = len(gen_mas(n, [(2, 2, 1)])) if n >= 1 else 1
    c = cerbai(n)
    ok &= (a == b == c)
    print(f"{n:2d} | {b:15d} | {a:10d} | {c:14d}")
print("Conjecture 7.3 holds for all n <=", NMAX, ":", ok)

print("\nContext: the other conjectures of Zhou-Wang, Section 7 (|B_n(sigma)| for n = 1..%d)" % (NMAX))
for p in ["1112", "1121", "2122", "2212", "1223", "2123", "2331", "4231", "1233"]:
    print(p, [len(gen(n, [tuple(int(c) for c in p)])) for n in range(1, NMAX + 1)])
print("A137550 (permutations avoiding 31-bar5-bar4-2), offset 0: 1, 1, 2, 5, 14, 43, 144, 522, 2030, 8398, ...")
print("Note: |B_n(1233)| matches A137550(n-1), i.e. |B_{n+1}(1233)| = |S_n(31-bar5-bar4-2)|.")

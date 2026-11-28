import sys
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ras import gen
from collections import Counter
from math import comb
N = int(sys.argv[1])
pat = tuple(int(c) for c in sys.argv[2])
def primitive(x):
    return all(x[i] != x[i+1] for i in range(len(x)-1))
tab = {}
for k in range(1, N+1):
    L = [x for x in gen(k, [pat]) if primitive(x)]
    c = Counter(max(x) for x in L)
    tab[k] = c
    print(k, len(L), sorted(c.items()))
# rebuild counts: |B_N| = sum_{k,m} P[k][m] * C(N-m, k-m)
for Nn in range(1, N+1):
    s = sum(tab[k][m] * comb(Nn - m, k - m) for k in tab if k <= Nn for m in tab[k])
    print("N", Nn, s)

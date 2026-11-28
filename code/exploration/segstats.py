import sys
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ras import gen
from collections import Counter
from math import comb
from functools import lru_cache
@lru_cache(None)
def S2(n, k):
    if n == 0 and k == 0: return 1
    if n == 0 or k == 0: return 0
    return k * S2(n-1, k) + S2(n-1, k-1)
def segs(x):
    m = max(x)
    if m == 1: return (0, 0)
    # split into segments of non-m entries
    s = []; cur = []
    for v in x[1:]:
        if v == m:
            if cur: s.append(cur); cur = []
        else:
            cur.append(v)
    endsm = 1
    if cur: s.append(cur); endsm = 0
    return (len(s), endsm)
N = int(sys.argv[1])
for n in range(1, N+1):
    R = gen(n+1, [(3,1,2,1)])
    c = Counter(segs(x)[0] + segs(x)[1] for x in R)
    c2 = Counter(segs(x)[0] for x in R)
    ci = Counter()
    for k in range(1, n+1):
        for i in range(1, k+1):
            ci[i] += S2(k-1, i-1) * comb(n-1-k+i, i-1)
    print(n, "segs+endsm:", sorted(c.items()), "| segs:", sorted(c2.items()), "| Cerbai i:", sorted(ci.items()))

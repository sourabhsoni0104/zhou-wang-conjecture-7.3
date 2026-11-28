import sys
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ras import gen
from mas import gen_mas
from collections import Counter
N = int(sys.argv[1])
def stats_ras(x):
    m = max(x)
    return dict(max=m, nm=x.count(m), n1=x.count(1), last=x[-1], runs0=next(i for i,v in enumerate(list(x)+[0]) if v!=m))
def stats_mas(x):
    m = max(x)
    return dict(max=m, nm=x.count(m), n1=x.count(1), last=x[-1], first_rep=x.count(x[0]))
for n in range(1, N+1):
    R = gen(n+1, [(3,1,2,1)])
    M = gen_mas(n, [(2,2,1)])
    for key in ["max", "nm", "n1", "last"]:
        cr = Counter(stats_ras(x)[key] for x in R)
        cm = Counter(stats_mas(x)[key] for x in M)
        print(n, key, "RAS:", sorted(cr.items()), " MAS:", sorted(cm.items()))
    print()

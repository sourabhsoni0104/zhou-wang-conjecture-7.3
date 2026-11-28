import sys
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ras import gen, contains, is_ras
from collections import Counter
P = (3,1,2,1)
def Add(x, l):
    n = len(x); xn = x[-1]
    if l <= xn:
        return tuple(x) + (l,)
    y = [ (v if v < xn else v + 1) for v in x[:-1] ] + [xn, l]
    return tuple(y)
def openvals(x):
    m = max(x)
    O = set()
    for v in range(1, m):
        last = max(i for i, u in enumerate(x) if u == v)
        if all(not (v < u < m) for u in x[last+1:]):
            O.add(v)
    return O
def label(x):
    m = max(x)
    return ('M' if x[-1] == m else 'L', len(openvals(x)))
def rule(lab):
    t, o = lab
    out = []
    if t == 'M':
        out.append(('M', o)); out.append(('M', 1))
        out += [('L', j) for j in range(1, o + 1)]
    else:
        out.append(('L', o)); out.append(('M', o + 1))
        out += [('L', j) for j in range(1, o + 1)]
    return sorted(out)
bad = 0
for n in range(2, 8):
    for x in gen(n, [P]):
        ch = []
        for l in range(1, max(x) + 2):
            y = Add(x, l)
            assert is_ras(y)
            if not contains(y, P):
                ch.append(label(y))
        if sorted(ch) != rule(label(x)):
            bad += 1
            if bad < 15:
                print("x=", x, "label", label(x), "open", sorted(openvals(x)), "actual", sorted(ch), "rule", rule(label(x)))
print("bad", bad)

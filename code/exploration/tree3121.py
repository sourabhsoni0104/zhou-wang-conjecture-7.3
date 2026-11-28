# simulate conjectured generating tree for 3121-avoiding RAS
from collections import Counter
def children(lab):
    t, o = lab
    out = []
    if t == 'M':
        out.append(('M', o)); out.append(('M', 1))
        out += [('L', j) for j in range(1, o + 1)]
    else:
        out.append(('L', o)); out.append(('M', o + 1))
        out += [('L', j) for j in range(1, o + 1)]
    return out
level = Counter({('M', 0): 1})
for N in range(2, 13):
    print(N, sum(level.values()))
    nxt = Counter()
    for lab, c in level.items():
        for ch in children(lab):
            nxt[ch] += c
    level = nxt

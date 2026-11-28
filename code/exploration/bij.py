import sys
import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from ras import gen, contains, is_ras
from mas import gen_mas
def ascent_sequences(n):
    # 1-based: x1=1, x_i <= asctop(x_1..x_{i-1}) + 1, asctop includes position 1
    out = []
    def rec(w, asc):
        if len(w) == n:
            out.append(tuple(w)); return
        for v in range(1, asc + 2):
            rec(w + [v], asc + (1 if v > w[-1] else 0))
    if n == 0: return [()]
    rec([1], 1)
    return out
def hat_classic(x):
    x = list(x); n = len(x)
    tops = [1] + [i for i in range(2, n + 1) if x[i-2] < x[i-1]]  # 1-based positions
    for i in tops:
        for j in range(1, i):
            if x[j-1] >= x[i-1]:
                x[j-1] += 1
    return tuple(x)
def eta(x):
    x = list(x); n = len(x)
    bots = [1] + [i for i in range(1, n) if x[i-1] < x[i]]
    for i in bots:
        for j in range(1, i):
            if x[j-1] >= x[i-1]:
                x[j-1] += 1
    return tuple([max(x)] + x)
if __name__ == "__main__":
    for n in range(1, 8):
        A = ascent_sequences(n)
        M = set(gen_mas(n)); B = set(gen(n + 1))
        HM = {hat_classic(x) for x in A}; EB = {eta(x) for x in A}
        assert HM == M, (n, len(HM), len(M))
        assert EB == B, (n, len(EB), len(B))
        theta = {hat_classic(x): eta(x) for x in A}
        img = {theta[x] for x in M if not contains(x, (2,2,1))}
        tgt = {y for y in B if not contains(y, (3,1,2,1))}
        print(n, len(A), "221->3121 image equal:", img == tgt, len(img & tgt), len(tgt))

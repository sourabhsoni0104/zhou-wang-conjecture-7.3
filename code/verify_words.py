"""
Check Proposition 13 (the EGF system for the reduced words) against brute force.
V_d = Cayley words on [d] that avoid 121 and whose ascent bottoms are letters occurring once;
e(y) = |y| + d - asc(y);  W_d(t) = sum_{y in V_d} t^{e(y)}.
Claim: W_d = d! [z^d] F with F = exp(G/(1-t)), G' = t(1-t)(t+G)/(1-t-G), G(0) = 0.
"""
import itertools
from collections import Counter
from fractions import Fraction as Fr
from math import factorial
def valid(y, d):
    if set(y) != set(range(1, d + 1)): return False
    cnt = Counter(y)
    for i in range(len(y) - 1):
        if y[i] < y[i + 1] and cnt[y[i]] > 1: return False
    for a in cnt:
        idx = [i for i, v in enumerate(y) if v == a]
        if any(y[j] > a for j in range(idx[0], idx[-1])): return False
    return True
T = 11  # compare t-coefficients up to t^(T-1)
brute = {}
for d in range(0, 5):
    c = Counter()
    for L in range(d, T):          # e(y) >= |y| + 1 for nonempty y, so |y| <= T-2 suffices
        for y in itertools.product(range(1, d + 1), repeat=L):
            if valid(y, d):
                asc = sum(1 for i in range(L - 1) if y[i] < y[i + 1])
                e = L + d - asc
                if e < T: c[e] += 1
    brute[d] = [c[k] for k in range(T)]
# ODE side (same code as egf_check)
def mul(a, b):
    c = [Fr(0)] * T
    for i, x in enumerate(a):
        if x:
            for j in range(T - i): c[i + j] += x * b[j]
    return c
def add(a, b): return [x + y for x, y in zip(a, b)]
def scal(a, s): return [x * s for x in a]
def inv(a):
    b = [Fr(0)] * T; b[0] = 1 / a[0]
    for n in range(1, T): b[n] = -sum(a[k] * b[n - k] for k in range(1, n + 1)) / a[0]
    return b
one = [Fr(0)] * T; one[0] = Fr(1); tp = [Fr(0)] * T; tp[1] = Fr(1)
omt = add(one, scal(tp, -1)); iomt = inv(omt); c = mul(tp, omt)
D = 6
G = [[Fr(0)] * T for _ in range(D + 2)]; Q = [[Fr(0)] * T for _ in range(D + 2)]; Q[0] = iomt[:]
for k in range(D + 1):
    if k >= 1:
        s = [Fr(0)] * T
        for j in range(1, k + 1): s = add(s, mul(G[j], Q[k - j]))
        Q[k] = mul(s, iomt)
    s = mul(tp, Q[k])
    for j in range(1, k + 1): s = add(s, mul(G[j], Q[k - j]))
    G[k + 1] = scal(mul(c, s), Fr(1, k + 1))
H = [mul(G[j], iomt) for j in range(D + 2)]
F = [[Fr(0)] * T for _ in range(D + 2)]; F[0] = one[:]
for k in range(D):
    s = [Fr(0)] * T
    for j in range(k + 1): s = add(s, mul(F[j], scal(H[k + 1 - j], k + 1 - j)))
    F[k + 1] = scal(s, Fr(1, k + 1))
ok = True
for d in range(0, 5):
    ode = [int(x * factorial(d)) for x in F[d]]
    print(d, "brute", brute[d], "\n  ode  ", ode)
    ok &= (ode == brute[d])
print("ALL MATCH" if ok else "MISMATCH")

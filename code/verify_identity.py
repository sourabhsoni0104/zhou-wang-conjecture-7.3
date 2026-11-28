"""
Exact power-series check of the main generating-function identity (Theorem 4):

   t * sum_{d>=0} (1-t)^{-(d+1)} W_d(t)  =  t + sum_{i>=1} t^{i+1} / ( (1-t)^i prod_{j=1}^{i-1} (1-jt) ),

where W_d(t) = d! [z^d] F(z),  F = exp(G/(1-t)),  G' = t(1-t)(t+G)/(1-t-G),  G(0) = 0
(Proposition 13).  The left side is computed from the ODE, the right side from the product formula,
and both are compared with Cerbai's double sum for |A_n(221)| (OEIS A368636).
Usage: python3 verify_identity.py [T]   compares coefficients of t^1 .. t^(T-1)   (default T = 31)
"""
import sys
from fractions import Fraction as Fr
from math import factorial, comb
from functools import lru_cache

T = int(sys.argv[1]) if len(sys.argv) > 1 else 31
D = T


def pz(): return [Fr(0)] * T
def add(a, b): return [x + y for x, y in zip(a, b)]
def scal(a, s): return [x * s for x in a]


def mul(a, b):
    c = [Fr(0)] * T
    for i, x in enumerate(a):
        if x:
            for j in range(T - i):
                c[i + j] += x * b[j]
    return c


def inv(a):
    b = [Fr(0)] * T
    b[0] = 1 / a[0]
    for n in range(1, T):
        b[n] = -sum(a[k] * b[n - k] for k in range(1, n + 1)) / a[0]
    return b


one = pz(); one[0] = Fr(1)
tp = pz(); tp[1] = Fr(1)
omt = add(one, scal(tp, -1)); iomt = inv(omt); c = mul(tp, omt)

# --- left side: solve the ODE system for G and F as series in z with coefficients in Q[[t]]
G = [pz() for _ in range(D + 2)]
Q = [pz() for _ in range(D + 2)]          # Q = 1/(1 - t - G)
Q[0] = iomt[:]
for k in range(D + 1):
    if k >= 1:
        s = pz()
        for j in range(1, k + 1):
            s = add(s, mul(G[j], Q[k - j]))
        Q[k] = mul(s, iomt)
    s = mul(tp, Q[k])
    for j in range(1, k + 1):
        s = add(s, mul(G[j], Q[k - j]))
    G[k + 1] = scal(mul(c, s), Fr(1, k + 1))
H = [mul(G[j], iomt) for j in range(D + 2)]
F = [pz() for _ in range(D + 2)]
F[0] = one[:]
for k in range(D):
    s = pz()
    for j in range(k + 1):
        s = add(s, mul(F[j], scal(H[k + 1 - j], k + 1 - j)))
    F[k + 1] = scal(s, Fr(1, k + 1))
lhs = pz(); p = iomt[:]
for d in range(D + 1):
    lhs = add(lhs, mul(mul(tp, scal(F[d], factorial(d))), p))
    p = mul(p, iomt)

# --- right side: t + sum_i t^{i+1} (1-t)^{-i} / prod_{j<i} (1-jt)
rhs = tp[:]
prod_inv = one[:]                          # 1/prod_{j=1}^{i-1}(1-jt)
pw = one[:]                                # (1-t)^{-i}
for i in range(1, T):
    pw = mul(pw, iomt)
    term = mul(prod_inv, pw)
    term = [Fr(0)] * (i + 1) + term[:T - i - 1] if i + 1 < T else pz()
    rhs = add(rhs, term)
    fac = pz(); fac[0] = Fr(1); fac[1] = Fr(-i)
    prod_inv = mul(prod_inv, inv(fac))


@lru_cache(None)
def S2(n, k):
    if n == 0 and k == 0: return 1
    if n == 0 or k == 0: return 0
    return k * S2(n - 1, k) + S2(n - 1, k - 1)


def cerbai(n):
    return 1 if n == 0 else sum(S2(k - 1, i - 1) * comb(n - 1 - k + i, i - 1)
                                for k in range(1, n + 1) for i in range(1, k + 1))


L = [int(x) for x in lhs[1:T]]
R = [int(x) for x in rhs[1:T]]
C = [cerbai(N - 1) for N in range(1, T)]
print("coefficients of t^1..t^%d" % (T - 1))
print("ODE side     :", L[:14], "...")
print("product side :", R[:14], "...")
print("Cerbai (A368636 shifted):", C[:14], "...")
print("all three agree up to t^%d:" % (T - 1), L == R == C)

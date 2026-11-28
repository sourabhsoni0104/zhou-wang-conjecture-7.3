"""
Numerical sanity checks of the analytic part of the proof (Sections 4-5 of proof/proof.pdf), with exact
rational arithmetic on truncated bivariate power series in (t, u).

  Lambda[f](t) := sum_d d! [u^d] f(u) t^d            (formal Borel-Laplace transform)
  Lemma 15    : Lambda[f - t f'] = f(0)
  Lemma 16    : omega(u) = u + t rho(u), rho(0) = 0  ==>  Lambda[f] = Lambda[ f(omega) omega' e^{-rho} ]
  Lemma 17    : gamma' = (t+gamma)/(1-t-gamma), gamma(0) = 0  ==>  gamma(u - t(e^u - 1)) = t(e^u - 1)
  Section 5    : Lambda[exp(gamma/(1-t))] = (1-t) + t Lambda[exp((e^u-1)/(1-t))]
"""
import random
from fractions import Fraction as Fr
from math import factorial

T = 9      # keep t-degrees < T
U = T      # keep u-degrees < U (enough, because Lambda multiplies [u^d] by t^d)


def zero():
    return [[Fr(0)] * T for _ in range(U)]


def const(c):
    s = zero(); s[0][0] = Fr(c); return s


def tmono(k=1):
    s = zero()
    if k < T:
        s[0][k] = Fr(1)
    return s


def add(a, b):
    return [[a[i][j] + b[i][j] for j in range(T)] for i in range(U)]


def neg(a):
    return [[-a[i][j] for j in range(T)] for i in range(U)]


def mul(a, b):
    c = zero()
    for i1 in range(U):
        for j1 in range(T):
            x = a[i1][j1]
            if x == 0:
                continue
            for i2 in range(U - i1):
                row = b[i2]
                ci = c[i1 + i2]
                for j2 in range(T - j1):
                    if row[j2]:
                        ci[j1 + j2] += x * row[j2]
    return c


def deriv(a):  # d/du
    c = zero()
    for i in range(1, U):
        for j in range(T):
            c[i - 1][j] = a[i][j] * i
    return c


def exp_s(a):  # exp of a series with zero constant term (in u and t)
    assert a[0][0] == 0
    res, term = const(1), const(1)
    for k in range(1, U + T):
        term = [[x / k for x in row] for row in mul(term, a)]
        res = add(res, term)
    return res


def inv_s(a):  # 1/a, a[0][0] != 0
    a0 = a[0][0]
    rest = add(a, const(-a0))
    q = [[x / a0 for x in row] for row in rest]
    res, term = const(Fr(1) / a0), const(Fr(1) / a0)
    for _ in range(U + T):
        term = neg(mul(term, q))
        res = add(res, term)
    return res


def lam(a):  # Lambda transform, returns list of t-coefficients
    out = [Fr(0)] * T
    for d in range(U):
        for j in range(T - d):
            out[d + j] += factorial(d) * a[d][j]
    return out


def compose(fz, om):  # fz: list over zeta-degree of t-polys (length T lists); om: series with om(0)=0
    res, pw = zero(), const(1)
    for k in range(len(fz)):
        ck = zero(); ck[0] = list(fz[k])
        res = add(res, mul(ck, pw))
        pw = mul(pw, om)
    return res


uvar = zero(); uvar[1][0] = Fr(1)
t = tmono(1)
expu_m1 = add(exp_s(uvar), const(-1))          # e^u - 1
random.seed(2026)
ok = True

# Lemmas 15 and 16 on random data
for trial in range(3):
    f = zero()
    for i in range(5):
        for j in range(3):
            f[i][j] = Fr(random.randint(-3, 3))
    lhs = lam(add(f, neg(mul(t, deriv(f)))))
    ok &= lhs[:T] == [f[0][j] for j in range(T)]
    rho = zero()
    for i in range(1, 4):
        for j in range(2):
            rho[i][j] = Fr(random.randint(-2, 2))
    om = add(uvar, mul(t, rho))
    fz = [f[i][:] for i in range(U)]               # f viewed as a series in zeta
    rhs = mul(mul(compose(fz, om), deriv(om)), exp_s(neg(rho)))
    ok &= lam(f) == lam(rhs)
print("Lemma 15 and Lemma 16 hold on random inputs (to t^%d):" % (T - 1), ok)

# gamma from its ODE as a series in zeta: gamma' = (t+gamma)/(1-t-gamma)
gam = [[Fr(0)] * T for _ in range(U)]
for k in range(U - 1):
    G = zero(); G = [row[:] for row in gam]
    rhs = mul(add(t, G), inv_s(add(const(1), neg(add(t, G)))))
    gam[k + 1] = [x / (k + 1) for x in rhs[k]]
omega = add(uvar, neg(mul(t, expu_m1)))
lhs51 = compose(gam, omega)
ok51 = lhs51 == mul(t, expu_m1)
print("Lemma 17  gamma(u - t(e^u-1)) = t(e^u-1):", ok51)

# Section 5: Lambda[Phi] with Phi = exp(gamma/(1-t))
inv1mt = inv_s(add(const(1), neg(t)))
Phi = exp_s(mul([row[:] for row in gam], inv1mt))
E = exp_s(mul(expu_m1, inv1mt))
lhs5 = lam(Phi)
rhs5 = [x + y for x, y in zip(lam(add(const(1), neg(t))), lam(mul(t, E)))]
print("Lambda[Phi] = (1-t) + t*Lambda[E]:", lhs5 == rhs5)
print("  Lambda[Phi] coefficients:", [int(x) for x in lhs5])

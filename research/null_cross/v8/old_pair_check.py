"""Verify the arithmetic bounds in the three sections on the six Maxwell scales.

Run with Python 3.10 or newer. Only the standard library is needed.
The proof takes exact distance equalities as hypotheses. None of the tests
below uses rounded gas weights or attempts to solve for them numerically.
All comparisons use rational arithmetic. Printed decimals are diagnostics.
"""
from fractions import Fraction as Q
from math import factorial, prod


def check(statement, description):
    if not statement:
        raise ArithmeticError(description)


def binomial(x, j):
    return abs(prod(x - r for r in range(j)) / factorial(j))


def c(j):
    return binomial(Q(1, 2), j)


def h(j):
    return binomial(Q(-3, 2), j)


def d(j):
    return prod(range(1, 2 * j + 2, 2))


# Conservative input intervals for the constants in hydrogen.py, in SI.
def check_subdivision():
    c_si = 299792458
    T0 = Q("2.7255")
    Ob = Q(".049")
    lo = Q(70000) / Q("3.086e22")
    hi = Q(70000) / Q("3.085e22")
    rho_lo = 3 * lo**2 / (8 * Q("3.142") * Q("6.675e-11"))
    rho_hi = 3 * hi**2 / (8 * Q("3.141") * Q("6.674e-11"))
    Og_lo = 4 * Q("5.670e-8") * T0**4 / (c_si**3 * rho_hi)
    Og_hi = 4 * Q("5.671e-8") * T0**4 / (c_si**3 * rho_lo)
    kap_lo = c_si * Q("6.652e-29") * Ob * rho_lo / (Q("1.673e-27") * hi)
    kap_hi = c_si * Q("6.653e-29") * Ob * rho_hi / (Q("1.672e-27") * lo)
    check(Ob < B and 0 < Og_lo < Og_hi < R, "positive remaining densities")
    check(700 < 3 * Ob / (4 * Og_hi) < 3 * Ob / (4 * Og_lo) < 800, "baryon loading")
    check(Q(".002") < kap_lo < kap_hi < Q(".003"), "opacity")
    check(Q(".003") * (Q("2.5")**4 - 1) / (4 * 700) < 1, "low depth")
    check(Q(".9") * Q(".002") * (T**2 - 2001**2) / (2 * 800) > 1, "high depth")


def check_response():
    # alpha slope < 1.147. Compare powers with no rounding.
    check(T**1147 < 10000**1000, "log X response")
    check(4 < 81 * B, "moving lower endpoint")
    check(all(h(j) / c(j) == 4*j*j - 1 for j in range(1, 6)), "binomial ratios")
    check(Q("2.5")**13 * d(5) / 99 < K, "vacuum bound")
    C = Q("4.3e7")
    check(c(5)*d(5) + K*h(5) < C, "fifth derivative")
    e = C * s**5 * T**10 / (2 * B)
    check(e < Q("3e-27") and 20001 * Q("3e-27") < Q("7e-23"), "drag displacement")
    print("Upper bound for expansion log difference per L", float(e))


def check_moments():
    m = [K*s**5]
    for j in range(1, 5):
        m.append((4*j*j - 1)*K*s**(5-j)/d(j)
                 + s*((j-Q(".5"))*Q("6.25")*(2*j+3) + Q("1.5")))
    check(max(m[:4]) < Q("2e-12") and m[4] < Q("1.1e-8"), "lower moments")
    print("Absolute moment bounds", *[float(x) for x in m])


def check_tail():
    y = Q("1.01")
    # pi > 3 suffices. The squared expressions have positive factors.
    check((Q(4, 3)-Q(4, 5)+Q(2, 7))**2 < Q(3, 4), "chi-square probability")
    check((c(5)*16)**2 > Q(".003")**2 * 3**9, "fifth divided difference")
    v = [Q(2*i+1, 12) for i in range(6)]
    gap = min(prod(abs(x-z) for z in v if z != x) for x in v) / 6
    check(gap == Q(2, 6**5), "last Newton product")
    check(1 + 3*y**2 < Q("2.02")**2, "zeroth coefficient")
    l1 = Q("2.02") + sum((2*y*y)**j * c(j)*d(j) for j in range(1, 5))
    check(l1 < 710 and y**8 * c(4)*d(4) < 40, "Newton coefficient bounds")
    check(710*Q("2e-12") + 40*Q("1.1e-8") < Q("4.42e-7"), "lower Newton terms")
    check(Q("2.02")*Q("1.5")*s < Q("4e-14"), "normalisers")
    F = Q(".003")*gap - Q("4.42e-7") - Q("4e-14") - K*s**5
    check(F > Q("3e-7"), "radiation contribution")
    hi = Q("1e-7")
    lo = hi/y
    check(hi**2 == s and 1/hi > T, "early interval")
    # sqrt(3s) < 2*hi. B, V and the total Maxwell mass are each below 1.
    check(R+B*hi+hi**4+3*hi < Q("1e-4"), "J squared")
    check(3*(1+800*hi) < 4, "sound speed")
    tail = (hi-lo)*Q(".5")*Q("3e-7")*lo/Q("2e-6")
    check(tail > Q("1e-18") > Q("7e-23"), "ruler versus moving boundary")
    print("Lower bound for radiation interval per L", float(tail))


if __name__ == "__main__":
    B, R, s, T, K = Q(".05"), Q(".00009"), Q("1e-14"), 3001, Q("1.565e7")
    check_subdivision()
    check_response()
    check_moments()
    check_tail()
    print("PASS. Arithmetic bounds only. No assertion about rounded weights.")

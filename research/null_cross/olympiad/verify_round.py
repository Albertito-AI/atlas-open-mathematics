"""Exact checks for Five Spheres, Olympiad-style practice round 1.0.

Run with Python 3 and SymPy. The solutions explain the inequalities,
continuity and equality cases. These checks cover the finite enumeration
and the algebra in those arguments. They do not test spacetime physics.
"""
from itertools import product

from sympy import Rational as R, cancel, expand, sqrt, symbols


def equal(lhs, rhs):
    if expand(lhs - rhs) != 0:
        raise AssertionError((lhs, rhs))


# 1. Work in tenths. The three consecutive comparisons imply that both
# readings are at least 95 and sum to at most 200, hence each is at most 105.
pairs = {(u, v) for u, v in product(range(95, 106), repeat=2)
         if u - 90 >= 100 - u >= v - 100 >= 90 - v}
if pairs != {(95+i, 95+j) for i in range(11) for j in range(11-i)}:
    raise AssertionError("Incorrect triangle")
equal(len(pairs), 66)
equal(sum(max(pair) > 100 for pair in pairs), 30)
print("1. All 66 pairs checked, including 30 above the threshold.")

# 2 and 4. Verify the interpolation and full midpoint quotient together.
t, h, a, b, s = symbols("t h a b s", real=True)
P = 10 - t**2 + t*(1 - t**2)*(a + b*t)
for point, value in [(-1, 9), (0, 10), (1, 9)]:
    equal(P.subs(t, point), value)
equal(expand(P).coeff(t, 1), a)
D = cancel((2*P - P.subs(t, t-h) - P.subs(t, t+h))/(2*h**2))
Q = 1 + 3*a*t + b*(6*t**2 - 1)
equal(D, Q + b*h**2)

# The cubic quotient is affine in t. Its endpoint limits bound a.
cubic = D.subs(b, 0)
for sign in (-1, 1):
    equal(cubic.subs(t, sign), 1 + sign*3*a)
    equal(cubic.subs(a, R(sign, 3)), 1 + sign*t)
equal(P.subs({a: R(1, 3), b: 0, t: R(1, 4)}), 10 + R(1, 64))
print("2. Cubic quotient, endpoint limits and extremisers checked.")

# 3. For arbitrary rows, telescope from a common middle value.
x, y = symbols("x y", real=True)
row = [*symbols("v1:5"), x, x, *symbols("v7:11")]


def drops(values):
    return [u-v for u, v in zip(values, values[1:])]


d = drops(row)
equal(sum(i*d[i-1] for i in range(1, 5)), sum(row[:5]) - 5*x)
equal(sum((10-i)*d[i-1] for i in range(6, 10)), 5*x - sum(row[5:]))
for sign in (-1, 1):
    # The weighted budget leaves precisely this slack on each side.
    equal(10*R(5, 4) - 5*(2 + sign*(x+y)), 5*(R(1, 2) - sign*(x+y)))


def construct(z):
    return ([z + i*(1-z)/2 for i in range(4, -1, -1)]
            + [z - i*(1+z)/2 for i in range(5)])


for z in (x, y):
    values = construct(z)
    equal(sum(values[:5]), 5)
    equal(sum(values[5:]), -5)
    equal(values[4], z)
    equal(values[5], z)
    for drop, sign in zip(drops(values), [-1]*4 + [0] + [1]*4):
        equal(drop, (1 + sign*z)/2 if sign else 0)
for i, (dv, dw) in enumerate(zip(drops(construct(x)), drops(construct(y)))):
    equal(dv + dw, 1 - (x+y)/2 if i < 4 else 0 if i == 4 else 1 + (x+y)/2)

# Both score gaps are sums of non-negative terms on the stated region.
score = 1 + x*y
equal(score, ((1+x)*(1+y) + (1-x)*(1-y))/2)
equal(R(17, 16) - score, ((R(1, 2)-x-y)*(R(1, 2)+x+y) + (x-y)**2)/4)
equal(score.subs({x: s, y: -s}), 1 - s**2)
equal(score.subs({x: s/4, y: s/4}), 1 + s**2/16)
print("3. Weighted sums, row construction and score interval [0, 17/16] checked.")

# 4. At the critical interior point the b term vanishes. At equality the
# linear term in s must also vanish, forcing b = 1/2.
t0 = -1/sqrt(6)
best = sqrt(6)/3
equal(Q.subs(t, t0), 1 - a/best)
equal(Q.subs({t: t0+s, a: best}), sqrt(6)*(1-2*b)*s + 6*b*s**2)
equal(D.subs({a: best, b: R(1, 2)}), ((1+sqrt(6)*t)**2 + h**2)/2)
print("4. Quartic upper bound, equality constraint and square identity checked.")

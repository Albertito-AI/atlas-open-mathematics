#!/usr/bin/env python3
"""Five Spheres. A pair with matching distances at five redshifts.

Run: python -B distance_pair.py
Dependencies: Python 3.10+, NumPy and SciPy. No files or network are read.

A model has six current energy fractions in isotropic, freely streaming
massive shells, followed by its constant vacuum fraction. The models are flat
and expanding, with the same H0. This is a numerical illustration of the
fixed-point argument, not an optimisation over all pairs or a fit to data.
"""
from decimal import Decimal as D, localcontext
from math import fsum, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.special import roots_legendre

Z = (D("0"), D("0.1"), D("0.3"), D("0.6"), D("1.0"), D("1.5"))
S = D("0.75")
ONE, ZERO = D(1), D(0)


def dot(a, b):
    return sum((x * y for x, y in zip(a, b)), ZERO)


def nodes():
    # Ascending x = s (1 - cos(j pi / 5))/2, where x = (v_today/c)^2.
    r, q = (D(5).sqrt()+1)/4, (D(5).sqrt()-1)/4
    return tuple(S * (1 - u) / 2 for u in (ONE, r, q, -q, -r, -ONE))


def gauss_rule(order):
    """Refine SciPy's Legendre nodes in decimal arithmetic for the small solve."""
    for seed in roots_legendre(order)[0]:
        u = D.from_float(float(seed))
        for _ in range(4):
            prev, val = ONE, u
            for k in range(2, order + 1):
                prev, val = val, ((2*k-1)*u*val - (k-1)*prev)/k
            deriv = order * (prev - u*val) / (1-u*u)
            u -= val/deriv
        yield u, 2/((1-u*u)*deriv*deriv)


def bins(x, order):
    """Precompute h(t) dt and kernels F(t) at the quadrature nodes of each bin."""
    rule = list(gauss_rule(order))
    t_edge = [1-(1+z)**2 for z in Z]
    out = []
    for right, left in zip(t_edge, t_edge[1:]):
        half = (right-left)/2
        rows = []
        for u, weight in rule:
            t = (right+left)/2 + half*u
            a_inv = (1-t).sqrt()
            h_dt = half*weight / (2*(1-t)*a_inv.sqrt())
            kernels = tuple((1-t*xi).sqrt() for xi in x) + (1/a_inv**3,)
            rows.append((h_dt, kernels))
        out.append(rows)
    return out


def solve(aug):
    """Partial pivoting on the augmented 6 by 7 matrix. The last column is vacuum."""
    a = [list(row) for row in aug]
    for j in range(len(a)):
        p = max(range(j, len(a)), key=lambda i: abs(a[i][j]))
        a[j], a[p] = a[p], a[j]
        a[j] = [x/a[j][j] for x in a[j]]
        for i in range(len(a)):
            if i != j:
                a[i] = [x-a[i][j]*y for x, y in zip(a[i], a[j])]
    return tuple(row[-1] for row in a)


def step(pair, data):
    """Reweight distance differences and split the signed representation."""
    high, low = pair
    matrix = [[ONE]*len(high)]  # present-day normalisation
    for interval in data:
        row = [ZERO]*len(high)
        denom = ZERO
        for h_dt, f in interval:
            a, b = dot(high, f).sqrt(), dot(low, f).sqrt()
            w = h_dt / (a*b*(a+b))
            denom += w
            row = [v+w*k for v, k in zip(row, f)]
        matrix.append([v/denom for v in row])
    weights = solve(matrix)
    diff = tuple(-w for w in weights) + (ONE,)
    plus = tuple(max(u, ZERO) for u in diff)
    minus = tuple(max(-u, ZERO) for u in diff)
    norm = sum(plus)
    target = (tuple(u/norm for u in plus), tuple(u/norm for u in minus))
    return target, weights, matrix


def gap(pair, other):
    return max(abs(a-b) for a, b in zip(sum(pair, ()), sum(other, ())))


def fixed_pair(x, order):
    data = bins(x, order)
    k = len(x)
    # Start from two coincident models, both uniform over the gas nodes.
    pair = ((ONE/k,)*k + (ZERO,),)*2
    for it in range(1, 41):
        new, weights, matrix = step(pair, data)
        residual = gap(pair, new)
        if residual < D("1e-29"):
            # Return the input pair whose actual map residual was measured.
            return pair, weights, matrix, it, residual
        pair = new
    raise ArithmeticError("No convergence. Brouwer does not guarantee iteration.")


def H_ratio(z, x, model):
    """Direct redshift Friedmann calculation for a separate SciPy check."""
    u = 1.0+z
    gas = fsum(w*sqrt(1.0+xi*z*(z+2.0)) for w, xi in zip(model[:-1], x))
    return sqrt(model[-1]+u**3*gas)


def chi(z, x, model):
    # Independent variable z and adaptive Gauss-Kronrod integration, not the
    # Gauss-Legendre t-grid or the reweighted fixed-point equations.
    return quad(lambda u: 1.0/H_ratio(u, x, model), 0.0, z,
                epsabs=2e-14, epsrel=2e-14, limit=150)


def main():
    with localcontext() as ctx:
        ctx.prec = 50
        x = nodes()
        pair, w, matrix, it, residual = fixed_pair(x, 48)
        repeat = fixed_pair(x, 72)[0]
        stability = gap(pair, repeat)
        cond = np.linalg.cond(np.asarray(matrix, dtype=float)[:, :-1])
        print("Flat expanding model. x=(present speed/c)^2. s=3/4.")
        print("Targets z=0.1, 0.3, 0.6, 1.0, 1.5. H0 is shared.")
        print("Gauss-Legendre order 48, decimal precision 50.")
        print("Map evaluations:", it)
        print(f"Fixed-point residual (max component): {residual:.3E}")
        print(f"Order 48 versus 72 (max component): {stability:.3E}")
        print(f"Row-normalised gas matrix condition number (2-norm): {cond:.6g}")
        print("\nNode x                 high V fraction          low V fraction          vacuum interpolation weight")
        for xi, hi, lo, wi in zip(x, pair[0], pair[1], w):
            print(f"{xi:.17f}    {hi:.17f}      {lo:.17f}       {wi:+.12f}")
        print(f"Vacuum                 {pair[0][-1]:.17f}      {pair[1][-1]:.17f}")
        print(f"Vacuum gap: {pair[0][-1]-pair[1][-1]:.17f}")
        assert min(sum(pair, ())) >= 0
        assert all(abs(sum(m)-1)<D("1e-40") for m in pair)
        assert stability < D("1e-25")
        assert pair[0][-1] > D("0.0001") and pair[1][-1] == 0
        x64 = tuple(map(float, x))
        high, low = (tuple(map(float, model)) for model in pair)
    print("\nIndependent adaptive redshift integral. chi=H0 D_comoving/c.")
    print(" z      chi high V         chi low V          delta chi     delta D_L H0/c   delta H/H0")
    targets = {float(z) for z in Z[1:]}
    worst, estimate = 0.0, 0.0
    for z in (0.05, 0.1, 0.2, 0.3, 0.45, 0.6, 0.8, 1.0, 1.25, 1.5, 2.0):
        a, ea = chi(z, x64, high)
        b, eb = chi(z, x64, low)
        d = a-b
        dh = H_ratio(z, x64, high)-H_ratio(z, x64, low)
        flag = "*" if z in targets else " "
        print(f"{flag}{z:.2f}   {a:.14f}   {b:.14f}   {d:+.4e}     {(1+z)*d:+.4e}     {dh:+.4e}")
        if z in targets:
            worst, estimate = max(worst, abs(d)), max(estimate, ea+eb)
        if z == 2.0:
            assert abs(d) > 1e-8
    assert worst < 1e-12 and estimate < 1e-12
    print(f"* target. Largest target |delta chi|: {worst:.3e}.")
    print(f"Largest summed quadrature error estimate at targets: {estimate:.3e}.")
    print("Differences are high minus low. Binary64 residuals can vary by platform.")
    print("Quadrature estimates are not rigorous error bounds. This is one example,")
    print("not a uniqueness, optimality, convergence or observational precision claim.")


if __name__ == "__main__":
    main()

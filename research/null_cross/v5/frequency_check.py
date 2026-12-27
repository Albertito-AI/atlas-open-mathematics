"""Exact checks of the dust frequency calculation. Run with Python 3 and SymPy.

Build the affine derivative directly on spatial derivatives of comoving
Lemaitre--Tolman fields. Evaluate in the initial shell gauge only AFTER
differentiating. Nothing here solves the inverse existence problem.
"""

import sympy as sy

R, U, W, e, m, La = sy.symbols("R U W e m Lambda")
Rx, Rxx, Rxxx = sy.symbols("Rx Rxx Rxxx")
Ux, Uxx, Uxxx = sy.symbols("Ux Uxx Uxxx")
mx, mxx, mxxx = sy.symbols("mx mxx mxxx")

# On the shell solution W_t = m_t = 0. Differentiate its first integral
# W**2 = 1 + U**2 - 2*m/R - La*R**2/3 to obtain the shell derivative of W.
W_x = (U * Ux - mx / R + m * Rx / R**2 - La * R * Rx / 3) / W
space = {
    R: Rx, Rx: Rxx, Rxx: Rxxx,
    U: Ux, Ux: Uxx, Uxx: Uxxx,
    m: mx, mx: mxx, mxx: mxxx, W: W_x,
}


def apply(expr, rule):
    """Directional derivative, treating the displayed jet variables as independent."""
    return sum(sy.diff(expr, k) * rate for k, rate in rule.items()
               if k in expr.free_symbols)


def dx(expr):
    # No third spatial jet may be differentiated using this truncated dictionary.
    assert not expr.has(Rxxx, Uxxx, mxxx)
    return apply(expr, space)


acc = -m / R**2 + La * R / 3
time = {R: U, Rx: Ux, Rxx: Uxx, U: acc, Ux: dx(acc), Uxx: dx(dx(acc))}
H = Ux / Rx
C = 2 * m / R + La * R**2 / 3
point = {e: 1, Rx: 1, Rxx: 0, Rxxx: 0}


def ray(expr, s):
    """Affine derivative at arbitrary (t,x), before choosing the shell gauge."""
    return sy.cancel(e * (apply(expr, time) + s * W * dx(expr) / Rx)
                     - e**2 * H * sy.diff(expr, e))


def jets(expr, s, n):
    ans = [expr]
    for _ in range(n):
        ans.append(ray(ans[-1], s))
    return ans


def at(expr):
    return sy.cancel(expr.subs(point))


def check(name, residual):
    reduced = sy.cancel(residual)
    if reduced != 0:
        raise AssertionError((name, reduced))
    print("OK", name)


def mean(data):
    return (data[1] + data[-1]) / 2


def odd(data):
    return (data[1] - data[-1]) / 2


def main():
    # The independent inputs are the metric equations and null geodesic law.
    # Take four derivatives of R, three of e. In particular the focusing
    # formula and derivatives of log Q below are not assumed in this step.
    L1, L2, Q1, nu1, nu2, nu3 = {}, {}, {}, {}, {}, {}
    for s in (1, -1):
        rjet = jets(R, s, 4)
        njet = jets(e, s, 3)
        check(f"affine focusing {s:+d}", rjet[2] + mx * e**2 / (R * Rx))
        q0, q1, q2 = [-at(y) for y in rjet[2:5]]
        Q1[s] = q1
        L1[s], L2[s] = q1 / q0, q2 / q0 - (q1 / q0)**2
        nu1[s], nu2[s], nu3[s] = [at(y) for y in njet[1:4]]

    q, h, eh = mx / R, at(H), at(W * dx(H) / Rx)
    h_data = sy.cancel(-(mean(L1) + U / R) / 3)
    eh_data = sy.cancel(-(odd(L2) + 2 * (h_data - U / R) * W / R
                         + 2 * h_data * odd(L1)) / 4)
    check("longitudinal expansion from radius", h_data - h)
    check("spatial derivative from radius", eh_data - eh)
    check("time derivative of expansion", at(apply(H, time)) + q / R - C / R**2 + h**2)
    for s in (1, -1):
        check(f"first frequency derivative {s:+d}", nu1[s] + h_data)
        check(f"second frequency derivative {s:+d}",
              nu2[s] - (3 * h_data**2 + q / R - C / R**2 - s * eh_data))

    # Impose the first integral to identify the compactness with the two slopes.
    m0 = R * (1 + U**2 - W**2 - La * R**2 / 3) / 2
    c_data = 1 + (U + W) * (U - W)
    check("compactness from slopes", C.subs(m, m0) - c_data)
    odd3 = sy.cancel(odd(nu3).subs(m, m0))
    rhs = (12 * h_data * eh_data + 2 * odd(Q1) / R
           - 6 * q * W / R**2 + 6 * c_data * W / R**3 - 2 * La * W / R)
    check("odd third frequency derivative", (odd3 - rhs).subs(m, m0))
    reconstruction = (3 * c_data / R**2 - 3 * q / R + odd(Q1) / W
                      + R * (12 * h_data * eh_data - odd3) / (2 * W))
    check("cosmological constant reconstruction", reconstruction.subs(m, m0) - La)
    check("sensitivity at fixed radius records", sy.diff(odd3, La) + 2 * W / R)

    # Dimensionless quadratic example. Values follow by inversion from
    # q = 1/4, v = H = E H = Q' = 0, w = 1/2, C = 3/4, r = 1.
    half, quarter = sy.Rational(1, 2), sy.Rational(1, 4)
    c0 = 1 - half**2
    check("quadratic example second derivative", quarter - c0 + half)
    check("quadratic example odd third derivative",
          -6 * quarter * half + 6 * c0 * half - 2 * La * half - (3 * half - La))


if __name__ == "__main__":
    main()

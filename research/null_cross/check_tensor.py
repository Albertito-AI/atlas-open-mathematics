"""Optional symbolic cross-check. Run with Python 3.12 and SymPy 1.14.0.

Compute the four-dimensional Einstein tensor from the metric in each example.
The identities are local, away from r = 0 and the angular coordinate poles.
They check the field equations and signs, not existence or optimality.
"""

from functools import cache

import sympy as sp

D = sp.diff
indices = range(4)


def check_zero(label, expression):
    """Fail even when Python is run with optimisation enabled."""
    remainder = sp.simplify(expression)
    if remainder != 0:
        raise ArithmeticError(f"{label} has residual {remainder}")


def geometry(coords, metric):
    """Return the connection, Einstein tensor and inverse metric for signature -+++."""
    inverse = metric.inv()

    @cache
    def gamma(i, j, k):
        return sp.cancel(sum(
            inverse[i, a] * (D(metric[a, k], coords[j])
                             + D(metric[a, j], coords[k])
                             - D(metric[j, k], coords[a]))
            for a in indices
        ) / 2)

    def ricci(i, j):
        return sp.simplify(sum(
            D(gamma(a, i, j), coords[a]) - D(gamma(a, i, a), coords[j])
            + sum(gamma(a, a, b) * gamma(b, i, j)
                  - gamma(a, j, b) * gamma(b, i, a) for b in indices)
            for a in indices
        ))

    tensor = sp.Matrix(4, 4, ricci)
    scalar = sp.simplify((inverse * tensor).trace())
    return gamma, tensor - metric * scalar / 2, inverse


def check_cross():
    u, v, theta, phi = sp.symbols("u v theta phi", real=True)
    radius = sp.Symbol("R", positive=True)
    q = sp.Function("q", positive=True)(u, v)
    r = sp.Function("r", positive=True)(u, v)
    metric = sp.diag(0, 0, r**2, r**2 * sp.sin(theta)**2)
    metric[0, 1] = metric[1, 0] = -2 * q
    _, einstein, inverse = geometry((u, v, theta, phi), metric)

    # Retain the equation residuals to verify identities before imposing the PDE.
    x, y = r**2, sp.log(q * r / radius) / 2
    ex, ey = D(x, u, v) + 2 * q, D(y, u, v) - q / (2 * x)

    def flux(a):
        return D(x, a, a) / 2 - D(y, a) * D(x, a)

    angular = -(x * ey + ex / 4) / q
    expected = sp.diag(-2 * flux(u) / x, -2 * flux(v) / x,
                       angular, angular * sp.sin(theta)**2)
    expected[0, 1] = expected[1, 0] = ex / x
    for i in indices:
        for j in indices:
            check_zero(f"cross G[{i},{j}]", einstein[i, j] - expected[i, j])

    # With ex = ey = 0, each flux is constant along the opposite direction.
    for a, b in ((u, v), (v, u)):
        check_zero(f"propagation along {b}", D(flux(a), b) - D(ex, a) / 2
                   + D(y, a) * ex + D(x, a) * ey)
        # Along an affine axis q = 1 and its tangential derivative vanishes.
        axis = flux(a).subs({D(q, a): 0, q: 1})
        check_zero(f"axis {a}", axis - r * D(r, a, a))

    grad = sp.Matrix([D(r, u), D(r, v), 0, 0])
    check_zero("radial norm", grad.dot(inverse * grad) + D(r, u) * D(r, v) / q)
    print("Double-null metric: 16 Einstein components, both flux laws, "
          "both affine axes and radial norm verified.")


def check_radiation():
    eta, chi, theta, phi = sp.symbols("eta chi theta phi", positive=True)
    coords = (eta, chi, theta, phi)
    metric = eta**2 * sp.diag(-1, 1, chi**2, chi**2 * sp.sin(theta)**2)
    gamma, einstein, inverse = geometry(coords, metric)
    expected = sp.diag(3, 1, chi**2, chi**2 * sp.sin(theta)**2) / eta**2
    for i in indices:
        for j in indices:
            check_zero(f"FLRW G[{i},{j}]", einstein[i, j] - expected[i, j])

    r = eta * chi
    grad = sp.Matrix([D(r, a) for a in coords])
    mass = r * (1 - grad.dot(inverse * grad)) / 2
    check_zero("crossing mass", mass.subs({eta: 1, chi: sp.Rational(1, 2)})
               - sp.Rational(1, 16))
    for sign in (-1, 1):
        k = sp.Matrix([1, sign, 0, 0]) / eta**2

        def along(expr):
            return sum(k[i] * D(expr, coords[i]) for i in indices)

        check_zero("null tangent", k.dot(metric * k))
        check_zero("affine parameter", along((eta**3 - 1) / 3) - 1)
        for i in indices:
            check_zero(f"geodesic {i}", along(k[i]) + sum(
                gamma(i, j, a) * k[j] * k[a] for j in indices for a in indices
            ))
        check_zero("focusing", along(along(r)) + r * k.dot(einstein * k) / 2)
    print("Radiation FLRW: 16 Einstein components, both affine null geodesics, "
          "focusing and crossing mass 1/16 verified.")


if __name__ == "__main__":
    check_cross()
    check_radiation()

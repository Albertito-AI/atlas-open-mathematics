"""Symbolic checks for the fluid jets in Five Spheres, version 4.

Run python -B check_jets.py with SymPy 1.14.0.  The metric, the Einstein
equations and the Euler flow equations are inputs to the calculation.
The script checks local algebra, not global existence or identifiability.
"""
import sympy as sp


def verify(label, expression):
    if sp.factor(expression) != 0:
        raise AssertionError(f"{label} failed: {sp.factor(expression)}")
    print("OK", label)


def verify_fluid_jets():
    # The frame points to the past and outwards. E = e rho, B = e K, C = e E.
    r, G, w, rho, p = sp.symbols("r Gamma omega rho p", positive=True)
    U, m, K, E, B, C, q, dq = sp.symbols("U m K E B C q dq")
    H = rho + p
    A = -q * E / H
    c = 4 * sp.pi
    F = c * r * H * w**2
    # q and dq stand for dp/d rho and d^2p/d rho^2, respectively.
    n_rho = -H * (K + 2 * U / r)
    n_U = G * A - m / r**2 - c * r * p
    njet = {
        r: U, G: U * A, rho: n_rho, p: q * n_rho, q: dq * n_rho,
        U: n_U, m: -c * r**2 * p * U,
    }
    ejet = {
        r: G, G: K * U + m / r**2 - c * r * rho, rho: E, p: q * E,
        q: dq * E, U: K * G, m: c * r**2 * G * rho, K: B, E: C,
    }

    def deriv(expr, jet):
        # No silently vanishing derivative of an unlisted jet is permitted.
        missing = expr.free_symbols.difference(jet)
        if missing:
            raise ValueError(f"Derivative not available for {missing}")
        return sum(sp.diff(expr, z) * jet[z] for z in expr.free_symbols)

    def n(expr):
        return deriv(expr, njet)

    def e(expr):
        return deriv(expr, ejet)

    # Apply [n,e] = A n - K e to rho and U, using e U = K Gamma.
    njet[E] = e(n_rho) + A * n_rho - K * E
    njet[K] = (e(n_U) + A * n_U - K**2 * G - K * njet[G]) / G
    identity = G**2 - 1 - U**2 + 2 * m / r
    verify("n preserves the mass relation", n(identity))
    verify("e preserves the mass relation", e(identity))
    verify("frame commutator on r", n(G) - e(U) - A * n(r) + K * e(r))
    verify("frame commutator on m", n(e(m)) - e(n(m)) - A * n(m) + K * e(m))

    first, second = {}, {}
    for s in (1, -1):
        def k(expr):
            # Use k omega separately. Do not set omega to 1 before differentiating.
            frame = {z: w * (njet[z] + s * ejet[z]) for z in njet}
            frame[w] = -w**2 * (K + s * A)
            return deriv(expr, frame)

        verify(f"radial affine focusing, sigma={s:+}", k(k(r)) + F)
        F1 = k(F)
        first[s] = sp.factor(F1.subs(w, 1))
        second[s] = k(F1).subs(w, 1)
        expected = c * (H * (-(1+2*q) * U - (3+q) * r * K)
                        + s * (H * G + r * (1+3*q) * E))
        verify(f"first derivative, sigma={s:+}", first[s] - expected)
        verify(f"pure second density coefficient, sigma={s:+}",
               sp.diff(second[s], C) - c * r * (1 + 6*q + q**2))

    delta = sp.factor(second[1] - second[-1])
    verify("e(e rho) disappears from the difference", sp.diff(delta, C))
    verify("e K coefficient", sp.diff(delta, B) + 8*c*r*H*(1+q))

    # At fixed r,m,U use rho,E,K,B as the four inputs. p and q depend on rho.
    def rho_derivative(f):
        return sp.diff(f, rho) + q * sp.diff(f, p) + dq * sp.diff(f, q)

    rows = [F.subs(w, 1), first[1], first[-1], delta]
    J = sp.Matrix([[rho_derivative(f), *[sp.diff(f, z) for z in (E, K, B)]]
                   for f in rows])
    # The lower-left entry also contains a derivative of dq in general.
    # It does not enter the determinant because the first row has one pivot.
    d3q = sp.Symbol("p3")
    J[3, 0] += d3q * sp.diff(delta, dq)
    determinant = sp.factor(J.det(method="berkowitz"))
    target = 16 * c**4 * r**4 * H**2 * (1+q)**2 * (3+q) * (1+3*q)
    verify("determinant of (F,F'+,F'-,F''+ minus F''-)", determinant - target)
    print("det =", determinant)
    kappa = sp.Symbol("kappa", positive=True)
    eos = kappa * rho**sp.Rational(4, 3)
    if determinant.subs({p: eos, q: sp.diff(eos, rho)}).is_positive is not True:
        raise AssertionError("Positive density polytrope determinant")
    print("OK positive determinant for p = kappa rho^(4/3), rho,kappa > 0")


def verify_filters():
    # O = centred first difference; D = negative centred second difference.
    h, b = sp.symbols("h b", positive=True)
    mu, f = sp.symbols("mu F")
    U = 1 / b
    gamma = sp.sqrt(1 + U**2 - (1 + mu*h**2))
    g = sp.series(gamma, h, 0, 6).removeO()
    odd, even, f1, f2 = {}, {}, {}, {}
    for s in (1, -1):
        x0 = U * (1 + s)
        x = U + s * g
        verify(f"mass tilt, sigma={s:+}",
               sp.expand(x-x0).coeff(h, 2) + s * b * mu/2)
        f1[s], f2[s], f3, f4 = sp.symbols(f"J{s} Q{s} R{s} S{s}")

        def cut(t):
            return (1 + x*t - f*t**2/2 - f1[s]*t**3/6
                    - f2[s]*t**4/24 - f3*t**5/120 - f4*t**6/720)

        odd[s] = sp.expand((cut(h) - cut(-h)) / (2*h))
        even[s] = sp.expand((2 - cut(h) - cut(-h)) / h**2)
        verify(f"odd coefficient, sigma={s:+}",
               odd[s].coeff(h, 2) + f1[s]/6 + s*b*mu/2)
        verify(f"rescaled odd limit, sigma={s:+}",
               sp.limit(6*(x0-odd[s])/h**2, h, 0) - f1[s] - 3*s*b*mu)
        verify(f"even coefficient, sigma={s:+}", even[s].coeff(h, 2) - f2[s]/12)

    verify("even mean limit", sp.limit((even[1] + even[-1])/2, h, 0) - f)
    verify("even difference limit",
           sp.limit(12*(even[1] - even[-1])/h**2, h, 0) - f2[1] + f2[-1])
    verify("product of both actual slopes",
           (U+gamma)*(U-gamma) - mu*h**2)


if __name__ == "__main__":
    verify_fluid_jets()
    verify_filters()

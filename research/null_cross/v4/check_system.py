"""Exact local identities for Five Spheres 4.0. Run python -B check_system.py.

Only SymPy is required. All derivatives are formal jets. The checks start
from the stated metric, spherical warped-product identities and evolution
laws. They do not verify estimates, global existence or the inverse theorem.
"""
from sympy import Matrix, Rational, cancel, diag, diff, pi, sqrt, symbols, together


def check(name, residual):
    """Count each named scalar or matrix identity once."""
    values = list(residual) if isinstance(residual, Matrix) else [residual]
    for value in values:
        remainder = cancel(together(value))
        if remainder != 0:
            raise AssertionError(f"{name} failed: {remainder}")
    print("OK", name)


def derivative(expression, rates):
    return sum(rate * diff(expression, var) for var, rate in rates.items())


def check_geometry():
    """Compute the quotient connection and curvature before imposing dynamics."""
    N, S = symbols("N S", positive=True)  # S = Gamma^2
    U = symbols("U")
    Nt, Nr, Ut, Ur, St, Sr = symbols("N_T N_r U_T U_r S_T S_r")
    Ntt, Ntr, Nrr, Utt, Utr, Urr, Stt, Str, Srr = symbols(
        "N_TT N_Tr N_rr U_TT U_Tr U_rr S_TT S_Tr S_rr"
    )
    dt = {N: Nt, U: Ut, S: St, Nt: Ntt, Nr: Ntr, Ut: Utt, Ur: Utr, St: Stt, Sr: Str}
    dr = {N: Nr, U: Ur, S: Sr, Nt: Ntr, Nr: Nrr, Ut: Utr, Ur: Urr, St: Str, Sr: Srr}
    partial = (dt, dr)
    h = Matrix([[-N**2 + N**2*U**2/S, -N*U/S], [-N*U/S, 1/S]])
    inverse = h.inv().applyfunc(cancel)
    n, e = Matrix([1/N, U]), Matrix([0, sqrt(S)])
    frame = Matrix.hstack(n, e)
    check("orthonormal fluid frame", frame.T*h*frame - diag(-1, 1))

    idx = range(2)
    connection = {}
    for a in idx:
        for i in idx:
            for j in idx:
                connection[a, i, j] = cancel(sum(
                    inverse[a, k] * (derivative(h[k, j], partial[i])
                                     + derivative(h[k, i], partial[j])
                                     - derivative(h[i, j], partial[k])) / 2
                    for k in idx
                ))
    # Hessian of the coordinate r, acceleration and radial expansion.
    B = Nr/N
    acc = sqrt(S)*B
    K = Ur + U*B - (St/N + U*Sr)/(2*S)
    hess = Matrix(2, 2, lambda i, j: -connection[1, i, j])
    hnn = Ut/N + U*Ur - S*B
    hne = (St/N + U*Sr)/(2*sqrt(S)) - U*acc
    hee = Sr/2 - K*U
    check("three independent radial Hessian components",
          frame.T*hess*frame - Matrix([[hnn, hne], [hne, hee]]))

    # Evaluate R_0101 directly in (T,r), using R(X,Y) = [nabla_X,nabla_Y]
    # on the commuting coordinate vector fields.
    R0101 = sum(h[0, a]*(
        derivative(connection[a, 1, 1], dt) - derivative(connection[a, 0, 1], dr)
        + sum(connection[a, 0, c]*connection[c, 1, 1]
              - connection[a, 1, c]*connection[c, 0, 1] for c in idx)
    ) for a in idx)
    half_Rh = R0101/h.det()
    nK = derivative(K, dt)/N + U*derivative(K, dr)
    eacc = sqrt(S)*derivative(acc, dr)
    check("quotient scalar curvature from Christoffel symbols",
          half_Rh - (nK - eacc - acc**2 + K**2))

    r, m, rho, p, mr, pr = symbols("r m rho p m_r p_r")
    # n = N^-1 partial_T + U partial_r, [n,partial_r] = B n - (Ur + B U) partial_r.
    nU = S*B - m/r**2 - 4*pi*r*p
    nm = -4*pi*r**2*p*U
    nrho = -(rho+p)*(Ur + 2*U/r)
    nS = 2*U*nU - 2*nm/r + 2*m*U/r**2
    check("n(Gamma) = U times radial acceleration", nS/(2*sqrt(S)) - U*acc)
    check("radial expansion K = U_r", K.subs(St, N*(nS-U*Sr)) - Ur)

    # Differentiate m and U in r before invoking the radial mass constraint.
    jets = {**dr, r: 1, m: mr, p: pr}
    nmr = derivative(nm, jets) + B*nm - (Ur + B*U)*mr
    defect = mr - 4*pi*r**2*rho
    ndefect = nmr - 4*pi*(2*r*U*rho + r**2*nrho)
    check("propagation of the physical mass constraint",
          (ndefect + (Ur+B*U)*defect).subs(pr, -(rho+p)*B))

    nUr = derivative(nU, jets) + B*nU - (Ur+B*U)*Ur
    shell = {pr: -(rho+p)*B, mr: 4*pi*r**2*rho,
             Sr: 2*U*Ur - 8*pi*r*rho + 2*m/r**2}
    check("n(U_r) from the commutator",
          (nUr - (eacc + acc**2 - Ur**2 - 4*pi*(rho+p) + 2*m/r**3)).subs(shell))

    # Warped product with a unit two-sphere. Apply the metric identities
    # above on the entire evolution, hence nK = n(U_r).
    flow = {Ut: N*(nU-U*Ur), St: N*(nS-U*Sr)}
    h00, h01, h11 = (cancel(x.subs(flow).subs(shell)) for x in (hnn, hne, hee))
    laplace = -h00 + h11
    potential = (1 - (S-U**2)).subs(S, 1+U**2-2*m/r)/r**2
    curvature = cancel((nUr - eacc - acc**2 + Ur**2).subs(shell))
    check("Einstein nn", -2*h00/r - 2*laplace/r + potential - 8*pi*rho)
    check("Einstein ne", -2*h01/r)
    check("Einstein ee", -2*h11/r + 2*laplace/r - potential - 8*pi*p)
    check("Einstein angular in a unit frame", laplace/r - curvature - 8*pi*p)


def check_rescaling():
    """Pull the three physical evolution equations into (sigma,z)."""
    b, q, z, W, Y, m = symbols("b q z W Y m")
    Ws, Ys, ms, Wz, Yz, mz = symbols("W_sigma Y_sigma m_sigma W_z Y_z m_z")
    T = symbols("T")
    qT = (1 + T/b)**(-Rational(1, 2))
    check("clock q_T", diff(qT, T) + qT**3/(2*b))
    check("clock sigma_T", diff(2*(1-qT), T) - qT**3/b)
    r = z/q**2
    rho, p = q**6*W**6, b**2*q**8*W**8
    H = 1 + b**2*q**2*W**2
    N = H**(-4)
    U = z/b + q*Y
    G = b**2 + (z+b*q*Y)**2 - 2*b**2*q**2*m/z
    check("rescaled radial norm", G - b**2*(1+U**2-2*m/r))
    A = b*N*Y + (N-1)*z/q
    # Total derivatives at fixed r or T. q = 1 - sigma/2, z = r q^2.
    ds = {q: -Rational(1, 2), W: Ws, Y: Ys, m: ms}
    dz = {z: 1, W: Wz, Y: Yz, m: mz}

    def radial(f):
        return q**2*derivative(f, dz)

    def normal(f):
        t_derivative = q**3/b*derivative(f, ds) - z*q**2/b*derivative(f, dz)
        return t_derivative/N + U*radial(f)

    check("lapse and pressure gradient", (rho+p)*radial(N) + N*radial(p))
    check("transformed fluid transport", b*N*normal(z)/q**3 - A)
    check("transformed radial constraint",
          radial(m) - 4*pi*r**2*rho - q**2*(mz-4*pi*z**2*W**6))

    a = b*N*W*H/6
    c = 8*b*N*G*W/H
    source_W = (1-N*H)*W/(2*q) - b*N*W*H*Y/(3*z)
    source_Y = ((1-N)*(z+b*q*Y)/(b*q**2)
                - N*b*(m/z**2 + 4*pi*b**2*q**2*z*W**8))
    source_m = -4*pi*b**2*q*N*z**2*(z+b*q*Y)*W**8
    eq_W = Ws+A*Wz + a*Yz - source_W
    eq_Y = Ys+A*Yz + c*Wz + Y/(2*q) - source_Y
    eq_m = ms+A*mz - source_m
    # Multiply residuals instead of dividing by W at vacuum.
    check("transformed continuity equation", normal(rho)
          + (rho+p)*(radial(U)+2*U/r) - 6*q**9*W**5*eq_W/(b*N))
    check("transformed radial Euler equation", (rho+p)*(
        normal(U) + m/r**2 + 4*pi*r*p - q**4*eq_Y/(b*N)) + G*radial(p)/b**2)
    check("transformed mass equation",
          normal(m) + 4*pi*r**2*p*U - q**3*eq_m/(b*N))

    # D(m_z) = partial_z(Dm) - A_z m_z.
    Dz_mass = derivative(source_m, dz) - derivative(A, dz)*mz
    Dz_density = 4*pi*(2*z*A*W**6 + 6*z**2*W**5*(source_W-a*Yz))
    check("transport of m_z - 4 pi z^2 W^6",
          Dz_mass - Dz_density + derivative(A, dz)*(mz-4*pi*z**2*W**6))

    principal = Matrix([[A, a, 0], [c, A, 0], [0, 0, A]])
    sym = diag(48*G/H**2, 1, 1)
    check("diagonal symmetriser", sym*principal - principal.T*sym)
    # Check that z²H⁷ clears all non-constant denominators after dividing
    # by b. Here z stays away from zero, and H is at least one.
    def regular(name, expr):
        den = cancel(together(z**2*H**7*expr/b)).as_numer_denom()[1]
        if not den.is_number:
            raise AssertionError(f"{name} has a residual denominator {den}")

    for name, expr in (("A", A), ("W source", source_W), ("Y source", source_Y),
                       ("m source", source_m), ("W coupling", a), ("Y coupling", c)):
        regular(name, expr)
    print("OK z^2 H^7 clears scaled denominators for six regular coefficients")
    ds_sym = derivative(sym[0, 0], ds).subs({
        Ws: source_W - a*Yz - A*Wz,
        Ys: source_Y - Y/(2*q) - c*Wz - A*Yz,
        ms: source_m - A*mz
    })
    regular("time derivative of symmetriser", ds_sym)
    print("OK z^2 H^7 clears scaled denominator for the symmetriser time derivative")


if __name__ == "__main__":
    check_geometry()
    check_rescaling()

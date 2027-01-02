"""Five Spheres v4. Run python -B check_edge.py with SymPy.

X = W**2 on the fluid side and is signed in the auxiliary continuation.
These checks concern formal identities and interface jets only.
"""
from sympy import cancel, diff, expand, pi, symbols, together


def check(label, residual):
    error = cancel(together(residual))
    if error != 0:
        raise AssertionError(f"{label} failed: {error}")
    print("OK", label)


def check_edge():
    b, q, z, X, Y, m, M = symbols("b q z X Y m M")
    Xz, Yz, mz, DX, DY, Dm = symbols("X_z Y_z m_z DX DY Dm")
    r, U = z/q**2, z/b + q*Y
    rho, p = q**6*X**3, b**2*q**8*X**4
    J = 1 + b**2*q**2*X
    N = J**-4
    V = b*N*Y + (N-1)*z/q
    G = b**2 + (z+b*q*Y)**2 - 2*b**2*q**2*m/z

    def dz(f):
        return diff(f, z) + Xz*diff(f, X) + Yz*diff(f, Y) + mz*diff(f, m)

    def normal(f):
        return q**3/(b*N)*(-diff(f, q)/2 + V*diff(f, z)
                           + DX*diff(f, X) + DY*diff(f, Y) + Dm*diff(f, m))

    check("n r = U", normal(r) - U)
    check("G = b^2 Gamma^2", G - b**2*(1+U**2-2*m/r))
    B = -4*b**2*q**4*Xz/J
    check("physical log lapse gradient", q**2*dz(N)/N - B)
    check("pressure gradient", q**2*dz(p) + (rho+p)*B)
    w = 4*b**2*q**2*X/3
    check("sound speed squared", diff(p, X) - w*diff(rho, X))
    check("outward sound speed derivative divided by Gamma", q**2*dz(w) - 4*b**2*q**4*Xz/3)

    rate = (1-N*J)/q - b*N*J*(Yz + 2*Y/z)/3
    S = -4*pi*b**2*q*N*z**2*(z+b*q*Y)*X**4
    check("signed continuity residual", normal(rho) + (rho+p)*(q**2*dz(U)+2*U/r)
          - 3*q**9*X**2*(DX-X*rate)/(b*N))
    check("signed mass evolution", normal(m)+4*pi*r**2*p*U - q**3*(Dm-S)/(b*N))
    check("radial mass constraint", q**2*mz - 4*pi*r**2*rho - q**2*(mz-4*pi*z**2*X**3))
    # D(m_z) = (Dm)_z - V_z m_z. The defect satisfies DZ + V_z Z = 0.
    check("mass defect transport", dz(S) - dz(V)*mz
          - 4*pi*(2*z*V*X**3 + 3*z**2*X**3*rate) + dz(V)*(mz-4*pi*z**2*X**3))
    DXz = dz(X*rate) + symbols("Y_zz")*diff(X*rate, Yz) - dz(V)*Xz
    check("edge slope transport", (DXz - (rate-dz(V))*Xz).subs(X, 0))

    # Treat the vacuum lapse and its logarithmic z derivative as prescribed data.
    L, ell = symbols("L ell")
    Vv = b*L*Y + (L-1)*z/q
    Gv = G.subs(m, M)
    Sv = -Y/(2*q) + (1-L)*(z+b*q*Y)/(b*q**2) - b*L*M/z**2 + L*Gv*ell/(b*q**2)
    nvU = q**3/(b*L)*(Vv/b - Y/2 + q*DY)
    check("vacuum with prescribed lapse", nvU - Gv*q**2*ell/b**2 + M/r**2
          - q**4*(DY-Sv)/(b*L))
    F = (-Y/(2*q) + (1-N)*(z+b*q*Y)/(b*q**2)
         - b*N*(m/z**2 + 4*pi*b**2*q**2*z*X**4) - 4*b*N*G*Xz/J)
    check("signed radial velocity", normal(U)-G*B/b**2+m/r**2+4*pi*r*p
          - q**4*(DY-F)/(b*N))

    # Same prescribed lapse in the collar. Hold the trial velocity Y fixed.
    vacuum = {L: N, ell: dz(N)/N}
    check("matching transport coefficient", V - Vv.subs(vacuum))
    gap = -b*N*(1/z**2 + 2*dz(N)/(N*z))*(m-M) - 4*pi*b**3*N*q**2*z*X**4
    check("scalar velocity source difference", F - Sv.subs(vacuum) - gap)
    u = symbols("u")  # u = Y_v - Y_a, Y = Y_a
    delta = Sv.subs(vacuum).subs(Y, Y+u) - F - (V.subs(Y, Y+u)-V)*Yz
    factor = ((1-2*N)/(2*q) + (2*z+b*q*(2*Y+u))*dz(N)/q - b*N*Yz)
    check("vacuum transport of velocity difference", delta - u*factor + gap)
    for term in (V, rate, S, F+Y/(2*q), Sv.subs(vacuum)+Y/(2*q)):
        if not cancel(z**2*J**5*term/b).is_polynomial(b, q, z, X, Y, m, M, Xz, Yz):
            raise AssertionError(f"Uncleared denominator in {term}")
    print("OK regular coefficients after removing the damping term and dividing by b")

    d, R, a, c, e = symbols("d R a c e")
    profile = a*d + c*d**2 + e*d**3
    jets = {z: R+d, X: profile, Xz: diff(profile, d)}
    dm = (4*pi*z**2*X**3).subs(jets).integrate(d)
    check("mass difference through order four",
          dm.series(d, 0, 5).removeO() - pi*R**2*a**3*d**4)
    # Clear only denominators nonzero at d = 0 before truncating.
    poly = cancel(gap*z**2*J**5).subs(m, M+dm).subs(jets)
    lead = pi*b*a**3*(4*b**2*q**2*R*a-1)
    check("velocity sources agree through order three",
          poly.series(d, 0, 5).removeO() - R**2*lead*d**4)


def check_observables():
    r, m, U, N, rho, p = symbols("r m U N rho p")
    H = rho+p
    C = 2*m/r
    nC = U*diff(C, r) - 4*pi*r**2*p*U*diff(C, m)
    Cr = diff(C, r) + 4*pi*r**2*rho*diff(C, m)
    check("compactness derivative at fixed r", N*(nC-U*Cr) + 8*pi*N*r*U*H)

    h, w, E, K, Gamma = symbols("h w E K Gamma")

    def slope(s):
        # Radius one. Differentiate F = 4 pi r H omega^2 at unit frequency.
        H1 = (1+w)*(-H*(K+2*U) + s*E)
        omega1 = -K + s*w*E/H
        F1 = 4*pi*((U+s*Gamma)*H + H1 + 2*H*omega1)
        return U+s*Gamma - h**2*F1/6

    P = (slope(1)-slope(-1))/2
    corrected = P + 2*pi*h**2*(H*P + (1+3*w)*E)/3
    check("Gamma correction through cubic order",
          expand(corrected-Gamma).series(h, 0, 4).removeO())


if __name__ == "__main__":
    check_edge()
    check_observables()

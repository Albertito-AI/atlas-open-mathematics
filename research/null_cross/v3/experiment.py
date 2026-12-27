#!/usr/bin/env python3
"""Consistency check for the mixed spacelike rectangle in Five Spheres 3.0.

Run python experiment.py from this directory. Requires NumPy and SciPy.
The output is a convergence diagnostic, not an enclosure or a proof.
Scalar convention Phi = sqrt(4*pi) * phi. Natural logarithms are used.
"""
import numpy as np
from numpy.polynomial.legendre import Legendre, legvander
from scipy.integrate import quad
from scipy.special import expit

R, Z = 10.0, 1.05
ORDER = 8


def chi(x):
    """Smooth rise on (1,2) using b(y) = exp(-1/y) for y > 0."""
    x = np.asarray(x)
    inside = (x > 1) & (x < 2)
    y = np.where(inside, x - 1, 0.5)
    return np.where(inside, expit(1 / (1 - y) - 1 / y), (x >= 2).astype(float))


def lobatto_rule(n):
    """P[i,j] integrates the j-th nodal polynomial from -1 to node i."""
    x = np.r_[-1.0, Legendre.basis(n - 1).deriv().roots(), 1.0]
    columns = [Legendre.basis(k).integ(lbnd=-1)(x) for k in range(n)]
    p = np.column_stack(columns) @ np.linalg.inv(legvander(x, n - 1))
    p[0] = 0
    return x, p


NODES, P = lobatto_rule(ORDER)


class Grid:
    """Composite Lobatto collocation in log(1+s/scale), with pulse joins."""
    def __init__(self, scale, refinement):
        joins = np.array([0, scale, 2 * scale, 0.25, 0.5, 1, Z])
        counts = np.array([1, 4, 24, 4, 1, 1]) * refinement
        u = np.log1p(joins / scale)
        edges = np.concatenate([np.linspace(a, b, n, endpoint=False)
                                for a, b, n in zip(u[:-1], u[1:], counts)] + [u[-1:]])
        half = np.diff(edges)[:, None] / 2
        nodes = edges[:-1, None] + half * (1 + NODES)
        self.s = (scale * np.expm1(nodes)).ravel()
        self.s[-1] = Z
        self.jac = half * (self.s.reshape(-1, ORDER) + scale)

    def integrate(self, values, reverse=False):
        """Integrate along the last index to each node, or from it to Z."""
        blocks = values.reshape(*values.shape[:-1], -1, ORDER) * self.jac
        if reverse:  # The reference Lobatto rule is reflection symmetric.
            blocks = blocks[..., ::-1, ::-1]
        partial = blocks @ P.T
        sums = np.cumsum(partial[..., :-1, -1], axis=-1)
        partial[..., 1:, :] += sums[..., None]
        if reverse:
            partial = partial[..., ::-1, ::-1]
        return partial.reshape(values.shape)


def axis(d, sign, eps, refinement):
    """Return perturbations of X, X', log(qr/R), plus H and H'."""
    scale = eps / (1 + d)
    grid = Grid(scale, refinement)
    s, integ = grid.s, grid.integrate
    h = chi(s / scale) * (1 - chi(4 * s)) / np.where(s > 0, s, 1)
    tail = integ(h**2, reverse=True)
    moment = integ(s * h**2)
    norm = tail[0] - moment[-1]
    coeff = (1 + d) / norm
    # a = A - (R-s). Direct tail integration avoids loss in a' at s >> eps.
    ap = coeff * (tail - moment[-1])
    a = s * ap + coeff * moment
    rad = R - s + a
    assert abs(ap[0] - 1 - d) < 1e-11 and norm > 0
    assert np.max(np.abs(a[np.isclose(s, 1, atol=1e-13, rtol=0)])) < 1e-12
    phip = sign * np.sqrt(coeff / rad) * h
    phi = integ(phip)
    return (grid, a * (2 * (R - s) + a), 2 * (rad * ap - a),
            np.log1p(a / (R - s)), rad * phi, (ap - 1) * phi + rad * phip)


def solve(d, e, length, refinement, scalar=True):
    """Volterra iteration in s,t >= 0. Both axes have q=1."""
    eps = np.exp(-float(length))
    scale = eps * length**2
    gs, dx, dxs, dz, hs, hss = axis(d, 1, eps, refinement)
    gt, dy, dyt, dw, ht, htt = axis(e, -1, eps, refinement)
    r0 = R - gs.s[:, None] - gt.s
    x0 = r0**2

    def int_s(f):
        return gs.integrate(f.T).T

    int_t = gt.integrate
    # D = r^2 - r0^2. E = log(q*r/r0). H = r*Phi.
    # D_st = 2(q-1), E_st = 1/r0^2 - q/r^2 - 2 Phi_s Phi_t.
    # H_st = (q-r_s r_t) H/r^2. Integrate first derivatives as well.
    qm = np.zeros_like(r0)
    hst = np.zeros_like(r0)
    previous = None
    for iteration in range(1, 17):
        ds = 2 * int_t(qm)
        dt = 2 * int_s(qm)
        diff = dx[:, None] + dy + int_s(ds)
        x = x0 + diff
        r = np.sqrt(x)
        dr = diff / (r + r0)
        # us, ut store r_s+1 and r_t+1 without subtraction from unity.
        us = (dr + (dxs[:, None] + ds) / 2) / r
        ut = (dr + (dyt + dt) / 2) / r
        est = (diff / x0 - qm) / x
        if scalar:
            ps = int_t(hst)
            h = hs[:, None] + ht + int_s(ps)
            phi = h / r
            phi_s = (hss[:, None] + ps + (1 - us) * phi) / r
            phi_t = (htt + int_s(hst) + (1 - ut) * phi) / r
            est -= 2 * phi_s * phi_t
        ediff = dz[:, None] + dw + int_s(int_t(est))
        qm = np.expm1(ediff - 0.5 * np.log1p(diff / x0))
        w = qm + us + ut - us * ut  # q - r_s r_t
        if scalar:
            hst = w * h / x
        mass = r[-1, -1] * w[-1, -1] / (2 * (1 + qm[-1, -1]))
        value = mass / scale
        if iteration >= 6 and abs(value - previous) < 1e-11:
            assert r.min() > 7 and r.max() < 11 and np.max(abs(qm)) < 0.5
            return value
        previous = value
    raise RuntimeError("Endpoint did not settle within the Picard iteration cap")


def main():
    constant = 0.5 + quad(lambda x: (chi(x) / x)**2, 1, 2, epsabs=1e-14,
                          epsrel=1e-13)[0]
    target = (R - Z) / (R * constant)
    print("Command: python experiment.py")
    print(f"R={R:g}, z={Z:g}, C={constant:.10f}, predicted scalar limit={target:.8f}")
    print("L = log(1/eps). Entries measure m(z,z)/(eps L^2).")
    print("Flat and trapped label the crossing. (d,e)=(x,-y) on the outer side.")
    print("Coarse/fine: 35/70 panels per axis, 8 Lobatto nodes per panel.")
    print("Delta = absolute scalar change on doubling. Dust uses the fine grid.")
    print("crossing       (d,e)    L      scalar coarse   scalar fine      delta       dust")
    for name, d, e in [("flat", 1.0, 1.0), ("trapped", -0.5, 0.5)]:
        for length in [8, 16, 32, 64, 128]:
            coarse = solve(d, e, length, 1)
            fine = solve(d, e, length, 2)
            dust = solve(d, e, length, 2, scalar=False)
            print(f"{name:8} ({d:+.1f},{e:+.1f}) {length:4}"
                  f"  {coarse:16.8f} {fine:13.8f} {abs(fine-coarse):10.2e} {dust:10.6f}")
    print("Float64 consistency check only. Delta is not a bound on the discretisation")
    print("error or the finite-L correction. No global continuation is simulated.")


if __name__ == "__main__":
    main()

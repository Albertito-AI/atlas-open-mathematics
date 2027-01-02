"""Five Spheres VI. A conditional transverse-distance test using DESI DR2.

This script needs Python 3.10+ and the standard library only. No network traffic
unless --verify-source is explicitly specified. Decimal displays are rounded.
The comparison certificates use exact rational endpoint arithmetic.

Source: DESI Collaboration, arXiv:2503.14738v3, Table 4 and sections III, X,
Appendix B. Numerical inputs below are the Cobaya Gaussian likelihood files
linked by section X, not the paper's rounded marginal posterior summaries.
The six-dimensional experiment here is a marginal subvector (not conditioned
on the omitted radial and volume measurements), not the DESI cosmology fit.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt
from itertools import accumulate
import sys

REV = "bb0c1c9009dc76d1391300e169e8df38fd1096db"
ROOT = "https://raw.githubusercontent.com/CobayaSampler/bao_data/" + REV + "/desi_bao_dr2/"
BASE = "desi_gaussian_bao_ALL_GCcomb_"
BLOBS = {"mean": "8aff444fdb42c0946342aa0011ab287eda097c4c",
         "cov": "fd8e5697ab61379b07b52efb781ea6713417a4d9"}
# One-based numeric rows 2,4,6,8,10,13. The last tracer reverses DH,DM.
Z, M, V = [tuple(map(F, xs.split())) for xs in (
    "0.510 0.706 0.934 1.321 1.484 2.330",
    "13.58758434 17.35069094 21.57563956 27.60085612 30.51190063 38.988973961958784",
    ".0283473742 .0323752442 .0261732816 .105336516 .583020277 .282685779")]
IDX = tuple(range(len(Z)))
CUT_LO, CUT_HI = F("12.59158724374"), F("12.59158724375")


def verify_source():
    """Optional comparison with the two pinned upstream files."""
    from urllib.request import urlopen
    from hashlib import sha1
    files = {}
    for name in BLOBS:
        with urlopen(ROOT + BASE + name + ".txt", timeout=25) as response:
            raw = response.read()
        digest = sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
        assert digest == BLOBS[name], (name, digest)
        files[name] = [r.split() for r in raw.decode().splitlines() if r and r[0] != "#"]
    I = [k for k, row in enumerate(files["mean"]) if row[2] == "DM_over_rs"]
    assert I == [1, 3, 5, 7, 9, 12]
    for k, i in enumerate(I):
        assert list(map(F, files["mean"][i][:2])) == [Z[k], M[k]]
        for j in I:
            assert F(files["cov"][i][j]) == (V[k] if j == i else 0)
    print("Pinned Gaussian likelihood files and marginal submatrix verified.")


class Box:
    """Closed rational interval. All displayed roots and divisions are positive."""
    def __init__(self, a, b=None):
        self.lo, self.hi = F(a), F(b if b is not None else a)
        assert self.lo <= self.hi

    def __add__(self, other):
        o = box(other)
        return Box(self.lo + o.lo, self.hi + o.hi)

    __radd__ = __add__

    def __neg__(self):
        return Box(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return (-self) + other

    def __mul__(self, other):
        o = box(other)
        ab = [x * y for x in (self.lo, self.hi) for y in (o.lo, o.hi)]
        return Box(min(ab), max(ab))

    __rmul__ = __mul__

    def __truediv__(self, other):
        o = box(other)
        assert o.lo > 0
        return self * Box(1 / o.hi, 1 / o.lo)

    def __rtruediv__(self, other):
        return box(other) / self

    def __float__(self):
        return float((self.lo + self.hi) / 2)


def box(a):
    return a if isinstance(a, Box) else Box(a)


def root(a):
    a = box(a)
    T = 10**22
    return Box(F(isqrt(int(a.lo*T*T)), T), F(isqrt(int(a.hi*T*T))+1, T))


def verify_cut():
    # Exact chi-square_6 upper tail = exp(-t)(1+t+t^2/2), t=cut/2.
    for c, direction in [(CUT_LO, 1), (CUT_HI, -1)]:
        t = c / 2
        term = acc = F(1)
        for j in range(1, 81):
            term = term * t / j
            acc += term
        exponential = Box(acc, acc + term * (t/81)/(1-t/82))
        diff = 20*(1+t+t*t/2) - exponential
        assert (direction * diff).lo > 0


@lru_cache(maxsize=None)
def integral(z, a, s=F(0), N=32768):
    """Rigorous composite Simpson enclosure for d(z,a).

    Write B=1+b((1+u)^3-1), b=2(1+a)/3 in [0,1]. B>=1 and
    B'/B <= 3, B''/B <= 6, B'''/B <= 6. The fourth derivative
    of B^(-1/2) is bounded in magnitude by
    (105/16)*3^4 + (15/8)*6*3^2*6 + (3/4)*(3*6^2+4*3*6) < 1300.
    For a shell with speed fraction squared s, put t=1+u, S=sqrt(1-s+s*t^2)
    and replace t^3 by t^3*S, b by 2(1+a)/(3+s). The k=1..4 derivatives
    of S divided by S are bounded in magnitude by 1,1/4,3/4,3 since
    S''=s(1-s)/S^3 and 0<=s*t^2/S^2<=1. Thus product differentiation
    bounds |B^(k)|/B by 4,13,27,45 respectively. Consequently
    (105/16)*4^4 + (15/8)*6*4^2*13 + (3/4)*(3*13^2+4*4*27)+45/2 < 5000.
    Integer square roots enclose each evaluation, including the nested root.
    """
    b = 2*(1+F(a))/(3+s)
    assert 0 <= s <= 1
    assert 0 <= b <= 1 and N % 2 == 0 and z > 0
    h = z/N
    den, step = h.denominator, h.numerator
    p, q = b.numerator, b.denominator
    const = (q-p)*den**3
    T = 10**22
    num = T*T*q*den**3
    acc = upper = 0
    r, t = s.numerator, s.denominator
    for i in range(N+1):
        weight = 1 if i == 0 or i == N else 4 if i%2 else 2
        x = den + step*i
        if not s:
            acc += weight * isqrt(num//(const + p*x**3))
        else:
            k = isqrt(T*T*((t-r)*den**2 + r*x*x)//(t*den**2))
            # k/T <= S <= (k+1)/T. Larger S lowers the integrand.
            acc += weight * isqrt(num*T//(const*T + p*x**3*(k+1)))
            upper += weight * isqrt(num*T//(const*T + p*x**3*k))
    lower = h*acc/(3*T)
    if not s:
        upper = acc
    err = (5000 if s else 1300)*z*h**4/180
    return Box(lower-err, h*upper/(3*T)+z/T+err)


def dust_distances(a):
    return tuple(integral(z, F(a)) for z in Z)


def witness(a, subset=IDX, bias=F(0), require_cone=True, show=True, shell=None):
    """Project on a constant scale. Verify it minimises over the larger cone.

    Nonzero bias allows |shift_i| <= bias*M_i. Fix a trial active set
    with residual signs (-,-,0,0,+,+) at the limiting bias. Verify all
    its inequalities independently before accepting the result.
    """
    # shell=None means the upper q test. shell supplied means lower q test.
    d = (dust_distances(a) if shell is None else tuple(integral(z, F(a), F(shell)) for z in Z))
    active = subset if bias == 0 else (0, 1, 4, 5)
    assert bias == 0 or subset == IDX
    m = list(M)
    if bias:
        for i in active:
            m[i] *= 1+bias if i < 2 else 1-bias
    K = sum(m[i]*d[i]/V[i] for i in active)/sum(d[i]*d[i]/V[i] for i in active)
    assert K.lo > 0
    r = []
    for i in subset:
        diff = m[i]-K*d[i]
        if bias:
            if i not in active:
                assert -bias*m[i] < diff.lo and diff.hi < bias*m[i]
                diff = Box(0)
            elif i < 2:
                assert diff.hi < 0
            else:
                assert diff.lo > 0
        r.append(diff)
    score = sum(e*e/V[i] for i,e in zip(subset,r))
    p = list(accumulate(e*d[i]/V[i] for i,e in zip(subset,r)))
    assert p[-1].lo <= 0 <= p[-1].hi
    sign = "negative" if shell is None else "positive"
    if require_cone:
        if shell is None:
            assert all(x.hi < 0 for x in p[:-1])
        else:
            assert all(x.lo > 0 for x in p[:-1])
    if show:
        print(f"a={a}  bias={float(bias):.12f}  K={float(K):.11f}  score={float(score):.11f}")
        if require_cone:
            print("   certified", sign, "proper prefixes", *(f"{float(x):.8f}" for x in p[:-1]))
        else:
            print("   feasible example only")
    return score


def main():
    if not __debug__:
        raise RuntimeError("Run without -O, so the certificates are checked.")
    if "--verify-source" in sys.argv:
        verify_source()
    verify_cut()
    print("DESI DR2 transverse Gaussian subvector / six-mean ellipsoid")
    print("0.95 cut strictly between 12.59158724374 and 12.59158724375")
    d = dust_distances(0)
    print("   z       measured      variance      d_i(0)          measured/d_i(0)")
    for z, y, v, x in zip(Z, M, V, d):
        print(f"{float(z):.3f}   {float(y):.8f}    {float(v):.9f}   {float(x):.11f}    {float(y/x):.9f}")
    val = witness("0")
    assert F("56.04462256") < val.lo and val.hi < F("56.04462257")
    assert witness("-.52", require_cone=False).hi < CUT_LO
    assert witness("-.36775291340").hi < CUT_LO
    assert witness("-.36775291339").lo > CUT_HI
    print("Certified maximum q bracket [-0.36775291340, -0.36775291339)")
    # The upper endpoint excludes its entire upper tail via monotonicity.
    # Test a lower limit in the reverse cone. Lower endpoint excluded,
    # upper endpoint feasible via a shell at the speed cap.
    for cap, left, right in [("0", "-.63699505752", "-.63699505751"),
                              ("1e-6", "-.63699593788", "-.63699593787")]:
        print(f"Lower test at squared speed cap {cap}")
        assert witness(left, shell=cap).lo > CUT_HI
        assert witness(right, shell=cap).hi < CUT_LO
        print(f"Certified minimum q bracket ({left}, {right}]")
    # For the speed-one closure the constant projection over all six fails.
    # The first four already exclude the lower tail at the full cut.
    # An actual shell x=.6 is feasible, leaving a gap between the bounds.
    print("Speed-one closure, outside the cold regime. Conservative lower test.")
    assert witness("-.79322916734", subset=(0, 1, 2, 3), shell="1").lo > CUT_HI
    assert witness("-.75974", shell=".6", require_cone=False).hi < CUT_LO
    print("Certified minimum q bracket (-.79322916734, -.75974] for s=1")
    f = val / Box(CUT_LO, CUT_HI)
    print(f"Critical covariance and standard-error factors {float(f):.10f} and {float(root(f)):.10f}")
    assert witness("0", bias=F(".02652705550")).lo > CUT_HI
    assert witness("0", bias=F(".02652705551")).hi < CUT_LO
    print("Certified relative box-bias boundary between 0.02652705550 and 0.02652705551")
    R = d[-1]/d[0]
    contrast = M[-1] - R*M[0]
    sig = root(V[-1] + R*R*V[0])
    worst = root(V[-1]) + R*root(V[0])
    print(f"Endpoint bound {float(R):.10f}  observed {float(M[-1]/M[0]):.10f}")
    print(f"Linear contrast {float(contrast):.10f}  diagonal SE {float(sig):.10f}  worst SE {float(worst):.10f}")
    print(f"Standardised contrast {float(contrast/sig):.9f}  worst {float(contrast/worst):.9f}")
    assert (contrast/worst).lo > root(CUT_HI).hi
    print("Dropping a tracer, kept five means, a=0. Compare with original six-mean cut.")
    for i in IDX:
        val_i = witness("0", tuple(k for k in IDX if i != k), show=False)
        assert val_i.lo > CUT_HI
        print(f"   omitted z={float(Z[i]):.3f}    score={float(val_i):.9f}")
    print("PASS. Conditional consistency checks, not an official survey fit.")


if __name__ == "__main__":
    main()

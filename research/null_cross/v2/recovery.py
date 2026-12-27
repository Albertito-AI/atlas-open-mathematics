"""Exact finite checks for the revised Five Spheres minimax problem.

Python 3.10+. All quantities except p=math.inf are small integers or Fractions.
An irrational intermediate raises ValueError. The code is a reference for
rational test examples, not a general real-arithmetic numerical solver.
All risks and estimates are in compactness units. To convert to joules,
multiply by c**4 * R / (2*G). R is exact and both axes are calibrated.
"""

from dataclasses import dataclass
from fractions import Fraction as Q
from math import inf


def _q(x):
    if isinstance(x, bool) or not isinstance(x, (int, Q)):
        raise TypeError("use int or Fraction")
    return Q(x)


def _radius(x):
    x = _q(x)
    if x <= 0:
        raise ValueError("positive radius required")
    return x


def _root(n, k):
    """Exact integer kth root of a non-negative integer, or reject."""
    if k == 1 or n < 2:
        return n
    lo, hi = 0, 1 << ((n.bit_length() + k - 1) // k)
    while hi - lo > 1:
        m = (lo + hi) // 2
        if m**k <= n:
            lo = m
        else:
            hi = m
    if lo**k != n:
        raise ValueError("irrational root in rational reference implementation")
    return lo


def _power(base, exponent):
    q = exponent.denominator
    return Q(_root(base.numerator, q), _root(base.denominator, q)) ** exponent.numerator


@dataclass(frozen=True)
class Profile:
    """On [-H,H], the full L^p budget for -r'' is M. Error is pointwise."""

    H: Q
    M: Q
    epsilon: Q
    p: Q | float = inf

    def __post_init__(self):
        for name in ("H", "M", "epsilon"):
            object.__setattr__(self, name, _q(getattr(self, name)))
        if self.p != inf:
            object.__setattr__(self, "p", _q(self.p))
        if self.H <= 0 or self.M < 0 or self.epsilon < 0 or self.p < 1:
            raise ValueError("require H>0, non-negative budget and error, p>=1")

    @property
    def beta(self):
        return Q(1) if self.p == inf else 1 - 1 / self.p

    def loss(self, t):
        """Supremum of the radius deficit relative to its central tangent."""
        t = _q(t)
        if not 0 < t <= self.H:
            raise ValueError("distance must lie in (0,H]")
        b = self.beta
        if not b or not self.M:
            return self.M * t
        return self.M * t * _power(t * b / (1 + b), b)

    def spacing(self):
        """A minimiser for one reading. None means a limit as t tends to 0."""
        b = self.beta
        if not b or not self.M:
            return self.H
        if not self.epsilon:
            return None
        # Interior stationarity gives b*loss(t) = 2*epsilon.
        m, n = b.numerator, b.denominator
        target = (2 * self.epsilon / (b * self.M))**n * ((1 + b) / b)**m
        if target >= self.H ** (m + n):
            return self.H
        return _power(target, Q(1, m + n))

    def diameter(self, R, mode="full"):
        """Slope diameter for full profiles, optimal finite designs, or ends.

        With zero noise and p>1 the optimal finite value can be an infimum.
        For p=1, zero noise and M>0 the exact continuous profile determines
        the slope, whereas uniformly bounded finite point queries do not.
        """
        B = _radius(R) / self.H
        if mode not in ("full", "finite", "ends"):
            raise ValueError("unknown observation mode")
        if mode == "full" and not self.epsilon:
            return Q(0)
        t = self.H if mode == "ends" else self.spacing()
        if t is None:
            return Q(0)
        return min(2 * B, (2 * self.epsilon + self.loss(t)) / t)

    def interval(self, R, s, z):
        """Outer slope interval from one signed offset and noisy reported radius.

        The clipped interval is an error certificate, not a feasibility test.
        """
        R, s, z = _radius(R), _q(s), _q(z)
        B = R / self.H
        L = self.loss(abs(s))
        a, b = sorted(((z - R - self.epsilon) / s,
                       (z - R + self.epsilon + L) / s))
        lo, hi = max(a, -B), min(b, B)
        if lo > hi:
            raise ValueError("inconsistent reading")
        return lo, hi


def estimate(u_interval, v_interval):
    """Midpoint of the compactness enclosure from two slope intervals."""
    a, b = map(_q, u_interval)
    c, d = map(_q, v_interval)
    if a > b or c > d:
        raise ValueError("reversed interval")
    corners = a * c, a * d, b * c, b * d
    return 1 + (max(corners) + min(corners)) / 2


def risk(R, u, v, mode="full"):
    """Worst absolute compactness error. See Profile.diameter for the modes."""
    R = _radius(R)
    bu, bv = R / u.H, R / v.H
    du, dv = u.diameter(R, mode), v.diameter(R, mode)
    return max(bv * du, bu * dv, bv * du + bu * dv - du * dv) / 2

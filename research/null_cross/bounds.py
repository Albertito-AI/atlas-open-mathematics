"""Exact arithmetic for Five Spheres and the Weight of Light (Python 3.10+).

All inputs are integers or fractions.Fraction, with affine lengths normalised
by g(k_u, k_v) = -2. Compactness is dimensionless. Multiply it or its error
by R/2 to obtain G E_MS / c**4 or its error in the chosen length unit.

Only an interior optimal spacing or its unsaturated error may need an
irrational square root. Those requests raise ValueError instead of rounding.
"""

from dataclasses import dataclass
from fractions import Fraction
from math import isqrt

Number = int | Fraction
Interval = tuple[Fraction, Fraction]


def _rational(value: Number) -> Fraction:
    if isinstance(value, bool) or not isinstance(value, (int, Fraction)):
        raise TypeError("use int or Fraction for exact input")
    return Fraction(value)


def _positive(value: Number) -> Fraction:
    result = _rational(value)
    if result <= 0:
        raise ValueError("radii and affine lengths must be positive")
    return result


def _sqrt(value: Fraction) -> Fraction:
    root = Fraction(isqrt(value.numerator), isqrt(value.denominator))
    if root * root != value:
        raise ValueError(f"sqrt({value}) is irrational in this rational implementation")
    return root


def secants(past: Number, radius: Number, future: Number,
            before: Number, after: Number) -> Interval:
    """Admissible central slopes from exact radii at -before, 0 and after."""
    p, r, f, a, b = map(_positive, (past, radius, future, before, after))
    low, high = (f - r) / b, (r - p) / a
    if low > high:
        raise ValueError("the three readings violate radial concavity")
    return low, high


def product_interval(u: tuple[Number, Number], v: tuple[Number, Number]) -> Interval:
    """Range of x*y for independent x in u and y in v, including the ends."""
    a, b = map(_rational, u)
    c, d = map(_rational, v)
    if a > b or c > d:
        raise ValueError("reversed slope interval")
    corners = a * c, a * d, b * c, b * d
    return min(corners), max(corners)


def compactness_interval(u: tuple[Number, Number], v: tuple[Number, Number]) -> Interval:
    """Range of 2 G E_MS / (c**4 R) from the two slope intervals."""
    low, high = product_interval(u, v)
    return 1 + low, 1 + high


@dataclass(frozen=True)
class Axis:
    """An observation interval [-H,H], focusing cap K and absolute error epsilon."""

    H: Fraction
    K: Fraction
    epsilon: Fraction

    def __init__(self, H: Number, K: Number, epsilon: Number) -> None:
        object.__setattr__(self, "H", _positive(H))
        object.__setattr__(self, "K", _rational(K))
        object.__setattr__(self, "epsilon", _rational(epsilon))
        if self.K < 0 or self.epsilon < 0:
            raise ValueError("focusing cap and error must be non-negative")

    def spacing(self) -> Fraction | None:
        """Optimise the centred difference. None denotes the limit t -> 0."""
        if self.K == 0 or 4 * self.epsilon >= self.K * self.H**2:
            return self.H
        if self.epsilon == 0:
            return None
        return 2 * _sqrt(self.epsilon / self.K)

    def diameter(self, radius: Number, *, endpoints: bool = False) -> Fraction:
        """Sharp supremum of indistinguishable slope differences on this axis."""
        bound = _positive(radius) / self.H
        if endpoints or 4 * self.epsilon >= self.K * self.H**2:
            return 2 * min(bound, self.epsilon / self.H + self.K * self.H / 4)
        # Compare squared errors first so saturation needs no irrational root.
        return 2 * _sqrt(min(bound**2, self.epsilon * self.K))


def minimax(radius: Number, u: Axis, v: Axis, *, endpoints: bool = False) -> Fraction:
    """Optimal worst absolute compactness error for a fixed exact centre.

    By default use continuous profiles. With endpoints=True use only the
    outermost pair on each axis. The two axes may have different designs.
    """
    r = _positive(radius)
    bu, bv = r / u.H, r / v.H
    du = u.diameter(r, endpoints=endpoints)
    dv = v.diameter(r, endpoints=endpoints)
    return max(bv * du, bu * dv, bv * du + bu * dv - du * dv) / 2

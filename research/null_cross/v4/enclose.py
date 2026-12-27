"""Exact rational enclosure for radius data. Python standard library.

h and the radii must be in common units in the paper's null calibration.
B bounds the absolute third derivative of radius on each ray. Errors
are absolute radius errors at each of the four non-central cuts.
The caller supplies these bounds. This program cannot infer them.
"""

from fractions import Fraction as Q
from itertools import product


def rational(x):
    if isinstance(x, (int, Q, str)) and not isinstance(x, bool):
        return Q(x)
    raise TypeError("Pass integers, fractions or decimal strings for exact arithmetic.")


def rate(past_radius, future_radius, h, B, error=0):
    p, f, h, B, error = map(rational, (past_radius, future_radius, h, B, error))
    if min(p, f, h) <= 0 or min(B, error) < 0:
        raise ValueError("Use positive radii and spacing and nonnegative bounds.")
    central = (p - f) / (2*h)
    radius = B*h*h/6 + error/h
    return central - radius, central + radius


def infer(plus, minus):
    """Inputs are closed slope intervals. Only certify strict signs or exact zeros."""
    a, b = map(rational, plus)
    c, d = map(rational, minus)
    if a > b or c > d:
        raise ValueError("An interval is reversed.")
    values = [1+x*y for x, y in product((a, b), (c, d))]
    if a > 0 and c > 0:
        status = "future trapped"
    elif b < 0 and d < 0:
        status = "past trapped"
    elif a > 0 and d < 0:
        status = "ordinary"
    elif b < 0 and c > 0:
        status = "reversed untrapped"
    elif a == b == 0 or c == d == 0:
        status = "at least one marginal direction"
    else:
        status = "inconclusive"
    return (min(values), max(values)), status


def demo():
    # Illustrative quadratic radii. No claim of a coupled spacetime.
    for h in (Q(1, 10), Q(1, 20)):
        def interval(slope):
            return rate(1+slope*h-h*h, 1-slope*h-h*h, h, 12)
        plus, minus = interval(Q(9, 10)), interval(Q(-12, 1000))
        bounds, state = infer(plus, minus)
        print("h =", h, "compactness enclosure", *(str(x) for x in bounds), state)
        assert state == ("inconclusive" if h == Q(1, 10) else "ordinary")
    assert infer((1, 2), (0, 1))[1] == "inconclusive"
    assert infer((1, 2), (0, 0))[1] == "at least one marginal direction"
    assert infer((1, 2), (1, 3)) == ((2, 7), "future trapped")
    assert infer((-2, -1), (-2, -1)) == ((2, 5), "past trapped")
    assert infer((-2, -1), (1, 2))[1] == "reversed untrapped"
    assert rate(2, 2, "0.1", 0, "0.01") == (Q(-1, 10), Q(1, 10))
    # For a cubic, the coefficient 1/6 in the slope error can be attained.
    assert rate("1.001", "0.999", "0.1", 6)[0] == 0


if __name__ == "__main__":
    demo()

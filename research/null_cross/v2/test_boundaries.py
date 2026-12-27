"""Exact adversarial examples for §§7, 8, 12 and 13 of Five Spheres, v2."""
import unittest
from fractions import Fraction as F
from itertools import product
from math import inf

if __package__:
    from .recovery import Profile, risk
else:
    from recovery import Profile, risk


class BoundaryTests(unittest.TestCase):
    def test_unknown_centre_two_answers(self):
        # All possible pairs of signed query locations on this grid, ordered.
        # Use different axes and a nonzero coordinate on each.
        grid = [F(i, 24) for i in range(-24, 25) if i]
        for a, b in product(grid, repeat=2):
            s, t = sorted((a, b), key=abs)
            long_slope = -F(1, 4) if s > 0 else F(1, 4)
            r = F(3, 2) - (a * long_slope if abs(a) > abs(b) else 0)
            delta = abs(s) / 8
            p = -delta/s
            q = long_slope - delta/t
            self.assertEqual(r, r+delta+s*p)
            self.assertEqual(r+t*long_slope, r+delta+t*q)
            self.assertTrue(1 <= r <= r+delta <= 2)
            self.assertGreater(r+delta, max(abs(p), abs(q)))
            self.assertGreaterEqual((r+delta)*(1+p*q)-r, F(5, 256))

    def test_independent_boxes(self):
        # Vary all four data on one axis. Extremal intervals are achievable
        # at endpoint lengths, with both outer radii set to their minima.
        choices = [(F(i), F(i)+F(1, 2), F(i)+1) for i in (1, 2, 3)]
        for P, Z, A, T in product(choices, repeat=4):
            for R in (F(i, 3) for i in range(2, 14)):
                l = min((Z[0]-R)/t for t in T)
                h = max((R-P[0])/a for a in A)
                feasible = set()
                for f, p, a, t in product(Z, P, A, T):
                    x, y = (f-R)/t, (R-p)/a
                    if x <= y:
                        self.assertTrue(l <= x <= y <= h)
                        feasible.add((x, y))
                self.assertEqual((l, h) in feasible, l <= h)

    def test_gap_tangent_envelope(self):
        values = [min(5*x/2, (1-x)/2)
                  for x in (F(i, 600) for i in range(601))]
        self.assertEqual(max(values), F(5, 12))
        self.assertEqual(values.index(max(values)), 100)

    def test_noisy_and_exact_axes_can_be_mixed(self):
        u, v = Profile(1, F(1, 2), 0, 1), Profile(1, 1, F(1, 16), inf)
        self.assertEqual(risk(1, u, v), F(1, 4))
        self.assertEqual(risk(1, u, v, 'finite'), F(3, 8))
        self.assertEqual(risk(1, u, u, 'finite'), F(3, 8))
        self.assertEqual(risk(1, u, u), 0)

    def test_second_reading_helps_a_particular_report(self):
        a = Profile(2, 1, F(1, 16))
        self.assertEqual(a.interval(4, F(1, 2), 4), (F(-1, 8), F(3, 8)))
        lo, hi = a.interval(4, -F(1, 2), 4+F(1, 16))
        self.assertEqual(hi, 0)
        self.assertLess(lo, 0)
        for x in (-F(1, 8), F(1, 8)):
            self.assertLessEqual(abs(x/2), F(1, 16))
        self.assertGreater(abs(-F(1, 8)/2-F(1, 16)), F(1, 16))


if __name__ == '__main__':
    unittest.main()

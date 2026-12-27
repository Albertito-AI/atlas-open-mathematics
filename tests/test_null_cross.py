"""Finite rational checks of the null-cross formulae, independent of SymPy."""

from fractions import Fraction as Q
from itertools import product
import unittest

from research.null_cross.bounds import (
    Axis, compactness_interval, minimax, product_interval, secants,
)


class ExactReadings(unittest.TestCase):
    def test_four_equal_readings(self):
        slopes = secants(9, 10, 9, 1, 1)
        self.assertEqual(slopes, (-1, 1))
        self.assertEqual(compactness_interval(slopes, slopes), (0, 2))
        for x, y, expected_mass in [(1, -1, 0), (0, -1, 5), (-1, -1, 10), (1, 1, 10)]:
            low, high = compactness_interval((x, x), (y, y))
            self.assertEqual(low, high)
            self.assertEqual(5 * low, expected_mass)

    def test_zero_expansion_and_signs(self):
        self.assertEqual(compactness_interval((0, 0), (-3, 4)), (1, 1))
        self.assertEqual(product_interval((-3, -2), (-5, -1)), (2, 15))
        self.assertEqual(product_interval((-2, 3), (-5, 4)), (-15, 12))
        self.assertEqual(compactness_interval((-2, -2), (1, 1)), (-1, -1))

    def test_shared_radius_stationary_point(self):
        def lower_twice_mass(r):
            slopes = secants(1, r, 2, 1, 1)
            return r * compactness_interval(slopes, slopes)[0]

        self.assertEqual([lower_twice_mass(r) for r in (Q(3, 2), Q(5, 3), 2)],
                         [Q(15, 8), Q(50, 27), 2])

    def test_flat_space_needs_joint_calibration(self):
        def measured(a, b):
            return compactness_interval(secants(9, 10, 11, a, a),
                                        secants(11, 10, 9, b, b))

        self.assertEqual(measured(1, 1), (0, 0))
        self.assertEqual(measured(Q(3, 5), Q(5, 3)), (0, 0))
        self.assertEqual(measured(2, 2), (Q(3, 4), Q(3, 4)))

    def test_schwarzschild_exterior(self):
        # Static frame at R=8, mass parameter 3, gives slopes +/- 1/2.
        u = secants(Q(15, 2), 8, 9, 1, 2)
        v = secants(Q(17, 2), 8, 7, 1, 2)
        self.assertEqual(tuple(4 * c for c in compactness_interval(u, v)), (3, 3))

    def test_passage_through_a_centre(self):
        # The absolute radius |1+s| is positive at the cuts but vanishes between.
        with self.assertRaisesRegex(ValueError, "concavity"):
            secants(1, 1, 2, 2, 1)

    def test_radiation_universe(self):
        # For scale factor eta, chi = 1/2 +/- (eta - 1) on the radial axes.
        past, future = Q(3, 4), Q(5, 4)
        a, b = (1 - past**3) / 3, (future**3 - 1) / 3

        def cut(eta, sign):
            return eta * (Q(1, 2) + sign * (eta - 1))

        def axis(sign, before, after):
            return secants(cut(past, sign), Q(1, 2), cut(future, sign), before, after)

        u, v = axis(1, a, b), axis(-1, a, b)
        self.assertEqual(u, (Q(84, 61), Q(60, 37)))
        self.assertEqual(v, (Q(-36, 61), Q(-12, 37)))
        low, high = compactness_interval(u, v)
        self.assertEqual((low, high), (Q(97, 2257), Q(1249, 2257)))
        self.assertLess(low / 4, Q(1, 16))
        self.assertGreater(high / 4, Q(1, 16))
        # Substituting conformal time for affine length fails concavity.
        with self.assertRaises(ValueError):
            axis(1, 1 - past, future - 1)

    def test_reject_inconsistent_or_inexact_inputs(self):
        for i in range(5):
            for value in (0, -1):
                readings = [9, 10, 9, 1, 1]
                readings[i] = value
                with self.assertRaises(ValueError):
                    secants(*readings)
        with self.assertRaises(ValueError):
            secants(11, 10, 11, 1, 1)
        with self.assertRaises(ValueError):
            product_interval((2, 1), (3, 4))
        for value in (True, 1.0, "1"):
            with self.assertRaises(TypeError):
                secants(9, 10, 9, 1, value)


class OptimalRecovery(unittest.TestCase):
    def test_design_comparison(self):
        u = Axis(2, 1, Q(1, 16))
        self.assertEqual(u.spacing(), Q(1, 2))
        self.assertEqual(u.diameter(4), Q(1, 2))
        self.assertEqual(u.diameter(4, endpoints=True), Q(17, 16))
        self.assertEqual(minimax(4, u, u), Q(7, 8))
        self.assertEqual(minimax(4, u, u, endpoints=True), Q(799, 512))

    def test_zero_focusing_or_zero_noise(self):
        line, exact, noiseless = Axis(2, 0, Q(1, 4)), Axis(3, 0, 0), Axis(1, 2, 0)
        self.assertEqual(line.spacing(), 2)
        self.assertEqual(exact.spacing(), 3)
        self.assertIsNone(noiseless.spacing())
        self.assertEqual(minimax(6, line, exact), Q(1, 4))
        self.assertEqual(minimax(6, noiseless, exact), 0)
        self.assertEqual(minimax(6, noiseless, exact, endpoints=True), 1)

    def test_irrational_root_only_when_required(self):
        u = Axis(2, 2, 1)
        with self.assertRaisesRegex(ValueError, "irrational"):
            u.spacing()
        with self.assertRaisesRegex(ValueError, "irrational"):
            u.diameter(4)
        self.assertEqual(u.diameter(4, endpoints=True), 3)
        self.assertEqual(u.diameter(1), 1)  # positivity cap already decisive
        self.assertEqual(Axis(1, 2, 1).spacing(), 1)
        self.assertEqual(Axis(2, 1, 1).spacing(), 2)

    def test_asymmetric_reciprocal_boost(self):
        u, v = Axis(2, 1, Q(1, 16)), Axis(3, Q(1, 2), Q(1, 8))
        scale = Q(7, 3)
        a = Axis(u.H * scale, u.K / scale**2, u.epsilon)
        b = Axis(v.H / scale, v.K * scale**2, v.epsilon)
        self.assertEqual(a.spacing(), u.spacing() * scale)
        self.assertEqual(b.spacing(), v.spacing() / scale)
        for ends in (False, True):
            self.assertEqual(minimax(4, a, b, endpoints=ends),
                             minimax(4, u, v, endpoints=ends))

    def test_exhaustive_integer_slope_pairs(self):
        # Enumerate every permitted grid pair, without a vertex formula.
        # Realise the same grid width d with two different observation models.
        radius = 12
        grids = []
        for bound in range(1, 5):
            h = Q(radius, bound)
            for d in range(2 * bound + 1):
                pairs = [(p, q) for p in range(-bound, bound + 1)
                         for q in range(-bound, bound + 1) if abs(p - q) <= d]
                curves = Axis(h, 2 * d / h, d * h / 8)
                ends = Axis(h, 2 * d / h, 0)
                grids.append((pairs, curves, ends))
        for (xs, u, a), (ys, v, b) in product(grids, repeat=2):
            gap = max(abs(x * y - xx * yy) for x, xx in xs for y, yy in ys)
            self.assertEqual(minimax(radius, u, v), Q(gap, 2))
            self.assertEqual(minimax(radius, a, b, endpoints=True), Q(gap, 2))

    def test_invalid_design(self):
        for params in [(0, 1, 1), (-1, 1, 1), (1, -1, 1), (1, 1, -1)]:
            with self.assertRaises(ValueError):
                Axis(*params)
        with self.assertRaises(TypeError):
            Axis(2, 1, 0.125)
        with self.assertRaises(ValueError):
            minimax(0, Axis(1, 0, 0), Axis(1, 0, 0))

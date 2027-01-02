"""Rational checks, including the moment identities of the L^1 adversary.

Run by unittest discovery in this directory. These examples do not prove
smooth existence, lower bounds for every strategy or historical priority.
"""
from fractions import Fraction as Q
from itertools import product
from math import comb, inf
import unittest

if __package__:
    from .recovery import Profile, estimate, risk
else:
    from recovery import Profile, estimate, risk


class RecoveryTests(unittest.TestCase):
    def test_reference_examples(self):
        axis = Profile(2, 1, Q(1, 16))
        self.assertEqual(axis.spacing(), Q(1, 2))
        self.assertEqual(axis.diameter(4), Q(1, 2))
        self.assertEqual(axis.diameter(4, "ends"), Q(17, 16))
        self.assertEqual(risk(4, axis, axis), Q(7, 8))
        self.assertEqual(risk(4, axis, axis, "ends"), Q(799, 512))
        # At t=1/2 the two signs need opposite corrections.
        self.assertEqual(axis.interval(4, Q(-1, 2), 4), (Q(-3, 8), Q(1, 8)))
        self.assertEqual(axis.interval(4, Q(1, 2), 4), (Q(-1, 8), Q(3, 8)))

    def test_polynomial_hoelder_extremals(self):
        # w(s)=q(1-s/a)^(q-1) on (0,a), zero outside, a=q+1.
        # Its L^p norm is q since integral (1-s/a)^q ds = a/(q+1).
        # Independently integrate powers by binomial expansion.
        for q in range(1, 7):
            p = inf if q == 1 else Q(q, q - 1)
            a = Q(q + 1)
            H = a * 2**q
            axis = Profile(H, q, a / 2, p)
            mass = sum(q * (-1)**j * comb(q-1, j) * a / (j+1)
                       for j in range(q))
            moment = sum(q * (-1)**j * comb(q-1, j) * a**2 / (j+2)
                         for j in range(q))
            self.assertEqual(mass, a)
            self.assertEqual(moment, 2 * axis.epsilon)
            self.assertEqual(axis.loss(a), a * mass - moment)
            self.assertEqual(axis.loss(H), 2*q*H)
            self.assertEqual(axis.spacing(), a)
            self.assertEqual(axis.diameter(20*H), mass)
            self.assertEqual(axis.diameter(20*H, "finite"), mass)
            self.assertEqual(axis.diameter(20*H, "ends"), 2*q + a/H)
            # Check the clipping boundary t*=H on both sides.
            for eps, answer in ((q*H, H), (2*H, H), (H, H), (a/2, a)):
                self.assertEqual(Profile(H, q, eps, p).spacing(), answer)

    def test_signed_estimator_for_both_arms(self):
        # Include positive, negative, zero and near-cap slopes, as well
        # as both extremes of noise and of the deficit from the tangent.
        axes = [Profile(2, 1, Q(1, 16)), Profile(3, 2, Q(3, 2), 2),
                Profile(2, 1, Q(1, 2), 1), Profile(4, 0, 1, 3)]
        R = 12
        count = 0
        for u, v in product(axes, repeat=2):
            expected = risk(R, u, v)
            cases = []
            for axis in (u, v):
                entries = []
                for sign, relative, fraction, noise in product(
                        (-1, 1), (Q(-9, 10), 0, Q(9, 10)),
                        (0, Q(1, 2), 1), (-1, 1)):
                    s = sign * axis.spacing()
                    slope = relative * R / axis.H
                    z = R + slope*s - fraction*axis.loss(abs(s)) + noise*axis.epsilon
                    box = axis.interval(R, s, z)
                    self.assertLessEqual(box[0], slope)
                    self.assertGreaterEqual(box[1], slope)
                    self.assertLessEqual(box[1]-box[0], axis.diameter(R))
                    entries.append((box, slope))
                cases.append(entries)
            # This tests the outer bound, including some abstract loss
            # combinations that need not come from a global positive profile.
            for (left, x), (right, y) in product(*cases):
                self.assertLessEqual(abs(estimate(left, right) - 1 - x*y), expected)
                count += 1
        self.assertEqual(count, 20736)

    def test_l1_noisy_concentration(self):
        # A symmetric unit-mass bump at m in (0,2m), scaled by d<=M,
        # has deficit d(H-m) at H. The difference stays nondecreasing.
        axis = Profile(2, 3, Q(1, 4), 1)
        self.assertEqual(axis.diameter(12), Q(13, 4))
        for n in (2, 10, 100, 10000):
            d = axis.diameter(12) - Q(1, n)
            mass = min(axis.M, d)
            m = Q(1, 4*n)
            gap = d*axis.H - mass*(axis.H-m)
            self.assertGreaterEqual(gap, 0)
            self.assertLess(gap, 2*axis.epsilon)

    def test_l1_zero_noise_jump_and_affine_limit(self):
        u = Profile(2, 1, 0, 1)
        self.assertEqual(u.diameter(4), 0)
        self.assertEqual(u.diameter(4, "finite"), 1)
        self.assertEqual(risk(4, u, u), 0)
        self.assertEqual(risk(4, u, u, "finite"), Q(3, 2))
        self.assertEqual(risk(4, u, u, "ends"), Q(3, 2))
        for p in (1, Q(3, 2), 2, inf):
            line = Profile(3, 0, 0, p)
            self.assertEqual(line.spacing(), 3)
            self.assertEqual(line.interval(4, -3, 1), (1, 1))
            for mode in ("full", "finite", "ends"):
                self.assertEqual(line.diameter(4, mode), 0)
            if p != 1:
                smooth = Profile(3, 1, 0, p)
                self.assertIsNone(smooth.spacing())
                self.assertEqual(smooth.diameter(4, "finite"), 0)

    def test_exact_adaptive_transcript_and_bump_moments(self):
        # Test a finite rule whose next signed query depends on the
        # previous reply. The fictitious trace is fixed before the gap.
        R, H, M = 4, 2, 2
        count = 0
        for n, sign, shift in product((1, 2, 6, 12), (-1, 1), (-1, 0, 1)):
            p, pp = Q(7, 8)+shift, Q(-7, 8)+shift
            d, delta = p-pp, Q(1, 64)
            self.assertLess(4*delta*H + d, M)
            self.assertGreater(R-max(abs(p), abs(pp))*H-delta*H**2, 0)
            transcript = []
            s = Q(sign*H)
            for j in range(n):
                z = R + (pp if s > 0 else p)*s - delta*s*s
                transcript.append((s, z))
                s = (1 if z >= R else -1) * abs(s) / (2 + int(z > R/2))
            gap = min(abs(s) for s, _ in transcript)
            # For the even bump proportional to exp(-1/(1-t^2)) on
            # (-1,1), the normalised peak is <2 by integration over
            # [-1/2,1/2]. Scale it to each centre and half-width.
            late, width = 5*gap/8, gap/8
            h = delta*width/2
            early = h*late/(d+h)
            self.assertLess(3*early/2, late-width)
            self.assertLess(late+width, gap)
            self.assertLess(h*2/width, 2*delta)
            self.assertEqual((d+h)-h, d)
            self.assertEqual((d+h)*early-h*late, 0)
            for s, z in transcript:
                t = abs(s)
                correction = (d+h)*(t-early)-h*(t-late)
                for slope in (p, pp):
                    bent = (s > 0 and slope == p) or (s < 0 and slope == pp)
                    value = R + slope*s - delta*s*s - (correction if bent else 0)
                    self.assertEqual(value, z)
                count += 1
        self.assertEqual(count, 126)

    def test_saturation_and_single_unmeasured_axis(self):
        R = 6
        u, v = Profile(2, 0, 0), Profile(3, 4, 0, 1)
        self.assertEqual(risk(R, u, v, "finite"), 6)
        self.assertEqual(risk(R, u, Profile(3, 0, 6)), 6)
        # Keep one line unchanged and reverse the other slope.
        for n in (2, 4, 25, 500):
            x, y = 3-Q(1, n), 2-Q(1, n)
            self.assertGreater(R - x*u.H, 0)
            self.assertGreater(R - y*v.H, 0)
            self.assertEqual(((1+x*y)-(1-x*y))/2, x*y)
            self.assertLess(6-x*y, Q(5, n))

    def test_validation(self):
        for args in [(0, 1, 1), (1, -1, 1), (1, 1, -1), (1, 1, 0, Q(1, 2))]:
            with self.assertRaises(ValueError):
                Profile(*args)
        for p in (True, 2.0):
            with self.assertRaises(TypeError):
                Profile(1, 1, 1, p)
        axis = Profile(2, 1, 1, 2)
        with self.assertRaisesRegex(ValueError, "irrational"):
            axis.loss(2)
        for t in (0, 3, -3):
            with self.assertRaises(ValueError):
                axis.interval(4, t, 5)
        with self.assertRaises(ValueError):
            axis.diameter(4, "random")
        with self.assertRaises(ValueError):
            Profile(1, 0, 0).interval(4, -1, 20)


if __name__ == "__main__":
    unittest.main()

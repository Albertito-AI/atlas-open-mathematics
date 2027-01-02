"""Numerical diagnostics for the mixed system. Run locally with NumPy and SciPy."""
import unittest
import numpy as np
from experiment import R, axis, solve, Grid

class GlobalTests(unittest.TestCase):
    def test_integrates_known_function_both_ways(self):
        grid = Grid(np.exp(-12), 2)
        f = 1 + 2*grid.s
        exact = grid.s + grid.s**2
        np.testing.assert_allclose(grid.integrate(f), exact, atol=1e-10)
        np.testing.assert_allclose(grid.integrate(f, True), exact[-1]-exact, atol=1e-10)

    def test_slope_and_exact_radius(self):
        for d in (-.9, -.5, 0., .5, 1.):
            grid, dx, dxs, dz, H, Hp = axis(d, 1, np.exp(-16), 2)
            self.assertAlmostEqual(dxs[0]/(2*R)-1, d)
            one = np.argmin(abs(grid.s-1))
            self.assertAlmostEqual(grid.s[one], 1)
            self.assertAlmostEqual(dx[one], 0)
            self.assertAlmostEqual(H[0], 0)
            self.assertAlmostEqual(Hp[0], 0)

    def test_interchange(self):
        self.assertAlmostEqual(solve(-.5,.5,16,1),solve(.5,-.5,16,1),places=8)

    def test_negative_controls(self):
        for d,e in ((1,1),(-.5,.5)):
            self.assertLess(solve(d,e,8,1),0)
            self.assertLess(solve(d,e,32,1,scalar=False),0)
            self.assertGreater(solve(d,e,32,1),0)

if __name__ == "__main__":
    unittest.main()

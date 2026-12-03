import unittest
from fractions import Fraction
from itertools import product
from math import exp, pi

from atlas_math.boundary_lab import geometry


class GeometryExperiments(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.phase = geometry.r01()
        cls.heat = geometry.r02()
        cls.layers = geometry.r03()

    def test_torus_phase_recovery_and_symmetries(self):
        self.assertEqual(self.phase["quadratic_weight_determinant"], "41/23040")
        self.assertEqual(self.phase["ground_derivatives_2"], ["-619/40", "-3739/240", "-211/6"])
        self.assertEqual(self.phase["recovered_squared_amplitudes"], ["5", "10", "13"])
        v = self.phase["variations"]
        self.assertEqual(v["original"], v["translation"])
        self.assertEqual(v["original"]["triad_real_imaginary"], [25, -5])
        self.assertEqual(v["inversion"]["triad_real_imaginary"], [25, 5])
        self.assertEqual(v["original"]["area_derivatives_2_3"], [224, 2400])
        self.assertEqual(v["inversion"]["area_derivatives_2_3"], [224, 2400])
        self.assertEqual(v["sign_reversal"]["area_derivatives_2_3"], [224, -2400])
        self.assertEqual(v["quarter_turn_last_mode"]["area_derivatives_2_3"], [224, -480])
        self.assertEqual(v["inversion"]["ground_derivative_3_at_first_twist"], "-1655/8")
        self.assertEqual(v["quarter_turn_last_mode"]["ground_derivative_3_at_first_twist"], "331/8")

    def test_cubic_from_independent_eigenfunction_recurrence(self):
        theta = geometry.TWISTS[0]
        energy = sum(t*t for t in theta)
        modes = {(sign*x, sign*y): 1 for (x, y), sign in product(geometry.MODES, (-1, 1))}

        def conv(k, left, right):
            return sum(c * right.get((k[0]-i[0], k[1]-i[1]), 0) for i, c in left.items())

        first = {k: 2 * energy / geometry._gap(k, theta) for k in modes}
        second = {k: 4 * energy * (conv(k, modes, first) + conv(k, modes, modes))
                  / geometry._gap(k, theta) for k in modes}
        moment = sum(conv((-x, -y), modes, modes) for x, y in modes)
        mixed = sum(c * conv((-x, -y), modes, modes) for (x, y), c in first.items())
        derivative = -energy * (8 * moment + 12 * mixed + 6 * sum(second.values()))
        self.assertEqual(derivative, Fraction(-331, 40))
        self.assertEqual(derivative, geometry._ground_cubic(theta, ((1, 0),) * 3))

    def test_circle_matching_and_measurement_error(self):
        expected = {"two": [0, -6], "three": [0, 0, -360], "four": [0, 0, 0, 2880]}
        for size, moments in expected.items():
            profile = self.heat["profiles"][size]
            self.assertEqual(profile["power_sum_differences"], moments)
            transition = profile["bands"]["transition"]
            self.assertAlmostEqual(transition["last_doubling_order"], len(moments), delta=.03)
            self.assertEqual(transition["indistinguishable_on_grid"], [False] * 5)
            late = profile["bands"]["late"]
            flags = [True] * 5 if size == "two" else [False, False, True, True, True]
            self.assertEqual(late["indistinguishable_on_grid"], flags)
        self.assertAlmostEqual(geometry._circle(pi), .5, places=14)
        self.assertAlmostEqual(geometry._circle(pi*exp(-1)) + geometry._circle(pi*exp(1)), 1)

    def test_chain_against_direct_interior_solve(self):
        # Solve both boundary drives in the full four-variable Euler system.
        f = Fraction
        s = f(29, 19)
        a, b, c = ((f(2), f(1), f(2)), geometry._rotated_middle(4), (f(3), f(1), f(3)))
        packed = lambda m: ((m[0], m[1]), (m[1], m[2]))
        for chain in ((a, b, c), (c, b, a)):
            front, middle, back = map(packed, chain)
            matrix = [[f(0) for j in range(6)] for i in range(4)]
            for i, j in product(range(2), repeat=2):
                matrix[i][j] = front[i][j] + middle[i][j] + s * (i == j)
                matrix[2+i][2+j] = middle[i][j] + back[i][j] + s * (i == j)
                matrix[i][2+j] = matrix[2+i][j] = -middle[i][j]
                matrix[i][4+j] = front[i][j]
            for i in range(4):
                pivot = matrix[i][i]
                matrix[i] = [x / pivot for x in matrix[i]]
                for j in range(4):
                    if j != i:
                        factor = matrix[j][i]
                        matrix[j] = [x - factor*y for x, y in zip(matrix[j], matrix[i])]
            direct = [[front[i][j] - sum(front[i][k]*matrix[k][4+j] for k in range(2))
                       for j in range(2)] for i in range(2)]
            self.assertEqual(direct[1][0], direct[0][1])
            self.assertEqual(geometry._force(chain, s), (direct[0][0], direct[0][1], direct[1][1]))

    def test_chain_uniform_bounds_order_and_mutations(self):
        bounds = self.layers["operator_supremum_bounds_in_billionths"]
        self.assertEqual(self.layers["rotation_numerator_over_128"], 4)
        self.assertEqual(bounds["deep_change_only"], [22668337, 24061525])
        self.assertEqual(bounds["deep_change_with_retuning"], [6639916, 7071558])
        self.assertGreater(10 * bounds["deep_change_only"][0], 32 * bounds["deep_change_with_retuning"][1])
        order = self.layers["order_reversal"]
        self.assertTrue(order["same_static_response"])
        self.assertEqual(order["original_at_one"], ["531/592", "171/592", "627/592"])
        self.assertEqual(order["reversed_at_one"], ["651/592", "27/592", "795/592"])
        for result in (self.phase, self.heat, self.layers):
            mutation = result["mutation"]
            self.assertEqual(mutation["oracle"], mutation["control"])
            self.assertNotEqual(mutation["mutant"], mutation["control"])


if __name__ == "__main__":
    unittest.main()

import unittest

from domain import EXAMPLE, analyse


class TestSearch(unittest.TestCase):
    def test_combined_parity(self):
        result = analyse(EXAMPLE)
        self.assertEqual(result["proof"], {"type": "modular", "modulus": 2,
                                           "row_weights": [1, 1]})
        self.assertEqual(result["verification"], "unreviewed")

    def test_large_prime_and_independent_replay(self):
        data = dict(EXAMPLE, A=[[2, -3], [11, -1]], b=[4, 1])
        proof = analyse(data)["proof"]
        self.assertEqual(proof["modulus"], 31)
        x, y = proof["row_weights"]
        self.assertEqual((2*x + 11*y) % 31, 0)
        self.assertEqual((-3*x - y) % 31, 0)
        self.assertNotEqual((4*x + y) % 31, 0)

    def test_fixing_one_variable_exposes_parity(self):
        data = dict(EXAMPLE, A=[[2, 1]], b=[2], lower=[0, 1], upper=[2, 1])
        self.assertEqual(analyse(data)["proof"]["modulus"], 2)
        self.assertIsNone(analyse(dict(data, lower=[0, 0]))["proof"])

    def test_no_false_feasibility_for_four_x_equals_two(self):
        data = {"A": [[4]], "b": [2], "lower": [0], "upper": [3]}
        self.assertIsNone(analyse(data)["proof"])
        self.assertEqual(analyse(dict(data, lower=[4]))["proof"], {"type": "empty"})

    def test_dimension_error(self):
        with self.assertRaises(ValueError):
            analyse(dict(EXAMPLE, upper=[1]))

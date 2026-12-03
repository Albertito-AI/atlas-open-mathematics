"""Independent controls for the causal, spectral, and circuit experiments."""

import math
import unittest
from fractions import Fraction
from itertools import combinations_with_replacement, product
from random import Random

from atlas_math.boundary_lab import information as lab


class CausalOrderTests(unittest.TestCase):
    def test_distance_calibration_and_periodic_seam(self):
        mean_on_square = (math.sqrt(2) + math.asinh(1)) / 6
        self.assertAlmostEqual(lab._mean_rectangle_distance(1, 1), mean_on_square)
        self.assertAlmostEqual(lab._mean_rectangle_distance(4, 16),
                               4 * lab._mean_rectangle_distance(1, 4))
        a, b = (0.8, 0.45, 0), (1.0, -0.45, 0)
        self.assertTrue(lab._precedes(a, b, (1, 1)))
        self.assertFalse(lab._precedes(b, a, (1, 1)))
        self.assertFalse(lab._precedes(a, b, (1, 1), periodic=False))

    def test_diamond_samples_lie_in_both_cones(self):
        rng = Random(32031)
        periods, duration = (1, 3), 2
        for _ in range(256):
            event = lab._diamond_event(rng, periods, duration)
            self.assertTrue(lab._precedes((0, 0, 0), event, periods))
            self.assertTrue(lab._precedes(event, (duration, 0, 0), periods))
            self.assertLessEqual(abs(event[1]), 0.5)
            self.assertLessEqual(abs(event[2]), 1.5)

    def test_chain_counts_and_flat_controls(self):
        result = lab.r08()
        self.assertEqual(result["total_trials"], 327680)
        self.assertEqual(result["trials_per_cell"], 16384)
        exact = [Fraction(x) for x in result["flat_probabilities"]]
        self.assertEqual(exact, [Fraction(8, 35), Fraction(4, 175)])
        expected = [
            [(3723, 359), (3841, 400), (3801, 359), (7944, 1705), (14182, 10469)],
            [(3741, 383), (3790, 363), (5734, 862), (8838, 2532), (14218, 10558)],
        ]
        seeds = set()
        for geometry, counts in zip(result["geometries"], expected):
            self.assertAlmostEqual(lab._mean_rectangle_distance(*geometry["periods"]), 1)
            for cell, pair in zip(geometry["samples"], counts):
                self.assertEqual(tuple(x["chains"] for x in cell["counts"]), pair)
                for stat, target in zip(cell["counts"], exact):
                    seeds.add(stat["seed"])
                    if cell["duration"] == 0.4:
                        lo, hi = stat["wilson_95"]
                        self.assertLess(lo, target)
                        self.assertLess(target, hi)
        self.assertEqual(len(seeds), 20)
        self.assertEqual(result["mutation"]["control"], result["mutation"]["oracle"])
        self.assertNotEqual(result["mutation"]["mutant"], result["mutation"]["oracle"])


class ReplicaMomentTests(unittest.TestCase):
    def test_partitions_against_direct_cartesian_enumeration(self):
        direct = {tuple(reversed([x for x in v if x]))
                  for v in combinations_with_replacement(range(10), 4) if sum(v) == 9}
        self.assertEqual(set(lab._partitions(9, 4)), direct)

    def test_exact_grid_and_constructive_families(self):
        result = lab.r09()
        grids = result["grids"]
        self.assertEqual([row["spectra"] for row in grids], [70, 919, 5812, 24699])
        self.assertEqual([row["orders"][-1]["collision_classes"] for row in grids],
                         [0, 0, 11, 57])
        for grid in grids:
            for case in grid["orders"]:
                if case["witness_low_high"] is None:
                    self.assertEqual(case["maximum_gap_bits"], 0)
                    continue
                low, high = case["witness_low_high"]
                for order in range(1, case["k"] + 1):
                    self.assertEqual(sum(x ** order for x in low), sum(x ** order for x in high))
                self.assertAlmostEqual(lab._entropy(high) - lab._entropy(low),
                                       case["maximum_gap_bits"], places=9)
        self.assertAlmostEqual(grids[-1]["orders"][-1]["maximum_gap_bits"], 0.0397076754)
        for family in result["families"]:
            k = family["k"]
            m = k + 1
            first_difference = (-1) ** m * math.factorial(m)
            if family["family"] == "digit_parity":
                first_difference *= 2 ** (m * (m - 1) // 2)
            self.assertEqual(int(family["next_numerator_difference"]), first_difference)
            self.assertEqual(family["dimension"], 2 ** k)
            self.assertGreater(family["gap_bits"], 0)
            self.assertAlmostEqual(64 * family["gap_bits"], family["gap_64_copies_bits"],
                                   places=8)
        self.assertEqual(result["mutation"]["control"], result["mutation"]["oracle"])
        self.assertNotEqual(result["mutation"]["mutant"], result["mutation"]["oracle"])

    def test_tensor_square_exact_moments_and_entropy(self):
        p, q = lab._moment_family(3, True)
        pp, qq = [[a*b for a, b in product(side, repeat=2)] for side in (p, q)]
        self.assertEqual(lab._power_sums(pp, 3), lab._power_sums(qq, 3))
        self.assertNotEqual(lab._power_sums(pp, 4), lab._power_sums(qq, 4))
        self.assertAlmostEqual(lab._entropy(pp) - lab._entropy(qq),
                               2 * (lab._entropy(p) - lab._entropy(q)))


class LocalCircuitTests(unittest.TestCase):
    def test_transfer_against_enumeration_and_witness(self):
        for n in range(3, 7):
            for mask in range(1, 1 << n):
                fields, bonds = lab._terms(n, mask)
                exact = lab._enumerated_amplitude(fields, bonds)
                self.assertAlmostEqual(abs(lab._amplitude(fields, bonds) - exact), 0)
                terms = sum(fields) + sum(bonds)
                spins = tuple(1 - 2 * bit for bit in fields)
                self.assertEqual(lab._energy((1,) * n, fields, bonds), terms)
                self.assertEqual(lab._energy(spins, fields, bonds), -terms)

    def test_n3_overlap_and_large_chain(self):
        result = lab.r10()
        self.assertEqual(result["total_masks"], 2032)
        self.assertAlmostEqual(result["catalogue"][0]["minimum_defect"], 7/16)
        self.assertEqual(result["catalogue"][0]["one_minimiser"], "101")
        for row in result["trajectories"]:
            n = row["qubits"]
            self.assertEqual(row["terms"], n - 1 + (n + 1) // 2)
            self.assertLessEqual(row["alternating_defect"], row["variance_upper_bound"])
            self.assertLess(row["alternating_defect"], row["one_site_defect"])
        self.assertAlmostEqual(result["trajectories"][-1]["alternating_defect"], 0.0064215399)
        mutation = result["mutation"]
        self.assertEqual(mutation["control"], mutation["oracle"])
        self.assertAlmostEqual(mutation["mutant"], math.cos(math.pi/8)**8)
        self.assertNotAlmostEqual(mutation["control"], mutation["mutant"])


if __name__ == "__main__":
    unittest.main()

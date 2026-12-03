"""Independent oracles for the finite holographic-network experiments."""

import unittest
from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb, prod

from atlas_math.boundary_lab import networks as lab


class EntropyCuts(unittest.TestCase):
    def test_all_graph_state_ranks_against_reduced_density_purity(self):
        # Actual amplitudes are sign/4. Matrix entries below have denominator 16.
        for graph in range(64):
            sign = []
            for bits in range(16):
                occupied = sum(1 for i, (u, v) in enumerate(lab.EDGES)
                               if graph & (1 << i) and bits & (1 << u) and bits & (1 << v))
                sign.append((-1)**occupied)
            entropy = lab._entropies(graph)
            for side in range(16):
                rho = Counter()
                outside = 15 ^ side
                for first in range(16):
                    for second in range(16):
                        if (first ^ second) & outside == 0:
                            rho[first & side, second & side] += sign[first] * sign[second]
                purity_numerator = sum(value**2 for value in rho.values())
                self.assertEqual((1 << (entropy[side]//4)) * purity_numerator, 256,
                                 (graph, side))

    def test_exhaustive_cut_results_and_mutation(self):
        result = lab.r04()
        hist = {int(k): v for k, v in result["outcomes_by_i3_quarters"].items()}
        self.assertEqual(sum(hist.values()), 3**4 * 2**4 * 2**6)
        self.assertEqual(sum(v for k, v in hist.items() if k > 0), 25)
        self.assertEqual(hist[0], 69038)
        self.assertEqual(result["signed_ratio_range"], ["-5/8", "1/4"])
        self.assertEqual(result["pairs_with_forced_switch"], 48867)
        self.assertEqual(result["boundary_terms_with_forced_switch"], 165908)
        self.assertEqual(max(map(int, result["named_state_histograms"]["product"])), 0)
        witness = result["first_forced_switch"]
        self.assertFalse(set(witness["classical_internal_masks"])
                         .intersection(witness["corrected_internal_masks"]))
        self.assertGreater(witness["best_frozen_cost_quarters"], witness["reoptimised_cost_quarters"])
        self.assertEqual(result["mutation"]["control"], result["mutation"]["oracle"])
        self.assertEqual(result["mutation"]["mutant"], 4)


class ErasureEvolution(unittest.TestCase):
    def test_outward_rounds_enclose_exact_parameter_evolution(self):
        scale, grid = lab.SCALE, lab.GRID
        states = ((0, scale), (17*scale//64, 59*scale//64), (7*scale//8, 7*scale//8))
        for lo, hi in ((0, grid), (113, 917), (111570, 111571), (grid, grid)):
            for a, b in states:
                lower = lab._uniform_bound(a, b, lo, hi, False)
                upper = lab._uniform_bound(a, b, lo, hi, True)
                for parameter in (Fraction(lo, grid), Fraction(lo+hi, 2*grid), Fraction(hi, grid)):
                    exact = lab._evolve(Fraction(a, scale), Fraction(b, scale),
                                        Fraction(1, 4), parameter)
                    for index in range(2):
                        self.assertLessEqual(lower[index], scale*exact[index])
                        self.assertLessEqual(scale*exact[index], upper[index])

    def test_complete_axis_simulations_and_slow_escape(self):
        result = lab.r05()
        proof = result["proof_e_one_quarter"]
        self.assertEqual(proof["intervals"], [
            {"start": 0, "end": 111571, "status": "recovery"},
            {"start": 111571, "end": 111572, "status": "undecided"},
            {"start": 111572, "end": 2**17, "status": "persistence"}])
        self.assertEqual(proof["longest_recovery_certificate"]["depth"], 1317)
        self.assertEqual(proof["persistent_lower_bound"], "27/128")
        self.assertEqual(len(result["phase_scan"]), 6)
        self.assertTrue(all(len(s["stationary_failure_at_depth_256"]) == 51 for s in result["phase_scan"]))
        self.assertEqual([x["failures"] for x in result["simulations"]], [5, 1907, 1964, 2064])
        for trial in result["simulations"]:
            lo, hi = trial["hoeffding_interval"]
            self.assertLessEqual(lo, trial["prediction"])
            self.assertLessEqual(trial["prediction"], hi)
        self.assertEqual(result["mutation"]["oracle"], "1/4")
        self.assertEqual(result["mutation"]["control"], "1/4")
        self.assertEqual(result["mutation"]["mutant"], "1075/16384")


class WickLengths(unittest.TestCase):
    def test_spin_expansion_and_full_weights(self):
        # Evaluate original spin sum directly, retaining loops and multi-edges.
        # Use the aggregate 'orders' only once for all exact tests.
        result = lab.r07()
        for order in result["orders"]:
            k = order["k"]
            counts = order["genus_one_length_counts"]
            self.assertEqual(order["pairings"], prod(range(1, 2*k, 2)))
            catalan = comb(2*k, k) // (k+1)
            self.assertEqual(counts[0], comb(k+1, 3) * catalan // 2)
            self.assertEqual(sum(counts[1:]), 3 * counts[0])
            self.assertEqual(counts[1:],
                             [(k-1)*d*comb(2*k, k-d)//2 for d in range(1, k+1)])
            triples = Counter()
            for text, multiplicity in order["nonempty_length_triples"].items():
                for length in text.split(","):
                    triples[int(length)] += multiplicity
            self.assertEqual([triples[i] for i in range(1, k+1)], counts[1:])
            self.assertEqual(Fraction(order["mean_nonempty_length"]), Fraction(4**k, 2*comb(2*k, k)))
            self.assertEqual(order["genus_one_mean_weights"][::4], ["1", "4"])
            if k <= 5:
                self.assertEqual(order["full_moment_N4"][::4],
                                 [order["one_block_N4"], order["decoupled_two_blocks_N2"]])
            if k <= 4:
                total = Fraction(0)
                for partner in lab._pairings(k):
                    vertices, labels = lab._vertices(partner)
                    edges = [(labels[i], labels[j]) for i, j in enumerate(partner) if i < j]
                    numerator = sum(prod(2 + spin[a] * spin[b] for a, b in edges)
                                    for spin in product((-1, 1), repeat=vertices))
                    genus = (k+1-vertices)//2
                    total += Fraction(numerator, 2**(vertices+k) * 4**(2*genus))
                self.assertEqual(str(total), order["full_moment_N4"][2])
        self.assertTrue(result["post_scan_formula"]["agreement_through_k7"])
        self.assertEqual(result["post_scan_formula"]["k8_prediction"],
                         [60060, 40040, 56056, 45864, 25480, 9800, 2520, 392, 28])
        self.assertEqual(result["mutation"]["oracle"], "9/4")
        self.assertEqual(result["mutation"]["control"], "9/4")
        self.assertEqual(result["mutation"]["mutant"], "1")


if __name__ == "__main__":
    unittest.main()

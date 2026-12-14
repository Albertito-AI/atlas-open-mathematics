"""Exercise the claim boundaries and both finite arithmetic paths."""
from itertools import combinations, permutations
from math import prod
import unittest
from unittest.mock import patch

import discover
import rank_search as r
import rank_cert as c


def small_det(matrix):
    n = len(matrix)
    return sum((-1)**sum(a > b for a, b in combinations(p, 2))
               * prod(matrix[i][p[i]] for i in range(n)) for p in permutations(range(n)))


class RankLabTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.record = discover.run(20261214)

    def test_record(self):
        x = self.record
        self.assertEqual(x["status"], "finite_checks_only")
        self.assertEqual(x["novelty"], "unassessed")
        self.assertEqual(x["publication"], "working_record")
        content = dict(x)
        self.assertEqual(content.pop("record_sha256"), discover.digest(content))
        self.assertEqual(x["target_sha256"], discover.digest(discover.TARGET))
        self.assertEqual(x, discover.run(x["seed"]))

    def test_sparse_seed(self):
        rec = self.record["fixed"]
        self.assertEqual([row["determinant"] for row in rec["minors"]], [1, 2, 1, 1, 1])
        self.assertEqual(rec["minors"][-1]["nonzero_words"], 27)
        self.assertEqual(rec["minors"][-1]["order"], 242)
        self.assertEqual(rec["jacobian"], -66382848)

    def test_deleting_a_term_changes_the_valid_fields(self):
        dims, order, mask, _ = c.CASES[-1]
        a = c.leading(c.witness(dims, mask ^ (1 << 88)), order)
        self.assertEqual(c.det(a), 9)
        self.assertLess(r.modular_rank(a, 3), order)
        self.assertEqual(r.modular_rank(a, 101), order)

    def test_disjoint_partitions(self):
        s = self.record["search"]
        train = {row["dims"] for row in s["training"]}
        held = {row["dims"] for row in s["holdout"]}
        self.assertFalse(train & held)
        self.assertEqual([len(s[k]) for k in ("training", "holdout", "three_term_cases")],
                         [51, 16, 92])
        self.assertNotEqual(s["training"], r.experiment(41)["training"])

    def test_formula_and_rejections(self):
        s = self.record["search"]
        self.assertEqual(s["fit"]["candidate"], [1, -2, 0])
        self.assertEqual(len(s["fit"]["rejections"]), 242)
        for rule, i, pred in s["fit"]["rejections"]:
            row = s["training"][i]
            self.assertNotEqual(pred, row["rank_Q"])
            self.assertEqual(r.predict(rule, row), pred)
        self.assertEqual(s["two_term_test"]["counterexamples"], [])
        self.assertEqual(s["three_term_extension"]["status"], "refuted")
        self.assertGreater(len(s["three_term_extension"]["counterexamples"]), 0)

    def test_no_selection_under_ambiguity_or_inconsistency(self):
        row = self.record["search"]["training"][0]
        self.assertIsNone(r.fit([row])["candidate"])
        self.assertEqual(r.fit([row, dict(row, rank_Q=0)])["survivors"], [])
        self.assertEqual(r.assess(None, [row])["status"], "abstained")
        self.assertEqual(r.assess([1, 0, 0], [])["status"], "abstained")

    def test_frozen_rule_cannot_fit_a_changed_holdout(self):
        x = self.record["search"]
        original = x["holdout"][0]
        changed = dict(original, rank_Q=original["rank_Q"]+1)
        s = dict(x, two_term_test=r.assess(x["fit"]["candidate"], [changed]))
        with patch.object(r, "experiment", return_value=s):
            record = discover.run(19)
        self.assertEqual(record["status"], "candidate_refuted")
        self.assertEqual(record["summary"]["holdout_counterexamples"], 1)

    def test_coefficient_witness(self):
        a, b = self.record["search"]["four_term_challenge"]["witness_pair"]
        self.assertEqual(a["words"], b["words"])
        self.assertEqual(a["features"], b["features"])
        self.assertNotEqual(a["rank_Q"], b["rank_Q"])

    def test_arithmetic_failure_is_distinct(self):
        with patch.object(r, "rebuild", return_value=[[0]]):
            x = discover.run(0)
        self.assertEqual(x["status"], "implementation_disagreement")
        self.assertIn("disagreement", x["error"])

    def test_hand_checks(self):
        for mask in range(512):
            a = [[(mask >> (3*i+j)) & 1 for j in range(3)] for i in range(3)]
            actual = small_det(a)
            self.assertEqual(c.det(a), actual)
            self.assertEqual(r.rational_rank(a) == 3, actual != 0)
            self.assertEqual(r.modular_rank(a, 101) == 3, actual % 101 != 0)
        self.assertEqual(r.modular_rank([[101]], 101), 0)
        self.assertEqual(r.rational_rank([[101]]), 1)

    def test_bad_inputs(self):
        for bad in (-1, True, 2**63, 1.2, "4"):
            with self.assertRaises(ValueError):
                discover.run(bad)
        for bad in [((3,), [0, 0], [1, 1]), ((3,), [0, 1], [0, 1]),
                    ((3,), [1, 4], [1, 1]), ((6,)*4, [0, 1], [1, 1])]:
            with self.assertRaises(ValueError):
                r.measure(*bad)


if __name__ == "__main__":
    unittest.main()

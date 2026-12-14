"""Exercise the bounded search and independently recheck a positive control."""
import unittest
from unittest.mock import patch

import frontier as f


class FrontierTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tiles = f.entries(5)

    def test_completion_filter_against_enumeration(self):
        masks = [sum(1 << i for i, _ in t) for t in self.tiles]
        pool = sum(1 << i for i in f.OUTSIDE)
        covers = [sum(1 << t for t in f.OUTSIDE if masks[t] & (1 << i))
                  for i in range(243)]
        for missing in (0, 1, 3, 45, 127, 513, (1 << 242) | 40):
            expected = sum(1 << t for t in f.OUTSIDE
                           if (missing & ~masks[t]).bit_count() <= 1)
            self.assertEqual(f.finish(missing, pool, covers), expected)

    def test_draws_reproduce_and_preserve_domain(self):
        sample = list(f.proposals(19, self.tiles, 100))
        self.assertEqual(sample, list(f.proposals(19, self.tiles, 100)))
        self.assertNotEqual(sample, list(f.proposals(20, self.tiles, 100)))
        self.assertTrue(any(sample))
        for s in filter(None, sample):
            self.assertEqual(len(set(s)), 20)
            self.assertIn(len(set(f.BASE).difference(s)), (3, 4, 5))
            rows = {i for t in s for i, _ in self.tiles[t]}
            self.assertGreaterEqual(len(rows), 242)

    def test_positive_control_in_both_arithmetic_paths(self):
        self.assertEqual(f.rank2(self.tiles, f.BASE), 242)
        attempts, result = f.test_signs(self.tiles, f.BASE)
        self.assertEqual(attempts[0]["det"], 25)
        self.assertEqual(result["schur_det"], result["bareiss_det"])
        self.assertEqual(result["bareiss_det"], 1)

    def test_reject_faulty_second_verifier(self):
        with patch.object(f.rank_cert, "det", return_value=7):
            with self.assertRaises(ArithmeticError):
                f.confirm(dict.fromkeys(f.BASE, 1), 242)

    def test_reject_positive_control_in_search(self):
        with patch.object(f, "proposals", return_value=[f.BASE] * f.DRAWS):
            with self.assertRaises(ArithmeticError):
                f.run(123)

    def test_record_replay_and_neutral_status(self):
        with patch.object(f, "DRAWS", 40):
            record = f.run(92)
            self.assertEqual(record, f.run(92))
            self.assertEqual(record["novelty"], "unassessed")
            self.assertEqual(record.pop("record_sha256"), f.digest(record))
            c = record["counts"]
            self.assertEqual(c["draws"], c["distinct"] + c["duplicates"]
                             + c["no_completion"])
        with patch.object(f, "proposals", return_value=[None] * f.DRAWS):
            self.assertEqual(f.run(92)["status"], "inconclusive")

    def test_invalid_seed(self):
        for seed in (-1, 2**63, True, "3"):
            with self.assertRaises(ValueError):
                f.run(seed)


if __name__ == "__main__":
    unittest.main()

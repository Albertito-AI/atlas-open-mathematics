"""Cross-check the binary rank method, the design search and the public program."""

from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from itertools import product
import json
import unittest

from atlas_math import cli
from atlas_math.boundary_lab.evolution import DEEP_ALTERNATIVE, HOLDOUT, TRAIN, exact_gap, search
from atlas_math.boundary_lab.tensors import binary_pivots, parity_rows


def ordinary_rank(rows):
    basis = {}
    for value in rows:
        while value:
            bit = value.bit_length()
            if bit not in basis:
                basis[bit] = value
                break
            value ^= basis[bit]
    return len(basis)


class CampaignTests(unittest.TestCase):
    def test_panel_rank_against_single_pivots(self):
        for rows in product(range(8), repeat=3):
            for width in (1, 2, 3):
                self.assertEqual(len(binary_pivots(rows, 3, width)), ordinary_rank(rows))
        for n in (3, 5):
            matrix = parity_rows(n, 7)
            self.assertEqual(len(binary_pivots(matrix, len(matrix))), ordinary_rank(matrix))

    def test_mixed_radix_matrix_entries(self):
        a = parity_rows(3, 7)
        digits = list(product(range(3), repeat=3))
        for i, row in enumerate(digits):
            for j, col in enumerate(digits):
                expected = 0
                if all(x != y for x, y in zip(row, col)):
                    word = 9*(row[0]+col[0]-1) + 3*(row[1]+col[1]-1) + row[2]+col[2]-1
                    expected = pow(word + 1, 7, 251) % 2
                self.assertEqual((a[i] >> j) & 1, expected)

    def test_evolution_is_replayable_and_scored_out_of_sample(self):
        run = search(7, generations=4, population=12)
        self.assertEqual(run, search(7, generations=4, population=12))
        self.assertEqual(run["evaluations_per_method"], 48)
        self.assertFalse(set(TRAIN) & set(HOLDOUT))
        self.assertEqual(run["best_error_by_generation"], sorted(run["best_error_by_generation"], reverse=True))
        for label in ("evolved", "uniform"):
            ticks = run[label]["ticks"]
            self.assertEqual(ticks[-1], DEEP_ALTERNATIVE)
            self.assertEqual(str(exact_gap(ticks, HOLDOUT)), run[label]["held_out_error_exact"])

    def test_cli_includes_mutation_result_and_rejects_inapplicable_large_mode(self):
        with redirect_stdout(StringIO()) as result:
            self.assertEqual(cli.main(["boundary-lab", "r06"]), 0)
        output = json.loads(result.getvalue())["results"]["r06"]
        self.assertEqual(output["mutation_status"], "detected")
        self.assertEqual(output["mutation"]["mutant"], 4)
        with redirect_stderr(StringIO()):
            self.assertEqual(cli.main(["boundary-lab", "r02", "--large"]), 2)

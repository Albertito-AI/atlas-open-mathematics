"""Finite checks for the stated models in research/holography, using the standard library."""

import cmath
from fractions import Fraction
from itertools import combinations, permutations, product
from math import comb, cos, exp, isclose, pi
import unittest

from research.holography import rank_certificate


def heat_dimension(x):
    # At the tested arguments x >= 0.2. Terms beyond n = 40 are negligible.
    weights = [exp(-x * n * n) for n in range(1, 41)]
    second_moment = sum(n * n * value for n, value in enumerate(weights, 1))
    return 4 * x * second_moment / (1 + 2 * sum(weights))


def equilibrium_force(first, second, s, x):
    """Solve the two interior equilibrium equations for this specific 2D example."""
    a = first[0][0] + second[0][0] + s
    b = first[0][1] + second[0][1]
    c = first[1][1] + second[1][1] + s
    rhs = [sum(v * w for v, w in zip(row, x)) for row in first]
    det = a * c - b * b
    y = (Fraction(c * rhs[0] - b * rhs[1], det), Fraction(a * rhs[1] - b * rhs[0], det))
    return tuple(sum(row[j] * (x[j] - y[j]) for j in range(2)) for row in first)


def pairings(positions):
    if not positions:
        yield ()
        return
    first = positions[0]
    for offset in range(1, len(positions)):
        rest = positions[1:offset] + positions[offset + 1:]
        for tail in pairings(rest):
            yield ((first, positions[offset]),) + tail


def direct_wick_moment(size, k, u):
    """Sum the colour-weighted covariances over actual cyclic matrix indices."""
    contractions = list(pairings(tuple(range(2 * k))))
    total = 0
    for indices in product(range(size), repeat=2 * k):
        edges = list(zip(indices, indices[1:] + indices[:1]))
        for pairing in contractions:
            weight = 1
            for i, j in pairing:
                start, end = edges[i]
                if edges[j] != (end, start):
                    weight = 0
                    break
                # For odd sizes only the one-colour u=0 case is used.
                same_colour = (start < size // 2) == (end < size // 2)
                weight *= 1 + (u if same_colour else -u)
            total += weight
    return Fraction(total, size ** (k + 1))


class BoundaryObservablesTests(unittest.TestCase):
    def test_c01_labelled_spherical_modes(self):
        data = [-4, 1, 8]
        alpha = Fraction(data[2] - 2 * data[1] + data[0], 2)
        q = (data[1] - data[0]) / alpha
        self.assertEqual((alpha, q), (1, 5))
        self.assertEqual([data[0] + alpha * ell * (ell + q - 1) for ell in range(3)], data)
        # The same first gap permits a differently scaled two-sphere.
        self.assertEqual(-4 + Fraction(5, 2) * 2, data[1])
        self.assertNotEqual(-4 + Fraction(5, 2) * 2 * 3, data[2])

    def test_c02_heat_duality_and_cubic_cancellation(self):
        for x in (0.2, 1.0, pi, 5.0, 16.0):
            self.assertTrue(isclose(heat_dimension(x) + heat_dimension(pi**2 / x),
                                    1.0, rel_tol=0, abs_tol=2e-14))
        a, b = (-7, 0, 7), (-5, -3, 8)
        differences = [sum(i**k for i in b) - sum(i**k for i in a) for k in (1, 2, 3)]
        self.assertEqual(differences, [0, 0, 360])

    def test_c03_noncommuting_layers(self):
        first, second = ((2, 1), (1, 2)), ((1, 0), (0, 3))
        for index, drive in enumerate(((1, 0), (0, 1))):
            static = equilibrium_force(first, second, 0, drive)
            self.assertEqual(tuple(14 * v for v in static), ((9, 3), (3, 15))[index])
            self.assertEqual(static, equilibrium_force(second, first, 0, drive))
            force = equilibrium_force(first, second, 1, drive)
            self.assertEqual(tuple(23 * v for v in force), ((22, 8), (8, 28))[index])
            self.assertNotEqual(force, equilibrium_force(second, first, 1, drive))

    def test_c04_cut_contraction_and_quantum_pins(self):
        images = {0b000: 0b0000, 0b110: 0b1001, 0b101: 0b0101, 0b011: 0b0011}
        for a, b in product(range(8), repeat=2):
            image_distance = (images.get(a, 1) ^ images.get(b, 1)).bit_count()
            self.assertLessEqual(image_distance, (a ^ b).bit_count())
        classical, corrected = [], []
        for mask in range(16):
            size = mask.bit_count()
            classical.append(min(size, 4 - size))
            # Each of four internal qubits is pinned with capacity 5, lambda = 1.
            corrected.append(min(5 * (mask ^ w).bit_count() + int(w not in (0, 15))
                                 for w in range(16)))
        for values, expected in ((classical, -2), (corrected, 1)):
            singletons = sum(values[i] for i in (1, 2, 4))
            pairs = sum(values[i] for i in (3, 5, 6))
            self.assertEqual(singletons - pairs + values[7], expected)

    def test_c05_coherent_decoding_for_all_erasure_positions(self):
        for prime in (3, 5, 7):
            for i, j in combinations(range(3), 2):
                lost = 3 - i - j
                for secret in range(prime):
                    labels = set()
                    for t in range(prime):
                        shares = [(t + pos * secret) % prime for pos in range(3)]
                        decoded = (shares[j] - shares[i]) * pow(j - i, -1, prime) % prime
                        junk = (shares[i] + (lost - i) * decoded) % prime
                        self.assertEqual((decoded, junk), (secret, shares[lost]))
                        labels.add(junk)
                    self.assertEqual(labels, set(range(prime)))
        marginals = [{(t, (t + 2 * s) % 2) for t in range(2)} for s in range(2)]
        self.assertEqual(marginals[0], marginals[1])

    def test_r05_correlated_erasure_rectangle(self):
        def majority(z):
            return 3 * z**2 - 2 * z**3
        e, kappa = Fraction(1, 4), Fraction(9, 10)
        for a, b in product((0, Fraction(1, 10)), (Fraction(9, 10), 1)):
            average = (1 - e) * a + e * b
            self.assertLessEqual(majority(kappa * a + (1 - kappa) * average), Fraction(1, 10))
            self.assertGreaterEqual(majority(kappa * b + (1 - kappa) * average), Fraction(9, 10))

    def test_c06_two_copy_operator_and_odd_certificates(self):
        matrix = [[0] * 9 for _ in range(9)]
        for a, b in combinations(range(3), 2):
            entries = ((a, b, 1), (b, a, -1))
            for (i, j, u), (k, l, v) in product(entries, repeat=2):
                matrix[3 * i + k][3 * j + l] += u * v
        for i, j, k, l in product(range(3), repeat=4):
            expected = int(i == j and k == l) - int(i == l and j == k)
            self.assertEqual(matrix[3 * i + j][3 * k + l], expected)
        self.assertEqual(rank_certificate.determinant_mod_prime(matrix, 101), 99)
        self.assertEqual(list(rank_certificate.certificates()), [
            "3 copies: leading 24 by 24 minor modulo 101 = 96",
            "3 copies: rational rank = 24",
            "5 copies: leading 242 by 242 minor modulo 101 = 64",
        ])

    def test_c07_wick_sums_and_block_weights(self):
        for size in (1, 2, 3):
            self.assertEqual(direct_wick_moment(size, 3, 0), 5 + Fraction(10, size**2))
        for size, u in product((2, 4), (0, Fraction(1, 2), 1)):
            self.assertEqual(direct_wick_moment(size, 2, u), 2 + Fraction((1 + u)**2, size**2))

    def test_c08_fixed_cardinality_order_statistics(self):
        for size in range(2, 8):
            count = total = squares = 0
            for sample in permutations(range(size)):
                pairs = sum(a < b for a, b in combinations(sample, 2))
                count += 1
                total += pairs
                squares += pairs**2
            mean = Fraction(total, count)
            self.assertEqual(mean, Fraction(comb(size, 2), 2))
            self.assertEqual(Fraction(squares, count) - mean**2,
                             Fraction(size * (size - 1) * (2 * size + 5), 72))

    def test_c09_swap_traces_and_matched_spectra(self):
        for a, b in ((1, 3), (2, 2), (2, 3), (3, 2)):
            # Count the fixed basis vectors of the two swap permutations.
            traces = sum(int(i == k) + int(j == l) for i, j, k, l in
                         product(range(a), range(b), range(a), range(b)))
            self.assertEqual(Fraction(traces, a * b * (a * b + 1)), Fraction(a + b, a * b + 1))
        p = (Fraction(1, 2), Fraction(1, 2), 0)
        q = (Fraction(2, 3), Fraction(1, 6), Fraction(1, 6))
        for order, expected in ((2, (Fraction(1, 2), Fraction(1, 2))),
                                (3, (Fraction(1, 4), Fraction(11, 36)))):
            self.assertEqual(tuple(sum(x**order for x in spectrum) for spectrum in (p, q)), expected)
        for k in (2, 3, 4):
            for j in range(k + 1):
                signed_sum = sum((-1)**i.bit_count() * i**j for i in range(2**(k + 1)))
                self.assertEqual(signed_sum, 0)

    def test_c10_partial_transpose_eigenvectors(self):
        for d, eta in product((2, 3, 5), (0, Fraction(2, 5), 1)):
            # Build J^{T_B} from transposed matrix units, then act on each basis vector.
            matrix = [[0] * d**2 for _ in range(d**2)]
            for i, j in product(range(d), repeat=2):
                matrix[d * i + j][d * j + i] = Fraction(1 if i == j else eta, d)
            eigenvalues = []
            for i in range(d):
                eigenvalues.append(matrix[d * i + i][d * i + i])
            for i, j in combinations(range(d), 2):
                a, b = d * i + j, d * j + i
                for sign in (-1, 1):
                    eigenvalue = sign * Fraction(eta, d)
                    for index, row in enumerate(matrix):
                        expected = eigenvalue * (int(index == a) + sign * int(index == b))
                        self.assertEqual(row[a] + sign * row[b], expected)
                    eigenvalues.append(eigenvalue)
            self.assertEqual(sum(abs(v) for v in eigenvalues), 1 + (d - 1) * eta)
            self.assertEqual(sum(eigenvalues), 1)

    def test_r10_shallow_and_unrestricted_phase_witnesses(self):
        for n in range(1, 8):
            size = 2**n
            theta = pi / (2 * n)
            shallow = [cmath.exp(1j * theta * (n - 2 * i.bit_count())) for i in range(size)]
            flip = [-1] + [1] * (size - 1)
            for phases, expected_x in ((shallow, cos(theta)**(2*n)), (flip, (1 - 2/size)**2)):
                # Each product-Hadamard state weights the diagonal phases uniformly.
                self.assertAlmostEqual(abs(sum(phases) / size)**2, expected_x)
                self.assertAlmostEqual(abs((phases[0] + phases[-1]) / 2), 0)
            observed_defect = 1 - abs(sum(shallow) / size)**2
            self.assertGreaterEqual(observed_defect, 1 - exp(-1 / (2 * n)) - 1e-14)

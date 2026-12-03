"""Reproducible geometric boundary measurements for R01–R03."""

from fractions import Fraction
from itertools import permutations, product
from math import exp, fsum, isqrt, log, pi


F = Fraction
MODES = ((1, 0), (0, 1), (1, 1))
TWISTS = ((F(1, 4), F(0)), (F(0), F(1, 4)), (F(1, 4), F(1, 4)))


def _multiply(z, w):
    """Multiply two Gaussian integers in exact coordinate pairs."""
    a, b = z
    c, d = w
    return a * c - b * d, a * d + b * c


def _conj(z):
    return z[0], -z[1]


def _triad_product(coefficients):
    a, b, c = coefficients
    return _multiply(_multiply(a, b), _conj(c))


def _signed_modes(coefficients):
    values = {}
    for (x, y), coefficient in zip(MODES, coefficients):
        values[x, y] = coefficient
        values[-x, -y] = _conj(coefficient)
    return values


def _area_derivatives(coefficients):
    """Integrate the second and third powers by zero-mode extraction."""
    values = _signed_modes(coefficients)
    derivatives = []
    for order in (2, 3):
        constant = 0
        for frequencies in product(values, repeat=order):
            if sum(k[0] for k in frequencies) or sum(k[1] for k in frequencies):
                continue
            coefficient = (1, 0)
            for k in frequencies:
                coefficient = _multiply(coefficient, values[k])
            constant += coefficient[0]
        derivatives.append(2**order * constant)
    return derivatives


def _gap(k, theta):
    return sum(i * (i + 2 * t) for i, t in zip(k, theta))


def _quadratic_row(theta):
    energy = sum(t * t for t in theta)
    row = []
    for x, y in MODES:
        two_gaps = 1 / _gap((x, y), theta) + 1 / _gap((-x, -y), theta)
        row.append(-8 * energy - 8 * energy**2 * two_gaps)
    return row


def _ground_cubic(theta, coefficients):
    """Differentiate the weighted eigenproblem, retaining rational gaps."""
    energy = sum(t * t for t in theta)
    values = _signed_modes(coefficients)
    value = F(0)
    for i, j in product(values, repeat=2):
        k = (-i[0] - j[0], -i[1] - j[1])
        if k not in values:
            continue
        left_gap = _gap((-i[0], -i[1]), theta)
        right_gap = _gap(k, theta)
        weight = 8 + 24 * energy * (1 / left_gap + 1 / right_gap)
        weight += 48 * energy**2 / (left_gap * right_gap)
        product_real = _multiply(_multiply(values[i], values[j]), values[k])[0]
        value -= energy * weight * product_real
    return value


def _det3(rows):
    total = 0
    for order in permutations(range(3)):
        inversions = sum(order[i] > order[j] for i in range(3) for j in range(i + 1, 3))
        total += (-1)**inversions * rows[0][order[0]] * rows[1][order[1]] * rows[2][order[2]]
    return total


def r01():
    """A marked square torus, six Fourier modes, three twists and four variations."""
    base = ((1, 2), (3, -1), (2, 3))
    a, b, c = base
    cases = {
        "original": base,
        "translation": (_multiply(a, (0, 1)), _multiply(b, (0, -1)), c),
        "inversion": tuple(_conj(z) for z in base),
        "quarter_turn_last_mode": (a, b, _multiply(c, (0, 1))),
        "sign_reversal": tuple((-x, -y) for x, y in base),
    }
    rows = [_quadratic_row(t) for t in TWISTS]
    powers = [real * real + imag * imag for real, imag in base]
    readings = [sum(a * b for a, b in zip(row, powers)) for row in rows]
    recovered = []
    for j in range(3):
        replaced = [row[:j] + [value] + row[j + 1:] for value, row in zip(readings, rows)]
        recovered.append(str(_det3(replaced) / _det3(rows)))
    variations = {}
    for label, coeff in cases.items():
        variations[label] = {
            "triad_real_imaginary": list(_triad_product(coeff)),
            "area_derivatives_2_3": _area_derivatives(coeff),
            "ground_derivative_3_at_first_twist": str(_ground_cubic(TWISTS[0], coeff)),
        }
    negative = cases["sign_reversal"]
    correct = _area_derivatives(negative)[1]
    return {
        "quadratic_twists": [[str(t) for t in row] for row in TWISTS],
        "quadratic_weight_determinant": str(_det3(rows)),
        "ground_derivatives_2": list(map(str, readings)),
        "recovered_squared_amplitudes": recovered,
        "variations": variations,
        "mutation": {
            "change": "Replace the signed cubic phase product by its absolute value.",
            "oracle": 96 * _triad_product(negative)[0],
            "control": correct,
            "mutant": abs(correct),
        },
    }


def _direct_circle(x, multiplicity=2):
    weights = [exp(-x * k * k) for k in range(1, 9)]
    numerator = 2 * x * multiplicity * fsum(k * k * w for k, w in enumerate(weights, 1))
    return numerator / (1 + multiplicity * fsum(weights))


def _circle(x):
    # Sum the faster of the direct and Poisson-dual theta series.
    return _direct_circle(x) if x >= pi else 1 - _direct_circle(pi * pi / x)


def r02():
    """Compare split-radius heat profiles with a fixed noise budget."""
    pairs = {
        "two": ((-1, 1), (-2, 2)),
        "three": ((-7, 0, 7), (-5, -3, 8)),
        "four": ((-8, -1, 1, 8), (-7, -4, 4, 7)),
    }
    bands = {"transition": (-1, 1), "late": (2, 3)}
    divisors = [8, 16, 32, 64, 128]
    noise = 1e-6
    results = {}
    for label, (left, right) in pairs.items():
        size = len(left)
        power_gaps = [sum(k**j for k in left) - sum(k**j for k in right)
                      for j in range(1, size + 1)]
        band_data = {}
        for name, (start, end) in bands.items():
            times = [pi * exp(start + (end - start) * i / 160) for i in range(161)]
            suprema = []
            for divisor in divisors:
                def response(t, offsets):
                    return fsum(_circle(t * exp(-k / divisor)) for k in offsets)
                gaps = [abs(response(t, left) - response(t, right)) for t in times]
                suprema.append(max(gaps))
            band_data[name] = {
                "sampled_max_gaps": [float(f"{v:.9g}") for v in suprema],
                "last_doubling_order": round(log(suprema[-2] / suprema[-1], 2), 4),
                "indistinguishable_on_grid": [gap <= 2 * noise for gap in suprema],
            }
        results[label] = {
            "offsets": [list(left), list(right)],
            "power_sum_differences": power_gaps,
            "bands": band_data,
        }
    return {
        "spacing_denominators": divisors,
        "samples_per_band": 161,
        "noise_per_reading": noise,
        "profiles": results,
        "mutation": {
            "change": "Drop the negative Fourier modes in the circle heat sum.",
            "oracle": 500000,
            "control": round(1e6 * _direct_circle(pi)),
            "mutant": round(1e6 * _direct_circle(pi, multiplicity=1)),
        },
    }



def _subtract(a, b):
    return tuple(x - y for x, y in zip(a, b))


def _force(chain, s):
    """Store symmetric 2 by 2 matrices as (top left, off diagonal, bottom right)."""
    response = chain[-1]
    for a, b, c in reversed(chain[:-1]):
        x, y, z = a + s + response[0], b + response[1], c + s + response[2]
        determinant = x * z - y * y
        response = (
            a - (a * a * z - 2 * a * b * y + b * b * x) / determinant,
            b - (a * b * z - (a * c + b * b) * y + b * c * x) / determinant,
            c - (b * b * z - 2 * b * c * y + c * c * x) / determinant,
        )
    return response


def _rotated_middle(k):
    tangent = F(k, 128)
    cosine = (1 - tangent**2) / (1 + tangent**2)
    sine = 2 * tangent / (1 + tangent**2)
    return cosine**2 + 3 * sine**2, -2 * cosine * sine, sine**2 + 3 * cosine**2


def _frobenius_squared(a):
    return a[0]**2 + 2 * a[1]**2 + a[2]**2


def _norm_interval(matrix):
    a, b, c = matrix
    scale = 10**12
    radicand = (a - c)**2 + 4 * b**2
    low = isqrt(radicand.numerator * scale**2 // radicand.denominator)
    return ((abs(a + c) + F(low, scale)) / 2,
            (abs(a + c) + F(low + 1, scale)) / 2)


def _uniform_enclosure(original, altered):
    steps = 256
    left_original = _force(original, F(1))
    left_altered = _force(altered, F(1))
    lower = _norm_interval(_subtract(left_altered, left_original))[0]
    upper = lower
    for step in range(1, steps + 1):
        s = 1 + F(step, steps)
        right_original, right_altered = _force(original, s), _force(altered, s)
        lower = max(lower, _norm_interval(_subtract(right_altered, right_original))[0])
        # Increasing responses give a Loewner sandwich on this entire subinterval.
        for corner in (_subtract(left_altered, right_original),
                       _subtract(right_altered, left_original)):
            upper = max(upper, _norm_interval(corner)[1])
        left_original, left_altered = right_original, right_altered
    scale = 10**9
    return [int(lower * scale), -((-upper * scale) // 1)]


def r03():
    """Search rational middle-layer rotations; certify two full-band signals."""
    near = (F(2), F(1), F(2))
    middle = _rotated_middle(0)
    far = (F(3), F(0), F(3))
    mutated_far = (F(3), F(1), F(3))
    original = (near, middle, far)
    frequencies = [1 + F(i, 32) for i in range(33)]
    baseline = [_force(original, s) for s in frequencies]

    def discrepancy(k):
        variant = (near, _rotated_middle(k), mutated_far)
        return max(_frobenius_squared(_subtract(_force(variant, s), known))
                   for s, known in zip(frequencies, baseline))

    rotation = min(range(-16, 17), key=lambda k: (discrepancy(k), abs(k), k))
    unrevised = (near, middle, mutated_far)
    retuned = (near, _rotated_middle(rotation), mutated_far)
    reversed_chain = tuple(reversed(original))
    dynamic = _force((near, middle), F(1))[0]
    static = _force((near, middle), F(0))[0]
    return {
        "band": [1, 2],
        "rotation_numerator_over_128": rotation,
        "rotations_tested": 33,
        "selection_points": 33,
        "certificate_cells": 256,
        "operator_supremum_bounds_in_billionths": {
            "deep_change_only": _uniform_enclosure(original, unrevised),
            "deep_change_with_retuning": _uniform_enclosure(original, retuned),
        },
        "order_reversal": {
            "same_static_response": _force(original, F(0)) == _force(reversed_chain, F(0)),
            "original_at_one": [str(x) for x in _force(original, F(1))],
            "reversed_at_one": [str(x) for x in _force(reversed_chain, F(1))],
        },
        "mutation": {
            "change": "Ignore the restoring term at positive frequency in the two-layer control.",
            "oracle": "22/23",
            "control": str(dynamic),
            "mutant": str(static),
        },
    }

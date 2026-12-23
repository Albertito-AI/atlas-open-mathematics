"""Dimensionless skew-generator experiment. No network or writes. Run with NumPy."""
import json
import os
import random
from itertools import product
from math import sqrt

# Avoid scheduling many BLAS threads for small matrices.
for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS",
            "VECLIB_MAXIMUM_THREADS", "BLIS_NUM_THREADS"):
    os.environ[key] = "1"

import numpy as np

# Base-three ORDINAL indices for pairs 01, 02, 12, most significant first.
# An entry in 'negative' reverses the entire corresponding tile.
DESIGNS = {
    "signed21": ((0, 3, 16, 47, 49, 55, 80, 114, 119, 129, 147, 151, 154,
                   155, 166, 182, 184, 204, 205, 224, 228), (16,)),
    "positive18": ((0, 14, 16, 31, 46, 77, 92, 100, 113, 142, 152, 159, 165,
                     192, 205, 213, 225, 236), ()),
    "positive17": ((0, 16, 39, 47, 52, 64, 90, 109, 113, 150, 158, 160, 166,
                    182, 186, 211, 224), ()),
}
WORDS = list(product(range(3), repeat=5))
TRIALS = 256
DELTA = 0.01
SEED = 20261215
TOL = 1e-10
SLOW = 0.01


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def basis():
    for j, k in ((0, 1), (0, 2), (1, 2)):
        a = np.zeros((3, 3), dtype=np.int8)
        a[j, k], a[k, j] = 1, -1
        yield a


def links(terms, negative):
    factors = list(basis())
    require(len(set(terms)) == len(terms) and set(negative) <= set(terms)
            and set(terms) <= set(range(243)), "invalid support")
    edges = []
    for t in terms:
        a = np.array([[(-1 if t in negative else 1)]], dtype=np.int8)
        for d in WORDS[t]:
            a = np.kron(a, factors[d])
        r, c = np.nonzero(a)
        require(len(r) == len(set(r)) == 32 and np.array_equal(a.T, -a),
                "invalid elementary tile")
        edges.append((r, c, a[r, c]))
    return edges


def generator(edges, weights):
    j = np.zeros((243, 243))
    for (r, c, signs), w in zip(edges, weights, strict=True):
        j[r, c] += w * signs
    require(np.count_nonzero(j) == 32 * len(edges) and np.array_equal(j.T, -j),
            "overlapping edges, zero weight or broken symmetry")
    z = j * (sqrt(242.0)/np.linalg.norm(j))
    require(abs(np.sum(z*z)-242) < 1e-9, "normalisation error")
    return z


def components(j):
    """Connected components of the support, ignoring direction and sign."""
    unseen = set(range(len(j)))
    sizes = []
    while unseen:
        stack = [unseen.pop()]
        count = 0
        while stack:
            row = stack.pop()
            count += 1
            for col in np.flatnonzero(j[row]):
                if col in unseen:
                    unseen.remove(col)
                    stack.append(col)
        sizes.append(count)
    return sorted(sizes, reverse=True)


def binary_rank(j):
    # Every unscaled nonzero entry is ±1 for the nominal designs.
    # A rank of 242 modulo 2 also gives a rational lower bound of 242.
    pivots = {}
    for row in j:
        mask = sum(1 << int(x) for x in np.flatnonzero(row))
        while mask:
            k = mask.bit_length()-1
            if k not in pivots:
                pivots[k] = mask
                break
            mask ^= pivots[k]
    return len(pivots)


def freqs(j):
    # For an odd real skew generator, iJ has real eigenvalues 0 and ±omega.
    vals = np.linalg.eigvalsh(1j*j)
    require(np.max(abs(vals+vals[::-1])) < TOL, "broken spectral pairing")
    omega = vals[122:]
    require(abs(np.dot(omega, omega)-121) < 1e-8, "frequency scale error")
    return omega


def rounded(x):
    return float(f"{x:.8g}")


def evaluate(terms, negative):
    edges = links(terms, negative)
    j = generator(edges, [1.0]*len(terms))
    require(binary_rank(j) == 242, "exact nominal rank not certified")
    blocks = components(j)
    require(sum(blocks) == 243, "component size error")
    # Test input e_r. In an isolated pair r < c, x_r = cos(a*t),
    # x_c = -sin(a*t) with a = J[r,c], all other coordinates zero.
    degree = np.count_nonzero(j, axis=1)
    pairs = [(int(r), int(c)) for r, c in zip(*np.nonzero(j))
             if r < c and degree[r] == degree[c] == 1]
    require(len(pairs) == blocks.count(2), "component cross-check")
    r, c = pairs[0]
    omega = freqs(j)
    require(omega[0] > TOL, "nominal frequency below tolerance")
    # A second numerical route using singular values.
    sv = np.linalg.svd(j, compute_uv=False)
    require(np.max(abs(sv[:-1] - np.repeat(omega[::-1], 2))) < TOL
            and sv[-1] < TOL, "singular value mismatch")
    rng = random.Random(SEED+len(terms))
    gap = []
    for _ in range(TRIALS):
        w = [1 + DELTA*(2*rng.random()-1) for _ in terms]
        gap.append(float(freqs(generator(edges, w))[0]))
    return {
        "tiles": len(terms),
        "nonzero_pairs": len(terms)*16,
        "nominal_rank": 242,
        "number_of_components": len(blocks),
        "largest_component_size": max(blocks),
        "isolated_pairs": blocks.count(2),
        "first_isolated_pair": [r, c],
        "first_isolated_J_rc": rounded(j[r, c]),
        "lowest_omega": rounded(omega[0]),
        "highest_omega": rounded(omega[-1]),
        "longest_period_in_reference_cycles": rounded(1/omega[0]),
        "slow_pairs_below_0.01": int(np.count_nonzero(omega < SLOW)),
        "seed": SEED+len(terms),
        "gap_min_median_max": list(map(rounded, (min(gap), np.median(gap), max(gap)))),
        "largest_observed_relative_gap_change":
            rounded(max(abs(g/omega[0]-1) for g in gap)),
        "runs_with_extra_zero_pair_at_tolerance": sum(g <= TOL for g in gap),
    }


if __name__ == "__main__":
    data = {"trials_per_design": TRIALS, "fractional_weight_range": [-DELTA, DELTA],
            "zero_tolerance": TOL, "target_Frobenius_norm_squared": 242}
    for name, design in DESIGNS.items():
        data[name] = evaluate(*design)
    print(json.dumps(data, indent=2))

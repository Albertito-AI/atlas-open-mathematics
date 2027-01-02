"""Independent orbit counts for k-subsets of {0,1,2}^4 by Burnside's lemma.

Python 3.10 or later. Run python3 -I burnside.py. No third-party modules or
data files. The group action allows coordinate permutations and separate
digit permutations in each coordinate. Counts concern one suffix set only.
"""
from collections import Counter
from itertools import permutations, product
from math import comb, factorial


def cycle_type(image):
    """Cycle lengths of a permutation of the 81 words."""
    seen = set()
    cycles = []
    for start in range(len(image)):
        if start in seen:
            continue
        i, length = start, 0
        while i not in seen:
            seen.add(i)
            i = image[i]
            length += 1
        if i != start:
            raise ValueError("Map is not a permutation")
        cycles.append(length)
    return tuple(sorted(cycles))


def fixed_subsets(cycles, limit):
    """Coefficients of product (1 + x^length) through degree limit."""
    coeff = [1] + [0] * limit
    for length in cycles:
        for k in range(limit, length - 1, -1):
            coeff[k] += coeff[k - length]
    return coeff


def counts(limit=5):
    words = list(product(range(3), repeat=4))
    idx = {word: i for i, word in enumerate(words)}
    types = Counter()
    for order in permutations(range(4)):
        inputs = [tuple(w[j] for j in order) for w in words]
        for a, b, c, d in product(permutations(range(3)), repeat=4):
            image = [idx[a[i], b[j], c[k], d[l]] for i, j, k, l in inputs]
            types[cycle_type(image)] += 1

    size = factorial(4) * factorial(3)**4
    if sum(types.values()) != size or types[(1,) * 81] != 1:
        raise ValueError("Check the group or identity multiplicity")
    totals = [0] * (limit + 1)
    for cycles, mult in types.items():
        for k, count in enumerate(fixed_subsets(cycles, limit)):
            totals[k] += mult * count
    print("Group order", size, "cycle types", len(types))
    print("k  labelled subsets  sum of fixed counts  orbits")
    for k, total in enumerate(totals):
        quotient, remainder = divmod(total, size)
        if remainder:
            raise ValueError("Nonintegral orbit count")
        print(k, comb(81, k), total, quotient)


if __name__ == "__main__":
    counts()

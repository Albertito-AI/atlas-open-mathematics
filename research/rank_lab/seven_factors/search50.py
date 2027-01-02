"""Replay the bounded search for a seven-factor support over the binary field.

Run python3 -I search50.py on CPython 3.12. No files, packages or network
are required. The output uses zero-based omitted-digit labels. Replay the
integer minors separately to check the claim over arbitrary fields.
"""

from functools import lru_cache
from itertools import product
from random import Random


# First five-factor example in omission order, with 190 taken out.
BASE = (18, 31, 56, 60, 76, 82, 84, 92, 129, 133, 152, 178, 195, 203, 226, 242)
X, Y = 191, 209
WORDS = tuple(product(range(3), repeat=5))
N = len(WORDS)
SEED = 67


def transform(rng):
    """Relabel BASE by a coordinate and digit permutation fixing X and Y."""
    # Randomising the order here preserves the discovery run's random stream.
    x, y = (Y, X) if rng.randrange(2) else (X, Y)
    u, v = WORDS[x], WORDS[y]
    same = [i for i in range(5) if u[i] == v[i]]
    different = [i for i in range(5) if u[i] != v[i]]
    rng.shuffle(same)
    rng.shuffle(different)
    source = [(same if u[i] == v[i] else different).pop() for i in range(5)]

    maps = []
    for i, j in enumerate(source):
        digits = [-1, -1, -1]
        digits[u[j]] = u[i]
        digits[v[j]] = v[i]
        available = [a for a in range(3) if a not in digits]
        rng.shuffle(available)
        for a in range(3):
            if digits[a] == -1:
                digits[a] = available.pop()
        maps.append(digits)

    def image(label):
        value = 0
        for j, digits in zip(source, maps):
            value = 3 * value + digits[WORDS[label][j]]
        return value

    if image(X) != X or image(Y) != Y:
        raise ArithmeticError("The two fixed words moved")
    return tuple(sorted(map(image, BASE)))


@lru_cache(maxsize=None)
def entries(label, length):
    """Binary nonzero entries of one tile, as (row, one-bit mask) pairs."""
    digits = [(label // 3**i) % 3 for i in reversed(range(length))]
    choices = [tuple(d for d in range(3) if d != a) for a in digits]
    result = []
    for word in product(*choices):
        row = col = 0
        for r, a in zip(word, digits):
            row = 3 * row + r
            col = 3 * col + (3 - r - a)
        result.append((row, 1 << col))
    return tuple(result)


def matrix(labels, length=5):
    rows = [0] * 3**length
    for t in labels:
        for row, bit in entries(t, length):
            rows[row] ^= bit
    return rows


def rank(rows):
    """Gaussian elimination over F_2 with one integer per row."""
    pivots = {}
    for row in rows:
        while row:
            i = row.bit_length()
            if i not in pivots:
                pivots[i] = row
                break
            row ^= pivots[i]
    return len(pivots)


def search():
    rng = Random(SEED)
    family = sorted({transform(rng) for _ in range(5000)})
    print("Seed", SEED, "distinct transformed supports", len(family))
    matrices = [matrix(s) for s in family]
    e, f = matrix([X]), matrix([Y])

    for step in range(10000):
        j, k = rng.sample(range(len(family)), 2)
        a, b = matrices[j], matrices[k]
        # Rows ending in 20,10 connect only to columns ending in 02,01.
        # In this order the binary rectangle has block rows [a e], [f b].
        # A singular rectangle and its transpose cost at least two ranks.
        rectangle = [left | (right << N) for left, right in zip(a + f, e + b)]
        if rank(rectangle) != 2 * N:
            continue

        groups = ((BASE, 0), (family[j], 4), (family[k], 8), ((X,), 5), ((Y,), 7))
        labels = sorted(9 * t + suffix for group, suffix in groups for t in group)
        if len(labels) != 50 or len(set(labels)) != 50:
            raise ArithmeticError("Expected 50 distinct terms")
        if rank(matrix(labels, 7)) == 2186:
            print("Zero-based trial", step, "binary rank", 2186)
            print("Labels", *labels)
            return

    raise ArithmeticError("No witness in the bounded search")


if __name__ == "__main__":
    search()

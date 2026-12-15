"""Verify three 17-term constructions by 121 forced eliminations each.

Only Python's standard library is needed. Run python3 seventeen.py.
All tile labels are base-three pair ordinals, not omitted-digit labels.
"""

from collections import Counter
from itertools import product


SUPPORTS = (
    (0, 16, 39, 47, 52, 64, 90, 109, 113, 150, 158, 160, 166, 182, 186, 211, 224),
    (0, 40, 58, 65, 69, 91, 93, 101, 111, 115, 161, 187, 199, 204, 212, 224, 235),
    (0, 11, 33, 44, 46, 93, 112, 143, 144, 158, 160, 170, 178, 180, 203, 220, 237),
)
PAIRS = ((0, 1), (0, 2), (1, 2))
WORDS = tuple(product(range(3), repeat=5))


def verify(terms):
    if len(terms) != 17 or len(set(terms)) != 17 or not all(0 <= t < 243 for t in terms):
        raise ValueError("The support must contain 17 distinct ordinals in 0..242.")
    # Expand each Kronecker product one nonzero entry at a time.
    rows = [dict() for _ in WORDS]
    for t in terms:
        choices = [PAIRS[d] for d in WORDS[t]]
        for bits in product((0, 1), repeat=5):
            i = j = 0
            for pair, b in zip(choices, bits):
                i = 3*i + pair[b]
                j = 3*j + pair[1-b]
            if i == j or j in rows[i]:
                raise ValueError("Diagonal entry or overlapping tiles")
            rows[i][j] = (t, (-1)**sum(bits))
    for i, row in enumerate(rows):
        for j, (t, sign) in row.items():
            if rows[j].get(i) != (t, -sign):
                raise ValueError("Failed skew-symmetry check")
    print("Pair ordinals:", *terms)
    print("Step  Leaf  Neighbour  Tile  Sign")
    live = set(range(242))  # Delete row and column 242.
    powers = Counter()
    for step in range(1, 122):
        for i in sorted(live):
            neighbours = live.intersection(rows[i])
            if len(neighbours) == 1:
                j = neighbours.pop()
                t, sign = rows[i][j]
                powers[t] += 2
                live.remove(i)
                live.remove(j)
                print(f"{step:4} {i:5} {j:10} {t:5} {sign:5}")
                break
        else:
            raise ValueError(f"No forced pair at step {step}")
    if live or sum(powers.values()) != 242:
        raise ValueError("Incomplete elimination")
    print("Exponents in the same order:", *(powers[t] for t in terms))
    print("All coefficients +1 give determinant 1.")
    print("Arbitrary nonzero coefficients give a nonzero determinant.")


if __name__ == "__main__":
    for support in SUPPORTS:
        verify(support)

"""Tan Rank Lab, local-trade-A-v1. Python 3.10+. Run python3 -I trade.py.

Uses only the definitions and support A. No data files or network access.
A tile is labelled by five pair ordinals, most significant digit first.
"""
from collections import Counter
from itertools import combinations, product
from math import comb

S = {0, 16, 39, 47, 52, 64, 90, 109, 113, 150, 158, 160, 166, 182, 186, 211, 224}
U = set(range(243))
WORDS = list(product(range(3), repeat=5))
PAIRS = ((0, 1), (0, 2), (1, 2))


def edges(t):
    """Return row -> column by choosing a direction for each of five pairs."""
    out = {}
    for bits in product((0, 1), repeat=5):
        r = c = 0
        for label, bit in zip(WORDS[t], bits):
            pair = PAIRS[label]
            r, c = 3*r + pair[bit], 3*c + pair[1-bit]
        out[r] = c
    if len(out) != 32 or any(out[c] != r or r == c for r, c in out.items()):
        raise ValueError("Invalid tile")
    return out


def check():
    graph = [edges(t) for t in range(243)]
    seen = set()
    counts = Counter()
    exceptions = []
    # Removing one allows no insertion. Removing two allows one outside S.
    for k in (1, 2):
        for gone in combinations(sorted(S), k):
            kept = S.difference(gone)
            holes = U.difference(*(graph[t] for t in kept))
            for new in combinations(sorted(U - S), k - 1):
                support = frozenset(kept.union(new))
                if (len(support) != 16 or len(support & S) < 15 or support in seen):
                    raise ValueError("Invalid or repeated support")
                seen.add(support)
                missing = holes.difference(*(graph[t] for t in new))
                counts[len(missing)] += 1
                if len(missing) >= 2:
                    continue
                if not missing:
                    raise ValueError(("All rows covered", gone, new))
                # One zero row. Find two other rows confined to the same column.
                owner = {}
                for r in sorted(U - missing):
                    cols = {graph[t][r] for t in support if r in graph[t]}
                    if len(cols) == 1:
                        c, = cols
                        if c in owner:
                            exceptions.append((gone, new, min(missing), owner[c], r, c))
                            break
                        owner[c] = r
                else:
                    raise ValueError(("Could not certify this case", gone, new))
    expected = [0, 3, 48, 459, 1948, 4689, 7531, 7452, 4739, 2232, 920, 559, 173]
    if len(seen) != 17 + comb(17, 2)*226 or counts != Counter(dict(enumerate(expected))):
        raise ValueError(("Recheck histogram", counts))
    print("Distinct supports", len(seen))
    print("Counts for 0 through 12 empty rows", *(counts[i] for i in range(13)))
    print("Removed, added, empty row, two rows, sole column")
    for row in exceptions:
        print(*row)


if __name__ == "__main__":
    check()

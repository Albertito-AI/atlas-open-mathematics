"""Verify the eight-tile slice obstruction by a fresh enumeration in Python 3.10+."""
from collections import defaultdict, Counter
from itertools import combinations, combinations_with_replacement, product

def touches(tile, row):
    return all(x != y for x, y in zip(tile, row))

def col(tile, row):
    return tuple(3-x-y for x, y in zip(tile, row))

def prove():
    triple = list(product(range(3), repeat=3))
    quad = list(product(range(3), repeat=4))
    masks = {t: sum(1 << i for i, r in enumerate(triple) if touches(t, r))
             for t in triple}

    def missing(tiles):
        seen = 0
        for t in tiles:
            seen |= masks[t]
        return 27 - seen.bit_count()

    # Two groups have size 3 and the remaining (marked) group has size 2.
    # Each 3+2 slice must have five distinct tails by the coverage bound.
    groups = defaultdict(list)
    counts = Counter()
    for five in combinations(triple, 5):
        miss = missing(five)
        if miss <= 1:
            counts[miss] += 1
            for c in combinations(five, 2):
                a = tuple(t for t in five if t not in c)
                groups[c].append((a, miss))
    print("Three-digit five-sets, full and one short:", counts[0], counts[1])
    tested = fully_covered = 0
    minimum = 82
    for c, records in groups.items():
        for (a, ma), (b, mb) in combinations_with_replacement(records, 2):
            # A and B can share tails. Interchanging them is a label change.
            miss = ma + mb + missing(a+b)
            if miss > 1:
                continue
            tested += 1
            fully_covered += (miss == 0)
            tiles = [(d,) + t for d, part in enumerate((a, b, c)) for t in part]
            forced = Counter()
            for r in quad:
                hit = [t for t in tiles if touches(t, r)]
                if len(hit) == 1:
                    forced[col(hit[0], r)] += 1
            multiplicity = max(forced.values(), default=0)
            minimum = min(minimum, multiplicity)
            if multiplicity < 4:
                raise ValueError(("Four-row obstruction failed", tiles))
    print("Unordered retained cases, fully covered:", tested, fully_covered)
    print("Minimum of the largest forced-column multiplicity:", minimum)
    if tested == 0:
        raise ValueError("Empty enumeration")

if __name__ == "__main__":
    prove()

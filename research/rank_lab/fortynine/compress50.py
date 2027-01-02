"""Which 49-word covers can retain at least 47 words of the earlier list?

Standalone Python 3.10+. Source labels are copied from
../seven_factors/search50.txt in zero-based omission order.
"""
from itertools import combinations, product
from math import comb

ORIGINAL = (
    17, 22, 31, 62, 107, 162, 229, 279, 310, 368,
    504, 540, 652, 656, 684, 738, 756, 828, 859, 863,
    1070, 1161, 1174, 1187, 1192, 1197, 1228, 1241, 1250, 1273,
    1318, 1368, 1448, 1552, 1602, 1664, 1669, 1682, 1724, 1732,
    1736, 1755, 1827, 1858, 1862, 1888, 2015, 2034, 2065, 2178,
)
N = 3**7
ALL = (1 << N) - 1


def indices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask -= bit


def neighbours(word):
    """A word touches a row iff the row touches the word."""
    mask = 0
    for row in product(*[[x for x in range(3) if x != d] for d in word]):
        label = 0
        for digit in row:
            label = 3*label + digit
        mask |= 1 << label
    if mask.bit_count() != 128:
        raise ValueError("Invalid row count")
    return mask


TOUCH = tuple(neighbours(word) for word in product(range(3), repeat=7))


def uncovered(terms):
    gaps = ALL
    for t in terms:
        gaps &= ~TOUCH[t]
    return gaps


def common(gaps, pool):
    """All eligible words that touch every row in gaps."""
    for row in indices(gaps):
        pool &= TOUCH[row]
        if not pool:
            break
    return pool


def repairs(gaps, count, pool):
    if not gaps:
        raise ValueError("Unexpected cover before adding terms")
    if count == 0:
        return []
    if count == 1:
        return [(t,) for t in indices(common(gaps, pool))]
    # Some new word x must touch the least gap. Every remaining gap
    # must be covered by the other new word y. Deduplicate unordered pairs.
    first = (gaps & -gaps).bit_length() - 1
    pairs = set()
    for x in indices(TOUCH[first] & pool):
        rest = gaps & ~TOUCH[x]
        for y in indices(common(rest, pool ^ (1 << x))):
            pairs.add(tuple(sorted((x, y))))
    return sorted(pairs)


def collision(terms):
    if len(terms) != 49 or uncovered(terms):
        raise ValueError("Expected a 49-word cover")
    support = sum(1 << t for t in terms)
    seen = {}
    for row, mask in enumerate(TOUCH):
        hits = support & mask
        if hits.bit_count() == 1:
            term = hits.bit_length() - 1
            # In each position the row, term and column digits sum to 3.
            col = 3*(N-1)//2 - row - term
            if col in seen:
                return seen[col], row, col
            seen[col] = row
    raise ValueError("Cover has no singleton collision")


def main():
    if (len(ORIGINAL) != 50 or tuple(sorted(set(ORIGINAL))) != ORIGINAL
            or any(type(t) is not int or not 0 <= t < N for t in ORIGINAL)
            or uncovered(ORIGINAL)):
        raise ValueError("Invalid original support")
    pool = ALL ^ sum(1 << t for t in ORIGINAL)
    for removed, expected in ((1, 0), (2, 0), (3, 6)):
        cases = covers = 0
        for drop in combinations(ORIGINAL, removed):
            cases += 1
            keep = set(ORIGINAL).difference(drop)
            for add in repairs(uncovered(keep), removed-1, pool):
                covers += 1
                i, j, c = collision(keep.union(add))
                print("Remove", drop, "add", add, "singleton rows", i, j, "column", c)
        print("Removed", removed, "cases", cases, "covers", covers, "collisions", covers)
        if cases != comb(50, removed) or covers != expected:
            raise ValueError("Unexpected counts")


if __name__ == "__main__":
    main()

"""Reproduce the bounded local search behind recheck.py.

Run python3 -B shrink_search.py from the folder containing recheck.py.
Only the Python standard library is required. The determinant target is +1
in these fixed row and column conventions. The search ignores larger odd
determinants and powers of two. A failed search cannot prove minimality.
"""
from itertools import combinations
from recheck import SEED, check, entries, principal_det


def binary_rank(rows):
    """Gaussian elimination over F_2, one bit per entry."""
    pivots = {}
    for row in rows:
        while row:
            i = row.bit_length()
            if i not in pivots:
                pivots[i] = row
                break
            row ^= pivots[i]
    return len(pivots)


def find_sign(order, tiles):
    """Return one sign choice or None, testing zero or one minus sign."""
    deleted = {242 - min(order)}
    weights = dict.fromkeys(order, 1)
    for neg in [None] + order:
        if neg is not None:
            weights[neg] = -1
        if principal_det(tiles, weights, deleted) == 1:
            return weights
        if neg is not None:
            weights[neg] = 1
    return None


def swap(order, tiles, masks):
    def toggle(t):
        for i, value in masks[t]:
            rows[i] ^= value

    rows = [0] * len(tiles)
    for t in order:
        toggle(t)
    proposals = survivors = 0
    for i, j in combinations(order, 2):
        toggle(i)
        toggle(j)
        for k in range(len(tiles)):
            if k in order:
                continue
            proposals += 1
            toggle(k)
            # All signs coincide modulo two. A determinant of one must
            # remain nonzero in F_2. A rank below 242 excludes every sign.
            if binary_rank(rows) == 242:
                survivors += 1
                candidate = [t for t in order if t not in (i, j)] + [k]
                weights = find_sign(candidate, tiles)
                print(f"Proposal {proposals}. Remove {i}, {j}. Add {k}. "
                      f"Unit minor found {weights is not None}.", flush=True)
                if weights is not None:
                    return candidate, weights
            toggle(k)
        toggle(i)
        toggle(j)
    print(f"Exhausted {proposals} proposals. "
          f"Rank 242 modulo two in {survivors} cases.")
    return None


def main():
    tiles = entries(5)
    masks = [[(i, 1 << j) for i, j in tile] for tile in tiles]
    order = [t for t in SEED if t != 88]
    weights = find_sign(order, tiles)
    check(weights is not None, "starting sign")
    while True:
        print(f"Terms {len(order)}. Delete row and column {242-min(order)}. "
              f"Negate {[t for t in order if weights[t] < 0]}.", flush=True)
        outcome = swap(order, tiles, masks)
        if outcome is None:
            break
        order, weights = outcome
    print(f"Final support {sorted(order)}")


if __name__ == "__main__":
    main()

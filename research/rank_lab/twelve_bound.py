"""Why twelve elementary tiles cannot give rank 242 on five copies.

Run python3 -B twelve_bound.py beside recheck.py. This finite supporting
calculation uses no fitted coefficients. Its upper bounds are necessary
conditions on the support of a matrix and hold for all scalar weights.

A tile touches a word if all corresponding digits avoid its omissions.
Tile numbers here use the order 01, 02, 12, whose omission digits are 2, 1, 0.
A board missing at most one row needs at least 3 tiles in two dimensions
(two squares cover at most seven cells). In m dimensions, slicing by the
first digit produces three boards of dimension m-1, each again missing at
most one row, and each tile occurs in exactly two slices. The successive
lower bounds are ceil(3*3/2)=5, ceil(3*5/2)=8 and ceil(3*8/2)=12.

A complete four-dimensional cover of size 8 has first tile digits occurring
3, 3 and 2 times in some order, because each slice needs at least 5 tiles.
The two five-tile slices must be complete, with distinct projected tiles
within each slice by the same lower bound. The two shared tiles need not
be the entire intersection of those projections. Try all two-element
subsets of the intersection. Require the third slice to be complete.

For twelve tiles in five dimensions all three first-digit frequencies
must equal 4. At least two of the projected 8-tile families cover all 81
rows of their slice. Again each has distinct projections. Try all shared
four-element subsets and require the third slice to cover at least 80
rows. The two full slices can be interchanged by permuting the first
digit. This preserves the row-column matching size. Identical projected
families cannot work since the third slice then has only four distinct
projections. Therefore unordered distinct pairs suffice at this stage.

Any nonzero minor requires a matching of its order between rows and
columns. None of the resulting candidate supports match 242 rows.
"""
from collections import Counter
from itertools import combinations, product

from recheck import check, entries, matching


def words(dim):
    return list(product(range(3), repeat=dim))


def row_masks(dim):
    grid = words(dim)
    return {tile: sum(1 << i for i, row in enumerate(grid)
                      if all(a + b != 2 for a, b in zip(tile, row)))
            for tile in grid}


def covered(support, masks):
    bits = 0
    for tile in support:
        bits |= masks[tile]
    return bits.bit_count()


def combine(pairs, shared_count, masks, threshold):
    for a, b in pairs:
        for common in combinations(a & b, shared_count):
            c = set(common)
            if covered((a-c) | (b-c), masks) >= threshold:
                yield {(d,) + w for d, group in enumerate((a-c, b-c, c))
                       for w in group}


def main():
    m3 = row_masks(3)
    triples = [set(x) for x in combinations(words(3), 5)
               if covered(x, m3) == 27]
    check(len(triples) == 54, "complete covers of dimension three")
    eights = []
    for cover in combine(product(triples, repeat=2), 2, m3, 27):
        for shift in range(3):
            eights.append({((x[0] + shift) % 3,) + x[1:] for x in cover})
    check(len(eights) == len(set(map(frozenset, eights))) == 972,
          "complete covers of dimension four")
    m4 = row_masks(4)
    tiles = dict(zip(words(5), entries(5), strict=True))
    counts = Counter()
    for cover in combine(combinations(eights, 2), 4, m4, 80):
        neighbours = {}
        for tile in cover:
            for i, j in tiles[tile]:
                neighbours.setdefault(i, []).append(j)
        check(len(cover) == 12 and len(neighbours) >= 242, "support size")
        singles = [cols[0] for cols in neighbours.values() if len(cols) == 1]
        check(len(singles) == 132 and len(set(singles)) == 96,
              "unexpected singleton row profile")
        counts[matching(neighbours)] += 1
    check(counts == {192: 3888}, "unexpected matching sizes")
    print("Complete five-tile covers of the three-copy board", len(triples))
    print("Complete eight-tile covers of the four-copy board", len(eights))
    print("Twelve-tile cases after fixing first-digit slice order", sum(counts.values()))
    print("Every case has 132 singleton rows using 96 columns.")
    print("Maximum row-column matching size", max(counts))
    print("At least 13 fixed-basis terms are needed for rank 242.")


if __name__ == "__main__":
    main()

"""An alternate check of the three- and five-copy examples in Tan Rank Lab.

Run python3 -B recheck.py with Python 3.10 or later. All matrices use the
three-dimensional elementary basis ordered by 01, 02, 12. The code uses
only the standard library and takes no inputs from the discovery programme.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product


def check(test, message):
    if not test:
        raise ArithmeticError(message)


def entries(depth):
    """Read every possible nonzero entry, assigning it to its unique tile."""
    words = list(product(range(3), repeat=depth))
    tiles = [dict() for _ in words]
    for i, row in enumerate(words):
        for j, col in enumerate(words):
            if i >= j:
                continue
            t = 0
            sign = 1
            for a, b in zip(row, col):
                if a == b:
                    break
                # On unequal digits, a + b - 1 is 0, 1, 2 for 01, 02, 12.
                t = 3*t + a + b - 1
                if a > b:
                    sign *= -1
            else:
                tiles[t][i, j] = sign
                tiles[t][j, i] = sign * (-1)**depth
    check(all(len(tile) == 2**depth for tile in tiles), "incomplete tile")
    return tiles


def matching(neighbours):
    """Maximum cardinality of a row-column matching by augmenting paths."""
    owner = {}

    def visit(i, seen):
        for j in neighbours[i]:
            if j in seen:
                continue
            seen.add(j)
            if j not in owner or visit(owner[j], seen):
                owner[j] = i
                return True
        return False

    return sum(visit(i, set()) for i in neighbours)


def four_tile_bound(tiles):
    # A nonzero k-minor has a nonzero permutation term, hence k disjoint
    # row-column pairs. The matching size bounds rank for arbitrary weights.
    counts = Counter()
    for choice in combinations(tiles, 4):
        neighbours = {}
        for tile in choice:
            for i, j in tile:
                neighbours.setdefault(i, []).append(j)
        counts[len(neighbours), matching(neighbours)] += 1
    check(sum(counts.values()) == 17550, "coverage")
    check(max(k for _, k in counts) < 24, "upper bound")
    check(sum(n for (r, _), n in counts.items() if r >= 24) == 216, "row count")
    print("Four distinct tiles, all 17,550 supports")
    print("Covered rows, maximum matching, number of supports")
    for (r, k), n in sorted(counts.items()):
        print(r, k, n)


def principal_det(tiles, weights, delete):
    """Exact determinant by sparse alternating two-coordinate elimination.

    All row/column permutations act simultaneously. For pivot c=A[i,j],
    the determinant is c^2 times the determinant of the Schur complement.
    """
    rows = {i: {} for i in range(len(tiles)) if i not in delete}
    for t, weight in weights.items():
        for (i, j), a in tiles[t].items():
            if i in rows and j in rows:
                rows[i][j] = Fraction(a*weight)
    check(all(i != j and rows[j][i] == -a
              for i in rows for j, a in rows[i].items()), "skew symmetry")
    ans = Fraction(1)
    while rows:
        i = min(rows, key=lambda x: len(rows[x]))
        if not rows[i]:
            return 0
        j = min(rows[i], key=lambda x: len(rows[x]))
        p, q = rows.pop(i), rows.pop(j)
        c = p.pop(j)
        del q[i]
        ans *= c*c
        for x in p:
            del rows[x][i]
        for y in q:
            del rows[y][j]
        for x, u in p.items():
            for y, v in q.items():
                if x == y:
                    continue
                value = rows[x].get(y, 0) - u*v/c
                if value:
                    rows[x][y], rows[y][x] = value, -value
                else:
                    rows[x].pop(y, None)
                    rows[y].pop(x, None)
    check(ans.denominator == 1, "nonintegral determinant")
    return ans.numerator


def verify(tiles, terms, delete, expected):
    value = principal_det(tiles, dict.fromkeys(terms, 1), delete)
    print(f"{len(terms)} terms {terms}")
    print(f"Deleted {sorted(delete)}. Principal determinant {value}.")
    check(value == expected, "determinant")


FIVE = [0, 7, 13, 15, 20]
SEED = [0, 16, 24, 49, 55, 66, 80, 83, 88, 92, 108, 114, 126,
        129, 135, 147, 151, 155, 166, 182, 184, 204, 205, 206, 218, 224, 228]



# A descent through shorter supports. Within each step, remove the two
# specified tiles, insert a new tile, reset weights to +1, then negate one.
# The first step is just one deletion. No optimality assertion is made.
# The count is the ordinal of the winning swap in the *ordered* search.
PATH = [
    ((88,), None, 16, None),
    ((0, 66), 3, 55, 871),
    ((24, 108), 0, 80, 6323),
    ((83, 206), 47, 55, 21726),
    ((92, 126), 119, 55, 18371),
    ((135, 218), 154, 16, 26441),
]


def shrink(tiles):
    order = SEED[:]
    for removed, added, flip, step in PATH:
        if step is not None:
            swaps = ((pair, candidate) for pair in combinations(order, 2)
                     for candidate in range(len(tiles)) if candidate not in order)
            for index, proposal in enumerate(swaps, start=1):
                if index == step:
                    check(proposal == (removed, added), "proposal sequence")
                    break
            else:
                raise ArithmeticError("proposal index")
        order = [t for t in order if t not in removed]
        if added is not None:
            order.append(added)
        check(flip in order, "missing tile")
        delete = 242 - min(order)
        w = dict.fromkeys(order, 1)
        plain = principal_det(tiles, w, {delete})
        w[flip] = -1
        signed = principal_det(tiles, w, {delete})
        print(f"{len(w)} terms. Omit {removed}, add {added}, proposal {step}.")
        print(f"Delete row and column {delete}. All positive gives {plain}.")
        print(f"Negate only tile {flip}. Determinant {signed}.")
        check(signed == 1, "unexpected determinant")
    print(f"Final support {sorted(order)}")


def main():
    small = entries(3)
    four_tile_bound(small)
    verify(small, FIVE, {6, 16, 17}, 1)
    large = entries(5)
    verify(large, SEED, {242}, 1)
    verify(large, [x for x in SEED if x != 88], {242}, 9)
    shrink(large)


if __name__ == "__main__":
    main()

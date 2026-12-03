"""Packed binary certificates for odd powers of the skew-matrix space."""

from itertools import product


def row_options(width):
    """List (column, word) pairs with unequal local indices at every site."""
    options = []
    for row in product(range(3), repeat=width):
        choices = [tuple(b for b in range(3) if b != a) for a in row]
        pairs = []
        for col in product(*choices):
            column = word = 0
            for a, b in zip(row, col):
                column = 3 * column + b
                word = 3 * word + a + b - 1
            pairs.append((column, word))
        options.append(pairs)
    return options


def parity_rows(copies, power=7):
    """Pack the integer tensor modulo two; bit j of row i is entry (i,j)."""
    left = copies // 2
    right = copies - left
    prefixes = row_options(left)
    suffixes = row_options(right)
    width = 3**right
    coefficients = [pow(j, power, 251) % 2 for j in range(1, 3**copies + 1)]
    tails = []
    for start in range(0, len(coefficients), width):
        tails.append([sum(1 << col for col, index in row if coefficients[start + index])
                      for row in suffixes])
    return [sum(tails[word][suffix] << (col * width) for col, word in prefix)
            for prefix in prefixes for suffix in range(width)]


def binary_pivots(rows, columns, panel=8):
    """Return pivot columns over F2, using tables of row combinations per panel."""
    if panel < 1 or panel > 10:
        raise ValueError("Panel width must be between 1 and 10")
    work = rows
    pivots = []
    for start in range(0, columns, panel):
        width = min(panel, columns - start)
        mask = (1 << width) - 1
        basis = {}
        chosen = set()
        for i, row in enumerate(work):
            value = row
            bits = value & mask
            while bits:
                flag = bits & -bits
                if flag not in basis:
                    basis[flag] = value
                    chosen.add(i)
                    break
                value ^= basis[flag]
                bits = value & mask
            if len(basis) == width:
                break
        # Clear the other pivot coordinates before indexing combinations by a mask.
        for flag in sorted(basis, reverse=True):
            for lower in basis:
                if lower < flag and basis[lower] & flag:
                    basis[lower] ^= basis[flag]
        table = [0] * (1 << width)
        for bits in range(1, len(table)):
            flag = bits & -bits
            table[bits] = table[bits ^ flag] ^ basis.get(flag, 0)
        pivots.extend(start + f.bit_length() - 1 for f in sorted(basis))
        work = [(row ^ table[row & mask]) >> width for i, row in enumerate(work)
                if i not in chosen]
        if not work:
            break
    return pivots


def rank_record(copies, power):
    size = 3**copies
    pivots = binary_pivots(parity_rows(copies, power), size)
    record = {"copies": copies, "power": power, "dimension": size, "rank_mod_2": len(pivots)}
    if len(pivots) == size - 1:
        # For an alternating form of corank one the pivot coordinate subspace
        # complements the radical. Its restricted form is nondegenerate.
        record["omit_coordinate_for_odd_principal_minor"] = next(
            iter(set(range(size)).difference(pivots))
        )
    return record


def rank_mod_three(matrix):
    rows = [[v % 3 for v in row] for row in matrix]
    rank = 0
    for column in range(len(rows[0])):
        pivot = next((i for i in range(rank, len(rows)) if rows[i][column]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        inv = pow(rows[rank][column], -1, 3)
        for i in range(rank + 1, len(rows)):
            mul = rows[i][column] * inv
            rows[i] = [(x - mul*y) % 3 for x, y in zip(rows[i], rows[rank])]
        rank += 1
    return rank


def two_layer_rank(pairs):
    matrix = [[0] * 9 for _ in range(9)]
    for a, b in pairs:
        entries = ((a, b, 1), (b, a, -1))
        for (i, j, s), (k, l, t) in product(entries, repeat=2):
            matrix[3*i+k][3*j+l] += s*t
    return rank_mod_three(matrix)


def r06(large=False):
    profiles = [rank_record(n, p) for n in (3, 5, 7) for p in (3, 5, 7, 11)]
    if large:
        profiles.extend(rank_record(9, p) for p in (7, 3))
    return {
        "field": "F2, for integer coefficients j^power mod 251",
        "profiles": profiles,
        "mutation": {
            "change": "Replace the correlated two-layer sum by one product term, measured over F3",
            "oracle": 9,
            "control": two_layer_rank(((0, 1), (0, 2), (1, 2))),
            "mutant": two_layer_rank(((0, 1),)),
        },
    }

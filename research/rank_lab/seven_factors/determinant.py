"""Second check for 50 terms. Standard library only, integer operations."""
from itertools import product
from math import gcd

SUPPORT = (
    17, 22, 31, 62, 107, 162, 229, 279, 310, 368,
    504, 540, 652, 656, 684, 738, 756, 828, 859, 863,
    1070, 1161, 1174, 1187, 1192, 1197, 1228, 1241, 1250, 1273,
    1318, 1368, 1448, 1552, 1602, 1664, 1669, 1682, 1724, 1732,
    1736, 1755, 1827, 1858, 1862, 1888, 2015, 2034, 2065, 2178,
)
N = 2187
OMIT = 17


def build(negative):
    """Enumerate by row and omission word, independent of tile expansion."""
    words = list(product(range(3), repeat=7))
    rows = {}
    for i, row in enumerate(words):
        if i == OMIT:
            continue
        rows[i] = {}
        for t in SUPPORT:
            col = 0
            sign = -1 if negative == t else 1
            for r, m in zip(row, words[t]):
                if r == m:
                    break
                x = 3 - r - m
                col = 3*col + x
                if r > x:
                    sign *= -1
            else:
                if col != OMIT:
                    if col in rows[i]:
                        raise ValueError('Overlap between tiles')
                    rows[i][col] = sign
    return rows


def determinant(rows):
    """Magnitude by arbitrary row/column pivots then integer condensation."""
    cols = set(rows)
    while rows:
        # Unsymmetric unit pivots. The row and column labels need not match.
        choice = min(((len(v), i, j) for i, v in rows.items()
                      for j, a in v.items() if abs(a) == 1), default=None)
        if choice is None:
            break
        _, i, j = choice
        v = rows.pop(i)
        pivot = v.pop(j)
        cols.remove(j)
        for row in rows.values():
            mult = pivot * row.pop(j, 0)
            if mult:
                for k, a in v.items():
                    new = row.get(k, 0) - mult*a
                    if new:
                        row[k] = new
                    else:
                        row.pop(k, None)
    print("Residual order", len(rows))
    dense = [[row.get(j, 0) for j in sorted(cols)] for row in rows.values()]
    previous = 1
    for k in range(len(dense)):
        pivot_row = next((i for i in range(k, len(dense)) if dense[i][k]), None)
        if pivot_row is None:
            return 0
        dense[k], dense[pivot_row] = dense[pivot_row], dense[k]
        pivot = dense[k][k]
        for row in dense[k+1:]:
            for j in range(k+1,len(dense)):
                row[j], rem = divmod(pivot*row[j]-row[k]*dense[k][j], previous)
                if rem:
                    raise ValueError('Non-integral Bareiss quotient')
        previous = pivot
    return abs(previous)


if __name__ == '__main__':
    if len(SUPPORT) != 50 or len(set(SUPPORT)) != 50 or not all(0 <= t < N for t in SUPPORT):
        raise ValueError("Check the support")
    if OMIT not in SUPPORT:
        raise ValueError("Check omission and sign indices")
    values = [determinant(build(negative)) for negative in (None, 17)]
    print('Minor determinants', *values, 'gcd', gcd(*values))
    if gcd(*values) != 1:
        raise ValueError('Non-coprime determinants')
    if values != [389811818995530689971695162108081**2,
                  3406855407220996079253635933955631**2]:
        raise ValueError("Determinant mismatch")

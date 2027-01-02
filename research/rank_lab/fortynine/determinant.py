"""Check two 49-term supports. Standard library only, integer operations."""
from itertools import product
from math import gcd

N = 3**7
A = (
    1, 21, 38, 69, 135, 193, 215, 274, 337, 342,
    350, 368, 468, 576, 643, 656, 670, 719, 764, 900,
    918, 967, 1052, 1061, 1116, 1138, 1233, 1241, 1242, 1264,
    1309, 1358, 1368, 1444, 1458, 1498, 1543, 1583, 1619, 1737,
    1773, 1777, 1822, 1863, 1880, 1921, 2006, 2151, 2159,
)
B = (
    11, 25, 139, 190, 234, 249, 311, 344, 387, 445,
    529, 540, 633, 655, 672, 698, 777, 789, 825, 857,
    949, 968, 1051, 1084, 1086, 1097, 1137, 1190, 1225, 1247,
    1286, 1366, 1413, 1463, 1511, 1539, 1630, 1653, 1750, 1766,
    1796, 1834, 1857, 1983, 2032, 2099, 2113, 2128, 2135,
)


def build(support, drop, negative):
    """Enumerate by row and omission word, independent of tile expansion."""
    words = list(product(range(3), repeat=7))
    rows = {}
    for i, row in enumerate(words):
        if i == drop:
            continue
        rows[i] = {}
        for t in support:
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
                if col != drop:
                    if col in rows[i]:
                        raise ValueError('Overlap between tiles')
                    rows[i][col] = sign
    if len(rows) != N-1 or any(i in row or not row for i,row in rows.items()):
        raise ValueError("Unexpected dimension, diagonal entry or zero row")
    for i,row in rows.items():
        if any(rows[j].get(i) != -v for j,v in row.items()):
            raise ValueError("Skew check failed")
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


def verify(name, support, drop, expected):
    if len(support) != 49 or tuple(sorted(set(support))) != support:
        raise ValueError("Expected 49 strictly increasing labels")
    if not all(type(t) is int and 0 <= t < N for t in support) or drop != support[0]:
        raise ValueError("Check label range and deletion index")
    values = []
    for negative in (None, drop):
        value = determinant(build(support, drop, negative))
        if value <= 0:
            raise ValueError("Singular minor")
        print(name, "delete", drop, "negate", negative, "determinant", value)
        values.append(value)
    if values != expected or gcd(*values) != 1:
        raise ValueError("Incorrect determinants or common divisor")
    print(name, "gcd", gcd(*values))


if __name__ == "__main__":
    verify("A", A, 1, [7655847734368162446403619271**2,
                       6159632830654123881932851721**2])
    verify("B", B, 11, [374270823**2, 231667991**2])
    if determinant({0: {1: 3}, 1: {0: -3}}) != 9 or determinant({0: {}}) != 0:
        raise ValueError("Failed control")
    print("Two small controls passed")

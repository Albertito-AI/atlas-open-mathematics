"""Second route. Expand sparse Kronecker products and pivot on alternating pairs.

Python 3.10+, no inputs. Zero-based omission labels. This file reads no
other program or witness file. Determinants are products of squared pivots.
"""
from fractions import Fraction
from math import gcd
from heapq import heapify, heappop, heappush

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


def check(value, expected):
    if value != expected:
        raise ValueError((value, expected))


def matrix(words, n):
    a = [{} for _ in range(3**n)]
    for label, weight in words.items():
        entries = [(0, 0, weight)]
        for k in range(n):
            label, digit = divmod(label, 3)
            i, j = ((1, 2), (0, 2), (0, 1))[digit]
            entries = [(u*3**k+r, v*3**k+c, z*h)
                       for u, v, z in ((i, j, 1), (j, i, -1)) for r, c, h in entries]
        check(label, 0)
        for i, j, z in entries:
            check(j in a[i], False)
            a[i][j] = z
    check(sum(map(len, a)), len(words)*2**n)
    for i, row in enumerate(a):
        for j, v in row.items():
            check(a[j].get(i), -v)
    return a


def binary_rank(a):
    basis = {}
    for row in a:
        r = sum((v % 2) << j for j, v in row.items())
        while r:
            j = r.bit_length() - 1
            if j not in basis:
                basis[j] = r
                break
            r ^= basis[j]
    return len(basis)


def remove(a, i):
    for k in a[i]:
        del a[k][i]
    a[i] = {}


def minor(a, dropped):
    remove(a, dropped)
    queue = [(len(row), i) for i, row in enumerate(a)]
    heapify(queue)
    total = 0
    value = 1
    while queue:
        size, i = heappop(queue)
        if not size or size != len(a[i]):
            continue
        j = min(a[i], key=lambda k: (len(a[k]), k))
        z = a[i][j]
        value *= z
        total += 2
        p, q = a[i].copy(), a[j].copy()
        del p[j], q[i]
        remove(a, i)
        remove(a, j)
        inverse = z if abs(z) == 1 else Fraction(1, z)
        # Both ordered contributions enter through the skew update.
        for k, x in p.items():
            for l, y in q.items():
                if k == l:
                    continue
                v = a[k].get(l, 0) - x*y*inverse
                if v:
                    a[k][l], a[l][k] = v, -v
                else:
                    a[k].pop(l, None)
                    a[l].pop(k, None)
        for k in p.keys() | q.keys():
            heappush(queue, (len(a[k]), k))
    if total != len(a)-1:
        return 0
    check(value.denominator, 1)
    return value.numerator**2


def verify(name, labels, dropped, expected):
    check(len(labels), 49)
    check(len(set(labels)), 49)
    check(all(type(t) is int and 0 <= t < 2187 for t in labels), True)
    check(min(labels), dropped)
    values = []
    for flip in (None, dropped):
        a = matrix({t: -1 if t == flip else 1 for t in labels}, 7)
        check(len(a), 2187)
        check(binary_rank(a), 2186)
        value = minor(a, dropped)
        check(value > 0, True)
        print(name, "delete", dropped, "negate", flip, "binary rank 2186, minor", value)
        values.append(value)
    check(values, expected)
    check(gcd(*values), 1)
    print(name, "gcd", gcd(*values))


if __name__ == "__main__":
    verify("A", A, 1, [58612004531830126018221633677510061660291102247922571441, 37941076608472134776509152685302104198146310735372661841])
    verify("B", B, 11, [140078648949097329, 53670058053976081])
    check(minor(matrix({0: 3}, 1), 0), 9)
    check(minor(matrix({0: 1}, 3), 0), 0)
    print("Two small controls passed")

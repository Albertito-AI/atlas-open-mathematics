"""Second route. Expand sparse Kronecker products and pivot on alternating pairs.

Python 3.10+, no inputs. Zero-based omission labels. This file reads no
other program or witness file. Determinants are products of squared pivots.
"""
from fractions import Fraction
from math import gcd
from heapq import heapify, heappop, heappush

EARLIER = (
    35, 98, 205, 210, 218, 257, 279, 322, 411, 477, 550, 568, 589, 600,
    633, 669, 692, 799, 813, 841, 852, 914, 960, 978, 1031, 1039, 1099,
    1216, 1266, 1269, 1316, 1393, 1415, 1426, 1471, 1488, 1504, 1607,
    1611, 1631, 1682, 1748, 1764, 1790, 1794, 1840, 1882, 1913, 1967,
    2059, 2166
)
WORDS = (
    17, 22, 31, 62, 107, 162, 229, 279, 310, 368,
    504, 540, 652, 656, 684, 738, 756, 828, 859, 863,
    1070, 1161, 1174, 1187, 1192, 1197, 1228, 1241, 1250, 1273,
    1318, 1368, 1448, 1552, 1602, 1664, 1669, 1682, 1724, 1732,
    1736, 1755, 1827, 1858, 1862, 1888, 2015, 2034, 2065, 2178,
)
FIVE = (18, 31, 56, 60, 76, 82, 84, 92, 129, 133, 152, 178, 190, 195, 203, 226, 242)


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


def run():
    check(minor(matrix({t: 1 for t in FIVE}, 5), 242), 1)
    check(len(set(WORDS)), 50)
    values = []
    for neg in (None, 17):
        a = matrix({t: -1 if t == neg else 1 for t in WORDS}, 7)
        check(binary_rank(a), 2186)
        values.append(minor(a, 17))
        print('50 terms, negative label', neg, 'binary rank', 2186, 'minor', values[-1])
    check(values, [389811818995530689971695162108081**2,
                   3406855407220996079253635933955631**2])
    check(gcd(*values), 1)
    check(len(set(EARLIER)), 51)
    values = [minor(matrix({t: -1 if t == neg else 1 for t in EARLIER}, 7), 35)
              for neg in (None, 279)]
    check(values, [7080492407299707**2, 22646715167189117**2])
    print('Earlier 51-term check, determinants', *values)
    check(gcd(*values), 1)
    lift = {9*t+b: 1 for t in FIVE for b in (0, 4, 8)}
    lift.update({511: 1, 77: 1, 1610: -1, 2038: -1})
    check(len(lift), 53)
    a = matrix(lift, 7)
    check(binary_rank(a), 1960)
    check(minor(a, 77), 2**250)
    print('53-term control, binary rank 1960, minor 2^250')
    check(minor(matrix({0: 1}, 3), 0), 0)
    print('Five-factor seed and singular control passed')


if __name__ == '__main__':
    run()

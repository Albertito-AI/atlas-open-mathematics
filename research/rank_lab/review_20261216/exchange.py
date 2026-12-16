"""Seven factors. Keep at least 46 of either list. Omission labels."""
from itertools import combinations, product
from functools import reduce
from operator import or_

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


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def neighbours(w):
    choices = [[x for x in range(3) if x != d] for d in w]
    return sum(1 << sum(x*k for x,k in zip(v, (729,243,81,27,9,3,1)))
               for v in product(*choices))


touch = [neighbours(w) for w in product(range(3),repeat=7)]
all_rows = (1 << N) - 1


def repairs(gap, slots, allowed):
    if not gap:
        yield from combinations(bits(allowed), slots)
    elif slots and gap.bit_count() <= 128*slots:
        if slots == 1:
            for r in bits(gap):
                allowed &= touch[r]
                if not allowed:
                    return
            for t in bits(allowed):
                yield (t,)
        else:
            r = (gap & -gap).bit_length()-1
            for t in bits(allowed & touch[r]):
                allowed ^= 1 << t
                for rest in repairs(gap & ~touch[t], slots-1, allowed):
                    yield (t,) + rest


def collision(s):
    mask = sum(1 << t for t in s)
    seen = {}
    for r, adj in enumerate(touch):
        row = mask & adj
        if not row:
            raise ValueError('uncovered')
        if row.bit_count() == 1:
            c = 3279 - r - (row.bit_length()-1)
            if c in seen:
                return seen[c], r, c
            seen[c] = r


def binary(s):
    pivots = {}
    for i in range(N):
        row = 0
        for t in s:
            if (touch[t] >> i) & 1:
                row |= 1 << (3279-i-t)
        while row:
            k = row.bit_length()
            if k not in pivots:
                pivots[k] = row
                break
            row ^= pivots[k]
    return len(pivots)


for name, base in [('A', A), ('B', B)]:
    if len(set(base)) != 49 or binary(base) != 2186 or collision(base):
        raise ValueError(name)
    allowed = all_rows ^ sum(1 << t for t in base)
    print(name, 'binary 2186')
    for count in (1,2,3):
        cuts = covers = blocked = 0
        for cut in combinations(base,count):
            cuts += 1
            kept = set(base).difference(cut)
            gap = all_rows ^ reduce(or_, (touch[t] for t in kept))
            for add in repairs(gap, count-1, allowed):
                covers += 1
                witness = collision(kept.union(add))
                if covers == 1 or not witness:
                    print('cut', cut, 'add', add, 'collision', witness)
                blocked += bool(witness)
        print('removed', count, 'cuts', cuts, 'covers', covers, 'blocked', blocked)
        if blocked != covers:
            raise ValueError('unresolved, inspect surviving repairs')

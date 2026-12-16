"""Alternative direct enumeration. CPython 3.12, no external files or packages. Run without -O."""
if not __debug__:
    raise RuntimeError('Run without -O')
import random
random.seed(20261216)
from itertools import combinations as comb, product
from collections import Counter
from functools import reduce
from operator import or_

def labels(k):
    return [''.join(z) for z in product('012', repeat=k)]

def matrix(k):
    return [sum((1 << j for j, w in enumerate(labels(k)) if all((i != l for i, l in zip(v, w))))) for v in labels(k)]

def bits(a):
    while a:
        b = a & -a
        yield (b.bit_length() - 1)
        a -= b

def cover(h, m):
    return reduce(or_, [m[i] for i in h], 0)

def conflict(h, m):
    seen = 0
    xx = 0
    for i in h:
        xx |= seen & m[i]
        seen |= m[i]
    assert seen == (1 << len(m)) - 1
    marks = {}
    nbr = [set() for i in h]
    for j, t in enumerate(h):
        for r in bits(m[t] & ~xx):
            c = 3 * (len(m) - 1) // 2 - r - t
            for i in marks.setdefault(c, []):
                nbr[i].add(j)
                nbr[j].add(i)
            marks[c].append(j)
    return nbr

def color(g, S, k=2):
    C = {}

    def rec(S):
        if not S:
            return True
        j = max(S, key=lambda x: (len(g[x] & C.keys()), len(g[x])))
        for c in range(min(k, len(set(C.values())) + 1)):
            if all((C.get(i) != c for i in g[j])):
                C[j] = c
                if rec(S - {j}):
                    return True
                del C[j]
        return False
    return rec(S)
m = matrix(5)

def splits(h):
    g = conflict(h, m)
    return [set(s) for s in comb(range(13), 6) if color(g, set(s)) and color(g, set(range(13)) - set(s))]
H = sorted((int(z, 3) for z in '0101 0110 0222 1122 1201 1210 2000 2011'.split()))
m4 = matrix(4)

def complete(m, need, avail, n):
    if not need:
        yield from comb(bits(avail), n)
        return
    if n == 0 or need.bit_count() > n * 16:
        return
    i = (need & -need).bit_length() - 1
    options = m[i] & avail
    if n == 1:
        for t in bits(options):
            if not need & ~m[t]:
                yield (t,)
        return
    top = 16
    for t in bits(options):
        avail ^= 1 << t
        rest = need & ~m[t]
        if rest.bit_count() <= (n - 1) * top:
            for w in complete(m, rest, avail, n - 1):
                yield ((t,) + w)
a4 = (1 << 81) - 1
from itertools import permutations, combinations_with_replacement
from collections import defaultdict
digits = labels(4)

def cols(h):
    return [''.join(z) for z in zip(*(digits[i] for i in h))]
trans = [str.maketrans('012', ''.join(o)) for o in permutations('012')]

def align(h, t):
    a = cols(h)
    match = [Counter([digits[z][:i] for z in t]) for i in range(1, len(digits[0]) + 1)]

    def rec(pref, maps, avail):
        i = len(maps)
        if i == len(digits[0]):
            yield maps
            return
        for j in avail:
            for tr in trans:
                q = [x + y for x, y in zip(pref, a[j].translate(tr))]
                if Counter(q) == match[i]:
                    yield from rec(q, maps + [(j, tr)], avail - {j})
    yield from rec([''] * len(h), [], set(range(len(digits[0]))))
m3 = matrix(3)
d = defaultdict(list)
s = Counter()
for v in comb(range(27), 5):
    k = 27 - cover(v, m3).bit_count()
    if k > 1:
        continue
    s[k] += 1
    for c in comb(v, 2):
        d[c].append((k, list(set(v) - set(c))))
print(s)
stat = Counter()
for c, arrays in d.items():
    for (i, a), (j, b) in combinations_with_replacement(arrays, 2):
        miss = i + j + 27 - cover(a + b, m3).bit_count()
        if miss > 1:
            continue
        h = a + [27 + t for t in b] + [54 + t for t in c]
        assert cover(h, m4) == a4
        g = conflict(h, m4)
        assert not color(g, set(range(8)))
        assert next(align(h, H), None)
        stat[miss] += 1
print(stat)
digits = labels(5)

def clique(g, n):
    return any((all((j in g[i] for i, j in comb(s, 2))) for s in comb(range(len(g)), n)))
stat = Counter()
for a in comb(H, 4):
    if H[0] not in a:
        continue
    b = sorted(set(H) - set(a))
    gap = a4 ^ cover(a, m4) & cover(b, m4)
    for c in complete(m4, gap, a4, 4):
        h = list(a) + [81 + i for i in b] + [162 + i for i in c]
        g = conflict(h, m)
        stat['covers'] += 1
        assert clique(g, 6)
        stat['6-clique'] += 1
print(stat)
stat = Counter()
keep = []
for k in (4, 5):
    for a in comb(H, k):
        if k == 4 and H[0] not in a:
            continue
        b = sorted(set(H) - set(a))
        gap = a4 ^ cover(a, m4) & cover(b, m4)
        for c in complete(m4, gap, a4, 5):
            h = list(a) + [81 + i for i in b] + [162 + i for i in c]
            g = conflict(h, m)
            stat['covers'] += 1
            if any((all((j in g[i] for i, j in comb(s, 2))) for s in comb(range(13), 5))):
                continue
            keep.append(h)
            stat['no5'] += 1
print(stat)
types = []
counts = Counter()
for h in keep:
    for i, t in enumerate(types):
        if next(align(h, t), None):
            counts[i] += 1
            break
    else:
        counts[len(types)] += 1
        types.append(h)
print(counts, flush=True)

def signature(h):
    return tuple(sorted((tuple(sorted((v.count(y) for y in '012'))) for v in cols(h))))
by = defaultdict(list)
for t in types:
    print('splits', len(splits(t)))
    for subset in splits(t):
        u = [t[i] for i in subset]
        v = sorted(set(t) - set(u))
        by[signature(u)].append((u, v))
print(len(by), sum((len(z) * (len(z) + 1) // 2 for z in by.values())), flush=True)
stat = Counter()
for group in by.values():
    for (u, v), (u2, w) in combinations_with_replacement(group, 2):
        for op in align(u2, u):
            stat['aligned'] += 1
            w1 = [int(''.join((digits[z][j].translate(tr) for j, tr in op)), 3) for z in w]
            if not all((sorted((z.count(i) for i in '012')) == [6, 7, 7] for z in cols(u + v + w1))):
                continue
            stat['balanced'] += 1
            if cover(v + w1, m) != (1 << 243) - 1:
                continue
            raise ValueError((u, v, w1))
print(stat, 'V+W covers 0')
assert stat['balanced'] == 27 and stat['aligned'] == 25230 and (len(types) == 5)

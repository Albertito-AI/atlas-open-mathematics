"""Five factors. Read data only from the pinned last16.js. Python 3.10+."""
from base64 import b64decode
from collections import Counter, defaultdict
from functools import cache
from hashlib import sha256
from itertools import permutations, product
from pathlib import Path
import sys

D = range(3)
words = list(product(D, repeat=5))
maps = defaultdict(list)


def require(condition, issue):
    if not condition:
        raise ValueError(issue)


def make_maps():
    # Every tail minimum contains 0000. Index maps by its preimage.
    digits = list(permutations(D))
    for order in permutations(range(4)):
        for rules in product(digits, repeat=4):
            table = bytes(sum(r[w[j]] * k for j, r, k in zip(order, rules, (27,9,3,1)))
                          for w in product(D, repeat=4))
            maps[table.index(0)].append(table + bytes(175))
    require(len(maps) == 81 and all(len(v) == 384 for v in maps.values()), 'group')


@cache
def minimise(c):
    best, ties = b'\xff', []
    for x in c:
        for table in maps[x]:
            image = bytes(sorted(c.translate(table)))
            if image < best:
                best, ties = image, []
            if image == best:
                ties.append(table)
    return best, ties


def normal(s):
    if s[5] < 81 <= s[6] and s[11] < 162 <= s[12]:
        a, b = sorted((s[:6], bytes(x-81 for x in s[6:12])))
        return a + bytes(x+81 for x in b) + s[12:]
    return s


def images(s):
    slices = []
    for power in (1, 3, 9, 27, 81):
        slices.append([bytes(sorted(x//(3*power)*power + x%power
                                    for x in s if x//power%3 == d)) for d in D])
    balanced = all(sorted(map(len, row)) == [5,5,6] for row in slices)
    for row in slices:
        for a, b, c in permutations(row):
            split = len(a), len(b), len(c)
            if split not in [(7,7,2),(6,7,3),(5,7,4),(6,6,4)] and not (
                    balanced and split == (5,6,5)):
                continue
            best, ties = minimise(c)
            for t in ties:
                yield normal(bytes(sorted(a.translate(t))) +
                             bytes(x+81 for x in sorted(b.translate(t))) +
                             bytes(x+162 for x in best))


def matching(s):
    # Standard augmenting paths. Each column owns at most one row.
    adj = [[] for _ in words]
    for x in s:
        for r in touches[x]:
            adj[r].append(363-r-x)
    owner = {}

    def augment(r, used):
        for c in adj[r]:
            if c in used:
                continue
            used.add(c)
            if c not in owner or augment(owner[c], used):
                owner[c] = r
                return True
        return False

    for r in range(243):
        augment(r, set())
    return len(owner)


touches = [[j for j,v in enumerate(words) if all(a != b for a,b in zip(u,v))]
           for u in words]


def main(path):
    data = Path(path).read_bytes()
    require(sha256(data).hexdigest() ==
            '0112de463630b4aa10e56bc356c7d7570f517e76e397ceb160eab162fafe8888', 'pin')
    packed = data.split(b'const records = `', 1)[1].split(b'`', 1)[0]
    raw = b64decode(b''.join(packed.split()), validate=True)
    records = {normal(raw[i:i+16]) for i in range(0,len(raw),16)}
    require(len(records) == 10373 and len(raw) == 16*len(records), 'count')
    require(all(bytes(sorted(set(s))) == s and max(s)<243 for s in records), 'indices')
    print('Normalised digest', sha256(b''.join(sorted(records))).hexdigest())
    make_maps()
    todo, sizes, bounds = records.copy(), Counter(), Counter()
    mixed = shared = missing = 0
    example = None
    while todo:
        s = min(todo)
        group = set(images(s))
        require(s in group, ('orientation', s.hex()))
        missing += len(group - records)
        require(not ((group & records) - todo), 'split overlap')
        todo -= group
        sizes[len(group)] += 1
        counts = {len({x%81 for x in t}) < 16 for t in group}
        if counts == {True} and example is None:
            example = list(s)
        mixed += len(counts) == 2
        shared += True in counts
        bounds[matching(s)] += 1
    print('Total classes', sum(sizes.values()), 'shared only', shared-mixed)
    print('Shared only example', example)
    require((sum(sizes.values()), shared, mixed, max(bounds)) == (865,136,106,238), 'class mismatch')
    print('Orbit size in file -> classes', sorted(sizes.items()))
    print('Classes containing shared tails', shared, 'mixed', mixed)
    print('Absent images', missing)
    print('Term rank -> classes', sorted(bounds.items()))
    print('Shared-tail records', sum(len({x%81 for x in s})<16 for s in records))
    control = (0,16,39,47,52,64,90,109,113,150,158,160,166,182,186,211,224)
    require(matching([242-x for x in control]) >= 242, 'positive control')
    require(missing == 0 and max(bounds)<242, 'investigate')


if __name__ == '__main__':
    main(sys.argv[1])

"""Check small C orbits by equality partitions; does not check joins.
Usage: python3 -I orbits23.py path/to/split664.txt path/to/sixteen655.txt
Python 3.10+ standard library. Protocol seed 20261223, no random choices.
"""
import itertools as it
import math
import sys
from collections import Counter
from pathlib import Path

def norm(col):
    # Restricted growth string, naming blocks by first occurrence.
    d = {}
    return tuple(d.setdefault(x, len(d)) for x in col)

def check(k, path):
    cols = sorted({norm(c) for c in it.product(range(3), repeat=k)})
    idx = {c: i for i, c in enumerate(cols)}
    moves = [tuple(idx[norm(c[i] for i in p)] for c in cols)
             for p in it.permutations(range(k))]

    def images(s):
        return {tuple(sorted(f[i] for i in s)) for f in moves}

    # Four columns, allowing identical partitions. Separate every pair of rows.
    remaining = {s for s in it.combinations_with_replacement(range(len(cols)), 4)
                 if len(set(zip(*(cols[i] for i in s)))) == k}
    n_sep = len(remaining)
    oracle = {}
    while remaining:
        s = next(iter(remaining))
        orbit = images(s)
        assert orbit <= remaining
        remaining -= orbit
        # Label columns, then inject the blocks into the three digits.
        ways = len(orbit) * 24 // math.prod(math.factorial(n) for n in Counter(s).values())
        ways *= math.prod(math.perm(3, 1 + max(cols[i])) for i in s)
        # The row permutations act freely once the four columns have digit labels.
        assert ways % math.factorial(k) == 0
        oracle[min(orbit)] = ways // math.factorial(k)
    assert sum(oracle.values()) == math.comb(81, k)
    print(k, len(cols), n_sep, len(oracle), sum(oracle.values()))
    if not path:
        return
    found = set()
    for line in path.read_text(encoding='utf-8').splitlines():
        fields = line.split()
        if len(fields) < 2 or not all(x.isdecimal() for x in fields[:2]):
            continue
        v = list(map(int, fields))
        assert len(v) == (11 if k == 4 else 16), v
        tail = v[1:k+1]
        assert len(set(tail)) == k and all(0 <= t < 81 for t in tail)
        key = min(images(tuple(idx[norm((t // 3**j) % 3 for t in tail)] for j in range(4))))
        assert key in oracle and key not in found
        found.add(key)
        if k == 5:
            assert oracle[key] == v[6]
    assert found == oracle.keys()
    print(path.name, 'orbits exactly once', len(found), 'weights checked', len(found) if k == 5 else 0)

if __name__ == '__main__':
    if not __debug__ or len(sys.argv) != 3:
        sys.exit('Use python3 -I orbits23.py split664.txt sixteen655.txt')
    print('k partitions separating classes labelled')
    for k, path in enumerate((None, None, Path(sys.argv[1]), Path(sys.argv[2])), 2):
        check(k, path)


"""Independent expansion, binary elimination and row certificates. Python 3.10+."""
from itertools import product
from pathlib import Path
from collections import deque
from sys import setrecursionlimit
setrecursionlimit(10000)
assert __debug__
B = set(map(int, """11 25 139 190 234 249 311 344 387 445
529 540 633 655 672 698 777 789 825 857
949 968 1051 1084 1086 1097 1137 1190 1225 1247
1286 1366 1413 1463 1511 1539 1630 1653 1750 1766
1796 1834 1857 1983 2032 2099 2113 2128 2135""".split()))

def matrix(words, n):
    rows = [[] for _ in range(3**n)]
    for t in sorted(words):
        pairs = []
        for _ in range(n):
            a,b = sorted({0,1,2}-{t%3})
            pairs.append(((a,b),(b,a)))
            t //= 3
        assert not t
        for digits in product(*pairs):
            r,c = (sum(d*3**i for i,d in enumerate(col)) for col in zip(*digits))
            rows[r].append(c)
    return rows

def binary(rows):
    base = {}
    for row in rows:
        x = sum(1<<c for c in row)
        while x and x.bit_length() in base:
            x ^= base[x.bit_length()]
        if x:
            base[x.bit_length()] = x
    return len(base)

def bounds(rows):
    owner = {}
    def augment(r):
        for c in rows[r]:
            if c in used:
                continue
            used.add(c)
            if c not in owner or augment(owner[c]):
                owner[c] = r
                return True
        return False
    for r in sorted(range(len(rows)),key=lambda i:len(rows[i])):
        used = set()
        augment(r)
    assert len(set(owner.values())) == len(owner)
    assert all(c in rows[r] for c,r in owner.items())
    R = set(range(len(rows))) - set(owner.values())
    q = deque(R)
    while q:
        for c in rows[q.popleft()]:
            if owner[c] not in R:
                R.add(owner[c])
                q.append(owner[c])
    neighbours = {c for r in R for c in rows[r]}
    cap = len(rows)-len(R)+len(neighbours)
    assert cap == len(owner)
    return cap, sorted(R), len(neighbours)

if __name__ == '__main__':
    assert binary(matrix(B,7)) == 2186
    seen = set()
    for line in Path('trades.txt').read_text().splitlines():
        if not line.startswith('Remove '):
            continue
        pieces = line.split()
        cut = set(map(int,pieces[1:5]))
        add = set(map(int,pieces[6:9]))
        assert len(cut)==4 and cut<=B and len(add)==3 and not add&B
        support = frozenset(B-cut|add)
        assert support not in seen
        seen.add(support)
        rows = matrix(support,7)
        assert all(rows)
        one = [r[0] for r in rows if len(r)==1]
        assert len(set(one))==len(one)
        cap,R,n = bounds(rows)
        rank = binary(rows)
        assert rank <= cap
        print('insert',sorted(add),'rank2',rank,'matching',cap,'row count',len(R),'neighbours',n)
        print('rows',*R)
    assert len(seen)==7

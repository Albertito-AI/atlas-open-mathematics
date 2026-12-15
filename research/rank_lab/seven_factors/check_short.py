"""Replay the two small tables and symmetry checks in seven_short.md."""
from collections import defaultdict
from itertools import product, combinations
from pathlib import Path

D = '012'
A = set('0101 0222 1210 2000'.split())
B = set('0110 1122 1201 2011'.split())
C = set('0020 1012 2121 2202'.split())
H = A | B


def agreements(x, y):
    return sum(a == b for a,b in zip(x,y))


def verify(ok, item):
    if not ok:
        raise ValueError(item)


def exchange(t, first, last):
    a,b,c,d = t
    if first:
        a,b = '102'[int(a)], '021'[int(b)]
    if last:
        c,d = '102'[int(c)], '102'[int(d)]
    return a+b+c+d


def check():
    verify(max(agreements(x,y) for x,y in combinations(H,2)) == 2, H)
    splits = {frozenset(g) for g in combinations(H,4)
              if all(agreements(x,y)<2 for x,y in combinations(g,2))
              and all(agreements(x,y)<2 for x,y in combinations(H-set(g),2))}
    images = set()
    for a,b in product((0,1),repeat=2):
        verify({exchange(t,a,b) for t in H} == H, (a,b))
        for group in (A,B):
            images.add(frozenset(exchange(t,a,b) for t in group))
    verify(len(images)==8 and images==splits, splits)
    cycle = set('0101 0110 1210 1201'.split())
    for t,u in combinations(H,2):
        verify((agreements(t,u) != 1) == ((t in cycle) == (u in cycle)), (t,u))
    for group in (A,B):
        verify(len(cycle & group)==2, group)
    text = Path(__file__).with_name('seven_short.md').read_text(encoding='utf-8')
    table = defaultdict(set)
    pairs = {}
    for line in text.splitlines():
        if not line.startswith('| ') or not line[2].isdigit():
            continue
        cells = [s.strip() for s in line.split('|')[1:-1]]
        key = tuple(map(int,cells[0].split(', ')))
        if len(cells)==2:
            table[key].update(cells[1].split(', '))
        else:
            pairs[key]=cells[1:]
    expected = defaultdict(set)
    for d in product(D,repeat=4):
        t = ''.join(d)
        if max(agreements(t,u) for u in H) < 3:
            key = tuple(sum(agreements(t,u)==1 for u in g) for g in (A,B))
            expected[key].add(t)
    verify(expected == table and expected[2,2] == C, expected)
    words = {k+t for k,g in zip(D,(A,B,C)) for t in g}
    chosen = ['','00101','01210','11122','12011','20020','22202']
    verify(all(any(agreements(r,t)==0 for t in words) for r in product(D,repeat=5)), words)
    verify(set(pairs)==set(combinations(range(1,7),2)),pairs)
    for (i,j),(r,s,c) in pairs.items():
        verify(r != s and len(r)==len(s)==len(c)==5, (r,s,c))
        for k,row in ((i,r),(j,s)):
            verify([t for t in words if agreements(t,row)==0] == [chosen[k]], (k,row))
            verify(all({a,b,u}==set(D) for a,b,u in zip(row,chosen[k],c)), (k,row,c))
    print('Verified 8 equivalent splits, 21 suffix candidates, 4 surviving suffixes, '
          '243 covered rows and all 15 pair certificates.')


if __name__=='__main__':
    check()

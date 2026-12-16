from collections import Counter
from itertools import product,permutations
from math import prod,factorial,comb
def norm(column):
    seen={}
    return tuple(seen.setdefault(x,len(seen)) for x in column)
def canonical(tiles):
    orbit=Counter(tuple(sorted(map(norm, zip(*p)))) for p in permutations(tiles))
    best=min(orbit)
    stabilizer=orbit[best]*prod(factorial(k) for k in Counter(best).values())*prod(factorial(3-len(set(word))) for word in best)
    weight,rem=divmod(31104,stabilizer)
    assert rem==0
    return best,weight
words=list(product(range(3),repeat=4))
distinct=set()
total=0
cases=Counter()
for line in open('../sixteen655/sixteen655.txt').read().splitlines()[2:-1]:
    fields=list(map(int,line.split()))
    tiles=[words[i] for i in fields[1:6]]
    name,weight=canonical(tiles)
    assert weight==fields[6]
    assert name not in distinct
    distinct.add(name)
    total+=weight
    cases[tuple(162+i for i in fields[1:6])]=fields[13]
assert len(distinct)==1245 and total==comb(81,5)
print('classes',len(distinct),'total',total,flush=True)
words=list(product(range(3),repeat=5))
neighbours=[[(i, sum(3**(4-k)*(3-x-y) for k,(x,y) in enumerate(zip(t,row)))) for i,row in enumerate(words) if all(x!=y for x,y in zip(t,row))] for t in words]
def peel(tiles):
    rows=[set() for i in range(243)]
    for t in tiles:
        for r,c in neighbours[t]:
            rows[r].add(c)
    singles=[r for r in range(243) if len(rows[r])==1]
    assert all(rows)
    assert len({next(iter(rows[r])) for r in singles})==len(singles)
    cols=[list(s) for s in rows]
    lost=0
    while singles:
        r=singles.pop()
        if not rows[r]: 
            continue
        c=next(iter(rows[r]))
        for u in cols[c]:
            rows[u].remove(c)
            if u==r: continue
            if not rows[u]: lost+=1
            elif len(rows[u])==1: singles.append(u)
    return lost
counts=Counter()
seen=set()
for line in open('supports.txt'):
    tiles=tuple(sorted(map(int,line.split())))
    assert len(tiles)==16
    assert all(0 <= t < 243 for t in tiles)
    assert len(set(tiles))==16 and tiles not in seen
    seen.add(tiles)
    cases[tiles[-5:]]-=1
    assert all(sorted(Counter(x).values())==[5,5,6] for x in zip(*(words[i] for i in tiles)))
    counts[peel(tiles)]+=1
print(len(seen),counts)
assert not any(cases.values())
assert len(seen)==8082 and min(counts.values())>0 and min(counts)==5

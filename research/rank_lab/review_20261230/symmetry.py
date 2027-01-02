"""Independent symmetry quotient and local Hall replay. No archive code executed."""
from itertools import product,permutations,groupby
from collections import Counter,defaultdict
from math import prod, factorial
import sys
assert __debug__
digits=list(product(range(3), repeat=5))
dist=[[sum(a!=b for a,b in zip(x,y)) for y in digits] for x in digits]
def options(keys):
    blocks=[tuple(g) for k,g in groupby(sorted(range(len(keys)),key=keys.__getitem__),keys.__getitem__)]
    for parts in product(*(permutations(g) for g in blocks)):
        yield sum(parts,())

def canon(S):
    # First colour every word by its distances. Colour digit classes by
    # their multisets of word colours. Keep every order of tied classes.
    colors=[tuple(sorted(dist[x][y] for y in S)) for x in S]
    keys=[]
    orders=[]
    for axis in zip(*(digits[x] for x in S)):
        key=[tuple(sorted(v for a,v in zip(axis,colors) if a==d)) for d in range(3)]
        keys.append(tuple(sorted(key)))
        orders.append([tuple(order.index(a) for a in axis) for order in options(key)])
    best=None
    for idx in options(keys):
        for axes in product(*(orders[j] for j in idx)):
            image=tuple(sorted(zip(*axes)))
            if best is None or image<best:
                best=image
    return best

def shortest(S):
    # Grow connected row sets instead of unions of columns.
    N=[{363-r-t for t in S if dist[r][t]==5} for r in range(243)]
    assert all(N)
    for k in range(2,7):
        pool={i for i,v in enumerate(N) if len(v)<k}
        pending=[(frozenset([i]),N[i]) for i in pool]
        seen=set()
        while pending:
            R,C=pending.pop()
            if R in seen: continue
            seen.add(R)
            if len(R)>len(C): return len(R)
            if len(R)==k: continue
            # Symmetric incidence: neighbours of a column use the same table.
            for i in pool.intersection(set().union(*(N[j] for j in C)))-R:
                u=C|N[i]
                if len(u)<k:
                    pending.append((R|{i},u))
    return 0

def components(S):
    todo=set(S)
    sizes=[]
    while todo:
        stack=[todo.pop()]
        count=0
        while stack:
            i=stack.pop()
            count+=1
            extra={j for j in todo if dist[i][j]==5}
            todo-=extra
            stack.extend(extra)
        sizes.append(count)
    return tuple(sorted(sizes))

groups=defaultdict(list)
for line in open(sys.argv[1]):
    S=tuple(map(int,line.split()))
    groups[canon(S)].append(S)
print('classes',len(groups),flush=True)
total=Counter()
classes=Counter()
lost=Counter()
for records in groups.values():
    S=records[0]
    k=shortest(S)
    assert k
    classes[k]+=1
    total[k]+=len(records)
    if all(len({x%81 for x in row})<16 for row in records):
        lost[k]+=1
    if k==6:
        print('six',S,len(records),components(S))
print('minimum size, records',sorted(total.items()))
print('minimum size, classes',sorted(classes.items()))
print('lost if overlap banned',sorted(lost.items()))

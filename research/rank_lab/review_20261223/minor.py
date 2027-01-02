"""Fixed matrix, three weight choices. Independent modular elimination paths."""
from itertools import product
from math import prod

assert __debug__
seed = [0,16,24,49,55,66,80,83,88,92,108,114,126,129,135,147,151,155,
        166,182,184,204,205,206,218,224,228]
digits=list(product(range(3),repeat=5))

def outer(coeff):
    # Pair ordinals 01,02,12. Ordinary row reduction on the direct expansion.
    rows=[[0]*243 for _ in digits]
    for t,c in coeff.items():
        pairs=[((0,1),(0,2),(1,2))[j] for j in digits[t]]
        for flip in product((0,1),repeat=5):
            i,j=(sum(pair[f^side]*3**(4-k) for k,(pair,f) in enumerate(zip(pairs,flip)))
                 for side in (0,1))
            rows[i][j]=c*(-1)**sum(flip)%3
    v=[coeff.get(242-i,0)*(-1)**sum(digits[i]) for i in range(243)]
    assert v[-1] and all(sum(a*b for a,b in zip(row,v))%3==0 for row in rows)
    return rows

def rank(rows):
    pivots={}
    for row in rows:
        v=row[:]
        for j,x in enumerate(v):
            if not x:
                continue
            if j not in pivots:
                pivots[j]=[a*x%3 for a in v]
                break
            v[:]=[(a-x*b)%3 for a,b in zip(v,pivots[j])]
    return len(pivots)

def paired(coeff):
    # Reconstruct from the two endpoint digits. Eliminate a nonsingular 2 by 2 block.
    a={}
    for i,r in enumerate(digits):
        for j,s in enumerate(digits):
            if all(u!=v for u,v in zip(r,s)):
                t=sum((u+v-1)*3**k for k,(u,v) in enumerate(zip(r[::-1],s[::-1])))
                if t in coeff:
                    a[i,j]=coeff[t]*prod(1 if u<v else -1 for u,v in zip(r,s))%3
    n=0
    active=set(range(243))
    while a:
        i,j=min(a)
        pivot=a[i,j]
        active-={i,j}
        near=[u for u in active if (u,i) in a or (u,j) in a]
        for u in near:
            for v in near:
                val=(a.get((u,v),0)+pivot*(a.get((u,i),0)*a.get((j,v),0)
                    -a.get((u,j),0)*a.get((i,v),0)))%3
                if val:
                    a[u,v]=val
                else:
                    a.pop((u,v),None)
        a={(x,y):z for (x,y),z in a.items() if x in active and y in active}
        n+=2
    return n

for omit,negative in [(None,None),(88,None),(88,16)]:
    coeff={t:1 if t!=negative else -1 for t in seed if t!=omit}
    a=outer(coeff)
    r=rank(a)
    leading=rank([row[:-1] for row in a[:-1]])
    pair=paired(coeff)
    assert r==leading==pair
    print('omit',omit,'negative',negative,'full',r,'leading',leading,'paired',pair)

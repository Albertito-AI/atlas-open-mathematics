"""Deterministic leaf-pair removal. Seed 20261230, zero random draws."""
from collections import Counter, deque
from itertools import product
from pathlib import Path
import sys
n=243
tables=[]
for t in range(n):
    rays=[]
    for digits in product(*[[u for u in range(3) if u != t//(3**i)%3] for i in range(5)]):
        r=sum(u*3**i for i,u in enumerate(digits))
        rays.append((r,1<<(363-r-t)))
    tables.append(rays)

def peel(s,reverse=False):
    rows=[0]*n
    for t in s:
        for i,b in tables[t]:
            rows[i] |= b
    order = reversed(range(n)) if reverse else range(n)
    q=deque(i for i in order if rows[i].bit_count()==1)
    pairs=0
    while q:
        i=q.popleft()
        if not rows[i]:
            continue
        j=rows[i].bit_length()-1
        assert rows[i]==1<<j and rows[j]>>i&1
        pairs+=1
        affected=rows[j]^(1<<i)
        rows[i]=rows[j]=0
        while affected:
            bit=affected & -affected
            k=bit.bit_length()-1
            affected-=bit
            rows[k] ^= 1<<j
            if rows[k].bit_count()==1:
                q.append(k)
    assert all(x.bit_count()!=1 for x in rows)
    return pairs,rows.count(0)-2*pairs,n-rows.count(0)

if __name__=='__main__':
    grouped={}
    for line in Path(sys.argv[1]).read_text().splitlines():
        s=tuple(map(int,line.split()))
        assert len(set(s))==16 and len(s)==16 and min(s)>=0 and max(s)<n
        key=''.join(str(sum(t//81==i for t in s)) for i in range(3))
        r=peel(s)
        assert r==peel(s,True)
        grouped.setdefault(key,Counter())[r]+=1
    print('groups, total, min-isolates, max-isolates, failure-count, nonempty-cores, max-core')
    for k,ct in sorted(grouped.items()):
        iso=[r[1] for r in ct]
        print(k,sum(ct.values()),min(iso),max(iso),sum(v for r,v in ct.items() if r[1]<2),sum(v for r,v in ct.items() if r[2]),max(r[2] for r in ct))

from itertools import product,combinations
from collections import Counter
for n,k in [(1,1),(2,2),(3,4)]:
    words=list(product(range(3),repeat=n))
    mask=[sum(1<<i for i,row in enumerate(words) if all(a!=b for a,b in zip(t,row))) for t in words]
    def uncovered(tiles):
        m=(1<<len(words))-1
        for t in tiles:
            m&=~mask[t]
        return m
    print(n,k,min(uncovered(s).bit_count() for s in combinations(range(len(words)),k)))
three={s:uncovered(s) for s in combinations(range(len(words)),3)}
two={s:uncovered(s) for s in combinations(range(len(words)),2)}
adj=[[(y,120-y-x) for y,r in enumerate(product(range(3),repeat=4)) if all(a!=b for a,b in zip(r,t))] for x,t in enumerate(product(range(3),repeat=4))]
result=Counter()
for c,u in two.items():
    triples=[(s,v) for s,v in three.items() if (u&v).bit_count()<=1]
    for a,v in triples:
        for b,w in triples:
            missing=(v&u).bit_count()+(w&u).bit_count()+(v&w).bit_count()
            if missing>1: continue
            rows=[[] for _ in range(81)]
            for t in list(a)+[27+x for x in b]+[54+x for x in c]:
                for r,d in adj[t]:
                    rows[r].append(d)
            assert rows.count([])==missing
            singleton=Counter(row[0] for row in rows if len(row)==1)
            result[missing,max(singleton.values(),default=0)]+=1
print(result)
assert result==Counter({(0,4):324})

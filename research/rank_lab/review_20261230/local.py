"""Shortest small Hall defect, using omission indices. Seed 20261230, no draws."""
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
from hashlib import sha256
import ast, base64, sys

assert __debug__

def records(path):
    payload = Path(path).read_text().split('const records = `')[1].split('`')[0]
    raw = base64.b64decode(''.join(payload.split()), validate=True)
    assert len(raw)==10373*16
    words=[raw[i:i+16] for i in range(0,len(raw),16)]
    assert len(set(words))==len(words)
    normal=[]
    for s in words:
        assert s==bytes(sorted(set(s))) and max(s)<243
        if split(s)==(6,6,4):
            other=bytes(x-81 for x in s[6:12])+bytes(x+81 for x in s[:6])+s[12:]
            s=min(s,other)
        normal.append(s)
    assert sha256(b''.join(sorted(normal))).hexdigest()=='d698b01e803b4c04e7a823343acbbb64fd6f99659898a09f95688332623387ac'
    return words

def split(s):
    return tuple(sum(t//81==i for t in s) for i in range(3))

def template(t,n):
    possible = [[a for a in range(3) if a!=t//3**j%3] for j in range(n)]
    for digits in product(*possible):
        r=sum(a*3**j for j,a in enumerate(digits))
        yield r,3*(3**n-1)//2-r-t

def rows(s,table):
    adj=[set() for _ in table]
    for t in s:
        for r,c in table[t]:
            adj[r].add(c)
    assert all(adj)
    return adj

def witness(adj,limit=6):
    touching=defaultdict(list)
    layers=[set() for _ in range(limit)]
    for i,row in enumerate(adj):
        if len(row)<limit:
            key=frozenset(row)
            layers[len(row)].add(key)
            for j in row:
                touching[j].append(i)
    for k in range(1,limit):
        for cols in sorted(layers[k],key=lambda x:tuple(sorted(x))):
            around={i for j in cols for i in touching[j]}
            contained=sorted(i for i in around if adj[i]<=cols)
            if len(contained)>k:
                return contained[:k+1],sorted(cols)
            for i in around:
                more=cols|adj[i]
                if k<len(more)<limit:
                    layers[len(more)].add(more)
    return [],[]

def check(s,table):
    adj=rows(s,table)
    R,C=witness(adj)
    if R:
        assert len(R)<len(s) and len(set(R))>len(C)
        assert set().union(*(adj[i] for i in R))==set(C)
    return R,C

def five(path):
    table=[list(template(t,5)) for t in range(243)]
    hist=defaultdict(Counter)
    examples={}
    words=records(path)
    with open('sets.dat','w') as f:
        for s in words:
            print(*s,file=f)
            R,C=check(s,table)
            overlap=len({t%81 for t in s})<16
            hist[split(s),overlap][len(R)]+=1
            examples.setdefault(len(R),(list(s),R,C))
    for group,count in sorted(hist.items()):
        print(group,sorted(count.items()))
    for k in sorted(examples):
        print('size',k,*examples[k])
    print('unresolved',sum(c[0] for c in hist.values()))

def seven(path):
    # Only parse the two literal tuples from the prior script.
    tree=ast.parse(Path(path).read_text())
    a,b=[ast.literal_eval(node.value) for node in tree.body if isinstance(node,ast.Assign)
         and node.targets[0].id in ('A','B')]
    table=[list(template(t,7)) for t in range(2187)]
    for s in (a,b):
        assert len(set(s))==49 and check(s,table)==([],[])
    print('49 controls passed')
    for cut,groups in [([655,1086,1286,2032],[[575,1239,x] for x in (1162,1168,1180,1186)]),
                       ([655,1097,1286,2032],[[575,1239,x] for x in (1006,1007)]),
                       ([1086,1286,2032,2113],[[1222,1455,2033]])]:
        for add in groups:
            s=set(b)-set(cut)|set(add)
            assert len(s)==48
            print('added',add,*check(s,table))

if __name__=='__main__':
    five(sys.argv[1])
    seven(sys.argv[2])

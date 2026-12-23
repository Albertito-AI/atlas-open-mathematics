"""Shrink and independently verify row obstructions. Read cuts and insertions from holes.txt."""
from itertools import product
from pathlib import Path
from collections import Counter
import re

assert __debug__
# Same two inputs as trades.cpp. Recompute neighbourhoods without hall.py.
src=Path('trades.cpp').read_text()
B=set(map(int,re.search(r'const int B\[L\]=\{([0-9,]+)\}',src)[1].split(',')))
digits=list(product(range(3), repeat=7))
def neighbours(r,T):
    return {3279-t-r for t in T if all(a!=b for a,b in zip(digits[r],digits[t]))}

def shrink(rows,adj):
    freq=Counter(c for r in rows for c in adj[r])
    for r in sorted(rows,key=lambda i:(-len(adj[i]),i)):
        freed=sum(freq[c]==1 for c in adj[r])
        if len(rows)-1>=len(freq)-freed+2:
            rows.remove(r)
            for c in adj[r]:
                freq[c]-=1
                if not freq[c]:
                    del freq[c]
    return rows

matches={}
for line in Path('holes.txt').read_text().splitlines():
    if '+' in line:
        left,right=line.split('+')
        add=tuple(map(int,right.split()))
        matches[add]=B-set(map(int,left.split()))|set(add)
assert len(matches)==7
data=Path('hall.txt').read_text().splitlines()
for header,line in zip(data[::2],data[1::2]):
    add=tuple(map(int,re.findall('[0-9]+',header.split(']')[0])))
    words=matches.pop(add)
    rows=set(map(int,line.split()[1:]))
    adj={r:neighbours(r,words) for r in rows}
    cols=set().union(*adj.values())
    assert len(words)==48 and 2187-len(rows)+len(cols)==int(header.split('matching ')[1].split()[0])
    while True:
        n=len(rows)
        shrink(rows,adj)
        if n==len(rows):
            break
    cols=set().union(*(neighbours(r,words) for r in rows))
    assert len(rows)-len(cols)>=2
    print(add,len(rows),len(cols))
    print('R',*sorted(rows))
    print('N',*sorted(cols))
assert not matches

def five(t,r):
    return all(t//p%3!=r//p%3 for p in [1,3,9,27,81])
bad=[41,52,70,72,77,92,93,109,114,121,131,160,162,166,170,198]
for r in [132,184]:
    assert [363-t-r for t in bad if five(t,r)]==[65]
print('Rejected trial join: rows 132 and 184 force column 65')

"""Can a path between two singleton rows explain every short witness?"""
from collections import Counter, defaultdict, deque
import sys
assert __debug__
def find(words,n):
    cols=defaultdict(list)
    ends={}
    for r in range(3**n):
        row=[3*(3**n-1)//2-r-t for t in words
             if all((r//p)%3!=(t//p)%3 for p in powers)]
        if len(row)==1:
            if row[0] in ends:
                return [ends[row[0]],r],row
            ends[row[0]]=r
        if len(row)==2:
            a,b=row
            cols[a].append((b,r))
            cols[b].append((a,r))
    best=([],[])
    for start in ends:
        seen={start}
        q=deque([(start,[ends[start]],[start])])
        while q:
            j,R,C=q.popleft()
            if j!=start and j in ends:
                if not best[0] or len(R)+1<len(best[0]):
                    best=(R+[ends[j]],C)
                break
            if len(R)+1>=limit or (best[0] and len(R)+1>=len(best[0])):continue
            for dest,r in cols[j]:
                if dest not in seen:
                    q.append((dest,R+[r],C+[dest]))
                    seen.add(dest)
    return best

limit=int(sys.argv[2]) if len(sys.argv)>2 else 243
powers=[1,3,9,27,81]
hist=Counter()
for line in open(sys.argv[1]):
    s=list(map(int,line.split()))
    R,C=find(s,5)
    if not hist[len(R)]:print('example',s,R,C)
    hist[len(R)]+=1
print('row count and records',sorted(hist.items()))

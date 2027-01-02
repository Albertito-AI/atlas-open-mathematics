from math import comb
def profiles(j,left,row=()):
    if j==0:
        if left[0]>=1 and left[1:]==[0]*3:
            yield (left[0],)+row
        return
    for n in range(min(left[0],left[min(j,3)]//comb(j,min(j,3)))+1):
        after=[l-n*comb(j,r) for r,l in enumerate(left)]
        if min(after)<0:break
        yield from profiles(j-1,after,(n,)+row)

def possible(counts,j):
    # Intersect every OTHER row with this one. Order r moments count
    # r-subsets of these j points times the number of further rows containing each.
    target=tuple(comb(j,r)*(m-1) for r,m in enumerate([28,10,4,2]))
    states={(0,0,0,0)}
    for k,n in reversed(list(enumerate(counts))):
        lo=max(0,j+k-7)
        allowed=range(lo,min(j,k,max(2,lo))+1)

        for _ in range(n-(k==j)):
            states={tuple(a+comb(t,r) for r,a in enumerate(s)) for s in states
                    for t in allowed if all(a+comb(t,r)<=target[r] for r,a in enumerate(s))}
    return target in states

p=list(profiles(7,[28,70,84,70]))
print(len(p))
for j in range(7,0,-1):
    p=[v for v in p if not v[j] or possible(v,j)]
    print(j,len(p))

print("Survivors",p)
if p!=[(2,3,14,1,6,1,0,1)]:raise ValueError(p)
# With a full block every 4-set must meet the 5-set in exactly two points.
# Each contains its two excluded points. Their pair can occur only four times.
if not all(v[7]==1 and v[5] and v[4]>4 for v in p):
    raise ValueError("unresolved")
print("Pair test leaves zero")

# Positive coverage control from David Brink (2011), p. 8, T(7,3).
# Convert columns to integers in base three, first digit most significant.
from itertools import product
control = [0,40,98,154,268,308,374,384,658,678,728,779,789,835,875,989,1045,1053,1093,1397,1447,1632,1648,1914,1922,1948,1980,2060,2100]
labels = list(product(range(3),repeat=7))
hits = {}
for row,r in enumerate(labels):
    active = [w for w in control if all(i != k for i,k in zip(r,labels[w]))]
    if not active:
        raise ValueError(row)
    if len(active)==1:
        hits.setdefault(3279-row-active[0],[]).append(row)
excess = sum(len(a)-1 for a in hits.values())
print('Brink control, covered',len(labels),'singleton excess',excess)
print('First forced collision',next((x,rs) for x,rs in hits.items() if len(rs)>1))
if excess < 2:
    raise ValueError(excess)

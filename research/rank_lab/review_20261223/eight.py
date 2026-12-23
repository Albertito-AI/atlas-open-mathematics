"""Check the full-cover eight-tail step without assuming any classification."""
from itertools import product,combinations,combinations_with_replacement
from collections import Counter
assert __debug__
def masks(n):
    words=list(product(range(3),repeat=n))
    return [sum(1<<i for i,r in enumerate(words) if all(a!=b for a,b in zip(w,r)))
            for w in words]
short=masks(3)
long=masks(4)
# Pick the least frequent leading group, of size two. Fix one suffix
# to 000. Its partner differs in one, two or three positions.
for d in range(1,4):
    second=sum(3**j for j in range(d))
    required=((1<<27)-1)&~(short[0]|short[second])
    groups=[]
    for a,b,c in combinations(range(27),3):
        cover=short[a]|short[b]|short[c]
        if not required&~cover:
            groups.append(((a,b,c),cover))
    result=Counter()
    for (X,x),(Y,y) in combinations_with_replacement(groups,2):
        if (x|y)!=(1<<27)-1:
            continue
        words=[0,second]+[27+t for t in X]+[54+t for t in Y]
        cols=Counter()
        for r in range(81):
            options=[120-r-t for t in words if long[t]>>r&1]
            assert options
            if len(options)==1:
                cols[options[0]]+=1
        result[max(cols.values(),default=0)]+=1
    assert all(k>=4 for k in result)
    print('distance',d,'groups',len(groups),'largest forced multiplicity and counts',sorted(result.items()))
# If fewer than eight distinct tails, the covering recurrence alone excludes them.

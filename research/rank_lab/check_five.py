"""Exact finite check of the elementary-support claim in five.md."""
from itertools import combinations, product

rows = list(product(range(3), repeat=3))
basis = list(product(list(combinations(range(3),2)), repeat=3))


def edges(word):
    """Return the only column used in each supported row, and its sign."""
    for row in product(*word):
        col = tuple(pair[1-pair.index(d)] for pair,d in zip(word,row))
        sign = (-1)**sum(a>b for a,b in zip(row,col))
        yield rows.index(row),rows.index(col),sign


def require(condition):
    if not condition:
        raise ValueError("certificate rejected")


def verify():
    terms = [list(edges(w)) for w in basis]
    few = collision = 0
    for ids in combinations(range(27),4):
        support = {}
        for k in ids:
            for r,c,_ in terms[k]:
                support.setdefault(r,set()).add(c)
        if len(support)<24:
            few+=1
            continue
        require(len(support)==24)
        singles = [next(iter(s)) for s in support.values() if len(s)==1]
        require(len(set(singles))<len(singles))
        collision+=1
    require((few,collision)==(17334,216))
    a = [[0]*27 for _ in rows]
    for k in (0,7,13,15,20):
        for r,c,s in terms[k]:
            a[r][c]+=s
    require(all(a[i][j]==-a[j][i] for i,j in product(range(27),repeat=2)))
    left = set(range(27))-{6,16,17}
    for i,j in [(1,12),(2,24),(4,9),(5,15),(7,21),(8,18),(11,22),
                (14,19),(20,13),(0,26),(23,10),(3,25)]:
        require(i in left and j in left and abs(a[i][j])==1)
        require({k for k in left if a[i][k]}=={j})
        left-={i,j}
    require(not left)
    print(f"{few} supports miss at least four rows. {collision} have a forced collision.")
    print("Five-term principal determinant 1 by 12 exact skew pivot pairs.")


if __name__=="__main__":
    verify()

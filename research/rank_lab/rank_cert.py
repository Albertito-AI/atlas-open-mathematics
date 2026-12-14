"""Exact finite ingredients of the mixed-dimension rank argument. Python 3.10+."""
from itertools import product, combinations
from math import prod
from typing import Iterable

def words(dims):
    """Lexicographic ordering of the elementary alternating matrix words."""
    return product(*(combinations(range(d), 2) for d in dims))


def matrix(dims, coefficients: Iterable[int]):
    """Expand a sum of Kronecker products without building dense individual terms."""
    size = prod(dims)
    rows = [[0] * size for _ in range(size)]
    for w, c in zip(words(dims), coefficients, strict=True):
        if not c:
            continue
        for bits in product((0, 1), repeat=len(dims)):
            a = b = 0
            for d, pair, bit in zip(dims, w, bits):
                a = a * d + pair[bit]
                b = b * d + pair[1-bit]
            rows[a][b] = -c if sum(bits) % 2 else c
    return rows


def det(a):
    """Integer determinant by fraction-free Bareiss elimination with row pivots."""
    n = len(a)
    if any(len(row) != n for row in a):
        raise ValueError("square matrix required")
    if not n:
        return 1
    a = [row[:] for row in a]
    prev = sign = 1
    for k in range(n-1):
        if not a[k][k]:
            i = next((i for i in range(k+1,n) if a[i][k]), None)
            if i is None:
                return 0
            a[k], a[i] = a[i], a[k]
            sign *= -1
        pivot = a[k][k]
        top = a[k][k+1:]
        for i in range(k+1,n):
            lead = a[i][k]
            row = a[i]
            for j,x in enumerate(top,k+1):
                val = row[j]*pivot-lead*x
                row[j], rem = divmod(val,prev)
                if rem:
                    raise ArithmeticError("non-exact Bareiss division")
        prev = pivot
    return sign*a[-1][-1]


def leading(a, size):
    return [row[:size] for row in a[:size]]


# Bit 0 selects the first tensor word. No use of a floating-point tolerance.
CASES = (
    ((3, 4), 12, 0xc801, 1),
    ((3, 5), 15, 0x8848014, 2),
    ((3, 3, 3), 24, 0x10a0a1, 1),
    ((3, 3, 5), 44, 0x4001208808100111020009, 1),
    ((3,)*5, 242, 0x1104007000014000400888008240041000110900040082000001010001, 1),
)


def witness(dims, mask):
    count = prod(d*(d-1)//2 for d in dims)
    if mask < 0 or mask.bit_length() > count:
        raise ValueError("invalid bit mask")
    return matrix(dims, ((mask >> i) & 1 for i in range(count)))


def jacobian():
    """Columns are three slice directions followed by the 24 group directions."""
    grid = list(product(range(3), repeat=3))
    h = [[int((a+t)%3 == b and (a-t)%3 == c) for a,b,c in grid] for t in range(3)]
    x = [u+v+2*w for u,v,w in zip(*h)]
    cols = h.copy()
    for sector in range(3):
        for i,j in list(product(range(3),repeat=2))[:-1]:
            col = [0]*27
            for weight, point in zip(x,grid):
                if point[sector] == j:
                    pos = point[:sector] + (i,) + point[sector+1:]
                    col[grid.index(pos)] += weight
            cols.append(col)
    return [list(r) for r in zip(*cols)]


def multiply(a,b):
    columns = list(zip(*b))
    return [[sum(i*j for i,j in zip(row,col,strict=True)) for col in columns] for row in a]


def schur():
    """Build twice the 9-by-9 form, deriving twice the inverse independently."""
    ij = list(product(range(3),repeat=2))
    k = matrix((3,3),[int(i==j) for i,j in ij])
    twice_inv = [[int(i==j and p==q)-2*int(i==q and j==p)
                  for p,q in ij] for i,j in ij]
    if multiply(k,twice_inv) != [[2*int(i==j) for j in range(9)] for i in range(9)]:
        raise ArithmeticError("inverse check failed")
    b = [matrix((3,3),[int(pos==t) for pos in ij]) for t in product(range(2),repeat=2)]
    m = [[0]*9 for _ in range(9)]
    for a,c in [(b[0],b[1]),(b[2],b[3])]:
        tmp = multiply(multiply(a,twice_inv),c)
        for i,j in product(range(9),repeat=2):
            m[i][j] += tmp[i][j]-tmp[j][i]
    return k,m


def verify():
    """Recompute all finite claims, raising even with Python optimisations enabled."""
    records = []
    for dims, n, mask, expected in CASES:
        a = witness(dims, mask)
        d = det(leading(a, n))
        if d != expected:
            raise ArithmeticError((dims,d,expected))
        records.append(dict(dimensions=dims, order=n, mask=hex(mask), determinant=d,
                            nonzero_words=mask.bit_count()))
    k,m = schur()
    minor = det(leading(m,8))
    jac = det(jacobian())
    entries = {(i,j):m[i][j] for i,j in combinations(range(9),2) if m[i][j]}
    if entries != {(0,5):1,(0,7):-1,(1,6):-2,(2,3):2,(4,5):-1,(7,8):-1}:
        raise ArithmeticError(entries)
    if (det(k),minor,abs(jac)) != (-2,16,66382848):
        raise ArithmeticError((det(k),minor,jac))
    return dict(minors=records, det_K=det(k), det_leading_2M=minor, jacobian=jac,
                scope="Finite identities only. Mathematical review and priority remain open.")


if __name__ == "__main__":
    import json
    print(json.dumps(verify(),indent=2))

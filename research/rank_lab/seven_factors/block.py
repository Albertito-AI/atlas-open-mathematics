"""Recompute the integral nine by nine identities in lift.md."""
from itertools import permutations


def skew(i, j):
    return [[int((r,c) == (i,j)) - int((r,c) == (j,i))
             for c in range(3)] for r in range(3)]


def tensor(a, b):
    return [[a[r//3][c//3]*b[r%3][c%3] for c in range(9)] for r in range(9)]


def combine(*terms):
    return [[sum(w*a[i][j] for w,a in terms) for j in range(9)] for i in range(9)]


def mul(a, b):
    return [[sum(x*y for x,y in zip(r,c)) for c in zip(*b)] for r in a]


def require(ok):
    if not ok:
        raise ValueError('Failed block identity')


def main():
    a, b, d = skew(0,1), skew(0,2), skew(1,2)
    p, q, r, s = tensor(a,a), tensor(a,b), tensor(b,a), tensor(b,b)
    k = combine((1,p), (1,s), (1,tensor(d,d)))
    # L is twice the proposed inverse of K.
    labels = [divmod(i,3) for i in range(9)]
    l = [[int(i==j and u==v) - 2*int(i==v and j==u)
          for u,v in labels] for i,j in labels]
    require(mul(k,l) == [[2*int(i==j) for j in range(9)] for i in range(9)])
    h = combine((1,mul(mul(p,l),q)), (-1,mul(mul(q,l),p)),
                (1,mul(mul(r,l),s)), (-1,mul(mul(s,l),r)))
    require(all(h[i][j] == -h[j][i] for i in range(9) for j in range(9)))
    nonzero = [(i,j,h[i][j]) for i in range(9) for j in range(i+1,9) if h[i][j]]
    det = 0
    for order in permutations(range(8)):
        term = 1
        for i,j in enumerate(order):
            term *= h[i][j]*(-1)**sum(u > j for u in order[:i])
            if not term:
                break
        det += term
    require(det == 16)
    print('2M upper triangle', nonzero)
    print('First eight coordinates of 2M, determinant', det)


if __name__ == '__main__':
    main()

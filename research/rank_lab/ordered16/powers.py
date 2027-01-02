"""Compute fixed counts without constructing any permutations of the words.

A coordinate cycle of length m carries m digit permutations. Their product
around the cycle has type e, a transposition or a three-cycle. The three
types have multiplicities 1,3,2 and fixed-digit counts 3,1,0 respectively.
For each prescribed product, 6**(m-1) assignments are possible. In the r-th
power the cycle splits into h = gcd(r,m) subcycles. Each imposes one digit
constraint from the (r/h)-th power of a conjugate of the original product.
All other digits on that subcycle follow from the one chosen digit.
"""
from itertools import product
from math import comb, gcd

# Cycle lengths of a permutation of four coordinates and class multiplicity.
ORDERS = [((1, 1, 1, 1), 1), ((1, 1, 2), 6), ((1, 3), 8),
          ((2, 2), 3), ((4,), 6)]
# (order of digit permutation, class multiplicity, fixed points)
SYMBOLS = [(1, 1, 3), (2, 3, 1), (3, 2, 0)]


def compute():
    sums = [0] * 6
    for lengths, weight in ORDERS:
        for kinds in product(SYMBOLS, repeat=len(lengths)):
            n = weight
            fixed = [1] * 6
            for m, (order, mult, points) in zip(lengths, kinds):
                n *= (6 ** (m - 1)) * mult
                for r in range(1, 6):
                    h = gcd(r, m)
                    f = 3 if (r // h) % order == 0 else points
                    fixed[r] *= f**h
            # Fixed points of g^r come from cycles of g of length dividing r.
            f1, f2, f3, f4, f5 = fixed[1:]
            a, b, c, d, e = f1, (f2-f1)//2, (f3-f1)//3, (f4-f2)//4, (f5-f1)//5
            if [a, a+2*b, a+3*c, a+2*b+4*d, a+5*e] != fixed[1:]:
                raise ValueError('Cycle decomposition mismatch')
            # One term per partition of k, k at most 5.
            by_size = (1, a, comb(a,2)+b, comb(a,3)+a*b+c,
                       comb(a,4)+comb(a,2)*b+comb(b,2)+a*c+d,
                       comb(a,5)+comb(a,3)*b+a*comb(b,2)+comb(a,2)*c+b*c+a*d+e)
            for i, value in enumerate(by_size):
                sums[i] += n * value
    if sums[0] != 31104 or any(s % sums[0] for s in sums):
        raise ValueError('Group count or integrality mismatch')
    print('Sums', *sums)
    print('Orbits', *(s//sums[0] for s in sums))


if __name__ == '__main__':
    compute()

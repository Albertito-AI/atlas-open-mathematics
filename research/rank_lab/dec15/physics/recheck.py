"""Exact nominal rank and frequency brackets for Positive seventeen A.
Only Python's standard library. Independent construction and rational pivots.
"""
import json
from fractions import Fraction
from itertools import product
from pathlib import Path

TERMS = {0,16,39,47,52,64,90,109,113,150,158,160,166,182,186,211,224}


def matrix():
    # For digits u != v the pair ordinal is u + v - 1.
    # Read every above-diagonal pair of words independently.
    words = list(product(range(3), repeat=5))
    result = [{} for _ in words]
    for i, a in enumerate(words):
        for j in range(i+1, 243):
            index, sign = 0, 1
            for u, v in zip(a, words[j]):
                if u == v:
                    break
                index = 3*index + u + v - 1
                if u > v:
                    sign = -sign
            else:
                if index in TERMS:
                    result[i][j] = sign
                    result[j][i] = -sign
    if sum(map(len, result)) != 544 or result[36] != {85:1} or result[85] != {36:-1}:
        raise ValueError("Unexpected entries")
    return result


def inertia(rows, threshold=None):
    # J = sqrt(242/544) M. Count negative eigenvalues of the symmetric
    # matrix 242 M^T M - 544 threshold^2 I exactly by congruence.
    # With no threshold use the unscaled Gram matrix of the leading minor.
    shift = 544*Fraction(threshold)**2 if threshold else 0
    scale = 242 if threshold else 1
    a = {i: {i:-shift} for i in range(len(rows))}
    for row in rows:
        for i, v in row.items():
            for j, w in row.items():
                a[i][j] = a[i].get(j, 0) + scale*v*w
    count, determinant = 0, 1
    while a:
        i = min(a, key=lambda x:len(a[x]))
        adj = a.pop(i)
        pivot = Fraction(adj.pop(i))
        if not pivot:
            raise ArithmeticError("Zero pivot, unable to certify this threshold")
        count += pivot < 0
        if not threshold:
            determinant *= pivot
        for j, w in adj.items():
            del a[j][i]
            ratio = w/pivot
            for k, v in adj.items():
                if j <= k:
                    z = a[j].get(k, 0) - ratio*v
                    if z or k == j:
                        a[j][k] = a[k][j] = z
                    else:
                        a[j].pop(k, None)
                        a[k].pop(j, None)
    return count if threshold else determinant


if __name__ == "__main__":
    path = Path(__file__).resolve().parent.parent / "examples.json"
    if path.exists():
        case, = (c for c in json.loads(path.read_text()) if c["name"]=="Positive seventeen A")
        if sorted(case["terms"]) != sorted(TERMS) or case["negative"]:
            raise ValueError("Support mismatch")
    m = matrix()
    b = [{k:v for k,v in row.items() if k < 242} for row in m[:-1]]
    if inertia(b) != 1:
        raise ArithmeticError("Leading minor determinant check failed")
    # Every nonsingular real skew matrix of even order has positive determinant.
    print("Leading 242 by 242 minor has determinant 1.")
    for x, reference in (("0.01951105",1), ("0.01951107",3),
                         ("1.9641759",241), ("1.9641761",243)):
        n = inertia(m, x)
        if n != reference:
            raise ArithmeticError("Frequency bracket failed")
        print(f"Singular values strictly below {x}: {n}")
    # Real skew symmetry in odd dimension forces at least one zero.
    # The first count puts every other singular value above 0.01951105.
    print("Exactly one zero, rank 242 over the reals.")

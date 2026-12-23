"""Finite controls for the damaged ruler's weighted count, Python 3.10+."""
from collections import Counter, defaultdict
from itertools import combinations


def slots(numbers, x):
    counts = Counter(abs(x-y) for y in numbers if x != y)
    assert all(1 <= v <= 2 for v in counts.values())
    return {(r, j) for r, count in counts.items() for j in range(1, count+1)}


def group(A, n, L, q, width, t, centres):
    # The midpoint can be a half-integer. Work in doubled units.
    kept = [x for x in A if abs(2*x-L) >= 2*t]
    I = set(range(1, L//2-t+width+1))
    J = set(range(max(1, 2*t), L//2+t+width+1))
    U = I | J
    V = (I & J) | set(range(1, width+1))
    positions = {(r, 1) for r in U} | {(r, 2) for r in V}
    m = len(centres)
    S = len(kept)-1
    uses = Counter()
    for x in centres:
        ticks = slots(kept, x)
        assert len(ticks) == S and ticks <= positions
        uses.update(ticks)
    D = sum(v for (r, j), v in uses.items() if j == 2)
    A1 = m*S-D
    assert 4*D <= m*n
    T = sum(v*v for v in uses.values())
    assert T <= m*S + m*(m-1)*(n-1-q)
    C3 = 3*len(U) + len(V)
    assert C3 <= 2*L + 7*width + 5
    # Compare (A1 + D/sqrt(3))^2 with C*T exactly, where C = C3/3.
    rest = C3*T - (3*A1*A1 + D*D)
    assert rest >= 0 and rest*rest >= 12*A1*A1*D*D


def inspect(A):
    n, L = len(A), A[-1]
    q = (n-1)//2
    records = [slots(A, x) for x in A[1:-1]]
    if any(len(p & r) > n-1-q for p, r in combinations(records, 2)):
        return None
    for x, ticks in zip(A[1:-1], records):
        R = sum(2*x-y in A for y in A)
        assert R == 1 + 2*sum(j == 2 for r,j in ticks) and R <= n-q
    total = 0
    for width in range(1, L//2+3):
        bins = defaultdict(list)
        for x in A[1:-1]:
            t = (abs(2*x-L)//(2*width))*width
            bins[t].append(x)
        for t, centres in bins.items():
            group(A, n, L, q, width, t, centres)
            total += 1
    return total


if __name__ == '__main__':
    assert (1, 2) in slots([0,5,6,7,24], 6)
    searched = valid = groups = 0
    for L in range(3, 18):
        for k in range(2, L):
            for inner in combinations(range(1, L), k):
                searched += 1
                n_groups = inspect((0,)+inner+(L,))
                if n_groups is not None:
                    valid += 1
                    groups += n_groups
    print('Spans 3 through 17, endpoints fixed, at least four marks')
    print('Rulers examined', searched)
    print('Rulers meeting the separation target', valid)
    print('Nonempty groups checked across all tested widths', groups)
    print('Reflection cap, slot ranges, weighted capacity and overlap bounds passed')

"""Search starts containing 0 and 1. Test successes against all translated plans."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import gcd


def verify(q, swaps):
    n = q*q
    assert len(swaps) == (q+1)//2 and len(set(sum(swaps, ()))) == q+1
    assert all(0 <= v < n for e in swaps for v in e)
    partners, protected = Counter(), Counter()
    for t in range(n):
        matching = {tuple(sorted(((a+t) % n, (b+t) % n))) for a, b in swaps}
        active = sorted(v for e in matching for v in e)
        partners.update(matching)
        protected.update(set(combinations(active, 2)) - matching)
    assert max(partners.values()) == 1
    assert len(protected) == n*(n-1)//2 and set(protected.values()) == {1}


def search(q):
    n, k = q*q, q+1
    limit = k//2
    bits = [1 << min(i, n-i) for i in range(n)]
    sets, radii = set(), Counter()

    def extend(s, seen, twice):
        if len(s) == k:
            assert seen.bit_count() == n//2 and twice.bit_count() == limit
            sets.add(s)
            pairs = defaultdict(list)
            for i, j in combinations(s, 2):
                pairs[min(j-i, n-j+i)].append((i,j))
            lengths = sorted(d for d in pairs if len(pairs[d]) == 2)
            for swaps in product(*(pairs[d] for d in lengths)):
                if len(set(sum(swaps, ()))) == k:
                    verify(q, swaps)
                    radii[max(lengths)] += 1
            return
        for x in range(s[-1]+1, n-k+len(s)+1):
            one, two = seen, twice
            for y in s:
                bit = bits[x-y]
                if two & bit:
                    break
                two |= one & bit
                one |= bit
            else:
                if two.bit_count() <= limit:
                    extend(s+(x,), one, two)

    extend((0,1), bits[1], 0)
    if q == 7:
        X = (0,1,2,5,24,33,36,44)
        orbit = {tuple(sorted(a*(x-b) % n for x in X)) for b in X
                 for a in range(1,n) if gcd(a,n) == 1}
        assert len(orbit) == 336 and sets == {s for s in orbit if 1 in s}
        freq = Counter(bits[j-i] for i,j in combinations(X,2))
        assert all(freq[bits[abs(x-24)]] == 1 for x in X if x != 24)
    print("q", q, "sets", len(sets), "plans", sum(radii.values()),
          "radius counts", sorted(radii.items()))
    return len(sets), sum(radii.values()), min(radii, default=None)


if __name__ == "__main__":
    verify(3, ((0,1), (2,4)))
    verify(5, ((1,2), (9,12), (0,6)))
    for q, expected in [(3,(14,10,2)), (5,(204,50,6)), (7,(50,0,None))]:
        result = search(q)
        assert result == expected
    print("Translation tests and 49-stall obstruction passed.")

"""F04, revision 1. Compare load recursion with a height-based forward search."""
from collections import Counter
from functools import lru_cache
from itertools import permutations, product


def require(test, why):
    if not test:
        raise ArithmeticError(why)


def orders(n):
    # Group every labelled permutation by adjacent precedences, up to rotation.
    groups = {}
    for p in permutations(range(n)):
        flags = tuple(p.index(i) < p.index((i+1) % n) for i in range(n))
        key = min(flags[i:] + flags[:i] for i in range(n))
        groups.setdefault(key, p)
    return groups


def sweep(s, p, skip):
    loads = list(s)
    for i in p:
        if i != skip:
            j = (i+1) % len(p)
            total = loads[i]+loads[j]
            loads[i], loads[j] = total//2, (total+1)//2
    return tuple(loads)


def backward(p, states):
    n = len(p)

    @lru_cache(None)
    def after(s):
        return [sweep(s, p, i) for i in range(n+1)]

    @lru_cache(None)
    def cost(s, avoid):
        if 0 not in s:
            return 0
        return 1 + max(cost(t, i) for i, t in enumerate(after(s))
                       if i != avoid or i == n)

    result = max(cost(s, n) for s in states)
    after.cache_clear()
    cost.cache_clear()
    return result


def forward(p, states):
    # Heights h[i] satisfy x[i] = 1 + h[i] - h[i-1], indices cyclic.
    # Keep one bit per possible previous omission, including bit n for none.
    n = len(p)
    flat = (0,)*n
    frontier = {}
    for x in states:
        a = []
        h = 0
        for value in x:
            h += value - 1
            a.append(h)
        if any(a):
            frontier[tuple(a)] = 1 << n
    bound = 2*((n-1)//2+2*(n//2)-1)
    transitions = {}
    for step in range(1, bound+1):
        new = {}
        for h, previous in frontier.items():
            if h not in transitions:
                dest = []
                for skip in range(n+1):
                    a = list(h)
                    for k in p:
                        if k != skip:
                            a[k] = (a[k-1]+a[(k+1) % n])//2
                    # Translate to the unique representative with last height zero.
                    dest.append(tuple(v-a[-1] for v in a))
                transitions[h] = dest
            for i, t in enumerate(transitions[h]):
                if t != flat and (i == n or previous != 1 << i):
                    new[t] = new.get(t, 0) | (1 << i)
        if not new:
            return step
        frontier = new
    raise ArithmeticError("Upper bound exceeded")


def trace(x, p, omissions):
    rows = [''.join(map(str, x))]
    for index, i in enumerate(omissions):
        require(i in range(len(p)+1), "Bad omission")
        require(not index or i == len(p) or i != omissions[index-1], "Repeated omission")
        require(0 in x, "Already balanced")
        x = sweep(x, p, i)
        rows.append(''.join(map(str, x)))
    require(0 not in x, "Trace stopped too soon")
    print(" -> ".join(rows))


def main():
    expected = {
        3: {2: 2}, 4: {3: 4}, 5: {5: 6}, 6: {5: 2, 6: 10},
        7: {8: 18}, 8: {6: 1, 8: 5, 9: 28}, 9: {11: 58},
    }
    print("sites | starts | classes | (worst sweeps, classes) | one optimal order")
    for n in range(3, 10):
        states = [x for x in product(range(3), repeat=n) if sum(x) == n]
        groups = orders(n)
        scores = {}
        for p in groups.values():
            v = backward(p, states)
            require(v == forward(p, states), ("Cross-check failed", p))
            scores[p] = v
        histogram = Counter(scores.values())
        require(histogram == expected[n], histogram)
        best = min(scores, key=lambda p: (scores[p], p))
        if n <= 6:
            # Bypass all order reductions as a further check at small sizes.
            raw = [forward(p, states) for p in permutations(range(n))]
            require(set(raw) == set(scores.values()), ("Reduction", n))
        print(n, len(states), len(groups), sorted(histogram.items()), best, sep=" | ")
    trace((2, 2, 1, 0, 0), tuple(range(5)), (1, 2, 0, 1, 5))
    trace((2,)*4+(0,)*4, (0, 2, 1, 4, 3, 6, 5, 7), (3, 8, 5, 8, 4, 8))
    require(sweep((2, 0, 1), (0, 1, 2), 0) == (2, 0, 1), "Permanent omission")
    print("Both methods agree. Unreduced order checks passed through six sites.")


if __name__ == "__main__":
    main()

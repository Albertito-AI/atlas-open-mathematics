"""Read spans.txt, reconstruct the records and check one-mark changes."""
from collections import Counter
from itertools import combinations, product
from math import comb
from pathlib import Path


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def separations(marks):
    records = {}
    for x in sorted(marks - {0, max(marks)}):
        records[x] = Counter(b-a for a, b in combinations(sorted(marks-{x}), 2))
    return {(x, y): sum((records[x]-records[y]).values())
            for x, y in combinations(records, 2)}


def read():
    lines = iter(Path(__file__).with_name('spans.txt').read_text().splitlines())
    rulers = {}
    represented = 0
    for n in range(4, 19):
        size, q, span, total, count = map(int, next(lines).split()[1::2])
        require(size == n and q == (n-1)//2, n)
        require(total == comb(span, n-1), n)
        represented += total
        candidates = set()
        for _ in range(count):
            a = frozenset(map(int, next(lines).split()))
            require(len(a) == n and min(a) == 0 and max(a) == span, a)
            require(min(separations(a).values()) >= q, a)
            candidates.add(a)
        require(len(candidates) == count > 0, n)
        require(all(frozenset(span-x for x in a) in candidates
                    for a in candidates), n)
        rulers[n] = span, candidates
    require(next(lines, None) is None, 'extra data')
    print('Sets represented', represented)
    print('Winners measured again', sum(len(v) for _, v in rulers.values()))
    return rulers


def main():
    rulers = read()
    print('n to span minimum_moves trials both_fail old_only new_only neither')
    for n in range(4, 18):
        L, small = rulers[n]
        L2, large = rulers[n+1]
        if L != L2:
            continue
        moves = min(len(a-b) for a, b in product(small, large))
        q = n//2
        counts = Counter()
        for a in small:
            for z in set(range(1, L)) - a:
                fail = [pair for pair, d in separations(a|{z}).items() if d < q]
                old = any(z not in pair for pair in fail)
                new = any(z in pair for pair in fail)
                require((a|{z} in large) == (not fail), (a, z))
                counts[old, new] += 1
        trials = sum(counts.values())
        require(trials == len(small)*(L+1-n), n)
        require((moves == 0) == (counts[False, False] > 0), n)
        print(n, n+1, L, moves, trials, counts[True, True], counts[True, False],
              counts[False, True], counts[False, False])


if __name__ == '__main__':
    main()

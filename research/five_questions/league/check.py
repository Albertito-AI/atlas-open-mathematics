"""F03, revision 1. Exhaust all cyclic patterns at odd n from 5 through 15."""
from collections import Counter
from itertools import combinations, product


def require(ok, witness):
    if not ok:
        raise ValueError(witness)


def fixture(n, pattern):
    # Ordered pairs give winner and loser. The leader has label n.
    games = []
    pairs = set()
    for r in range(n):
        day = [(n, r)] + [((r-d) % n, (r+d) % n) for d in pattern]
        require(sorted(i for game in day for i in game) == list(range(n+1)), day)
        games.append(day)
        pairs.update(tuple(sorted(game)) for game in day)
    require(pairs == set(combinations(range(n+1), 2)), 'pair missing')
    return games


def full_search(n, pattern):
    # Method one. Try selected round sets in increasing order.
    losses = [sum(1 << ((i-d) % n) for d in pattern) for i in range(n)]
    low = (2*n*(n+2) + 3*n-2) // (3*n-1)
    for count in range(low, n+1):
        for days in combinations(range(n), count):
            mask = sum(1 << r for r in days)
            if all(count+(row & mask).bit_count() >= n+2 for row in losses):
                return count, days
    raise ValueError(pattern)


def independent(n, games):
    # Method two. Remove results, start with the full official score,
    # try missing days in decreasing number. Count losses day by day.
    # Rotation permits labelling one missing day zero.
    total = Counter(w for day in games for w, _ in day)
    require(total[n] == n and all(total[i] == (n-1)//2 for i in range(n)), total)
    # More than (n-1)//2 missing makes the unchanged rival score sufficient.
    for m in range((n-1)//2, 0, -1):
        for tail in combinations(range(1, n), m-1):
            # First make every omitted game go against the leader.
            # A rival gains one on that fixture if it was omitted.
            worst = [total[i] for i in range(n)]
            for r in (0,) + tail:
                for _, loser in games[r]:
                    worst[loser] += 1
            # A reversal costs two points of margin against a
            # reported direct opponent and one against everyone else.
            if all(worst[i] + (1 if i == 0 or i in tail else 2) < n-m
                   for i in range(n)):
                return n-m
    return n


def literal(n, games):
    # Method three, n=5 only. Generate every corrected scoresheet even
    # after failure. No formula, symmetry reduction or counting bound.
    checks = 0
    winning = []
    all_games = [(r, w, l) for r, day in enumerate(games) for w, l in day]
    for mask in range(1 << n):
        known = [(w, l) for r, w, l in all_games if mask >> r & 1]
        missing = [(w, l) for r, w, l in all_games if not (mask >> r & 1)]
        ok = True
        for bits in product((0, 1), repeat=len(missing)):
            score = [0] * (n+1)
            for game, bit in zip(missing, bits):
                score[game[bit]] += 1
            for w, _ in known:
                score[w] += 1
            for w, l in [(0, 0)] + known:
                score[w] -= 1
                score[l] += 1
                checks += 1
                if max(score[:n]) >= score[n]:
                    ok = False
                score[w] += 1
                score[l] -= 1
        if ok:
            winning.append(mask)
    require(winning == [(1 << n)-1], winning)
    return checks


def main():
    literal_count = 0
    for n in range(5, 16, 2):
        histogram = Counter()
        for pattern in product(*[(d, n-d) for d in range(1, (n+1)//2)]):
            games = fixture(n, pattern)
            k, days = full_search(n, pattern)
            require(k == independent(n, games), (n, pattern, k))
            if n == 5:
                literal_count += literal(n, games)
            histogram[k] += 1
        print('n', n, 'minimum rounds and pattern counts', sorted(histogram.items()))
    print('n 5 literal corrected score tables', literal_count)
    for pattern in [tuple(range(1, 6)), (1, 3, 4, 5, 9)]:
        k, days = full_search(11, pattern)
        print('n 11 D', pattern, 'first smallest set', days)
        if 9 in pattern:
            require(k == 10, days)
            counts = Counter((x-y) % 11 for x in pattern for y in pattern if x != y)
            require(counts == Counter({i: 2 for i in range(1, 11)}), counts)
            games = fixture(11, pattern)
            for k2, expected in [(8, 0), (9, 55)]:
                valid = 0
                for chosen in combinations(range(11), k2):
                    losses = Counter(l for r in chosen for _, l in games[r])
                    if all(k2 > 11-losses[i] for i in range(11)):
                        valid += 1
                require(valid == expected, (k2, valid))
                print('n 11 squares without errors', k2, 'days, valid selections', valid)
        else:
            require(k == 9, days)


if __name__ == '__main__':
    main()

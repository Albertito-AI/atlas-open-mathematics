"""F02 revision 1. Run python3 -B -I check.py, no files or packages needed."""
from collections import Counter
from itertools import combinations
from math import comb

# Fixed inputs. Columns are n, first span, number of labelled winners.
CASES = ((4,4,2), (5,7,2), (6,8,6), (7,11,6), (8,11,2), (9,14,2),
         (10,16,4), (11,19,2), (12,20,12))


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def passes(marks, target):
    """Two bit sets encode the distances seen at least once and twice."""
    signatures = []
    for x in marks[1:-1]:
        one = two = 0
        for y in marks:
            bit = 1 << abs(x-y)
            two |= one & bit
            one |= bit
        # Including the single zero at each centre leaves separation unchanged.
        for a, b in signatures:
            overlap = (one & a).bit_count() + (two & b).bit_count()
            if len(marks) - overlap < target:
                return False
        signatures.append((one, two))
    return True


def direct(marks):
    """Independent measurement after deletion, plus the arithmetic-run check."""
    decks = {}
    for x in marks[1:-1]:
        survivors = [u for u in marks if u != x]
        decks[x] = Counter(v-u for u, v in combinations(survivors, 2))
    distances = []
    for x, y in combinations(decks, 2):
        distance = sum((decks[x] - decks[y]).values())
        unmatched = set(marks) - {x+y-t for t in marks}
        ends = [u for u in unmatched if u+y-x not in unmatched]
        require(distance == len(ends), (marks, x, y, distance, ends))
        distances.append(distance)
    symmetric = tuple(marks[-1]-t for t in reversed(marks)) == marks
    require((min(distances) == 0) == symmetric, marks)
    return min(distances)


def run():
    require(direct((0, 1, 2, 3, 5, 9, 11)) == 3, 'worked example')
    require(direct((0, 1, 3, 4)) == 0, 'symmetric control')
    require(direct((0, 1, 2, 4)) == 2, 'asymmetric control')
    print('n target span sets_tested winners first_ruler')
    replays = 0
    for n, limit, count in CASES:
        threshold = (n-1)//2
        tested = 0
        for span in range(n-1, limit+1):
            winners = []
            for inner in combinations(range(1, span), n-2):
                marks = (0, *inner, span)
                tested += 1
                keep = passes(marks, threshold)
                if keep or n <= 8:
                    require(keep == (direct(marks) >= threshold), marks)
                    replays += 1
                if keep:
                    winners.append(marks)
            require(len(winners) == (count if span == limit else 0), (n, span))
        require(tested == comb(limit, n-1), ('incomplete search', n))
        print(n, threshold, limit, tested, len(winners), *winners[0])
    print('Direct deletion replays including every winner', replays)


if __name__ == '__main__':
    run()

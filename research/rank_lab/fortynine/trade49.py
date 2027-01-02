"""Check whether replacing any pair of terms in list A by one term is possible.

All labels are omitted-digit words in numerical order. No network or files.
"""
from collections import Counter
from itertools import combinations, product

LABELS = (
    1, 21, 38, 69, 135, 193, 215, 274, 337, 342, 350, 368, 468, 576, 643,
    656, 670, 719, 764, 900, 918, 967, 1052, 1061, 1116, 1138, 1233, 1241,
    1242, 1264, 1309, 1358, 1368, 1444, 1458, 1498, 1543, 1583, 1619,
    1737, 1773, 1777, 1822, 1863, 1880, 1921, 2006, 2151, 2159,
)
WORDS = tuple(product(range(3),repeat=7))


def main():
    if (len(LABELS) != 49 or tuple(sorted(set(LABELS))) != LABELS
            or any(type(t) is not int or not 0 <= t < len(WORDS) for t in LABELS)):
        raise ValueError("Invalid support")
    touches = [{t for t in LABELS if all(i != j for i,j in zip(row,WORDS[t]))}
               for row in WORDS]
    if not all(touches):
        raise ValueError("Original row gap")
    losses = [sum(s == {t} for s in touches) for t in LABELS]
    print("Rows lost on single deletion, minimum and maximum",min(losses),max(losses))
    hist = Counter()
    for a,b in combinations(LABELS,2):
        removed = {a,b}
        lost = [row for row,s in zip(WORDS,touches) if s <= removed]
        blocked = [j for j in range(7) if len({row[j] for row in lost}) == 3]
        if not blocked:
            raise ValueError(("Could cover all gaps",a,b))
        hist[len(blocked)] += 1
        if (a,b) == (1,21):
            print("Remove 1 and 21, empty row labels",*[WORDS.index(row) for row in lost])
            print("Blocked coordinates, zero-based",*blocked)
    print("Pairs",sum(hist.values()))
    print("Number of blocked coordinates and count",sorted(hist.items()))


if __name__ == "__main__":
    main()

"""Find a 49-term example in a selected family, CPython 3.10+.

This deterministic replay fixes one diagonal group and varies two others
under permutations. The family was selected after a broader heuristic
search. There are no external inputs and no claim of minimality.
"""
from functools import lru_cache
from itertools import permutations, product


BASE = (18, 31, 56, 60, 76, 82, 84, 92, 129, 133, 152, 178, 195, 203, 226, 242)
WORDS = tuple(product(range(3), repeat=5))
CROSS = (1, 21, 38, 69)


def image(labels, order, maps):
    """Permute coordinates, then substitute digits in output order."""
    def value(t):
        return sum(3**(4-j)*int(maps[j][WORDS[t][i]]) for j,i in enumerate(order))
    return tuple(sorted(value(t) for t in labels))


def family(removed, anchors):
    """Send four anchor words to 0, 4, 2, 7 by all compatible maps."""
    columns = list(zip(*(WORDS[t] for t in anchors)))
    targets = list(zip(*(WORDS[t] for t in (0,4,2,7))))
    group = tuple(t for t in BASE if t != removed)
    images = set()
    for order in permutations(range(5)):
        options = []
        for i, target in zip(order, targets):
            options.append([p for p in permutations(range(3))
                            if tuple(p[x] for x in columns[i]) == target])
        for maps in product(*options):
            images.add(image(group, order, maps))
    return sorted(images)


@lru_cache(None)
def tile(t):
    """Omission label to the 128 nonzero positions, in binary arithmetic."""
    digits = [t//(3**k) % 3 for k in range(6,-1,-1)]
    choices = [[a for a in range(3) if a != d] for d in digits]
    pairs = []
    for word in product(*choices):
        r = c = 0
        for x, d in zip(word, digits):
            r = 3*r+x
            c = 3*c+(3-x-d)
        pairs.append((r, 1 << c))
    return pairs


def rows(labels):
    result = [0]*2187
    for t in labels:
        for i, bit in tile(t):
            result[i] ^= bit
    return result


def rank(binary_rows):
    pivots = {}
    for row in binary_rows:
        while row:
            k = row.bit_length()
            if k not in pivots:
                pivots[k] = row
                break
            row ^= pivots[k]
    return len(pivots)


def main():
    fixed = image((t for t in BASE if t != 195), (0,1,2,4,3),
                  ("210","201","012","102","201"))
    first = family(133, (46,130,208,133))
    second = family(195, (191,192,190,195))
    print("Group sizes",len(fixed),len(first),len(second))
    best = 0
    checks = 0
    successes = []
    for a,b in product(first,second):
        labels = sorted([9*t+u for u,group in ((0,fixed),(4,a),(8,b))
                         for t in group]+list(CROSS))
        if len(set(labels)) != 49:
            raise ValueError("Repeated term")
        m = rows(labels)
        if not all(m):
            continue
        singles = [x for x in m if x.bit_count() == 1]
        if len(set(singles)) < len(singles):
            continue
        checks += 1
        r = rank(m)
        best = max(best,r)
        if r == 2186:
            successes.append(labels)
    print("Pairs",len(first)*len(second),"rank calculations",checks)
    print("Highest binary rank",best,"successes",len(successes))
    if not successes:
        raise ValueError("No solution in this family")
    for labels in successes:
        print("Labels",*labels)


if __name__ == '__main__':
    main()

"""Cross-check the support lines from ./seven --list by bipartite matching."""
from collections import Counter
from itertools import product
import sys

words = list(product(range(3), repeat=5))
index = {word: i for i, word in enumerate(words)}
edges = []
for tile in words:
    choices = []
    for i, row in enumerate(words):
        if all(a != b for a, b in zip(tile, row)):
            col = tuple(3-a-b for a, b in zip(tile, row))
            choices.append((i, index[col]))
    edges.append(choices)

def check(tiles):
    adj = [[] for _ in words]
    for t in tiles:
        for r, x in edges[t]:
            adj[r].append(x)
    singleton = [neighbours[0] for neighbours in adj if len(neighbours) == 1]
    if not all(adj) or len(singleton) != len(set(singleton)):
        raise ValueError("Incoming support failed the coverage or singleton test")
    mate = {}

    def augment(r, seen):
        if r in seen:
            return False
        seen.add(r)
        for x in adj[r]:
            if x not in mate or augment(mate[x], seen):
                mate[x] = r
                return True
        return False

    for r in range(243):
        augment(r, set())
    # Exhibit an upper bound of the same size. Close the unmatched rows
    # under taking neighbours and then the rows matched to those neighbours.
    rows = set(range(243)) - set(mate.values())
    while True:
        neighbours = {x for r in rows for x in adj[r]}
        if not neighbours <= mate.keys():
            raise ValueError("Matching is incomplete")
        new = {mate[x] for x in neighbours} - rows
        if not new:
            break
        rows.update(new)
    upper = 243 - len(rows) + len(neighbours)
    if upper != len(mate) or upper >= 242:
        raise ValueError(("Failed to obtain a sufficient upper bound", tiles))
    return upper

if __name__ == "__main__":
    cases = set()
    count = Counter()
    bounds = []
    for line in sys.stdin:
        if not line.startswith("P "):
            continue
        tiles = tuple(map(int, line.split()[1:]))
        if len(tiles) != 16 or tiles != tuple(sorted(set(tiles))) or tiles[0] < 0 or tiles[-1] > 242:
            raise ValueError("Invalid indices")
        if tiles in cases:
            raise ValueError("Duplicate support")
        cases.add(tiles)
        sizes = tuple(sum(t//81 == digit for t in tiles) for digit in range(3))
        count[sizes] += 1
        bounds.append(check(tiles))
    if count != Counter({(6, 7, 3): 2, (5, 7, 4): 1358}) or max(bounds) != 238:
        raise ValueError(("Unexpected cases or upper bounds", count))
    print("Checked 1,360 distinct listed supports. Largest matching size in this filtered list is 238.")

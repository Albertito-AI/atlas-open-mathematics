"""Check the final 11 short row certificates using explicit ternary words."""
from itertools import product
from pathlib import Path

words = list(product(range(3), repeat=5))
index = {w: i for i, w in enumerate(words)}


def check(tiles, rows, cols):
    if len(tiles) != 15 or len(set(tiles)) != 15:
        raise ValueError("Invalid support")
    if not set(tiles + rows + cols) <= set(range(243)):
        raise ValueError("Invalid label")
    if any(sum(words[t][j] == x for t in tiles) != 5
           for j in range(5) for x in range(3)):
        raise ValueError("Unbalanced support")
    if len(set(rows)) < len(set(cols)) + 2:
        raise ValueError("Insufficient row loss")
    adj = []
    for r in words:
        targets = []
        for t in tiles:
            if all(i != j for i, j in zip(r, words[t])):
                opposite = tuple(({0, 1, 2} - {i, j}).pop() for i, j in zip(r, words[t]))
                targets.append(index[opposite])
        adj.append(targets)
    if {x for r in rows for x in adj[r]} != set(cols):
        raise ValueError("Incorrect column set")

    # Supplementary matching check. The row certificate above already
    # suffices to rule out size 242 for this support.
    matched = {}

    def augment(r, seen):
        if r in seen:
            return False
        seen.add(r)
        for x in adj[r]:
            if x not in matched or augment(matched[x], seen):
                matched[x] = r
                return True
        return False

    for r in range(243):
        augment(r, set())
    if len(matched) != 231:
        raise ValueError("Unexpected matching size")
    unmatched = set(range(243)) - set(matched.values())
    while True:
        reached = {x for r in unmatched for x in adj[r]}
        new = unmatched | {matched[x] for x in reached}
        if new == unmatched:
            break
        unmatched = new
    if (len(unmatched), len(reached)) != (51, 39):
        raise ValueError("Unexpected alternating-path certificate")


def main():
    supports = set()
    for line in Path(__file__).with_name("balanced.txt").read_text().splitlines():
        if not line.startswith("CASE "):
            continue
        parts = line.split()
        i, j = parts.index("ROWS"), parts.index("COLS")
        tiles = list(map(int, parts[1:i]))
        rows = list(map(int, parts[i+1:j]))
        cols = list(map(int, parts[j+1:]))
        check(tiles, rows, cols)
        supports.add(tuple(sorted(tiles)))
    if len(supports) != 11:
        raise ValueError("Expected eleven listed supports")
    print("All 11 final certificates checked. Each support has matching size 231.")


if __name__ == "__main__":
    main()

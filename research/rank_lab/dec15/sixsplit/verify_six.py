"""Rebuild and check every listed Hall obstruction from the five digits alone."""
from collections import Counter
from itertools import product
from pathlib import Path

WORDS = list(product(range(3), repeat=5))
INDEX = {w: i for i, w in enumerate(WORDS)}

def parse(fields):
    numbers = [int(s) for s in fields]
    if numbers != sorted(set(numbers)) or not set(numbers) <= set(INDEX.values()):
        raise ValueError("Invalid word indices")
    return numbers

def verify():
    cases = set()
    for line in Path(__file__).with_name("result.txt").read_text().splitlines():
        if not line.startswith("Matching "):
            continue
        fields = line.split()
        r, x = fields.index("R"), fields.index("X")
        tiles = parse(fields[3:r])
        rows = parse(fields[r+1:x])
        cols = parse(fields[x+1:])
        if fields[2] != "T" or len(tiles) != 15:
            raise ValueError("Invalid support")
        if Counter(WORDS[t][0] for t in tiles) != {0: 5, 1: 6, 2: 4}:
            raise ValueError("Unexpected first-digit split")
        reached = set()
        for row in rows:
            for tile in tiles:
                pairs = list(zip(WORDS[row], WORDS[tile]))
                if all(a != b for a, b in pairs):
                    # The column digit is the third symbol, for each position.
                    key = tuple(next(iter({0, 1, 2} - {a, b})) for a, b in pairs)
                    reached.add(INDEX[key])
        if reached != set(cols) or (len(rows), len(cols)) != (104, 75):
            raise ValueError("Invalid Hall witness")
        if int(fields[1]) != 243 - len(rows) + len(cols):
            raise ValueError("Matching claim inconsistent with witness")
        cases.add(tuple(tiles))
    if len(cases) != 12:
        raise ValueError("Expected twelve distinct supports")
    print("Verified 12 certificates. Each confines 104 rows to 75 columns, so rank is at most 214 for that support.")

if __name__ == "__main__":
    verify()

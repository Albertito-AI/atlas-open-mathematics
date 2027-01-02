"""Compare the output of ordered.cpp with a specified copy of the release.

Usage: python3 -I compare.py path/to/dec15
Run from the directory with the .sets and .counts files. Reference JavaScript
is read as plain text only. No external packages or network calls.
"""
import base64
import hashlib
from itertools import product
from math import comb
from pathlib import Path
import re
import sys


def require(value, message):
    if not value:
        raise ValueError(message)


def normal(s):
    # Only the equal sixes in (6,6,4) are unordered in the earlier transcript.
    if s[5] < 81 <= s[6] and s[11] < 162 <= s[12]:
        a, b = sorted((s[:6], bytes(i-81 for i in s[6:12])))
        return a+bytes(i+81 for i in b)+s[12:]
    return s


def read_rows(path):
    return [tuple(map(int, row.split())) for row in path.read_text().splitlines()]


def table(label, root):
    k = int(label[2])
    data = read_rows(Path(label+'.counts'))
    require(len(data) == {2: 4, 3: 20, 4: 144, 5: 1245}[k], 'orbit count')
    require(sum(r[k] for r in data) == comb(81, k), 'orbit sizes')
    require(len(set(r[:k] for r in data)) == len(data), 'duplicate class')
    total = [sum(x) for x in list(zip(*data))[k+1:]]
    if label == '565':
        lines = (root/'sixteen655/sixteen655.txt').read_text().splitlines()[2:-1]
        check = [tuple(map(int, s.split()[1:14])) for s in lines]
        require(data == check, 'changed representative, weight or count in 565')
    elif label == '664':
        lines = (root/'sixteen664/split664.txt').read_text().splitlines()[2:146]
        check = [tuple(map(int, s.split()[1:10])) for s in lines]
        require([r[:4]+r[5:7]+r[9:12] for r in data] == check, '664 mismatch')
    else:
        s = (root/'sixteen7/summary.txt').read_text().splitlines()
        line = ' '.join(s[2*k-4:2*k-2])
        numbers = list(map(int, re.findall(r'\d+', line)))
        require(numbers[:7] == [k, comb(81, k), len(data), *total[:2], *total[4:6]],
                'sevenfold summary mismatch')
    return total[-1]


def make_edges():
    words = list(product(range(3), repeat=5))
    # For omitted digit x the pair of row symbols available is listed here.
    choices = ((1, 2), (0, 2), (0, 1))
    indices = {w: i for i, w in enumerate(words)}
    edges = []
    for t in words:
        tile = []
        for r in product(*(choices[x] for x in t)):
            c = tuple(3-x-y for x, y in zip(t, r))
            tile.append((indices[r], 1 << indices[c]))
        edges.append(tile)
    return edges


def obstruction(s, edges):
    # Discard all current singleton columns in one batch. All newly zero rows
    # give an explicit deficient collection when the accumulated loss is large.
    rows = [0]*243
    for t in s:
        for r, mask in edges[t]:
            require(not rows[r] & mask, 'overlapping entries')
            rows[r] |= mask
    original = rows[:]
    require(all(rows), 'unexpected initial empty row')
    singles = [m for m in rows if m.bit_count() == 1]
    require(len(singles) == len(set(singles)), 'initial singleton collision')
    while True:
        remove = 0
        for m in rows:
            if m.bit_count() == 1:
                remove |= m
        if not remove:
            break
        rows = [m & ~remove for m in rows]
    # Rebuild the entire neighbourhood of all emptied rows in the *original*
    # incidence matrix. Even faulty deletion logic cannot fake this inequality.
    neighbours = 0
    for i, m in enumerate(rows):
        if not m:
            neighbours |= original[i]
    return rows.count(0) - neighbours.bit_count()


def main(root):
    script = (root/'web/results/last16.js').read_text()
    packed = script.split('const records = `', 1)[1].split('`', 1)[0]
    raw = base64.b64decode(''.join(packed.split()), validate=True)
    require(len(raw) == 10373*16, 'wrong archive size')
    old = [raw[i:i+16] for i in range(0, len(raw), 16)]
    require(all(max(s)<243 and list(s)==sorted(set(s)) for s in old), 'archive label')
    require(len(set(map(normal, old))) == len(old), 'duplicate archive record')
    graph = make_edges()
    # Positive control uses omission indices, converted from pair ordinals.
    witness = (0,16,39,47,52,64,90,109,113,150,158,160,166,182,186,211,224)
    require(obstruction([242-x for x in witness], graph) <= 1, 'positive control')
    fresh = []
    print('split  sets  shared_suffix  minimum_deficit')
    for label in ('772', '673', '574', '664', '565'):
        count = table(label, root)
        current = [bytes(r) for r in read_rows(Path(label+'.sets'))]
        require(count == len(current) == len(set(current)), 'count or uniqueness')
        losses = []
        for s in current:
            require(len(s) == 16 and list(s) == sorted(set(s)), 'invalid support')
            require(tuple(sum(i//81 == j for i in s) for j in range(3)) ==
                    tuple(map(int, label)), 'prefix mismatch')
            if label == '565':
                for p in (1, 3, 9, 27):
                    require(sorted(sum(i//p%3 == j for i in s) for j in range(3)) ==
                            [5, 5, 6], 'suffix mismatch')
            loss = obstruction(s, graph)
            require(loss >= 2, ('unresolved', s.hex()))
            losses.append(loss)
        overlap = sum(len({i%81 for i in s}) < 16 for s in current)
        print(label, len(current), overlap, min(losses, default='-'))
        fresh.extend(current)
    require(len(fresh) == len(old) and sorted(fresh) == sorted(map(normal, old)),
            'full lists disagree')
    print('Records reoriented', sum(s != normal(s) for s in old))
    print('Matched', len(fresh), 'records, no unresolved neighbourhoods')
    print('SHA256 sorted normalised bytes', hashlib.sha256(b''.join(sorted(fresh))).hexdigest())


if __name__ == '__main__':
    main(Path(sys.argv[1]))

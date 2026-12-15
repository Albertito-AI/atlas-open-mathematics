"""Check the eight row-set certificates in independent.log directly from the digits."""
from itertools import product
from pathlib import Path

words = list(product(range(3), repeat=5))
index = {w: i for i, w in enumerate(words)}

def neighbours(tiles, rows):
    reached = set()
    for r in rows:
        for t in tiles:
            if all(x != y for x,y in zip(words[r], words[t])):
                col = tuple(3-x-y for x,y in zip(words[r], words[t]))
                reached.add(index[col])
    return reached

def check():
    lines = Path(__file__).with_name('independent.log').read_text().splitlines()
    verified = set()
    for i, line in enumerate(lines):
        if not line.startswith('CANDIDATE '):
            continue
        fields = line.split()
        tiles = []
        for digit, (letter, size) in enumerate(zip('ABC', (5,5,4))):
            k = fields.index(letter)+1
            tiles.extend(81*digit+int(x) for x in fields[k:k+size])
        if len(set(tiles)) != 14 or min(tiles)<0 or max(tiles)>242:
            raise ValueError("Bad tile set")
        cert = lines[i+1].split()
        x = cert.index('X')
        rows = set(map(int, cert[4:x]))
        cols = set(map(int, cert[x+1:]))
        if cert[0]!='HALL' or cert[3]!='R' or not rows <= set(range(243)):
            raise ValueError("Bad certificate")
        if (len(rows),len(cols))!=(68,43) or cols != neighbours(tiles,rows):
            raise ValueError("Neighbourhood mismatch")
        verified.add(tuple(sorted(tiles)))
    if len(verified)!=8:
        raise ValueError("Expected eight different listed cases")
    print("Checked 8 listed supports. Each certificate confines 68 rows to 43 columns.")

if __name__ == '__main__':
    check()

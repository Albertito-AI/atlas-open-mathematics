"""Run from here with -I. Read JS as inert data only."""
from pathlib import Path
from base64 import b64decode
from collections import Counter
from sys import argv
from runpy import run_path
h = run_path('hall.py')
assert __debug__
def split(w):
    return tuple(sum(x//81==i for x in w) for i in range(3))

def normal(w):
    if split(w)==(6,6,4) and w[:6]>bytes(t-81 for t in w[6:12]):
        return bytes([t-81 for t in w[6:12]]+[t+81 for t in w[:6]])+w[12:]
    return w

raw = b64decode(Path(argv[1]).read_text().split('const records = `')[1].split('`')[0])
assert len(raw)==10373*16
archive = {raw[i:i+16] for i in range(0,len(raw),16)}
assert len(archive)==10373
expected = {normal(w) for w in archive}
assert len(expected)==len(archive)
print('reoriented',len(archive-expected))
lines = Path('sets.dat').read_text().splitlines()
actual = {bytes(map(int,line.split())) for line in lines}
print('generated, archived, extras, missing',len(actual),len(expected),
      len(actual-expected),len(expected-actual))
assert len(lines)==len(actual) and expected==actual
for k in [(7,7,2),(6,7,3),(5,7,4),(6,6,4),(5,6,5)]:
    group = sorted(w for w in actual if split(w)==k)
    common = sum(len({t%81 for t in w})<16 for w in group)
    caps=Counter()
    for w in group:
        rows=h['matrix'](w,5)
        assert all(rows)
        forced=[r[0] for r in rows if len(r)==1]
        assert len(forced)==len(set(forced))
        cap,_,_=h['bounds'](rows)
        assert cap<242
        caps[cap]+=1
    print('split',k,'total',len(group),'overlap',common,'matching counts',sorted(caps.items()))

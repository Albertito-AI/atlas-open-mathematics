"""Follow-up after finding Brink. Expand his table by columns, independently."""
from collections import Counter
from itertools import product

# Seven lines on p. 8 of Brink (2011), T(7,3). Digit strings read downwards.
table = ["00000000000111111111122222222",
         "00001111222000011112200112222",
         "00110011222001100112222220011",
         "01020212012120202010201120112",
         "01122120102202112012110200102",
         "01202012012122020010210211021",
         "01211220102201221012101021020"]
if list(map(len,table)) != [29]*7:
    raise ValueError('width')
edges = [set() for _ in range(2187)]
for word in zip(*table):
    pairs = []
    for d in word:
        x,y = sorted(set('012') - {d})
        pairs.append(((x,y),(y,x)))
    for path in product(*pairs):
        a,b = (int(''.join(digits),3) for digits in zip(*path))
        edges[a].add(b)
if not all(edges):
    raise ValueError('uncovered')
singles = Counter(next(iter(e)) for e in edges if len(e)==1)
print('Singleton rows, columns',sum(singles.values()),len(singles))
if sum(singles.values())-len(singles)!=355 or edges[3]!=edges[661] or edges[3]!={1829}:
    raise ValueError('Brink transcription')

# Keep absorbing rows with exactly one available column.
columns = set()
while True:
    more = set()
    for row in edges:
        if len(row-columns)==1:
            more.update(row-columns)
    if not more:
        break
    columns |= more
rows = [i for i,e in enumerate(edges) if e <= columns]
union = set().union(*(edges[i] for i in rows))
print('Trapped rows, actual neighbours, rank ceiling',len(rows),len(union),
      2187-len(rows)+len(union))

pivots = {}
for e in edges:
    v = sum(1<<j for j in e)
    while v:
        lead = v.bit_length()
        if lead not in pivots:
            pivots[lead] = v
            break
        v ^= pivots[lead]
print('All positive, binary rank',len(pivots))
if len(pivots)>2187-len(rows)+len(union):
    raise ValueError('inconsistent bounds')

# Follow-up. Compare with independent maximum matching and signed modular rank.
owner = {}
def extend(i, seen):
    for j in sorted(edges[i]):
        if j in seen:
            continue
        seen.add(j)
        if j not in owner or extend(owner[j], seen):
            owner[j] = i
            return True
    return False

for i in range(2187):
    extend(i,set())
trapped = set(range(2187))-set(owner.values())
while True:
    neighbour = set().union(*(edges[i] for i in trapped))
    extra = {owner[j] for j in neighbour} - trapped
    if not extra:
        break
    trapped |= extra
print('Matching, trapped, neighbours',len(owner),len(trapped),len(neighbour))
if len(owner) != 2187-len(trapped)+len(neighbour):
    raise ValueError('matching')

digits = list(product(range(3),repeat=7))
prime = 65521
for power in (0,1):
    pivots = {}
    for i,e in enumerate(edges):
        v = {}
        for j in e:
            sign = (-1)**sum(a>b for a,b in zip(digits[i],digits[j]))
            v[j] = sign * (3280-i-j)**power % prime
        while v:
            lead = min(v)
            if lead not in pivots:
                inv = pow(v[lead],-1,prime)
                pivots[lead] = {j:x*inv%prime for j,x in v.items()}
                break
            factor = v[lead]
            for j,x in pivots[lead].items():
                y = (v.get(j,0)-factor*x)%prime
                if y:
                    v[j] = y
                else:
                    v.pop(j,None)
    print('Power, modular rank',power,len(pivots))
    if len(pivots)>len(owner):
        raise ValueError('inconsistent')

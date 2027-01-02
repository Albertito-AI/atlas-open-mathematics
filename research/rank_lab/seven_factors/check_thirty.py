"""Finite obstruction for a 20-term slice of seven elementary factors.

Run with Python 3.10+ as python3 -B -I check_thirty.py.
Only the standard library is needed. The reduction is in thirty.md.
"""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, permutations, product
from functools import lru_cache

D = '012'
BASE = '0101 0110 0222 1122 1201 1210 2000 2011'.split()


def require(ok, context):
    if not ok:
        raise ValueError(context)


def four_table():
    """Complete the 0- and 1-parts of every labelled eight-word four-cover."""
    covers = set()
    for order in permutations(range(4)):
        for f in product(list(permutations(D)), repeat=4):
            h = frozenset(''.join(f[j][int(t[k])] for j,k in enumerate(order))
                          for t in BASE)
            covers.add(h)
    table = defaultdict(set)
    for h in covers:
        key = frozenset(t for t in h if t[0]!='2')
        table[key].add(frozenset(t[1:] for t in h if t[0]=='2'))
    print('Labelled four-digit covers', len(covers))
    return table


def drop(t,j):
    return t[:j]+t[j+1:]


def supplements(a,b,table):
    """All possible groups C of size five given 0A, 1B with A+B = BASE."""
    options = []
    for j in range(4):
        choices = []
        for x in D:
            part = [i+drop(t,j) for i,g in zip('01',(a,b)) for t in g if t[j]!=x]
            if len(set(part))==len(part):
                for o in table[frozenset(part)]:
                    choices.append((x,o))
        if not choices:
            return
        options.append(choices)
    for selection in product(*options):
        pool = []
        for word in product(D,repeat=4):
            t = ''.join(word)
            if all(t[j]==x or drop(t,j) in o for j,(x,o) in enumerate(selection)):
                pool.append(t)
        for c in combinations(pool,5):
            if all(sorted(drop(t,j) for t in c if t[j]!=x)==sorted(o)
                   for j,(x,o) in enumerate(selection)):
                yield c


@lru_cache(None)
def tile(t):
    """All row-column pairs of the term t."""
    return [(''.join(r), ''.join(str(3-int(x)-int(y)) for x,y in zip(r,t)))
            for r in product(*(D.replace(x,'') for x in t))]


def forced(h):
    """Group the terms of singleton rows by their column. Return None for a gap."""
    rows = defaultdict(list)
    for t in h:
        for r,c in tile(t):
            rows[r].append((c,t))
    if len(rows)!=3**len(h[0]):
        return None
    singles = defaultdict(list)
    for values in rows.values():
        if len(values)==1:
            c,t = values[0]
            singles[c].append(t)
    return singles


def has_five_clique(h,singles):
    edges = {tuple(sorted(p)) for v in singles.values() for p in combinations(v,2)}
    return any(all(p in edges for p in combinations(u,2))
               for u in combinations(sorted(h),5))


def five_candidates():
    table = four_table()
    for n in (4,5):
        for a in combinations(sorted(BASE),n):
            if n==4 and min(BASE) not in a:
                continue
            b = sorted(set(BASE)-set(a))
            for c in sorted(set(supplements(a,b,table))):
                yield [i+t for i,g in zip(D,(a,b,c)) for t in g]


@lru_cache(None)
def distance(t,u):
    return sum(x!=y for x,y in zip(t,u))


def profile(t,h):
    return tuple(sorted(distance(t,u) for u in h))


def signature(h):
    return tuple(sorted(profile(t,h) for t in h))


def orders(h):
    """All row orderings sorted by profile, keeping all ties."""
    groups = defaultdict(list)
    for t in h:
        groups[profile(t,h)].append(t)
    for arrangement in product(*(permutations(groups[k]) for k in sorted(groups))):
        yield [t for part in arrangement for t in part]


def labels(column):
    return dict(zip(dict.fromkeys(column+tuple(D)),D))


def normal(column):
    return ''.join(map(labels(column).__getitem__,column))


def key(order):
    return tuple(sorted(normal(column) for column in zip(*order)))


def equivalent(h,g):
    """Equal canonicalised columns for compatible orders give an explicit map."""
    expected = key(next(orders(h)))
    return any(key(o)==expected for o in orders(g))


def five_types():
    result = defaultdict(list)
    counts = Counter()
    for h in five_candidates():
        singles = forced(h)
        if singles is None:
            counts['incomplete'] += 1
        elif has_five_clique(h,singles):
            counts['clique'] += 1
        else:
            counts['kept'] += 1
            group = result[signature(h)]
            if not any(equivalent(g,h) for g in group):
                group.append(h)
    require(counts == {'incomplete': 140, 'clique': 57, 'kept': 356}, counts)
    print('Five-digit candidates', sorted(counts.items()))
    types = [h for group in result.values() for h in group]
    print('Types retained', len(types))
    for h in types:
        print(' '.join(sorted(h)))
    return types


def maps(a):
    """All symbol and coordinate maps taking a six-subset to a common form."""
    best = min(key(order) for order in orders(a))
    for order in orders(a):
        if key(order)!=best:
            continue
        groups = defaultdict(list)
        renames = []
        for j,col in enumerate(zip(*order)):
            require(len(set(col))>=2, ('A column is constant',a))
            groups[normal(col)].append(j)
            renames.append(labels(col))
        for choice in product(*(permutations(groups[k]) for k in sorted(groups))):
            yield best, [(j,renames[j]) for group in choice for j in group]


def extensions(types):
    pools = defaultdict(set)
    for h in types:
        for a in combinations(sorted(h),6):
            b = set(h)-set(a)
            for form,op in maps(a):
                image = tuple(sorted(''.join(tab[t[j]] for j,tab in op) for t in b))
                pools[form].add(image)
    return pools


def admissible(h,signatures):
    for j in range(1,6):
        if sorted(Counter(t[j] for t in h).values())!=[6,7,7]:
            return False
    for j in range(1,6):
        for x in D:
            tails = [drop(t,j) for t in h if t[j]!=x]
            if len(tails)==13 and signature(tails) not in signatures:
                return False
    return True


def main():
    types = five_types()
    signatures = set(map(signature,types))
    pools = extensions(types)
    print('Canonical six-word subsets',len(pools))
    print('Extensions across them',sum(map(len,pools.values())))
    count = Counter()
    for form,pool in pools.items():
        a = ['0'+''.join(row) for row in zip(*form)]
        for b,c in combinations_with_replacement(sorted(pool),2):
            count['joined'] += 1
            h = a+['1'+t for t in b]+['2'+t for t in c]
            if not admissible(h,signatures):
                continue
            count['tested'] += 1
            singles = forced(h)
            if singles is None:
                count['incomplete'] += 1
                continue
            top = max(map(len,singles.values()),default=0)
            require(top>=3, ('Unresolved 20-word cover',h))
            count['max forced '+str(top)] += 1
    require(len(types) == 5 and len(pools) == 1476, 'Unexpected reduction counts')
    require(sum(map(len, pools.values())) == 6640, 'Unexpected extension count')
    require(count == {'joined': 615472, 'tested': 1322, 'max forced 4': 1322}, count)
    print('Six-digit candidates',sorted(count.items()))


if __name__=='__main__':
    main()

"""Independent check. Run python3 referee.py > referee.txt (standard library only)."""
from fractions import Fraction as F
from itertools import product, permutations
from collections import Counter

def eligible(menu, base, w, t):
    cap = (100 - t) * (base[0] + w * base[1])
    return tuple(100 * (o + w*s) <= cap for o, s, c in menu)

def actual(menu, flags, bonus, orders):
    profits = tuple(bonus*e - c for (_, _, c), e in zip(menu, flags))
    return tuple(max(p, key=profits.__getitem__) for p in orders)

def criterion(menu, flags, bonus, i):
    c = menu[i][2]
    return (flags[i] and c - min(x[2] for x in menu) < bonus and
            all(k == i or not e or other[2] > c
                for k, (other, e) in enumerate(zip(menu, flags))))

def main_case():
    menu, base, bonus = ((82, 0, 1), (70, 30, 4)), (80, 20), 5
    orders = list(permutations(range(2)))
    cuts = {F(0), F(1)}
    print('Original menu. Residual = 100 times measured emissions less 100 times cap.')
    for t, (name, (o, s, c)) in product((3, 5), zip('AB', menu)):
        a, b = 100*o-(100-t)*base[0], 100*s-(100-t)*base[1]
        cut = F(-a, b)
        print(f'{t}% {name}: {a} {b:+d}w <= 0, so w', '>=' if b < 0 else '<=', cut)
        if 0 < cut < 1:
            cuts.add(cut)
    cuts = sorted(cuts)
    cells = [(f'[{cuts[0]}]', cuts[0])]
    for a, b in zip(cuts, cuts[1:]):
        cells += [(f'({a},{b})', (a+b)/2), (f'[{b}]', b)]
    print('Separate endpoints and interval midpoints suffice because every residual is affine.')
    print('w cell          eligible 3%/5%   AB priority   BA priority   paid rise both orders')
    for cell, w in cells:
        flags = [eligible(menu, base, w, t) for t in (3, 5)]
        winners = [actual(menu, e, bonus, orders) for e in flags]
        paths, results = [], []
        for i, j in zip(*winners):
            paths.append('AB'[i]+' -> '+'AB'[j])
            results.append(flags[0][i] and flags[1][j] and sum(menu[i][:2]) < sum(menu[j][:2]))
        shown = '/'.join(''.join(x for x, ok in zip('AB', e) if ok) or '-' for e in flags)
        print(f'{cell:16}{shown:17}{paths[0]:14}{paths[1]:14}{all(results)}')
        if not all(r == (F(22,97) <= w < F(6,19)) for r in results):
            raise AssertionError((cell, paths))
    print('Paid adverse switch A -> B exactly on [22/97,6/19). Physical totals 82 -> 100.')
    print('Eligible/ineligible payoffs: A 4/-1, B 1/-4. No payoff ties occur.')

def test(n):
    # w = 1/2, baseline (80,40), caps 97 then 95. Invert metric m and total T.
    projects = [(2*m-T, 2*(T-m), c)
                for m,T,c in product((95,97,99),(110,120),(0,1,5,6))]
    orders = list(permutations(range(n)))
    pairs = list(permutations(range(n), 2))
    counts = Counter()
    for menu in product(projects, repeat=n):
        lo, hi = (eligible(menu, (80,40), F(1,2), t) for t in (3,5))
        totals = tuple(o+s for o,s,c in menu)
        for bonus in (0,1,5,6,7):
            counts['cases'] += 1
            before, after = [actual(menu, e, bonus, orders) for e in (lo,hi)]
            paths = set(zip(before, after))  # same order used at both targets
            counts['top_tie_at_either_target'] += len(paths) > 1
            counts['orders_checked'] += len(orders)
            def adverse(i,j):
                return lo[i] and hi[j] and totals[i] < totals[j]
            if len(paths) > 1 and all(adverse(i,j) for i,j in paths):
                counts['all_orders_adverse_but_pair_varies'] += 1
            for i,j in pairs:
                counts['ordered_pair_tests'] += 1
                observed = paths == {(i,j)} and adverse(i,j)
                predicted = (criterion(menu,lo,bonus,i) and criterion(menu,hi,bonus,j)
                             and totals[i] < totals[j])
                counts['forced_paid_adverse_pairs'] += observed
                counts['disagreements'] += observed != predicted
                if observed != predicted:
                    raise AssertionError((menu, bonus, i, j, paths, observed, predicted))
    print(f'{n} projects: {dict(counts)}')

if __name__ == '__main__':
    main_case()
    print('\nEnumeration: all labelled menus, repetition allowed. Baseline (80,40), w=1/2.')
    print('Metrics 95,97,99 cover both eligible, only 3%, neither, with both caps hit exactly.')
    print('Totals 110,120; costs 0,1,5,6; bonuses 0,1,5,6,7. Cases count menu-bonus pairs.')
    print('Each priority permutation breaks payoff ties identically at both targets.')
    print('For each ordered pair compare the direct outcome under every permutation with')
    print('eligibility, strictly cheapest eligible, cost gap below bonus at each target, and a rise.')
    for n in (2,3):
        test(n)
    print('Scope: finite synthetic checks, not an empirical test or a general proof.')
    print('The pair must be fixed. A rise for every order alone can allow different winners.')

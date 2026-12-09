# The Two Missing Lamps, 10 December 2026 (Singapore)

In this desktop Chrome maintainer playthrough, I used Enter on **Play the math arcade** at [the homepage](https://alberttansinhon.com/), opened **Enter the Olympiad** and chose [The Two Missing Lamps](https://alberttansinhon.com/math-arcade/olympiad/#two-missing-lamps) by keyboard. This is the fixed five-switch lab case in proof edition 1.0.0. The previous [maintenance record](ARCADE_PLAYTEST_2026-12-09.md) covered Hard Nim. I reviewed recent repository changes and issue and pull request listings in the mathematics and profile repositories. This run was prompted by the rotation.

## Which schedule should the lab choose?

I revealed the second hint and expanded the worked model. With a budget of 14 settings, my choice for counting complete experiments was Schedule I. To exercise the specified warning (E on, A off), I chose Schedule II. Replacing 00110 with 00111 loses four complete experiments but exercises the warning once. The worked model made it clear why the one added setting cannot complete a new cube: a cube in which E varies needs four E-on settings. These are counts in an illustrative design, with no observed learner or laboratory outcomes.

I submitted **16** with Enter for the four-dimensional example asking how many cubes contain exactly one of two missing lamps. The page accepted it and explained the subtraction: 15 cubes through each point, seven through both, so twice eight survive this test. That feedback made it possible to check what was counted twice.

The [problem and worked model](../research/olympiad/problems/two-missing-lamps.md) matched the live example. I ran the published [application verifier](../research/olympiad/source/checks/verify-applications.py). All four application checks passed. The independent check below describes cubes by parity equations. It gives 620 distinct candidate experiments, counts of seven and three complete experiments, and warning counts of zero and one. It also checks the 16-cube answer for every one of the 120 possible pairs of missing lamps in four dimensions.

```sh
python3 - <<'PY'
from itertools import combinations, product
from collections import Counter

def parity(mask, x):
    return (mask & x).bit_count() % 2

# In five dimensions a 3-flat satisfies two independent parity equations.
def cube(first, second, a, b):
    return frozenset(x for x in range(32)
                     if parity(first, x) == a and parity(second, x) == b)

flats = {cube(u, v, a, b) for u, v in combinations(range(1, 32), 2)
         for a, b in product(range(2), repeat=2)}
one = set(range(0, 32, 2)) - {0, 30}
two = (one - {6}) | {7}
def measure(plan):
    return (sum(f <= plan for f in flats),
            sum(x % 2 == 1 and x < 16 for x in plan))
assert len(flats) == 620 and all(len(f) == 8 for f in flats)
assert len(one) == len(two) == 14
assert (measure(one), measure(two)) == ((7, 0), (3, 1))

# In four dimensions a 3-flat satisfies just one nonzero parity equation.
hyperplanes = [{x for x in range(16) if parity(u, x) == a}
               for u in range(1, 16) for a in range(2)]
for holes in combinations(range(16), 2):
    assert Counter(len(h.intersection(holes)) for h in hyperplanes) == {0: 7, 1: 16, 2: 7}
print(len(flats), measure(one), measure(two), 'and all 120 hole pairs passed')
PY
```

## Daily share check

At the Arcade lobby, **Share today’s puzzle** displayed a copy confirmation. The browser’s virtual clipboard yielded no Arcade URL, and a paste into the empty proof notebook reported no clipboard data. The shared challenge was therefore unverified in this session. A previous run verified a same-tab opening link for a Nim match. The next share check should copy the daily link on a device with an observable system clipboard, then open it in a fresh session and compare the starting puzzle and date. The Arcade maintainer owns that check. No player report or production clipboard failure was established.

Direction and attribution: Albert Tan Sin Hon, Atlas Open Mathematics. [Educational content terms](../LICENSE-CONTENT.md) and [code licence](../LICENSE).

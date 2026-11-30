# Target Forge playtest, 1 December 2026 (Singapore)

Desktop Chrome maintainer playthrough. Recent issues, pull requests, repository changes and the [previous maintenance record](ARCADE_PLAYTEST_2026-11-30.md) were checked. The selected path tests arithmetic, hints, undo, sharing and a different local opponent from Monday. The sampled issues contained no player report about this path.

## Daily puzzle

From [Albert’s homepage](https://alberttansinhon.com/), Enter on **Play the math arcade**, then **Play today’s challenge**, opened [Warm-up Target Forge for 1 December](https://alberttansinhon.com/math-arcade/#daily/2026-12-01). The target was 52 from 5, 5, 7 and 4. The first hint named 5 and 4 without giving the operation. Using the keyboard, I tried division, saw the exact tile 5/4, and pressed Undo. The two separate fives returned to their original slots. Adding 5 and 4 instead gave 9. Multiplying by the other 5 gave 45, and adding 7 reached 52. The calculation history and terminal expression agreed.

The hint left a real choice to test. The exact search below shows that adding 4 and 5 is the only successful first operation, up to exchanging equal tiles or swapping operands. **Copy puzzle link** reported success. Opening the dated address in a fresh tab restored all four starting tiles. This run tested replay from the address bar.

## Local opponent

From that board I followed **Play Target Forge against the agent**, chose Medium and started [seed 4157623561](https://alberttansinhon.com/math-arcade/#match/forge/1/4157623561). The target was 48 from 2, 6, 9 and 8. I chose 2 − 8 = −6, 6 × 9 = 54, then −6 + 54 = 48 and submitted. Atlas revealed 6 × 9 = 54, 54 − 8 = 46, then 2 + 46 = 48. The board declared a draw, with distance zero and working peak 54 for both. Revealing the two expressions side by side made it possible to see why moving the subtraction to a different step still gave the same score.

## Reproduction

Run with Python 3. The search tries all ordered tile pairs, each of the four operations and all resulting legal continuations with exact fractions.

```sh
python3 - <<'PY'
from fractions import Fraction
from itertools import permutations

def reaches(values, target):
    if len(values) == 1:
        return values[0] == target
    return any(reaches(rest, target) for _, rest in moves(values))

def moves(values):
    for i, j in permutations(range(len(values)), 2):
        a, b = values[i], values[j]
        rest = [v for k, v in enumerate(values) if k not in (i, j)]
        for op, c in [('+', a+b), ('-', a-b), ('*', a*b)] + ([('/', a/b)] if b else []):
            yield (a, op, b), rest + [c]

first = {(int(a), op, int(b)) for (a, op, b), rest in moves(list(map(Fraction, [5,5,7,4]))) if reaches(rest, 52)}
assert first == {(5, '+', 4), (4, '+', 5)}
assert Fraction(5,4) == Fraction(5)/4
assert (2-8)+(6*9) == 2+(6*9-8) == 48
assert max(map(abs, [-6,54,48])) == max(map(abs, [54,46,48])) == 54
print(sorted(first), "match verified")
PY
```

The sampled controls and results agreed with the calculations. No application release was needed. The previously recorded question about Hard Nim reply variety remains open for comparison on a second seed.

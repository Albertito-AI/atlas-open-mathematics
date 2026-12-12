# Sunday Arcade review, 13 December 2026 (Singapore)

## Hard Target Forge

In desktop Chrome I followed **Play the math arcade** by keyboard from [Albert’s homepage](https://alberttansinhon.com/). The lobby share button replaced a test clipboard string with the dated [13 December challenge](https://alberttansinhon.com/math-arcade/#daily/2026-12-13). From **Play against the agent** I selected Target Forge and Hard, then started [seed 4084882551](https://alberttansinhon.com/math-arcade/#match/forge/2/4084882551). The tiles were 5, 9, 2 and 5. The target was 47.

Using Enter, I divided 2 by the first 5, added 9 to the resulting 2/5, then multiplied 47/5 by the remaining 5. The intermediate tiles kept their fractions. The displayed working peak rose from 5 to 47: for each intermediate value in lowest terms the rule considers both its absolute numerator and its denominator. Atlas revealed the same line on submission. Both scores were distance zero and peak 47, and the board announced a draw. The fraction label explained why an intermediate worth only 9.4 could still carry a peak of 47.

An independent exact-arithmetic enumeration found eight ordered ways to reach 47, all with peak 47. The count treats tile choices and operand order separately, so it does not represent eight distinct mathematical strategies. Python 3 reproduction:

```python
from fractions import Fraction as F
from collections import Counter

scores = Counter()

def explore(tiles, peak=0):
    for i, a in enumerate(tiles):
        for j, b in enumerate(tiles):
            if i == j:
                continue
            rest = [x for k, x in enumerate(tiles) if k not in (i, j)]
            results = [a + b, a - b, a * b]
            if b:
                results.append(a / b)
            for x in results:
                if rest:
                    explore(rest + [x], max(peak, abs(x.numerator), x.denominator))
                elif x == 47:
                    scores[peak] += 1

explore(list(map(F, [5, 9, 2, 5])))
print(sorted(scores.items()))
```

Expected output: `[(47, 8)]`.

## Boardroom boundary case

I followed **Play the case** from the Arcade lobby and completed all three roles in [The Boardroom Bonus](https://alberttansinhon.com/math-arcade/boardroom/). I chose B as manager and A as board chair. Outsourcing earns the original bonus because own emissions fall from 80 to 50, a 37.5% cut. Including suppliers changes the comparison: A totals 68 + 20 = 88 and B totals 50 + 65 = 115 against the baseline of 100.

I selected combined emissions and matched operating, supplier and output records. At a 13% minimum both proposals missed. At exactly 12% A earned the bonus and B missed. The final rule retained the same-output and same-period conditions. These results apply to the two fictional proposals.

## Week in review

- [Sudoku](ARCADE_PLAYTEST_2026-12-07.md) covered recovery of an unfinished grid. [Hard Nim](ARCADE_PLAYTEST_2026-12-09.md) exposed a recurring player-facing question in maintainer play: why does the opponent keep taking one? The new lesson uses two equal heaps and a different legal reply to explain what the player can control.
- [The Two Missing Lamps](ARCADE_PLAYTEST_2026-12-10.md) checked a modelling limit: the switch schedule that preserves the most complete experiments misses the example warning entirely.
- Repeated immediate clipboard reads were inconclusive in the test browser. The [11 December check](ARCADE_PLAYTEST_2026-12-11.md) verified the dated link after the copy confirmation. On [12 December](ARCADE_PLAYTEST_2026-12-12.md) the saved link reproduced all 16 original cells while the homepage advanced to Lattice Dash. This resolves the desktop daily-replay question for that date pair. End-of-match sharing on the previously tested Hard Nim seed still merits its own clipboard readback.
- The next rotation priority is a full Reversi match with a forced pass. This week’s dated records cover saves, arithmetic, vectors and parity in detail, but contain no comparable trace of a Reversi pass and terminal count. The Arcade maintainer should record the first reachable pass, verify both players’ legal moves and count the terminal discs.
- Recent issues, pull requests and commits in the mathematics and profile repositories yielded no new Arcade player report in the reviewed results. This report records maintainer play only. No game release was warranted.

Albert Tan Sin Hon, Atlas Open Mathematics. [Educational content terms](../LICENSE-CONTENT.md) and [code licence](../LICENSE).

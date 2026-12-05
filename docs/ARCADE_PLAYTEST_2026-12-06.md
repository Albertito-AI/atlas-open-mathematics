# Sunday Arcade review, 6 December 2026 (Singapore)

## The Boardroom Bonus

In desktop Chrome I pressed Enter on **Play the math arcade** on [Albert’s homepage](https://alberttansinhon.com/) and opened **Play the case** from the lobby. This [fixed scenario](https://alberttansinhon.com/math-arcade/boardroom/) uses fictional figures and holds output and period constant. I chose B (outsource) as manager and A (upgrade) as board chair. Both checks agreed with the ledger.

| Proposal | Own emissions reduction from 80 | Combined reduction from 100 |
| --- | ---: | ---: |
| A (68 own, 20 supplier) | 15% | 12% |
| B (50 own, 65 supplier) | 37.5% | −15% |

I selected combined emissions and matched operating, supplier and output records. At a 13% threshold neither proposal earned the bonus. Reducing only the threshold to 12% rewarded A alone. The first result made it possible to predict the second before submitting it. The final screen explicitly limits the rule to the two proposals tested. The boundary is inclusive: 100 − (68 + 20) = 12.

In **The missing buses** I compared the two periods before opening **Check your reasoning**. Among buses that ran, 88/90 exceeds 90/100. Per scheduled service, 88/100 falls below 90/100. Comparing the timetable with arrival and cancellation records gives the denominator that includes the missing ten buses. The worked answer and the following exact calculation agree.

```sh
python3 - <<'PY'
from fractions import Fraction as F
for own, suppliers in [(68, 20), (50, 65)]:
    print(100 * (1 - F(own, 80)), 100 * (1 - F(own + suppliers, 100)))
print([100 * F(on_time, denominator) for on_time, denominator
       in [(90, 100), (88, 90), (88, 100)]])
PY
```

The percentage scores for the buses are 90, 880/9 and 88. These playthroughs are maintainer checks of an illustrative activity.

## Dated links across midnight

A new tab on Sunday reopened [Saturday’s Expert Parity Lights](https://alberttansinhon.com/math-arcade/#daily/2026-12-05) with the same ten lit squares recorded in [Saturday’s playtest](ARCADE_PLAYTEST_2026-12-05.md): A1, A3, B5, C3, C4, D1, D4, E1, E2 and E3. The counter read zero moves and par nine. In the lobby, **Play today’s challenge** opened [Sunday’s Tricky Lattice Dash](https://alberttansinhon.com/math-arcade/#daily/2026-12-06) with the date 6 December, Singapore. **Share today’s puzzle** showed the copy announcement. Pasting in an empty proof notebook in the same tab produced the exact Sunday address. I cleared the test text. Direct clipboard inspection had been inconclusive. The paste checks what a player can actually retrieve.

## Weekly priorities

- Recent issues and PRs in both public repositories showed no new player report for these paths. Recent merged maintenance included maths PR 27 and profile PR 99. Friday’s [Boundary Detective repair](ARCADE_PLAYTEST_2026-12-04.md) corrected an obsolete accessible instruction after the verdict. Saturday’s Reversi match ended correctly with one vacant square after four forced White passes.
- Clipboard inspection has produced inconsistent results across tabs. A dated replay and a real paste after the announcement give stronger evidence. This weekend’s checks established the daily rollover and a matching starting position in this desktop browser. Device-to-device sharing remains untested.
- The outstanding gameplay question is reply variety in Hard Nim. On [Monday’s seed](ARCADE_PLAYTEST_2026-11-30.md), the agent removed exactly one counter on all 17 replies while the player restored zero XOR. The moves were legal. The next comparison for the Arcade maintainer is a second seed under the same strategy before deciding whether to change the fallback.
- Sudoku save recovery merits the next rotation check because losing a partly completed grid costs a player their work. That is a coverage priority, with no lost save reported in the issue review. Suggested test: record the seed, a digit and a pencil mark, then reload and revisit the same puzzle.

No gameplay or teaching change was justified by the Boardroom or daily-link checks. No learner outcome is claimed.

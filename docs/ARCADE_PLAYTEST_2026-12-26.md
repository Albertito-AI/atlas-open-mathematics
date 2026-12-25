# Target Forge opponent replay, 26 December 2026 (Singapore)

Desktop Chrome maintainer playthrough. The [25 December record](ARCADE_PLAYTEST_2026-12-25.md) covered Reversi. Recent issue and pull request searches in the maths and profile repositories returned no reports updated since 23 December. I reviewed the recent commits in both repositories and selected rational arithmetic for this rotation.

From the [public homepage](https://alberttansinhon.com/) I pressed Enter on “Play the Maths Arcade”. “Share today’s puzzle” replaced a test clipboard value with the [26 December daily link](https://alberttansinhon.com/math-arcade/#daily/2026-12-26). In Matches I selected Target Forge and Medium, then started [seed 774144195](https://alberttansinhon.com/math-arcade/#match/forge/1/774144195). The hand was 6, 2, 6, 5 and the target was 18.

| Playthrough | Moves in order | Result shown |
| --- | --- | --- |
| First line | 6 + 2 = 8, 8 − 5 = 3, 6 × 3 = 18 | Win, distance 0, working peak 8 |
| Same URL opened in a new tab | 6 − 5 = 1, 2 + 1 = 3, 6 × 3 = 18 | Win, distance 0, working peak 3 |
| Medium opponent on both plays | 6 + 6 = 12, 5 + 12 = 17, 2 + 17 = 19 | Distance 1, working peak 17 |

I used Enter on the tiles, operations and submit button. Before committing to the first line I tried 6 ÷ 5. The board displayed the exact fraction 6/5. Undo restored all four tiles in their original order and cleared the working. Seeing the peak of 8 in the first result prompted me to try subtracting before adding. Both lines reached 18, but the second kept the largest intermediate result down to 3.

**Independent calculation.** Starting from the four tiles as Python `Fraction` values, I enumerated every pair at each step. I replaced the pair by its sum, product, either difference or either quotient with nonzero divisor. For each line ending at 18, I kept the larger absolute value of its first two results, excluding the final 18. The distinct peaks were 3, 8, 30 and 36. Thus 3 was the smallest possible peak on this hand. The opponent's displayed expression also checks directly: 2 + (5 + (6 + 6)) = 19.

These checks warranted no repair or release. The offline browser playthrough remains pending with the Arcade maintainer. The local Chromium launcher still lacks its executable. The [20 December review](ARCADE_PLAYTEST_2026-12-20.md) gives the tested ZIP and the steps to repeat when an offline-capable browser is available.

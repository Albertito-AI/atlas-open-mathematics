# Sunday arcade review, 29 November 2026

Maintainer observations from desktop Chrome. The 28 November [playtest](ARCADE_PLAYTEST_2026-11-28.md) covered Sudoku hint staging, the skip link and a transient Nim loading failure. Today's sample covers a different parity position and the shared-clock assumption in an Olympiad case.

## Daily parity and replay

From [Albert's home page](https://alberttansinhon.com/), pressing Enter on **Play the math arcade** opened the arcade. **Play today’s challenge** opened [Parity Lights, 29 November](https://alberttansinhon.com/math-arcade/#daily/2026-11-29). The Singapore date selected Warm-up, seed 2442794581. The prior date in the published daily generator selects Target Forge, seed 3879942700.

Five lights were on: A2, A3, B1, C1 and C3. I pressed A3, C1 and C3 using Enter. The board reported zero lights and three moves against a shortest solution of three. Each press toggles the centre and its orthogonal neighbours, and pressing twice cancels out. I enumerated all 512 subsets of the nine tiles independently; only the subset containing those three tiles clears this opening. The exact shortest count made it possible to distinguish solving the board from solving it optimally.

**Copy puzzle link** reported success. The test browser could not read the clipboard contents. Opening the dated address from the address bar in a separate tab restored the initial five lights and zero moves. A pasted-link transfer to another device remains unverified. Neither public arcade lobby nor the HTML in the current offline download contained the retired My record navigation.

## The shifted squares

I followed the [independent arcade](https://albertito-ai.github.io/Albertito-AI/math-arcade/) into the Olympiad, selected [The shifted squares](https://albertito-ai.github.io/Albertito-AI/math-arcade/olympiad/#shifted-squares), requested the first hint and opened the sensor-logger model and worked proof. An appealing but insufficient test is to try the proposed +2 update at mode 3 alone. Its new width is 120 and its old width is 8. At mode 4 the corresponding widths are 323 and 15, leaving remainder 8. Tick 323 cuts the old interval from 315 to 330. With different clock origins even integer width ratios do not guarantee aligned boundaries. This matches the [published solution and assumptions](../research/olympiad/problems/shifted-squares.md).

## Follow-up

The recurring test priority is continuity when moving between pages and puzzles. Yesterday's report recorded a skip-link failure and a one-off Nim loading failure. Today's parity round and direct replay worked. The maintainer should next exercise an actual cross-device paste when a receiving browser with observable clipboard access is available. No external player report or learning outcome is inferred. This was a review of the operating build, with no gameplay release.

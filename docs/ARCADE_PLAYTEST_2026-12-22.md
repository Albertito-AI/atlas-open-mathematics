# From the research index to Nim Lab, 22 December 2026 (Singapore)

Desktop Chrome maintainer playthrough following the [21 December Lattice Dash check](ARCADE_PLAYTEST_2026-12-21.md). Recent commits included changes to the shared profile and research navigation. I reviewed recent issues and pull requests in the maths and profile repositories. No player report prompted this check.

From the homepage I used Enter on “Play the Maths Arcade”. The lobby copied the [22 December daily link](https://alberttansinhon.com/math-arcade/#daily/2026-12-22). I followed “Read the arcade research papers” to the [research index](https://albertito-ai.github.io/Albertito-AI/maths-arcade-research/), then “Read the Nim paper” to [version 1.0](NIM_RESEARCH.md). Its “Play the worked example” link opened [Warm-up, seed 7](https://alberttansinhon.com/math-arcade/#play/nim/0/7) with heaps A, B and C holding 1, 1 and 6 counters.

Taking two from C let Atlas take its remaining four. “Undo my turn” restored the complete opening, including the opponent’s counters. That made it possible to compare the second prediction immediately. Taking six from C forced Atlas to empty a singleton. It took A. I took B using Enter and the board reported a win in two player turns, with zero counters left. Both replies matched the worked paper.

I independently classified positions by the last-counter-wins rule. Starting with the empty board losing, enumerate every reduction of one labelled heap and mark a position winning if any child is losing. On the index’s example (1,3,5), only (1,3,2) wins for the mover. Leaving (1,3,1) instead lets the opponent win by emptying the middle heap. Across the paper’s three finite ranges (three heaps of 0–7, four of 0–5, five of 0–3), the recurrence agreed with the binary criterion in all 2,832 positions. Counting losing children gave three winning moves for (3,3,3) and none among eight legal moves for (2,2,2,2). This checks the calculations for those ranges. The paper supplies the general proof.

No repair or game release was needed. The separate offline browser check remains open as recorded in the [Sunday review](ARCADE_PLAYTEST_2026-12-20.md).

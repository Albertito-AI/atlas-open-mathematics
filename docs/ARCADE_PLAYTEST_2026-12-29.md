# Parity Lights, 29 December 2026 (Singapore)

I reviewed the [28 December Olympiad check](ARCADE_PLAYTEST_2026-12-28.md), recent commits and issues and pull requests updated since 27 December in the maths and profile repositories. The spherical-energy question concerned the research model. I found no new player report about Parity Lights and selected Hard opponent mode for a maintainer playthrough.

In desktop Chrome I activated “Play the Maths Arcade” by keyboard on the [homepage](https://alberttansinhon.com/). The share button copied the [29 December daily link](https://alberttansinhon.com/math-arcade/#daily/2026-12-29). In Matches I chose Parity Lights, Hard, and started [seed 2700344443](https://alberttansinhon.com/math-arcade/#match/parity/2/2700344443). Both boards began with A1, A2, A3, A4, B1, B4, C4, C5, D5, E3 and E5 lit. The board showed par 10.

**Independent calculation.** A second press on the same cell cancels the first, and presses commute. For each of the 32 subsets of row A, I applied the toggles to a copy of the opening. In each subsequent row I pressed precisely the cells beneath lights still on in the previous row. Those moves are forced because later rows cannot affect those lights. Four subsets cleared the last row. Their total press counts were 10, 12, 14 and 16. This verifies both the minimum and the uniqueness of the ten-cell set, up to order.

**Live decisions.** I played the shortest set from the bottom up using Enter: E5, D4, D3, C5, C2, B4, B2, B1, A2, A1. The rival opened with A1. Its move log showed eight lights left after one press while my board showed ten. That early difference made it worth continuing in reverse order to see whether it affected the score. My tenth press left zero lights and the game announced a 10–10 draw. This example lets a player distinguish immediate progress from the minimum total number of presses.

No repair or release was warranted. The separate offline ZIP browser test remains pending as described in the [Sunday review](ARCADE_PLAYTEST_2026-12-27.md).

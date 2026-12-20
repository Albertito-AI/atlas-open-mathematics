# Lattice Dash, 21 December 2026 (Singapore)

Desktop Chrome maintainer playthrough. Following the [Sunday review](ARCADE_PLAYTEST_2026-12-20.md), I checked recent issues, pull requests and commits in the maths and profile repositories. I selected the graph and vector opening for this rotation. No player report prompted this check.

I used Enter on “Play the Maths Arcade” on the public homepage. The lobby’s share button copied the [21 December daily URL](https://alberttansinhon.com/math-arcade/#daily/2026-12-21). I followed the six-game teaching guide to [Lattice Dash, Warm-up, seed 2](https://alberttansinhon.com/math-arcade/#play/lattice/0/2). The board and [player sheet](teaching/PLAYER_SHEETS.md) agreed on the opening, target and four vectors.

Starting at (1, 3), I used Enter on jump 1 to reach (0, 4). Both westward jumps became disabled. The hint gave the remaining displacement (0, +1) and a distance of two jumps. It left the choice of the first jump to the player. Moving east with jump 4 to (1, 4) made the final north-west jump possible. Jump 1 reached (0, 5). The board reported three jumps and par three.

A direct proof uses the fact that only jump 1 increases height. To gain two rows in two jumps would require using it twice, which would move two columns west instead of the required one. A single jump cannot gain two rows. The legal route above therefore attains the minimum. As a separate check, breadth-first enumeration from (1, 3), adding each published vector and discarding out-of-bounds and previously visited positions on the 0–5 grid, found 4, 5 and 8 new positions at distances one, two and three respectively. The beacon first appeared at three.

The public board passed this check. No release was warranted. The offline browser playthrough remains open under the owner and trigger recorded on Sunday.

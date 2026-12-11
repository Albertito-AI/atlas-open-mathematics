# Lattice Dash and next-day replay, 12 December 2026 (Singapore)

In a new desktop Chrome tab I reopened [the 11 December shared puzzle](https://alberttansinhon.com/math-arcade/#daily/2026-12-11). All four Parity Lights rows matched [yesterday’s record](ARCADE_PLAYTEST_2026-12-11.md): 0001, 1111, 1111 and 1110. The starting counters were zero moves, 12 lights and par five.

From [the homepage](https://alberttansinhon.com/), Enter on **Play the math arcade** and **Play today’s challenge** opened [12 December’s Lattice Dash](https://alberttansinhon.com/math-arcade/#daily/2026-12-12). The date label advanced to 12 December, Singapore. Both the board’s copy button and the lobby’s share button returned that dated URL. The first lobby read was inconclusive. On a second check the share button replaced a distinct clipboard test string with the expected address.

## Why five jumps suffice

The Warm-up board starts at (1,1) with its beacon at (4,0). The first hint gave the displacement (+3,−1) and distance five, leaving the choice of first move open. I pressed jump keys 1, 4, 1, 4, 1 using Enter. The successive positions were (2,0), (2,1), (3,0), (3,1) and (4,0). At the lower edge, both downward moves were disabled. The terminal message confirmed five jumps and par five.

An independent lower bound comes from adding the coordinates. The two diagonal jumps preserve their sum. Only vertical jumps change it, by one. Moving right by three requires at least three diagonal jumps. Raising the coordinate sum from two to four requires at least two vertical jumps. The played route meets both bounds.

## Medium opponent race

I followed **Play Lattice Dash against the agent**, selected Medium and started [seed 1942906843](https://alberttansinhon.com/math-arcade/#match/lattice/1/1942906843). The start was (2,1) and the beacon (1,3). I took (+2,+1) twice and then (−1,0) five times. The rival also opened at (4,2), went right to (5,2) and returned to (4,2). The move announcements made the two-jump cost of that detour visible. The final board reported a win in seven jumps to nine.

For a separate check of par, the vertical displacement of two requires a net two upward diagonal jumps. These contribute a net four units to the right because every diagonal has horizontal component twice its vertical component. To finish one unit left of the start requires a net five horizontal jumps left. Hence seven is a lower bound even before excluding blocked landings. The played route proves it is attainable on this board.

This was maintainer play. The recent issue and pull request searches in the mathematics and profile repositories returned no entries updated since 9 December. I reviewed recent commits and the previous maintenance record. No game change was warranted.

Albert Tan Sin Hon, Atlas Open Mathematics. [Educational content terms](../LICENSE-CONTENT.md) and [code licence](../LICENSE).

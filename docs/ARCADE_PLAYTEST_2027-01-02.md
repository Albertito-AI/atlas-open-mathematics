# 2 January 2027, Singapore | Offline classroom play

The [1 January record](ARCADE_PLAYTEST_2027-01-01.md) carried forward an outstanding classroom check. The [27 December review](ARCADE_PLAYTEST_2026-12-27.md) specified the exact Target Forge opening to test once a desktop browser was available. This maintainer playthrough closes that check. A review of recent issues, pull requests and commits in the maths and Pages repositories supplied no new player report for these openings.

## Classroom ZIP

The [canonical teaching download](https://alberttansinhon.com/math-arcade/teaching/Maths_Arcade_Offline.zip) and [GitHub Pages download](https://albertito-ai.github.io/Albertito-AI/math-arcade/offline/Maths_Arcade_Offline.zip) each returned 963,673 bytes with SHA-256 `e0dcf8e977ffc489143688374120fbaace5c4aab8f5e8b97bd8f29cfc0835185`. Both bundled PDFs matched the corresponding public [teaching guide](https://alberttansinhon.com/math-arcade/teaching/Maths_Arcade_Teaching_Guide.pdf) and [player sheets](https://alberttansinhon.com/math-arcade/teaching/Maths_Arcade_Player_Sheets.pdf) byte for byte.

I extracted the Pages ZIP and opened Maths_Arcade.html directly from disk in headless desktop Chromium 131.0.6778.0. Browser networking was disabled before opening the file. In separate fresh browser contexts, both tests reported offline and recorded zero HTTP or HTTPS page requests.

- **Target Forge, warm-up 2.** From the local menu I used Enter on the player-sheet opening and on each tile and operation. The calculation history showed 4 + 2 = 6, 6 × 3 = 18 and 18 + 5 = 23. The board displayed “Puzzle complete”. [Online replay](https://alberttansinhon.com/math-arcade/#play/forge/0/2)
- **Lattice Dash, warm-up 2.** The local hint gave the remaining displacement (−1, +2) and the shortest length before offering the first jump. That left room to choose the route. Keyboard jumps 1, 4, 1 reached the beacon in three moves and matched par. [Online replay](https://alberttansinhon.com/math-arcade/#play/lattice/0/2)

## Public entry and independent check

In a 390 × 844 touch-emulated Chromium viewport, Enter on “Play the Maths Arcade” on the [homepage](https://alberttansinhon.com/) opened the lobby. Tapping its share button copied the [2 January daily URL](https://alberttansinhon.com/math-arcade/#daily/2027-01-02). The six-game teaching link opened the [canonical teaching hub](https://alberttansinhon.com/math-arcade/teaching/). From “Play Lattice Dash, warm-up 2”, the same three jumps by touch moved (1, 3) → (0, 4) → (1, 4) → (0, 5) and produced the same completion feedback.

Three jumps are necessary. Only (−1, +1) raises the vertical coordinate. Two jumps gaining two units would both have to use it, moving two units left when only one is needed. The (+1, 0) jump between them gives a legal three-jump route. This proves the displayed par independently of the game.

These results cover the two named openings. No game repair or new teaching edition was required.

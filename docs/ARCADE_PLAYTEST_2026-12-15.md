# Arcade playtest, 15 December 2026 (Singapore)

Maintainer playthrough in desktop Chrome. The [14 December record](ARCADE_PLAYTEST_2026-12-14.md) left one check open from the [9 December Hard Nim match](ARCADE_PLAYTEST_2026-12-09.md): what a friend receives when the winner shares the finished game. Recent issues and pull requests in the maths and profile repositories were checked before replay.

## From the front page

Activated “Play the math arcade” by keyboard on the [public homepage](https://alberttansinhon.com/). The lobby's “Share today’s puzzle” copied the [15 December daily challenge](https://alberttansinhon.com/math-arcade/#daily/2026-12-15), which opened Lattice Dash, Tricky. The Matches menu offered Easy, Medium and Hard.

## Hard Nim, seed 2320652607

Opened the [recorded match](https://alberttansinhon.com/math-arcade/#match/nim/2/2320652607). The five heaps held 3, 8, 13, 14 and 11 counters. The player took the opening move. The table shows the number removed from the named heap on successive turns.

| Player turn | Player | Atlas reply |
| --- | --- | --- |
| 1 | A, 3 | B, 1 |
| 2 | C, 11 | B, 1 |
| 3 | E, 1 | B, 1 |
| 4–5 | C, 1 each turn | B, 1 each turn |
| 6 | D, 5 | B, 1 |
| 7 | D, 1 | B, 1 |
| 8 | E, 1 | B, 1 |
| 9–16 | E, 1 each turn | D, 1 each turn |
| 17 | E, 1 | Game over |

Independent arithmetic on the moves observed in the browser gave a bitwise exclusive-or (nim-sum) of zero after each of the player's 17 moves. For example, removing all three from A leaves 8, 13, 14 and 11, whose exclusive-or is zero. After Atlas emptied B on turn 8, D and E each held eight. The move feedback named the heap Atlas had changed, making the endgame rule visible: take one from E every time Atlas takes one from D to leave equal heaps again. This line exercises the opponent's replies from losing positions.

The final board showed five empty heaps, disabled move controls and “You won”. At this point, “Share match” replaced a test clipboard value with the exact seeded URL above. Opening the copied URL in a fresh tab restored Hard, all 49 counters in the original five heaps, and the choice of who moves first. That is the expected replay behaviour. This resolves the outstanding terminal-share check on this browser. No player report or learner feedback was involved.

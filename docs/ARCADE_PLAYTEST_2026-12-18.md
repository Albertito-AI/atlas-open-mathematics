# Sudoku save and replay, 18 December 2026 (Singapore)

Desktop Chrome maintainer check following the [17 December parity playtest](ARCADE_PLAYTEST_2026-12-17.md). Recent issue and pull-request searches in the maths and profile repositories showed no new Sudoku report. This was a rotation check.

I activated “Play the Maths Arcade” on the homepage with Enter and followed “Warm up with Sudoku”. [Practice seed 3320009251](https://alberttansinhon.com/math-arcade/#play/sudoku/0/3320009251) opened puzzle 1IWNBJ7 with 41 givens. The rows below use zero for a blank.

~~~text
080345600
410062350
000800049
079401063
046700092
300008070
705200480
004106705
008070020
~~~

I counted completions independently from the 81 accessible cell labels. At each step I selected an empty cell with the fewest candidates, tried each digit allowed by its row, column and box, and counted all complete branches. Exactly one grid survived. Row 1 is 982345617. In particular, both 2 and 9 satisfy the immediate constraints at the top left, but only 9 extends to a complete grid.

Entering 9 there raised the count to 42. Reloading the seeded page restored that digit as a player entry and announced the unfinished puzzle had been restored. “Copy puzzle link” copied the seed above. Opening the same route on [GitHub Pages](https://albertito-ai.github.io/Albertito-AI/math-arcade/#play/sudoku/0/3320009251), a separate browser storage origin, reproduced all 41 original clues with the top left blank. On the canonical site I filled the remaining 39 cells through the visible board. It accepted the completed grid and displayed 81 of 81 filled. The explicit restore message and filled-cell count made it easy to check that play could resume where I had left it.

No repair or release was warranted by this board. The offline browser check from 16 December remains pending until a local browser executable is available.

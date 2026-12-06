# Sudoku save recovery, 7 December 2026 (Singapore)

[Sunday’s review](ARCADE_PLAYTEST_2026-12-06.md) identified unfinished grids as a priority for testing. Recent commits, issues and pull requests in the mathematics and profile repositories showed no new player report about Sudoku saves. This was a maintainer playthrough in desktop Chrome.

## Leaving the board and coming back

From [Albert’s homepage](https://alberttansinhon.com/), I pressed Enter on **Play the math arcade** and **Warm up with Sudoku**. [Seed 3282193961](https://alberttansinhon.com/math-arcade/#play/sudoku/0/3282193961) had 40 clues. **Hint** asked me to eliminate digits at row 1, column 1. The row excluded 3, 4, 5 and 9. The column and box also excluded 1, 2, 6 and 8. I entered 7 by keyboard and used the number pad in pencil mode to mark 1 and 6 at row 1, column 6. The hint left the deduction to me.

- Reload restored the 7, both pencil marks, the selected square and pencil mode. The display counted 41 filled squares. Undo was available before reload and disabled afterwards. Earlier edits could be seen but the undo history did not carry over.
- **Resume my Sudoku** in the lobby restored the seeded address and all 81 cell labels. **Copy puzzle link** followed by a paste into an empty local proof notebook gave the exact seeded address. I cleared the test text. Direct clipboard inspection had been inconclusive.
- **Deal a fresh puzzle** opened [seed 3301101606](https://alberttansinhon.com/math-arcade/#play/sudoku/0/3301101606). Compared with the original opening, 62 of the 81 cell labels differed. I returned to the first address before editing the second grid. All entries and notes matched.
- I switched pencil mode off and used the independently computed answer to fill the remaining 40 squares by keyboard. The game announced completion at 81/81. Every displayed digit matched the only solution.

This checks recovery in one browser profile. It does not establish cross-device recovery or retention of multiple edited grids. No lost progress was reproduced and no release was required.

## Independent check

Zero denotes a blank. The search below starts with the original clues, branches on a square with the fewest candidates and exhausts every branch. The two pencil marks are locally possible. Only 1 at row 1, column 6 extends to a complete solution.

```sh
python3 - <<'PY'
grid = list(map(int, "043050900280370005165092007407020860090730150050048029030000501000010230501003008"))
def options(i):
    r, c = divmod(i, 9)
    start = (r // 3) * 27 + (c // 3) * 3
    box = {grid[start + x + 9*y] for x in range(3) for y in range(3)}
    return set(range(1, 10)) - set(grid[9*r:9*r+9]) - set(grid[c::9]) - box

def completions():
    blanks = [i for i, n in enumerate(grid) if not n]
    if not blanks:
        yield ''.join(map(str, grid))
        return
    i = min(blanks, key=lambda j: len(options(j)))
    for n in options(i):
        grid[i] = n
        yield from completions()
        grid[i] = 0

assert options(0) == {7} and options(5) == {1, 6}
answers = list(completions())
assert len(answers) == 1
print(answers[0])
PY
```

Expected output in row order:

```text
743651982289374615165892347417529863892736154356148729634287591978415236521963478
```

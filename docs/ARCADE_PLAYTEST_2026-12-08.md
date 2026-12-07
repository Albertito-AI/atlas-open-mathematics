# Hard Nim reply variety, 8 December 2026 (Singapore)

After [Monday’s Sudoku check](ARCADE_PLAYTEST_2026-12-07.md), I returned to the question in [Sunday’s review](ARCADE_PLAYTEST_2026-12-06.md). The recent issues, pull requests and commits in the maths and profile repositories showed no new Nim report or competing change to this strategy. The lead came from [a maintainer match on 30 November](ARCADE_PLAYTEST_2026-11-30.md), when Atlas took one counter on all 17 replies.

## What happened on the live board

In desktop Chrome I pressed Enter on **Play the math arcade** at [Albert’s homepage](https://alberttansinhon.com/) and opened **Matches**, Nim, Hard, **Start match**. [Seed 2320652607](https://alberttansinhon.com/math-arcade/#match/nim/2/2320652607) gave 3, 8, 13, 14, 11 counters in heaps A through E. I always chose the first heap that could restore zero nim-sum. A3 means take three from A.

| Turn | My move | Atlas reply |
| --- | --- | --- |
| 1 | A3 | B1 |
| 2 | C11 | B1 |
| 3 | E1 | B1 |
| 4–5 | C1 each time | B1 each time |
| 6 | D5 | B1 |
| 7 | D1 | B1 |
| 8 | E1 | B1 |
| 9–16 | E1 each time | D1 each time |
| 17 | E1 | No counters left. The screen announced “You won”. |

The counter display made it easy to recognise matching heaps. After my ninth turn, D and E both held eight. For the rest of the match I could repeat the same move. On 15 of the 16 agent turns a larger removal was possible. The last pair of singletons allowed only one-counter moves.

**Share match** announced a copy. The cross-tab virtual clipboard was empty. Copying again and pasting in the same tab into an empty local proof notebook yielded the exact seeded URL. I cleared the field. A new tab restored all five opening sizes and Hard mode.

## A controlled comparison

The [live Hard opponent](https://alberttansinhon.com/math-arcade/match-nim.mjs) calls [optimalMove](https://alberttansinhon.com/math-arcade/nim.mjs). If no winning move exists, it takes one from the first occupied heap. This agrees with the [published strategy](NIM_RESEARCH.md). A change to this convention would change historical replays.

The experiment below changes only that tie-break. At every agent turn it checks that there are no winning moves, then uses either the first legal move or a seeded choice from the legal moves. In both runs the simulated player takes the first available zero nim-sum move. The move list orders heaps alphabetically and removal sizes from smallest to largest.

| Opening | Current policy, total turns | Alternative, total turns | Alternative agent removals |
| --- | ---: | ---: | --- |
| 2320652607 | 33 | 17 | 2, 8, 2, 3, 6, 1, 1, 1 |
| 2572590895 | 41 | 9 | 4, 5, 5, 1 |

These are simulations. The first baseline reproduces today’s full trace. The second baseline uses a fixed player tie-break, so its length differs from the earlier human-side choices recorded on 30 November. All four lines end in a player win. This comparison measures turn counts and removal sizes on two openings. It cannot establish enjoyment or human difficulty.

```sh
python3 - <<'PY'
from functools import reduce
from operator import xor

def moves(heaps):
    for i, size in enumerate(heaps):
        for take in range(1, size + 1):
            yield i, take, heaps[:i] + (size - take,) + heaps[i+1:]

def compare(seed, heaps, varied):
    history = []
    while any(heaps):
        options = list(moves(heaps))
        winning = [move for move in options if reduce(xor, move[2]) == 0]
        if len(history) % 2 == 0:
            assert winning
            i, take, heaps = winning[0]
        else:
            assert not winning
            seed = (1664525 * seed + 1013904223) % 2**32
            index = (seed * len(options)) // 2**32 if varied else 0
            i, take, heaps = options[index]
        history.append("ABCDE"[i] + str(take))
    assert len(history) % 2 == 1
    return history

for seed, opening in [(2320652607, (3,8,13,14,11)), (2572590895, (14,5,15,10,5))]:
    for varied in (False, True):
        trace = compare(seed, opening, varied)
        print(seed, varied, len(trace), " ".join(trace))
PY
```

The implementation question for the Arcade maintainer is how to preserve existing match addresses if a later edition introduces varied replies. A regression check should keep the 33-turn line reproducible, require identical replies on repeated plays of a new seed and verify that every available winning move chosen by the agent leaves zero nim-sum. This experiment changes no deployed policy.

## Publication check

After the [opponent note](ARCADE_OPPONENT_MODES.md#why-does-hard-keep-taking-one-counter) was extended, I opened Matches from each public lobby, loaded the same seed on [Albert’s site](https://alberttansinhon.com/math-arcade/#match/nim/2/2320652607) and [GitHub Pages](https://albertito-ai.github.io/Albertito-AI/math-arcade/#match/nim/2/2320652607), and repeated all 17 player decisions using the heap buttons, quantity selector and Take counters. Both sites reproduced every observed reply, including the reduction from 8 and 8 to 7 and 8. Both reported a player win with five empty heaps. The five-counter example in the note is a paper variation. The documentation update uses the existing game and archived edition.

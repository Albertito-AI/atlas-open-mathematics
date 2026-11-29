# Arcade playtest, 30 November 2026 (Singapore)

Maintainer playthrough in desktop Chrome, following [Sunday’s review](ARCADE_PLAYTEST_2026-11-29.md). The earlier transient Nim loading failure and the outstanding share check supplied the leads. The sampled issue and pull request searches in the mathematics and profile repositories surfaced no new player report about either path.

## Daily puzzle and sharing

I pressed Enter on **Play the math arcade** on [Albert’s homepage](https://alberttansinhon.com/), then chose **Play today’s challenge**. The [30 November daily](https://alberttansinhon.com/math-arcade/#daily/2026-11-30) opened Expert Lattice Dash at (5, 6), with a beacon at (2, 6) and a displayed par of nine.

On Monday, a fresh tab opened [Sunday’s dated puzzle](https://alberttansinhon.com/math-arcade/#daily/2026-11-29) on Warm-up with the same five lights recorded on Sunday (A2, A3, B1, C1, C3). I activated **Copy puzzle link** on that board and pasted into an empty local proof-notebook field in another tab. The pasted text exactly matched the dated Sunday URL. I cleared the field afterwards. This verifies a same-browser copy and paste across tabs and a next-day reopening. Transfer between physical devices remains untested.

## Two ways to play one Hard Nim opening

From **Matches**, I selected **Nim**, chose **Hard** and started [seed 2572590895](https://alberttansinhon.com/math-arcade/#match/nim/2/2572590895). Heaps A to E held 14, 5, 15, 10 and 5 counters. Each turn removes counters from one heap. Whoever takes the last counter wins.

| My move | Atlas’s reply | Heaps after the reply |
| --- | --- | --- |
| Empty C (15) | Take 4 from A | 10, 5, 0, 10, 5 |
| Empty A (10) | Take 10 from D | 0, 5, 0, 0, 5 |
| Empty B (5) | Take 5 from E | 0, 0, 0, 0, 0 |

The game announced **The agent won** and disabled further moves. The first reply exposed two equal pairs. From there I could predict both replies by pairing heaps, without calculating in binary.

Opening the same URL in a fresh tab restored all five original heaps. This time I took **9 from A**. That left 5, 5, 15, 10, 5, whose bitwise XOR is zero. Atlas took one from A. After each subsequent reply I reduced one heap to restore zero XOR. I took the final counter from D and the game announced **You won**, with zero counters left. Both runs reached a playable board and a terminal result.

One point of friction arose during the winning replay. Atlas took one counter on each of its 17 turns. The legal replies made the final exchanges predictable. This trace is an example from one seed. A useful next comparison is another Hard seed where the player maintains zero XOR, before considering a change to reply variety.

## Independent calculation

Run the following with Python 3. It derives wins and losses by searching legal moves, with an empty board as a loss for the player to move. The check covers all 252 unordered five-heap configurations with each heap between zero and five, plus the actual opening and the positions after both first moves.

```sh
python3 - <<'PY'
from functools import lru_cache, reduce
from itertools import combinations_with_replacement
from operator import xor

@lru_cache(None)
def winning(heaps):
    for i, size in enumerate(heaps):
        for left in range(size):
            child = tuple(sorted(heaps[:i] + (left,) + heaps[i+1:]))
            if not winning(child):
                return True
    return False

small = list(combinations_with_replacement(range(6), 5))
assert len(small) == 252
assert all(winning(p) == bool(reduce(xor, p)) for p in small)
for p, expected in [
    ((14, 5, 15, 10, 5), True),
    ((14, 5, 0, 10, 5), True),
    ((10, 5, 0, 10, 5), False),
    ((5, 5, 15, 10, 5), False),
]:
    assert winning(tuple(sorted(p))) == expected
print("252 small positions and four match positions verified")
PY
```

The playthrough and calculations support the two recorded outcomes. No gameplay or teaching edition was released.

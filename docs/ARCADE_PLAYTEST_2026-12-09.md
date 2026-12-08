# Wednesday lesson check, 9 December 2026 (Singapore)

This week’s addition is [Why does Hard keep taking one counter?](ARCADE_OPPONENT_MODES.md#why-does-hard-keep-taking-one-counter), published on 8 December. The lead was repeated one-counter replies in [maintainer play](ARCADE_PLAYTEST_2026-12-08.md). The question asks whether a player can still win if an opponent takes five instead. The [Nim teaching notes](teaching/TEACHING_GUIDE.md#nim-lab) explain the same mirroring argument. The lesson works offline with two groups of eight counters. This review covers the existing addition. There is no new game or archive edition.

I checked recent commits, issues and pull requests in the mathematics and profile repositories. [Issue 28](https://github.com/Albertito-AI/atlas-open-mathematics/issues/28) was an automated check that closed with no outstanding finding. I found no new player report concerning this lesson.

## Replaying Hard Nim

In desktop Chrome I used Enter on **Play the math arcade** at [Albert’s homepage](https://alberttansinhon.com/). I opened Matches from both Arcade lobbies and loaded seed 2320652607 on [the main site](https://alberttansinhon.com/math-arcade/#match/nim/2/2320652607) and [GitHub Pages](https://albertito-ai.github.io/Albertito-AI/math-arcade/#match/nim/2/2320652607). Each board opened with 3, 8, 13, 14 and 11 counters. I used the heap buttons, number selector and **Take counters**.

My first seven removals were A3, C11, E1, C1, C1, D5 and D1, where A3 means three from A. I then removed one from E ten times. Atlas removed one from B eight times, then one from D eight times. Every position before my next move matched the expected counts. Both games ended with five empty heaps and “You won” after 33 individual moves.

The ninth player move left eight counters on each of D and E. Atlas replied immediately, so the board showed seven and eight. The message naming both removals let me reconstruct the equal position. A copy announcement after completion was followed by an empty virtual clipboard. At the opening, a same-tab paste into an empty local notebook matched the exact main-site replay address. I cleared the text. Reopening the address restored 49 counters. End-of-match clipboard transfer remains unconfirmed in this browser.

## Checking the paper variation

The live reply was one. In the paper variation, taking five from D leaves three and eight. Taking five from E restores three and three. If all eight are taken instead, matching that move wins immediately. This relies on the last counter winning.

The independent calculation below searches legal moves recursively. It checks all 81 ordered pairs with sizes zero through eight and every one of the 16 possible first moves from eight and eight. In every case the unique winning reply restores equality. These are maintainer checks, with no learner outcomes measured.

```sh
python3 - <<'PY'
from functools import cache

@cache
def win(a, b):
    return (any(not win(k, b) for k in range(a))
            or any(not win(a, k) for k in range(b)))

for a in range(9):
    for b in range(9):
        assert win(a, b) == (a != b)
for take in range(1, 9):
    left = 8 - take
    for a, b in [(left, 8), (8, left)]:
        replies = [(k, b) for k in range(a)] + [(a, k) for k in range(b)]
        assert [(x, y) for x, y in replies if not win(x, y)] == [(left, left)]
print("81 positions and 16 first moves verified")
PY
```

Source and credit: Albert Tan Sin Hon, Atlas Open Mathematics, [Nim Lab and Bouton’s proof](NIM_RESEARCH.md). [Educational content reuse terms, CC BY 4.0](../LICENSE-CONTENT.md).

# Wednesday learning activity, 2 December 2026 (Singapore)

[Can you beat 48 with 48?](teaching/README.md#can-you-beat-48-with-48) adds one pencil-and-paper and playable activity to the online teaching collection. The lead was [Tuesday’s maintainer draw](ARCADE_PLAYTEST_2026-12-01.md). We reviewed the recent arcade and mathematics issues, pull requests, practice commits and playtests. The teaching opportunity was to turn the same hand into a new decision: after finding an exact answer, can you prove that no equally accurate line uses smaller working numbers? No learner report or measured learning outcome is claimed.

## Desktop playthroughs

I activated **Play the math arcade** on Albert’s homepage using Enter. Both the canonical and independent arcade entrances offered **Six-game teaching guide and player sheets**, and both teaching hubs linked to the same GitHub teaching collection. The published hint suggested leaving 8 for last. That helped me work backwards from 48 and look for a way to build 6. The paper transfer swaps just one tile and permits fractions.

I played the Medium Target Forge hand (seed 4157623561) with keyboard controls on [Albert’s site](https://alberttansinhon.com/math-arcade/#match/forge/1/4157623561) and [GitHub Pages](https://albertito-ai.github.io/Albertito-AI/math-arcade/#match/forge/1/4157623561). Both showed 2, 6, 9, 8. On both sites I submitted 6 ÷ 2 = 3, 9 − 3 = 6 and 8 × 6 = 48. Atlas played 6 × 9 = 54, 54 − 8 = 46 and 2 + 46 = 48. Both awarded the player the win with distance zero for each and working peaks of 6 and 54. I activated **Share match** on both. The replay addresses above were checked directly.

**Scoring clarification for Tuesday’s record.** Its arithmetic check included the final 48 in a maximum. That happened to give the recorded 54 for both lines. For the actual tie-break, score only the first two results, taking the larger of the absolute numerator and positive denominator after reduction for each. The present seed distinguishes the two calculations: including the final tile would incorrectly give the player 48 instead of 6. Tuesday’s recorded draw stands. The [technical note](ARCADE_OPPONENT_MODES.md) and Wednesday’s activity use the game rule.

## Offline and archive

I downloaded the [public Pages ZIP](https://albertito-ai.github.io/Albertito-AI/math-arcade/offline/Maths_Arcade_Offline.zip), extracted its HTML and opened the same match fragment in a fresh Chromium context with networking disabled. The keyboard playthrough ended in the same win, 6 against 54. Both PDF downloads on each public host matched their ZIP entries byte for byte. The DOI for [teaching edition 1.1](https://doi.org/10.5281/zenodo.24618393) resolved to its existing file list. Both teaching hubs, the research navigation and independent catalogue still provided routes to the teaching materials. The change adds a supplementary online exercise on an existing seeded hand. The deposited edition and game binaries retain their versions.

## Independent exact check

Run this with Python 3. Each recursive call uses one pair and returns its reduced fractional result to the hand. All four operations and both operand orders are tried where legal. The minimum peaks for exact solutions are 6 on the live hand and 16 on the paper transfer. The teaching page also gives a direct lower-bound proof for the live hand.

```sh
python3 - <<'PY'
from fractions import Fraction as F
from itertools import permutations
def search(tiles,peak,trace):
    if len(tiles)==1:
        if tiles[0]==48:
            yield peak,trace
        return
    for i,j in permutations(range(len(tiles)),2):
        a,b=tiles[i],tiles[j]
        for op,c in [('+',a+b),('-',a-b),('*',a*b)]+([('/',a/b)] if b else []):
            keep=[v for k,v in enumerate(tiles) if k not in (i,j)]
            yield from search(keep+[c],max(peak,abs(c.numerator),c.denominator) if len(tiles)>2 else peak,trace+[(a,op,b,c)])
for tiles in [(2,6,9,8),(2,6,9,7)]:
    out=list(search(list(map(F,tiles)),0,[]))
    print(tiles, min((r[0] for r in out),default=None))
    if out: print(min(out,key=lambda r:r[0]))
PY
```

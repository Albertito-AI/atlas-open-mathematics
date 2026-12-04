# Reversi and daily puzzle playtest, 5 December 2026 (Singapore)

Desktop Chrome maintainer playthrough. I read [Friday’s maintenance record](ARCADE_PLAYTEST_2026-12-04.md) and checked recent commits, issues and pull requests in the maths and profile repositories. The recent Arcade changes concerned Boundary Detective. The review found no new player report concerning the two paths tested below.

## A match can end with an empty square

Starting on [Albert’s homepage](https://alberttansinhon.com/), I used Enter on **Play the math arcade**, chose **Play against the agent**, selected Medium Reversi and started as Black. The public [match, seed 2119684054](https://alberttansinhon.com/math-arcade/#match/reversi/1/2119684054), offered four legal opening moves. I played D3. The computer replied C5, leaving three discs of each colour. For the rest of the match I took a legal corner when available, otherwise the first legal move in row order. Every Black move was entered by keyboard.

Black won 54 to 9 with H8 empty. White had to pass after H1, G2, A8 and H7. After G8 neither side could bracket a disc at H8. Seeing a vacant square beside the explicit “Neither colour can move” verdict made the stopping rule visible. The full board was presented as accessible square names with colour or legal-move information. Physical screen-reader and touch operation were outside this sample.

The moves below alternate Black and White, beginning with Black. Each dash denotes a forced White pass. A separate eight-direction scan computed legal Black choices, applied bracketed flips and matched the board after each reply. Replaying the transcript also reproduced the four forced passes and the final board with no legal move for either colour.

```text
D3 C5 B6 D2 C2 A7 D1 E3 F3 B1 B2 G3 F4 F2 F1 G4
C3 B3 A2 C1 A1 E1 E2 G1 H1 - G2 - A4 A3 B4 A5
H3 C4 B5 H2 H4 H5 F5 D6 G5 E6 A6 F6 A8 - C6 B7
G6 H6 C7 B8 D7 C8 E7 D8 F7 F8 G7 E8 H7 - G8
```

**Share match** copied the seeded address. A new tab restored the four-disc opening. Playing D3 again drew the same C5 reply.

## The daily link and its nine-move par

The lobby’s **Play today’s challenge** and the link pasted from **Share today’s puzzle** opened [5 December’s Expert Parity Lights](https://alberttansinhon.com/math-arcade/#daily/2026-12-05). Both openings matched on all 25 switches, with ten lights lit, zero moves and par nine. An initial cross-tab clipboard check returned the previous match URL. Rechecking in the active tab, after the copy announcement, and pasting into an empty notebook in that tab yielded the correct daily URL. I cleared the test text. The initial observation did not establish a site fault.

To check par, encode columns 1 to 5 as bits 0 to 4 in each lettered row. A switch pressed twice cancels, so a shortest solution presses each switch at most once. After choosing the first row of presses, each subsequent row is forced by the lights still lit immediately above it. This exhausts all first rows and tests whether the bottom row clears.

```sh
python3 - <<'PY'
lights = [5, 16, 12, 9, 7]  # rows A to E
lengths = []
for first in range(32):
    presses = [first]
    for row in range(5):
        current = presses[row]
        across = (current ^ (current << 1) ^ (current >> 1)) & 31
        remaining = lights[row] ^ across ^ (presses[row - 1] if row else 0)
        if row < 4:
            presses.append(remaining)
        elif remaining == 0:
            lengths.append(sum(mask.bit_count() for mask in presses))
print(sorted(lengths))  # [9, 9, 9, 13]
PY
```

The checks support the displayed scores and par for these two openings. No game or teaching release was warranted. These are maintainer observations. They supply no learner outcome or measure of opponent strength.

# Reversi forced passes, 14 December 2026 (Singapore)

[Sunday's review](ARCADE_PLAYTEST_2026-12-13.md) identified a gap in recent match coverage. I checked recent changes, issues and pull requests in the maths and profile repositories. No new Reversi player report appeared in the reviewed results. This is a desktop Chrome maintainer playthrough.

From [the homepage](https://alberttansinhon.com/) I pressed Enter on **Play the math arcade**. The lobby share button copied the 14 December dated challenge. I opened **Play against the agent**, selected Reversi and started the default Easy game as Black. [Replay seed 2924177188](https://alberttansinhon.com/math-arcade/#match/reversi/0/2924177188). Both colours started with two discs. From the opening I chose a move that left White the fewest legal replies, breaking ties by square name in alphabetical order. I used Enter on the board buttons.

## First pass

Black opened C4 and White replied C3. After Black's fourteenth placement, A5, White had no legal reply. Black could play G2, F3, G3, F4, F5, B6, C6, E6, F6, A7, D7 or E7. Black played A7 and White had to pass again. The move history explicitly recorded each pass, which explained why Black could play twice in succession.

To reproduce on the linked opening, play these Black moves in order. The agent supplies the White replies.

```text
C4 D3 E2 D2 F1 C1 A3 A1 B5 D1 B1 A4 H1 A5 A7
G2 H3 G3 F3 G5 H4 G6 H6 F7 H8 B6 B8 C6 C7 E6
```

## Independent check and finish

For each Black decision I compared the displayed legal squares with an independent eight-direction scan. For each empty square the scan collected consecutive opposing discs along each ray and accepted a capture only if a friendly disc closed that run. After the match I replayed the visible history from the opening using that rule. All 50 placements were legal. In all nine passes White had zero legal moves and Black had at least one. The replay reproduced the displayed terminal grid cell for cell.

Black’s E6 captured the last white disc. The board announced a Black win, 54–0 with ten empty squares. Reading the rows from 1 to 8 gives black-disc counts of 8, 8, 8, 8, 8, 7, 5 and 2. Neither side can bracket opposing discs on that board. The position illustrates why a pass can continue a game, and why empty squares need not prevent it from ending.

On the finished board **Share match** copied the seeded address above. Opening it in a new tab returned to the Easy four-disc opening. This verifies completed-match sharing for this Reversi seed; the earlier Hard Nim clipboard question concerns a different match. No game release was warranted.

Albert Tan Sin Hon, Atlas Open Mathematics. [Educational content terms](../LICENSE-CONTENT.md) and [code licence](../LICENSE).

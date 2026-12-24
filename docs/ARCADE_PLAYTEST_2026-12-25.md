# Reversi forced pass and replay, 25 December 2026 (Singapore)

Desktop Chrome maintainer playthrough following the [24 December geometry check](ARCADE_PLAYTEST_2026-12-24.md). Recent issues, pull requests and commits in the maths and profile repositories supplied no player report about this position. I chose Reversi for the rotation.

From the homepage I pressed Enter on “Play the Maths Arcade”. The lobby copied the [25 December daily puzzle link](https://alberttansinhon.com/math-arcade/#daily/2026-12-25). I followed the six-game teaching guide to “Read the player sheets as text” and opened the [Reversi transfer position, Warm-up seed 14](https://alberttansinhon.com/math-arcade/#play/reversi/0/14). Black had three legal moves.

- **Force the pass.** Enter on B8 flipped two discs. The game announced that White passed and left A2 as Black’s only legal move. I played A2. White replied A8 and the board finished 47–17. The feedback gave both my margin (+30) and the best attainable margin (+36), giving me a reason to replay.
- **Try the corner.** “Replay position” restored the three choices. A8 flipped one disc and White replied B8. I took A2 and the game finished 50–14. It confirmed the target margin of +36.

For an independent check, I transcribed the eight rows from the [player sheet](teaching/PLAYER_SHEETS.md#reversi-endgame-lab). For each empty square I scanned all eight directions for bracketed discs and enumerated every continuation, switching sides on a forced pass. At a terminal position I scored Black minus White. Taking the maximum on Black’s turn and minimum on White’s gave A2 +30, A8 +36 and B8 +30. Both live finishes agreed. The corner flipped fewer discs immediately but secured the largest final lead on this board.

No repair or release was warranted. The separate offline browser test remains pending as recorded in the [Sunday review](ARCADE_PLAYTEST_2026-12-20.md).

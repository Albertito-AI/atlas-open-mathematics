# Sunday review, 20 December 2026 (Singapore)

## Target Forge on the teaching route

In desktop Chrome I used Enter on “Play the Maths Arcade” on the [homepage](https://alberttansinhon.com/), then followed “Six-game teaching guide and player sheets” and “Play Target Forge, warm-up 2”. The [live board](https://alberttansinhon.com/math-arcade/#play/forge/0/2) and the Target Forge page in the ZIP’s player sheets both gave 3, 4, 2 and 5, with a target of 23. The printed question asks for two routes, keeping an original tile for the last move in one of them.

The hint named 3 and 5 as a possible first pair. I tried the alternative of keeping 5. The board recorded 4 + 2 = 6, then 6 × 3 = 18, then 18 + 5 = 23. It confirmed that all four original numbers were used once. Seeing the running list made it easy to tell which tile I had kept. The hint leads to a different solution: 3 × 5 + 4 × 2 = 23. Independent exact arithmetic confirmed both expressions. The second route was checked by calculation.

The lobby’s share control also replaced a test clipboard value with the [20 December daily link](https://alberttansinhon.com/math-arcade/#daily/2026-12-20). Opening that link showed Parity Lights, Tricky.

## Offline evidence and its limit

I tested the [repository copy of the offline ZIP](https://github.com/Albertito-AI/Albertito-AI/blob/main/site/math-arcade/offline/Maths_Arcade_Offline.zip), SHA-256 `c5d3a7e34dc1067840d2bfd5010d4dce2d9d7db21b608f127fc8eb0153184c47`. With network socket creation disabled and verified to fail, I ran the Target Forge module extracted from the bundled HTML. Calling `makeForge(0, 2)` reproduced the same four tiles and target. Starting with `initialTiles`, calls to `combine` using zero-based index pairs `(1, '+', 2)`, `(2, '*', 0)` and `(1, '+', 0)` left a single exact fraction, 23/1.

The public playthrough used visible controls. The ZIP test covered the game engine and printed opening. The local Chromium launcher lacked its executable and the available display server could not start, so opening the extracted HTML and playing by its visible controls with networking disabled remains unverified.

## Weekly priority

The offline browser check first appeared in the [16 December record](ARCADE_PLAYTEST_2026-12-16.md) and remained open through [19 December](ARCADE_PLAYTEST_2026-12-19.md). Teachers using the download need the local menu, controls and feedback as well as the calculation. The Arcade maintainer’s next check, when a desktop browser with offline control is available, is to extract the ZIP, disable networking, open Maths_Arcade.html, select the Target Forge opening under “Practise with the player sheets” and repeat the three moves above.

These were maintainer checks. Recent issues and pull requests in the maths and profile repositories supplied no player report for this opening. The checks found no game defect requiring a release.

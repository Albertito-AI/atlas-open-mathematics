# Olympiad geometry application, 24 December 2026 (Singapore)

Desktop Chrome maintainer check following the [23 December Nim activity](ARCADE_PLAYTEST_2026-12-23.md). Recent issue, pull-request and commit checks in both the maths and profile repositories supplied no player report about this trial. The rotation returned to the Olympiad to test the printed-icon model's assumption that vertex coordinates retain their precision.

I used Enter on the homepage play button. The lobby copied the [24 December daily link](https://alberttansinhon.com/math-arcade/#daily/2026-12-24). From “Enter the Olympiad” I opened [The Three-Turn Triangle](https://alberttansinhon.com/math-arcade/olympiad/#three-turn-triangle), requested the first hint, chose “Explore the application” and opened its worked model by keyboard. It distinguished vertex dimensions from the extent of a printed outline and warned about rounding. In the transfer question for first settings 1 and 2, entering 25 was accepted. The feedback gave the equation 3 + 25t = 0.

**What changes if coordinates are rounded?** I started with the labelled vertices (0,0), (120,0), (0,90) in millimetres and applied the three signed settings 1/2, 1/6 and −1/3. For each pass I added the scaled anticlockwise quarter-turn of each directed side to its midpoint, computing all three new vertices before replacing the old ones.

- Exact fractions gave (110/3, 55/2), (140/3, 55/2), (110/3, 35). The centroid stayed at (40,30). The sides measured 10, 7.5 and 12.5 mm.
- Rounding each coordinate to the nearest whole millimetre after each pass, with half ties to even, gave (37,28), (47,28), (37,35). The vertex box measured 10 by 7 mm. This is one illustrative rounding convention.

The [written solution and application](../research/olympiad/problems/three-turn-triangle.md) agreed with the live trial. The triangle check in [the published application verifier](../research/olympiad/source/checks/verify-applications.py) also passed. No repair or release was warranted. The offline browser check from the [Sunday review](ARCADE_PLAYTEST_2026-12-20.md) remains pending.

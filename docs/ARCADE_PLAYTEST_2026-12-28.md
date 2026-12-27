# Five Spheres cubic boundary, 28 December 2026 (Singapore)

After the [Sunday review](ARCADE_PLAYTEST_2026-12-27.md), I checked recent issues, pull requests and commits in the maths and profile repositories. The new research question about five spherical areas concerns the physical model. It supplied no player report. I selected the recently [published Olympiad round](https://github.com/Albertito-AI/Albertito-AI/commit/24af1b71cd4f23e51c63715b9a4fccbcecf08728) and tested problem 2.

## Visitor route and decisions

In desktop Chrome, Enter on “Play the Maths Arcade” opened the canonical lobby. Its share control copied the [28 December daily link](https://alberttansinhon.com/math-arcade/#daily/2026-12-28). The canonical Olympiad directory led via “GitHub Pages edition” to the named challenge link. The independent GitHub Pages arcade also linked directly to the [9, 10, 9 Challenge](https://albertito-ai.github.io/Albertito-AI/math-arcade/five-spheres/puzzle/). The extra edition link on the canonical route makes the round less obvious there.

In the GitHub Pages challenge I opened the hint, then the lab. The hint suggested adding a polynomial that vanishes at all three readings. Starting from zero in Cubic mode, 20 right-arrow presses selected slope 1/3. The lab reported a concave boundary case with minimum curvature indicator zero at the left endpoint. One more press selected 7/20. The feedback located the failure at the left endpoint and gave the minimum as −1/20. This suggested checking an interior midpoint as the printed problem requires.

## Paper and independent calculation

The [solutions, page 3](https://albertito-ai.github.io/Albertito-AI/math-arcade/five-spheres/puzzle/Five_Spheres_Solutions.pdf#page=3) require the midpoint inequality for positive steps lying inside [−1,1]. For the displayed cubic, P(t) = 10 − t² + at(1 − t²), direct substitution gives the same readings 9, 10, 9 at either slider setting. Expanding the midpoint difference gives 2P(t) − P(t−h) − P(t+h) = 2h²(1 + 3at).

For a separate exact check, I evaluated the three polynomial values with Python fractions at centre −99/100 and step 1/100. At slope 1/3 the difference was 1/500000. At 7/20 it was −79/10000000. Thus an admissible triple witnesses the failure even though no positive symmetric step can be centred at the endpoint itself. The lab and the printed proof agree. Equal outer readings allow a non-horizontal middle tangent.

This was a maintainer playthrough of the existing public round. The teaching material credits Albert Tan Sin Hon, acknowledges OpenAI Codex assistance and specifies CC BY 4.0. No game correction or release was warranted by the calculation. The separate offline ZIP browser check remains pending as recorded on Sunday.

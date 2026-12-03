# Boundary Detective playtest, 4 December 2026 (Singapore)

After [Thursday’s review](ARCADE_PLAYTEST_2026-12-03.md), the newest relevant published change was Boundary Detective (profile PRs 96 and 97, mathematics PR 25). Recent issue and PR searches covered both repositories. The stale status described below was found during maintainer play. No player report or learner outcome is attached to it.

## The two-spring case

In desktop Chrome, Enter on **Play the math arcade** at [Albert’s homepage](https://alberttansinhon.com/) opened the canonical lobby. From **Read the arcade research papers** on the lobby, the research hub’s **Boundary Detective** link opened [spring seed 1651276025](https://albertito-ai.github.io/Albertito-AI/math-arcade/boundary-detective/?case=springs&seed=1651276025) on GitHub Pages. Model A put stiffness 5 at the handle and 2 at the wall. Model B reversed them.

I predicted A. A bare pull read 10/7 and left both orders possible. Adding a brace gave 15/8. Selecting **Model A only** earned 2/3. Copy link reported success, and opening the starting-case address in a fresh tab restored both probes and an empty log. On replay I predicted B and made two bare measurements at different pulls. The readings doubled from 10/7 to 20/7. Selecting **Both models still fit** earned 1/3. Comparing the two runs made clear why changing the apparatus can teach more than pulling harder.

## Correction and regression check

After **Close case**, the focused heading correctly gave the result, but the accessible status still instructed the player to choose a conclusion. The decision control had already disappeared. The [one-line repair](https://github.com/Albertito-AI/Albertito-AI/commit/5ae4a298e9c6b74f78966e691ed6e4c4d66e5265) clears the previous probe announcement before focusing the verdict. It applies to the shared case-closing handler.

All nine existing engine tests passed, as did the publication and entry checks. The original browser session continued serving the old script during cache propagation. A fresh Chromium browser opened the public Pages arcade, followed **Play Boundary Detective** and used the same seeded address. After replaying both pairs of probes by keyboard, the two accessible status elements were empty and focus was on the expected result heading in each case. This checks the accessible page state. Spoken output on a physical screen reader was not measured. The separate six-game offline teaching edition was unaffected.

## Independent arithmetic

Let the joint move by x when the handle moves by u. The force at the handle is a(u−x). Balancing that against (b+c)x gives x=au/(a+b+c), where c is the brace stiffness. The following reproduces the two bare readings and the distinct predictions with a unit brace.

```sh
python3 - <<'PY'
from fractions import Fraction
for first, second in [(5, 2), (2, 5)]:
    for brace, pull in [(0, 1), (0, 2), (1, 1)]:
        # Force balance at the joint: first*(pull-x) = (second+brace)*x
        x = Fraction(first*pull, first + second + brace)
        print(first, second, brace, pull, first*(pull-x))
PY
```

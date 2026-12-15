# The Nine Badges, 16 December 2026 (Singapore)

Wednesday's activity is the existing [combinatorics companion](https://alberttansinhon.com/math-arcade/olympiad/rank/#board-1), published this week in [PR 108](https://github.com/Albertito-AI/Albertito-AI/pull/108). The lead was the week's release and the maintainer playthrough. The [previous check](ARCADE_PLAYTEST_2026-12-15.md) covered Nim. This check concerns the badge puzzle only.

From Albert's homepage and the GitHub Pages Arcade lobby, I followed “The Nine Badges” in desktop Chrome. I used Enter to choose the same badges on [both boards](https://albertito-ai.github.io/Albertito-AI/math-arcade/olympiad/rank/#board-1). Board 1 fixes 000, 111 and 222. I tried 001. Both boards identified 222 as the opponent it missed. Naming the missed opponent made the next decision easier to reason about: a new badge needs each of 0, 1 and 2 somewhere. The six permutations are therefore the entire supply for two more teams.

I entered 012, 120, 201 for B and 021, 102, 210 for C. Both boards announced three teams and invited a fourth. Retrying 001 left nine placed on each. The public proof and the [written proof and maths-circle hints](../research/olympiad/labs/rank.md) agree. Among the six candidates, only 120 and 201 can join 012 as team-mates. This forces the split when team and player order are ignored.

I separately enumerated the unordered triples of distinct ternary badges, retaining a triple only when every pair differed in every position. For each retained team I counted disjoint triples such that every opposing pair agreed somewhere. All 36 teams had exactly two compatible opponents, themselves mutually compatible. Deduplicating these triangles gave 12 largest rosters. The published checker also passed, including its four-symbol counterexample. Reproduce it from the repository root with `python3 research/olympiad/labs/check_rank.py`.

The homepage Arcade button worked with Enter. Its share control copied the [16 December Target Forge puzzle](https://alberttansinhon.com/math-arcade/#daily/2026-12-16), Expert. Yesterday's [dated link](https://alberttansinhon.com/math-arcade/#daily/2026-12-15) still opened Lattice Dash, Tricky.

The existing offline ZIP documents six core games and supplies two teaching PDFs. The Nine Badges is a separate companion. A local offline browser playthrough could not be verified because the installed Chromium launcher has no browser executable. The Arcade maintainer can repeat that check when a local browser is available. No game or teaching-pack release was made in this run. These are maintainer observations; learner outcomes were not measured.

Project direction and publication: Albert Tan Sin Hon. The activity credits OpenAI Codex for preparation. [Source credits and reuse terms](../research/rank_lab/RIGHTS.md).

# Maths Arcade teaching resources

Atlas Open Mathematics · Albert Tan Sin Hon, project director · 28 November 2026

Choose the player sheets for independent or paired play. The teaching guide contains worked solutions, counterexamples, assessments and research investigations for the six games. Each shared opening has a fixed level and seed so the position can be reconstructed. [Teaching resources on Albert’s website](https://alberttansinhon.com/math-arcade/teaching/)

| Resource | Read in the browser | Download |
| --- | --- | --- |
| Teaching mathematical thinking through play | [Six game studies, answers and research investigations](TEACHING_GUIDE.md) | [Download the 17-page teaching guide (PDF)](https://raw.githubusercontent.com/Albertito-AI/atlas-open-mathematics/main/docs/teaching/Maths_Arcade_Teaching_Guide.pdf) |
| Six player sheets | [Twelve positions, questions and board descriptions](PLAYER_SHEETS.md) | [Download the six player sheets (PDF)](https://raw.githubusercontent.com/Albertito-AI/atlas-open-mathematics/main/docs/teaching/Maths_Arcade_Player_Sheets.pdf) |

The guide contains 20 replayable positions across the six games. Each player sheet includes an opening and a transfer exercise. The classroom designs have yet to be evaluated with learners. [Play the games](https://alberttansinhon.com/math-arcade/) · [Read the underlying research](https://albertito-ai.github.io/Albertito-AI/maths-arcade-research/) · [Check the calculations](../../research/arcade/README.md) · [Visit the club pilot](https://alberttansinhon.com/math-arcade/club-pilot/)

## Can you beat 48 with 48?

A five-minute Target Forge challenge from Albert Tan Sin Hon’s Atlas Maths Arcade, added 2 December 2026. Tuesday’s [maintainer playthrough](../ARCADE_PLAYTEST_2026-12-01.md) ended in a draw. Both players hit 48 and both made 54 along the way. Can you win the same match by keeping your working numbers smaller?

[Play the fixed hand on Albert’s website](https://alberttansinhon.com/math-arcade/#match/forge/1/4157623561) · [Play on GitHub Pages](https://albertito-ai.github.io/Albertito-AI/math-arcade/#match/forge/1/4157623561)

You have **2, 6, 9 and 8**. Combine two tiles at a time. Use all four once to make 48. For the tie-break, look only at the first two results. Write each result as a fraction in lowest terms (a whole number has denominator 1). Count the larger of the numerator’s size, ignoring its sign, and the denominator. Your **working peak** is the larger score from those two steps. Try to get it down to six. On paper, cross out used tiles and write each result as a new tile.

<details>
<summary>Hint: leave the 8 for last</summary>

What must you multiply by 8? Can you build that number from 2, 6 and 9 while staying at or below six?

</details>

<details>
<summary>See the moves and prove the best possible peak</summary>

Divide 6 by 2 to get 3. Subtract 3 from 9 to get 6. Multiply 8 by 6 to get 48. Your working peak is **6**. The final 48 is the target and does not count towards the tie-break.

Could five suffice? At the last step, at least one tile must be a result you made. With a peak of five, every nonzero result so far has size between 1/5 and 5. If both final tiles are results, multiplying or dividing them can reach at most 25 in size. If one is an original tile, it is a whole number from 2 to 9. Multiplication can reach at most 9 × 5 = 45. Division can reach at most 9 ÷ (1/5) = 45 in one order or 5 ÷ 2 in the other. Addition and subtraction stay within 14 in either case. A zero tile cannot improve these bounds, and division by zero is forbidden. Thus five is impossible, and six is optimal.

</details>

**Try one change on paper.** Swap the 8 for a 7, keeping 48 as the target. Can you use a fraction to finish with a working peak of 16 or less?

<details>
<summary>Check the changed hand</summary>

2 ÷ 6 gives 1/3. Add 9 and 7 to get 16. Then 16 ÷ (1/3) = 48. The two working scores are 3 and 16. The denominator matters even when a fraction is smaller than one.

</details>

The [opponent rules](../ARCADE_OPPONENT_MODES.md) give the scoring definition. This supplementary activity uses the existing Medium match. Credit Albert Tan Sin Hon, Atlas Open Mathematics. [CC BY 4.0](../../LICENSE-CONTENT.md).

## Citation and editions

Tan, Albert Sin Hon. (2026). *Teaching mathematical thinking through play: Teaching guide and player sheets for the Maths Arcade* (Version 1.1). Zenodo. [https://doi.org/10.5281/zenodo.24618393](https://doi.org/10.5281/zenodo.24618393).

Version 1.1 archives the teaching guide, the six spoiler-free player sheets and the offline arcade with an opponent for each game. The [opponent-mode technical note](../ARCADE_OPPONENT_MODES.md) explains the strategies and scoring. Cite [version 1.0](https://doi.org/10.5281/zenodo.24617751) for work using the earlier edition. [All versions on Zenodo](https://doi.org/10.5281/zenodo.24617750) · [Author’s ORCID](https://orcid.org/0009-0001-8996-7933) · [Browse the teaching resources on GitHub Pages](https://albertito-ai.github.io/Albertito-AI/math-arcade/teaching/) · [Search the public library](https://albertito-ai.github.io/Albertito-AI/public-library/)

The wider Atlas Open Mathematics software project has its own [Zenodo project archive](https://doi.org/10.5281/zenodo.24189520). The [November 2026 GitHub teaching edition](https://github.com/Albertito-AI/atlas-open-mathematics/tree/04585a6ee4c08d81063e77e1f17e6351c7fdfd34/docs/teaching) preserves the Markdown and PDF sources. [Project website](https://alberttansinhon.com/) · [GitHub profile](https://github.com/Albertito-AI)

Original educational text and diagrams are available under [Creative Commons Attribution 4.0](../../LICENSE-CONTENT.md). Credit Albert Tan Sin Hon and the named contributors, link to the source version and identify any adaptations.

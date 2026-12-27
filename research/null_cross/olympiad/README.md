# Five Spheres · The 9, 10, 9 Challenge

**Albert Tan Sin Hon · Atlas Open Mathematics · Olympiad-style practice round 1.0 · 27 December 2026**

[Play the interactive challenge](https://albertito-ai.github.io/Albertito-AI/math-arcade/five-spheres/puzzle/) · [Teaching record on Zenodo](https://doi.org/10.5281/zenodo.25688153) · [Share an alternative proof](https://github.com/Albertito-AI/atlas-open-mathematics/issues/40)

Three points are fixed. How far can a concave curve lean as it passes through the middle one? Make a guess, try to break it, then prove that your best example cannot be beaten.

## Run a session

Give individuals or teams the [two-page question paper](Five_Spheres_Problems.pdf). Allow 90 minutes and seven marks for each of the four problems. No calculus or prior knowledge of relativity is needed for this round. Keep the [hints, solutions and mark scheme](Five_Spheres_Solutions.pdf) separate. A complete solution earns full credit even if it follows another route.

| Problem | First move | What to listen for |
| --- | --- | --- |
| 1. The missing readings | Work in tenths. | Why are there no other points outside your diagram? |
| 2. The leaning cubic | Start with the curve through all three points. | Is the bound valid for every admissible midpoint? |
| 3. The shared budget | Trace one drop through each average. | Can you build two rows for every pair you claim is possible? |
| 4. The fourth degree | Look for a place where the extra parameter disappears. | What forces equality, and does the candidate pass the original test? |

For another session, use the [one-page warm-up](handout.pdf). This sheet uses derivatives and includes optional extensions. Its final two questions go beyond the scored round. The afterword in the solutions distinguishes polynomial and smooth curves.

In a group, ask one team to tackle the cubic and another to tackle the quartic. Have each team identify the first step of its proof that the other team cannot use. For problem 3, [a reusable LaTeX fragment](new-the-shared-budget.tex) gives a second proof by adding the rows first. It contains spoilers.

## From a curve to a research question

The earlier Five Spheres experiment superposes two triples of radius readings at one shared sphere. These exercises isolate interpolation and the effect of a bound on changes between readings. A polynomial through three points does not construct a spacetime. In particular, the original symmetric data fail the regular-past test in [working paper 4.0](../v4/). That paper studies different observations for a special family of collapsing fluids. See [the paper DOI](https://doi.org/10.5281/zenodo.25687978).

## Reuse and verification

This is an independent educational activity associated with ATLAS-NULL-CROSS-01. It has no affiliation with an official competition. No priority claim is made for these exercises. To share a proof, label your contribution with the problem number, put answers inside a spoiler and cite any earlier source you know.

Run `python -B verify_round.py` with Python 3 and SymPy. The four checks cover finite enumeration, polynomial identities and endpoint limits, the construction of both rows, and the sharp quartic candidate. The written arguments supply the inequalities and limiting reasoning. These tests do not verify the research paper.

Rebuild each PDF with two passes of `pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error` followed by the corresponding filename, [questions](Five_Spheres_Problems.tex), [solutions](Five_Spheres_Solutions.tex) or [warm-up](handout.tex). Use a TeX distribution with TikZ, mathpazo and qrcode. The separate problem 3 fragment requires an enclosing document with problem and solution environments.

Teaching text and figures © 2026 Albert Tan Sin Hon, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code follows the repository licence. OpenAI Codex assisted with design, writing, proof checks, software and figures.

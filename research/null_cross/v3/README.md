# Five Spheres and the Weight of Light

**What remains when one requires a centre and an infinity**  
Albert Tan Sin Hon · Atlas Open Mathematics · Working paper 3.0 · 27 December 2026

[Read the 20-page paper](Five_Spheres_v3.pdf) · [Zenodo 3.0](https://zenodo.org/records/25685599) · [Maths Arcade](https://albertito-ai.github.io/Albertito-AI/math-arcade/five-spheres/) · [LaTeX](Five_Spheres_v3.tex) · [Research record](record.md) · [Sources](sources.md) · [Problem](problem.json) · [Local problem in 2.0](../v2/)

Two light fronts cross at a sphere of radius 10. On each front the radius one affine unit earlier and later is 9. Can those five readings describe a flat neighbourhood in one spacetime and a future trapped sphere in another? What changes if we insist on a regular centre, a complete spatial slice and one asymptotically flat end?

## Results proposed for scrutiny

The paper works in smooth, globally hyperbolic, spherically symmetric general relativity with zero cosmological constant. The outward direction is fixed by the end. The central radius may be any $R>2$ with the four other radii $R-1$. The normalised future radial null tangents have inner product $-2$ at their crossing. Let $x$ be the outward future derivative and $y$ the inward future derivative there.

| Hypothesis | Consequence |
| --- | --- |
| Local only, as in [2.0](../v2/) | All pairs in the closed square $[-1,1]^2$ are possible. |
| Complete one-ended initial surface, regular centre, dominant energy condition | The admissible set is $(-1,1)^2$ together with $(1,-1)$. The compactness $1+xy$ ranges over $[0,2)$. |
| A canonical real massless scalar field | The entire admissible set occurs. Any positive total mass at spatial infinity can be fixed in advance. The data can agree exactly sufficiently far out. |
| Two streams of non-negative radial null dust alone | No pair survives. The outer characteristic rectangle forces a contradictory zero mass orientation. |
| Null convergence, regardless of matter | The outward future and outward past rays have at most $R-1$ affine units remaining from their respective measured endpoints. |

**At radius 10.** The flat crossing survives for the scalar model. The old trapped pair $(-1,-1)$ fails for all dominant-energy matter. The replacement $(-1/2,-1/2)$ has compactness $5/4$ and spherical mass $25/4$ in geometric units. These are statements about the five readings. The curves between them may differ from the old ones.

**If a gap is left.** Section 15 proves an exact common-record construction for any finite collection of interior pairs. Section 16 explains why the zero-mass example cannot participate. Even a very small omitted interval can conceal compactness differences approaching two. Nothing here supplies a past-complete collapse model or an astrophysical detection.

## Reproduce

From this directory, using Python 3.12.16, SymPy 1.14.0, NumPy 2.3.5 and SciPy 1.17.0 in the recorded run, execute

```sh
python -B check_identities.py
python -B test_global.py -v
python -B experiment.py
```

The [recorded table](results.txt) is a floating-point diagnostic. Small differences between machines are possible. The experiment tests the mixed equations, including runs with negative mass. The proofs of extension and incompleteness are analytic. Build the paper by running `pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error Five_Spheres_v3.tex` twice. All diagrams and references are in the source.

## Transfer exercise

A sphere of radius 12 has radius 11.5 after two affine units along a future outward ray. Assume null convergence and the one-centre topology of the paper. How much more affine distance could that ray have? Would the same bound follow on an inward ray?

<details><summary>Solution</summary>

The secant slope is −1/4. Concavity bounds the remaining affine length by 11.5 divided by 1/4, or 46 units. An inward ray could reach a regular centre and continue. Its area radius then ceases to be smooth as a function of the same parameter, so this argument would not imply geodesic incompleteness.

</details>

This is an open working paper. Historical priority and independent peer review remain outstanding. [Content licence](../../../LICENSE-CONTENT.md) · [Code licence](../../../LICENSE)

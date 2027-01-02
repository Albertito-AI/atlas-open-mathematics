# Five Spheres and the Weight of Light

**Can five areas tell us when a fluid first traps light?**

Albert Tan Sin Hon · Atlas Open Mathematics · Working paper 4.0 · 27 December 2026

[Paper](Five_Spheres_v4.pdf) · [Interactive experiment](https://albertito-ai.github.io/Albertito-AI/math-arcade/five-spheres/) · [LaTeX](Five_Spheres_v4.tex) · [Research record](record.md) · [Source audit](sources.md) · [Question](problem.json) · [Version 3.0](https://zenodo.org/records/25685599)

[Version 4.0 on Zenodo](https://doi.org/10.5281/zenodo.25687978) · [Olympiad-style practice round](../olympiad/) · [Teaching DOI](https://doi.org/10.5281/zenodo.25688153)

## Read the result in ten minutes

Read pp. 2–5, then pp. 19–21, 27 and 28. The sign of each light expansion can be read from the rate at which its area radius is changing. Five separate area measurements need not give the instantaneous rates. Even when the collapsing gas is regular throughout its past, the observations can straddle the threshold in two different ways.

* The four readings of 9 around a central 10 in the earlier paper cannot occur with a past-complete outward ray under null convergence. One earlier ordinary Cauchy slice preceding the whole experiment already excludes them.
* With different readings, one fixed reference flow supplies a record at each sufficiently small spacing h. Within each choice of boundary law, for any fixed such h the same record is realised with every compactness from 1 − ch² to 1 + ch². The positive constant c is existential. The meeting radius is the length unit.
* At one endpoint every round sphere on the chosen slice is ordinary. At the other the meeting sphere is future trapped. Both models develop marginality. The examples share a pressure law, infall rate at the crossing and mass at infinity.
* The matter is an ideal rapidly infalling gas. The second construction permits squared sound speed falling linearly to zero at the boundary. The density then has two continuous derivatives across the surface. The metric has at least three.
* A fixed pair of solutions agreeing for a sequence of spacings tending to zero cannot have distinct compactnesses at the crossing. A measurement of the proper density gradient, given the local rate of fall, also changes the recovery order.

## Run the illustration

Open the [fluid experiment](https://albertito-ai.github.io/Albertito-AI/math-arcade/five-spheres/#fluid) with JavaScript enabled. The page also preserves the earlier global and local experiments.

In the error display, the initial illustrative values are h = 0.10, B = 12, D− = −0.012 and D+ = 0.90. The slope uncertainty is ±0.02. Select **Halve h** and it falls to ±0.005. The negative slope is then certified. The sliders are an illustration of a conditional estimate, not numerical realisations of the existence proof. **Fluid profile** instead draws an exact segment of the reference data. The rotating surface lower down belongs to the earlier local experiment.

For independent exact rational arithmetic, run `python -B enclose.py`. The script evaluates the corner products of two slope intervals, including optional bounded radius error. It reports the initial enclosure [0.97056, 1.00736] and the halved-spacing enclosure [0.984615, 0.993735]. These are illustrative inputs, without a claim that a fluid in the proof exhibits those particular values.

## Reproduce the algebra

Use Python 3 and SymPy. The recorded run used Python 3.12.16 and SymPy 1.14.0. From this directory run

```sh
python -B check_edge.py
python -B check_jets.py
python -B check_system.py
```

Compare with [results.txt](results.txt). There are 21, 25 and 24 successful check groups respectively. They test algebraic identities, including derivative signs and coefficients. They cannot verify the existence of the solutions in the theorem.

To rebuild the manuscript, run the following command twice in this directory with a TeX installation that includes TikZ, mathpazo and the packages named in the source.

```sh
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error Five_Spheres_v4.tex
```

The figures and references are inside the source. The PDF has 31 pages. A fresh TeX build may change the file hash. The file SHA256SUMS records the bytes of this copy.

## Status

This is a public working paper for critical examination. Historical priority, general stability and astrophysical applicability remain unresolved. OpenAI Codex assisted Albert Tan Sin Hon with research, derivations, adversarial examination, text, figures and tests. No independent human peer review or formal verification is claimed.

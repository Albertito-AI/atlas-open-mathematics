# Five Spheres and the Weight of Light

**Sharp bounds on spherical energy from finite null data**  
Albert Tan Sin Hon · Atlas Open Mathematics · Working paper 2.0 · 27 December 2026

[Zenodo 2.0 · DOI 10.5281/zenodo.25684170](https://zenodo.org/records/25684170) · [Read the illustrated PDF](Five_Spheres_v2.pdf) · [LaTeX source](Five_Spheres_v2.tex) · [Try both experiments](https://albertito-ai.github.io/Albertito-AI/math-arcade/five-spheres/) · [Source audit](sources.md) · [Question](problem.json) · [Research record](record.md) · [Archived version 1.0](https://zenodo.org/records/25683499)

Two light fronts meet on a round sphere. On each front, an earlier and a later sphere have smaller area. The middle radius might seem to be a maximum. Even a flat neighbourhood of the crossing can give these readings. The missing information lies in how the light fronts were focused between the cuts.

## Three points open to challenge

* **§§3–8.** Theorem 1 claims that every energy in the four-product interval is realised locally by smooth solutions with non-negative radiation. The proof uses two thin intersecting strips. Try requiring an entire causal diamond or a regular centre. The proof ceases to apply.
* **§§10–12.** For an exact central radius, calibrated intervals, separate focusing budgets and strictly positive error bounds, only one well-placed noisy reading on each axis is needed to match the full-profile worst-case risk. Both may be in the past. Either two readings are necessary or the bounds already leave no possible improvement. The earlier symmetric four-reading result was sufficient.
* **§§12–13.** If only integrated focusing is bounded, a uniform finite cap on deterministic queries differs from finite stopping on each input. With exact readings and unit arms, unit radius and budgets 1/2, the best error in compactness is 3/8 for any fixed cap of at least two queries. It tends to zero with an input-dependent stopping rule as tolerance tends to zero. Removing the exact centre changes the question even in vacuum.

## Reproduce

Run from the repository root using Python 3.10 or newer. Only the symbolic check needs SymPy (tested with 1.14.0).

```sh
python -B -m unittest discover -s tests -p 'test_null_cross*.py' -v
python -B -m unittest discover -s tests -v
python -B research/null_cross/check_tensor.py
```

The [original calculator](../bounds.py) handles exact secants. The [second calculator](recovery.py) uses rational arithmetic and rejects irrational intermediate roots. Its risks refer to compactness. Multiply by $c^4R/(2G)$ for energy in joules.

```python
from fractions import Fraction as Q
from research.null_cross.v2.recovery import Profile, risk

a = Profile(2, 1, Q(1, 16))
assert a.spacing() == Q(1, 2)
assert risk(4, a, a) == Q(7, 8)
b = Profile(1, Q(1, 2), 0, p=1)
assert risk(1, b, b, "finite") == Q(3, 8)
assert risk(1, b, b, "full") == 0
```

For the 27-page PDF compile twice from this directory with `pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error Five_Spheres_v2.tex`. Figures and references are self-contained.

## Transfer exercise

With R = 4, half-length 2, focusing cap 1 and radius error 1/16, a past reading at distance 1/2 reports 4. Which slopes does the one-sided bound permit? Would blindly using the forward correction give the right interval?

<details><summary>Solution</summary>

The uncorrected estimate is zero. The past correction is −1/8 and the error radius is 1/4. This gives [−3/8, 1/8]. The forward correction instead gives [−1/8, 3/8]. The orientation is material even though the two widths agree.

</details>

The proposed theorems remain open to independent review. Historical priority is unresolved. See the [content licence](../../../LICENSE-CONTENT.md) and [code licence](../../../LICENSE).

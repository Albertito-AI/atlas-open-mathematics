# Five Spheres V
## What Can Light Tell Us About the Dark Sector?

Albert Tan Sin Hon · Atlas Open Mathematics · 28 December 2026
Corrected working paper 5.1 · 36 pages

[Read the paper](Five_Spheres_V.pdf) · [Run the four experiments](https://albertito-ai.github.io/Albertito-AI/math-arcade/five-spheres/dark-sector/) · [Zenodo](https://doi.org/10.5281/zenodo.25700755) · [Change record](record.md) · [Sources](sources.md)

For every finite positive redshift schedule in the stated flat kinetic model, some pairs agree on all selected distances yet have opposite signs of acceleration today. This does not imply that every set of readings is ambiguous. See §14.4 for the known-dust correction and §§21–23 for the provisional mathematical extensions.

### Read and explore

Start with Five_Spheres_V.pdf. For the acceleration result go directly to §11, pp. 14–15. The local construction and its clock test appear in §§16–17. The final pages distinguish previous work, proposed contributions and open questions.

Download Five_Spheres_V_Lab.html and open it in a browser with JavaScript enabled. It runs offline. The four experiments use a distance pair, the derivative bound, a rotatable quadratic illustration, and two further pairs which test the sign of acceleration. The controls belong to separate experiments. The redshift schedules coincide across the distance experiments. The actual distances need only coincide within a pair.

The local speed of light is fixed. The homogeneous model assumes flat spatial sections, free massive particles and a cosmological constant. It is deliberately permissive about particle speeds. The high-speed examples do not model observed cold dark matter. The spherical example instead assumes a single freely falling dust flow near one event. Its radius, vacuum units and clock convention are specified separately. The diagram is a Taylor polynomial of the radius function. No full spacetime is simulated.

### Reproduce the calculations

From this extracted directory, in a clean environment with Python 3.12, run the following commands.

```sh
python -m pip install -r requirements.txt
python -B vacuum_checks.py
python -B distance_pair.py
python -B acceleration.py
python -B frequency_check.py
python -B adversarial_checks.py
python -B figures.py
```

The pinned versions are the ones used for this draft. All scripts run locally after installing dependencies. To rebuild the paper from the eight supplied figure PDFs, use a full TeX Live installation with pdfLaTeX and run the following twice.

```sh
pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error Five_Spheres_V.tex
```

Alternatively, after installing the Python and TeX dependencies, run `bash build.sh` to regenerate figures and compile twice. The source includes shells.tex, acceleration.tex, ltbproof.tex, picture.tex, frequency.tex clock.tex, clock_extra.tex, priority.tex, ordinary.tex and geometry_addendum.tex. Keep them beside the main file. Regenerated PDFs may differ in timestamps and font embedding.

### What to check

- vacuum_checks.py checks the square-root functional, coefficient ratios, low-order widths and the speed-limit formula to order 12. It tests 18 discrete moment pairs and 63 single-epoch moves. It also solves the two alternation systems that bracket the five-distance example. See vacuum_results.txt.
- distance_pair.py uses decimal arithmetic and two orders of Gauss–Legendre quadrature for the fixed point. A separate adaptive calculation in redshift checks each target. The largest observed mismatch is much smaller than the estimated quadrature uncertainty. See distance_results.txt.
- acceleration.py recomputes the common component inside the map. It checks opposite signs and a second example with a common 70 per cent vacuum contribution. See acceleration_results.txt for the numerical results displayed to 22 decimal places or fewer. The computations use 68 decimal digits.
- frequency_check.py differentiates the spherical dust equations symbolically. See frequency_results.txt for the 15 identities. The inverse construction requires a separate existence proof.
- figures.py rebuilds the plots and checks the acceleration calculation using the energy density and pressure. adversarial_checks.py tests the known-dust counterexample, expanding clocks, scalar noise optima and independent local variation in a five-component instance. The HTML carries its own constants and integration routine. It needs no local server.

### How to interpret the results

The exact claims rely on the arguments in the paper. Floating-point residuals and quadrature estimates are diagnostic. They do not certify an exact numerical enclosure or establish convergence of all possible iterations. The six speed-shell pattern concerns the maximum possible vacuum difference, whereas the demonstration grid is one feasible construction. The extra common component in §11 changes the optimisation problem. The opposite-sign example is very close to zero acceleration today.

A particular set of observations may rule out deceleration. The existence claim quantifies over finite choices of redshifts and constructs its own matching data. There is no inference here about the actual sign or magnitude of cosmic acceleration, a new particle species, or a varying speed of light. Nothing in this bundle constitutes independent peer review, empirical validation or a determination of priority.

SHA256SUMS records the files in this distribution except itself. Run `sha256sum -c SHA256SUMS` inside the extracted directory to verify the originals before rebuilding.


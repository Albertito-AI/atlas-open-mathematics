# Source register

Numbering follows each paper. The primary references identify inputs and earlier results. None constitutes verification of a new inference theorem. This comparison is targeted. Priority has not been established.

## Five Spheres VIII

1. Albert Tan Sin Hon. *How Much of a Universe Can We Hear?* Five Spheres VII, working paper 7.0, 2026. [doi:10.5281/zenodo.25703442](https://doi.org/10.5281/zenodo.25703442). Sections 5 to 12 and 27 for rank transfer, continuation and the exact six-label precursor.
2. Y. Ali-Haïmoud and C. M. Hirata. HyRec. A fast and highly accurate primordial hydrogen and helium recombination code. [arXiv 1011.3758](https://arxiv.org/pdf/1011.3758). Equations (1) to (5) and (10) to (12) give detailed balance, escape, recombination and the Compton temperature equation. The paper uses the introductory three-level closure.
3. S. Seager, D. D. Sasselov and D. Scott. A new calculation of the recombination epoch. [arXiv astro-ph/9909275](https://arxiv.org/pdf/astro-ph/9909275). Equation (3) and the parameters following equation (5) give the case B fit. The multiplier is set to one in this model.
4. F. Asensio-Rivera, N. Schöneberg, H. Gil-Marín and L. Verde. The BAO scale. How standard is the standard ruler? [arXiv:2603.03443v2](https://arxiv.org/html/2603.03443v2). Equations (2) to (5) for integral acoustic scales and comparison with a clustering feature.
5. C.-P. Ma and E. Bertschinger. Cosmological perturbation theory in the synchronous and conformal Newtonian gauges. [arXiv astro-ph/9506072](https://arxiv.org/pdf/astro-ph/9506072). Equations (18), (21), (22), (23d), (39), (40), (42), (55), (56), (59), (60), (63), (66), (96) and (97) for metric, transport, collisions and early adiabatic coefficients.
6. M. Bucher, K. Moodley and N. Turok. The general primordial cosmic perturbation. [arXiv astro-ph/9904231](https://arxiv.org/pdf/astro-ph/9904231). Classification of regular and singular primordial modes. Only one curvature column is selected.
7. D. Hanson, A. Challinor and A. Lewis. Weak lensing of the CMB. [arXiv 0911.0612](https://arxiv.org/pdf/0911.0612). Equations (9) to (12) for the Born projection, with an overall angular factor removed.
8. A. A. Starobinsky. How to determine an effective potential for a variable cosmological term. [arXiv astro-ph/9810431](https://arxiv.org/pdf/astro-ph/9810431). Earlier reconstruction from growth in a dust setting.
9. National Institute of Standards and Technology. *Digital Library of Mathematical Functions*. Spherical Bessel power series, [10.53.1](https://dlmf.nist.gov/10.53). The power series 10.53.1 is applied uniformly on a bounded argument interval.
10. G. Bernstein. Metric tests for curvature from weak lensing and baryon acoustic oscillations. [arXiv astro-ph/0503276](https://arxiv.org/pdf/astro-ph/0503276). Equation (32) for the fractional change of distance. The future asymptote in this work is a further assumption.
11. J. Zhang, L. Hui and A. Stebbins. Isolating geometry in weak lensing measurements. [arXiv astro-ph/0312348](https://arxiv.org/pdf/astro-ph/0312348). Equations (4) to (10) for offset scaling under the stated projection assumptions.
12. J. Alvey, M. Escudero and N. Sabti. What can CMB observations tell us about the neutrino distribution function? [arXiv 2111.12726](https://arxiv.org/pdf/2111.12726). Limits on information about the relic distribution.
13. P. L. Taylor, T. D. Kitching and J. D. McEwen. Non-parametric cosmology with cosmic shear. [arXiv 1810.10552](https://arxiv.org/pdf/1810.10552). A distinct reconstruction programme for cosmic shear.

## Observational identity I

1. M. Ullrich. A Borsuk–Ulam theorem for adaptive continuous measurements. [arXiv 2610.33781](https://arxiv.org/pdf/2610.33781). Antipodal coincidences for adaptive continuous measurements. The present target is a specified sign.
2. B. Mityagin. The zero set of a real analytic function. [arXiv 1512.07276](https://arxiv.org/pdf/1512.07276). The null-set theorem is used on finite-dimensional slices only.
3. Albert Tan Sin Hon. *What the First Light Leaves Undecided. Primordial growth, recombination and gravitational lensing*. Five Spheres VIII, working paper 8.0. [Text and calculations](https://github.com/Albertito-AI/atlas-open-mathematics/blob/research/null-cross-energy/research/null_cross/v8/Five_Spheres_VIII.pdf), §§13–19. Companion application in sections 13 to 19 of this deposit.
4. E. D. Sontag. For differential equations with $r$ parameters, $2r+1$ experiments are enough for identification. [arXiv math/0111135](https://arxiv.org/pdf/math/0111135). Identifiability in finite-dimensional analytic families.
5. D. Krieg, E. Novak and M. Ullrich. On the power of adaption and randomization. [arXiv 2406.07108](https://arxiv.org/pdf/2406.07108). Adaptive and randomised linear approximation.
6. D. Krieg, E. Novak, L. Plaskota and M. Ullrich. Noisy nonlinear information and entropy numbers. [arXiv 2510.23213](https://arxiv.org/pdf/2510.23213). Noisy nonlinear measurements and their information content.

## Reproducible inputs

The older exact comparison uses the hypotheses and ordered scales of [the archived proof](https://github.com/Albertito-AI/atlas-open-mathematics/blob/9385085397f0412722938f3c49f50884f7dc923a/research/null_cross/v7/Five_Spheres_VII.tex). The new hydrogen controls are separate. The constants, approximations and unit choices are listed in [hydrogen.py](hydrogen.py) and sections 4 and 5. The laboratory embeds samples from those controls. The other examples are analytic test functions. No telescope catalogue, fitted recombination table or observed likelihood is imported.

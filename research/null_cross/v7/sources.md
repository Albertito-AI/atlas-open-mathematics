# Source register for Five Spheres VII

Numbers follow the paper. Equation numbers refer to the linked editions. The references identify inputs, techniques and comparisons. No source is represented as independently verifying the new arguments.

1. Albert Tan Sin Hon. *How Cold Is the Ambiguity?* Five Spheres VI, working paper 6.0, 2026. [doi:10.5281/zenodo.25703000](https://doi.org/10.5281/zenodo.25703000). Sections 5 to 8 and 14 supply determinant arguments and numerical inputs. Sections 18 to 23 address the separate survey question.
2. F. Astorga, O. Sarbach and T. Zannias. The evolution of a spatially homogeneous and isotropic universe filled with a collisionless gas. [arXiv 1405.2173](https://arxiv.org/pdf/1405.2173). Homogeneous isotropic kinetic stress and background evolution.
3. C. Armendariz-Picon and J. T. Neelakanta. How cold is cold dark matter? [arXiv 1309.6971](https://arxiv.org/pdf/1309.6971). Momentum dispersion and the physical interpretation of coldness.
4. F. Asensio-Rivera, N. Schöneberg, H. Gil-Marín and L. Verde. The BAO scale. How standard is the standard ruler? [arXiv:2603.03443v2](https://arxiv.org/html/2603.03443v2). Equations (2) to (5) for the acoustic integral. See also the discussion of physical and observed acoustic scales.
5. C.-P. Ma and E. Bertschinger. Cosmological perturbation theory in the synchronous and conformal Newtonian gauges. [arXiv astro-ph/9506072](https://arxiv.org/pdf/astro-ph/9506072). Equations (21), (22), (39), (40), (42), (43), (52) to (56), (59), (60), (63) and (66) for the metric, species and collision terms.
6. A. A. Starobinsky. How to determine an effective potential for a variable cosmological term. [arXiv astro-ph/9810431](https://arxiv.org/pdf/astro-ph/9810431). Equations (13) to (16) for the earlier growth-inversion argument.
7. F. Schmidt. The effect of relative velocity and density perturbations between baryons and dark matter on the clustering of galaxies. [arXiv 1602.09059](https://arxiv.org/pdf/1602.09059). Equations (2) to (5) for the relative motion of pressureless components.
8. A. Eftekhari, J. Tanner, A. Thompson, B. Toader and H. Tyagi. Sparse non-negative super-resolution, simplified and stabilised. [arXiv 1804.01490](https://arxiv.org/pdf/1804.01490). Positive sparse recovery and the role of ordered determinants.
9. National Institute of Standards and Technology. *Digital Library of Mathematical Functions*. Spherical Bessel functions, [10.53.1](https://dlmf.nist.gov/10.53) and [10.54.1](https://dlmf.nist.gov/10.54). Equations 10.53.1 and 10.54.1 for the power series and angular projection.
10. B. L’Huillier, A. Shafieloo, D. Polarski and A. A. Starobinsky. Defying the laws of Gravity I. Model-independent reconstruction of the Universe expansion from growth data. [arXiv 1906.05991](https://arxiv.org/pdf/1906.05991). Growth-based reconstruction of the expansion history.
11. A. Cuoco, J. Lesgourgues, G. Mangano and S. Pastor. Do observations prove that cosmological neutrinos are thermally distributed? [arXiv astro-ph/0502465](https://arxiv.org/pdf/astro-ph/0502465). Precedent for limited information on particle momentum distributions.
12. J. Alvey, M. Escudero and N. Sabti. What can CMB observations tell us about the neutrino distribution function? [arXiv 2111.12726](https://arxiv.org/pdf/2111.12726). Distribution sensitivity in cosmological data.
13. A. Bera, A.-S. Bonnet-Ben Dhia and L. Chesnel. A continuation method for building invisible obstacles in waveguides. [arXiv 2005.06939](https://arxiv.org/pdf/2005.06939). Theorem 2.2 for comparison with a finite-data continuation argument in scattering.
14. S. Dodelson and M. Vesterinen. Cosmic neutrino last scattering surface. [arXiv 0907.2887](https://arxiv.org/pdf/0907.2887). Equation (3) for the momentum-dependent free-streaming distance.
15. C. G. Tully and G. Zhang. Multi-messenger astrophysics with the cosmic neutrino background. [arXiv 2103.01274](https://arxiv.org/pdf/2103.01274). Equations (2.15) and (2.16) for line-of-sight propagation.
16. J. H. Schwarz. The generalized Stieltjes transform and its inverse. [arXiv math-ph/0405050](https://arxiv.org/pdf/math-ph/0405050). Equation (8) for the generalised Stieltjes transform.

## Numerical provenance

* The high-precision Maxwell fractions in [ruler.py](ruler.py) are the printed values in [maxwell_pair.txt](https://github.com/Albertito-AI/atlas-open-mathematics/blob/8f13238bb396d708774670605c4800aff3561431/research/null_cross/v6/maxwell_pair.txt). The letters P and Q are reversed in this paper so that P has the higher vacuum. Section 27 treats the exact construction. The printed decimals are used only for numerical comparison.
* The proper electron density is prescribed through the opacity model of section 3. Both depth roots are solved and both sound integrals evaluated. There is no imported recombination history, galaxy survey or fitted likelihood in this calculation.
* The two-bin shell populations in [paired.py](paired.py), the marker and projection checks in [clocks.py](clocks.py) and the illustrations in [figures.py](figures.py) are synthetic. [certificate.py](certificate.py) checks the indicated algebra and rational bounds with assertions enabled.
* All text, code and graphics in this edition are supplied with the licensing information in the [README](README.md). External publications keep their own licences.

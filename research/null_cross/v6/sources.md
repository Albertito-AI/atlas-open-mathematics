# Sources, inputs and attribution

Numbers refer to the bibliography on page 30. All mathematical arguments in the text should be assessed on their own hypotheses. The following comparisons identify prior ingredients and the limits of transfer.

| Source | What it supports |
| --- | --- |
| [1 · Tan, 5.1](https://doi.org/10.5281/zenodo.25700755) | Previous finite distance construction. Version 6 uses the opposite sign convention for the auxiliary argument of F. |
| [2 · Astorga, Sarbach and Zannias](https://arxiv.org/abs/1405.2173) and [3 · Hogg](https://arxiv.org/abs/astro-ph/9905116) | Collisionless integral, equations 39 to 43, and line-of-sight distance, equations 15 and 16. |
| [4 · Armendariz-Picon and Neelakanta](https://arxiv.org/abs/1309.6971) and [5 · Boyanovsky](https://arxiv.org/abs/0711.0470) | Frozen momentum law, equations 6 to 8, conditional temperature bound, equation 64, and mixed relics. No universal limit on every component follows. |
| [6 · Eftekhari and others](https://arxiv.org/abs/1804.01490) | Positive sparse uniqueness, in particular Proposition 8. Here the functions also depend on the competing histories. |
| [7 · DESI Collaboration](https://arxiv.org/html/2503.14738v3) and [8 · CobayaSampler](https://github.com/CobayaSampler/bao_data/tree/bb0c1c9009dc76d1391300e169e8df38fd1096db/desi_bao_dr2) | Table 4, section X and Appendix B. Numerical inputs from the linked Gaussian products as detailed below. |
| [9 · Guntuboyina and Sen](https://arxiv.org/abs/1709.05707) | Order-restricted regression. The prefix certificate is derived in section 20. |
| [10 · Linder and Scherrer](https://arxiv.org/abs/0811.2797) and [11 · Ma and Bertschinger](https://arxiv.org/abs/astro-ph/9506072) | Restrictions on barotropic fluids and the missing perturbation hierarchy in section 5.4, equations 52 to 57, of the latter. |
| [12 · Kunz](https://arxiv.org/abs/astro-ph/0702615) and [13 · Wu and Yang](https://arxiv.org/abs/1504.01227) | Dark degeneracy and polynomial moment matching, especially equations 13 and 14 of the latter. |
| [14 · Sahni and others](https://arxiv.org/abs/0807.3548), [15 · Seikel and Schwarz](https://arxiv.org/abs/0810.4484), [16 · Sutherland](https://arxiv.org/abs/1105.3838) | Earlier diagnostics and acceleration tests, respectively equations 2.9, 5 and 15. |
| [17 · Lu and others](https://arxiv.org/abs/2409.13399v3), [18 · Sapone and Nesseris](https://arxiv.org/abs/2603.18986), [19 · Herold and others](https://arxiv.org/abs/2610.40785) | Overlapping acoustic tests. The last comparison uses the [abstract only](https://papers.cool/arxiv/2610.40785). No claim to first use of these data or first evidence of acceleration. |

## Numerical provenance

The inputs are the transverse DM_over_rs entries in numeric rows 2, 4, 6, 8, 10 and 13, counting from one and omitting comments. Both files use revision `bb0c1c9009dc76d1391300e169e8df38fd1096db`.

* [Means](https://raw.githubusercontent.com/CobayaSampler/bao_data/bb0c1c9009dc76d1391300e169e8df38fd1096db/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_mean.txt) · Git object `8aff444fdb42c0946342aa0011ab287eda097c4c`.
* [Covariance](https://raw.githubusercontent.com/CobayaSampler/bao_data/bb0c1c9009dc76d1391300e169e8df38fd1096db/desi_bao_dr2/desi_gaussian_bao_ALL_GCcomb_cov.txt) · Git object `fd8e5697ab61379b07b52efb781ea6713417a4d9`.

The 30 off-diagonal marginal entries are zero. The sixth tracer reverses the order of transverse and radial entries. Table 4 is useful for identifying the tracers. The file decimals, including their different uncertainty at redshift 0.934, govern this experiment. The Gaussian sampling law, common multiplier and propagation to trial cosmologies are assumptions. No endorsement or determination of cosmological parameters by the survey team is implied here.

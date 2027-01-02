# Research record · ATLAS-NULL-CROSS-01-A3

[Problem](problem.json) · [Earlier attempt](../v2/record.md) · [Issue 40](https://github.com/Albertito-AI/atlas-open-mathematics/issues/40) · [Public review branch](https://github.com/Albertito-AI/atlas-open-mathematics/pull/41)

The baseline was 868f341907a692188865f1f87bd8fe9a4c69467a. The requested question is whether the local examples in version 2.0 can be realised with a regular centre, physically realistic matter and asymptotic flatness. This work keeps the measured affine intervals and separates the two-stream model from an uncharged massless scalar. The problem card records this interpretation and the extension to general R. The earlier versions are unchanged. Albert Tan Sin Hon directed the investigation. OpenAI Codex assisted with research, derivations, adversarial checks, writing, graphics, implementation and testing.

## Verification

The paper presents analytic arguments. No formal proof or independent human endorsement is claimed. The checks on 27 December 2026 used Python 3.12.16, SymPy 1.14.0, SciPy 1.17.0 and NumPy 2.3.5. In this folder run

```sh
python -B check_identities.py
python -B test_global.py -v
python -B experiment.py
```

The symbolic script verified eleven algebraic residuals, including the constraint transport, mixed mass derivative and both spacelike constraints. It returned 6.71961165828859 for the reversal estimate at R = 10. Four numerical tests passed. They cover two-way integration, the axis slope and final radius, interchange of the mixed axes and sign controls. The full [table](results.txt) was reproduced in a second run. The paper was compiled twice with pdfLaTeX and all 20 pages were rendered for inspection. The GitHub and Zenodo PDF has SHA-256 `711a343f24e31ab9ad99e74675797d98196fb44208236ad69d07cb540b9eb565`.

The numerical runs concern only a mixed rectangle with R = 10. In particular the two scalar examples at log(1/ε) = 8 fail the mass test. Grid refinement cannot supply the analytic sign proof. At the largest concentration, coordinate cancellation and quadrature errors warrant particular care. There is no numerical claim of a complete spacetime.

## Objections that changed the argument

* Merely appending a centre to local null dust fails at the outer corner. The old extreme trapped pair fails even with dominant-energy matter of a different kind.
* Convergence to flat data does not establish the sign of the remaining mass. The leading coefficient keeps the factor 1/R from the scalar normalisation. Reversing one field sign spoils extendibility while preserving the measured radii.
* An initial constraint solution alone does not contain the entire experiment. Section 13 constructs a common slab in the completed development and verifies the Cauchy property before invoking maximality.
* The fixed exterior is a statement about sufficiently distant initial data. No claim is made that the inner geometry can be observed from infinity.
* The common-record construction excludes the exact zero-mass corner. The energy difference has a supremum of two in compactness units. It is not attained.

## Novelty and publication

Priority is unconfirmed. The [source assessment](sources.md) identifies the established methods and the proposed new results. Version 3.0 is a public [Zenodo working paper](https://zenodo.org/records/25685599), DOI 10.5281/zenodo.25685599. It has not been accepted by a journal or independently peer reviewed. The review branch remains open. No new paid service was used.

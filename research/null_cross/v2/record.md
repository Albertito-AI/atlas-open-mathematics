# Research record · ATLAS-NULL-CROSS-01-A2

This extension of [the first record](../record.md) addresses [issue 40](https://github.com/Albertito-AI/atlas-open-mathematics/issues/40). The prior state is 64259547680028bc8b3527703bfd093e59367b59. The [extended question](problem.json) is recorded in ce3edabc90a3a55981dfa248a70eb2a98dc50899. It preserves the exact five-cut problem. Version 1.0 remains separately accessible. The author directed this investigation. OpenAI Codex (GPT-6) with three parallel model-assisted checks contributed to the arguments, writing, code, graphics and verification.

## What changed and why

The first symmetric experiment with four additional readings was valid but left minimality unsettled. A one-sided chord has a known sign of bias. Using half its upper loss and the exact centre yields the same error with one reading per axis. The new lower construction treats a bound on the full-axis Lᵖ norm of focusing for 1 ≤ p ≤ ∞. At p = 1 and zero noise a fixed finite budget can leave a nonzero error even when repeated observations with no common bound on stopping would be sufficient.

Other changes include endpoint classification for repeated chords, uncertainty in all nine inputs under independence, a smaller concentration estimate on a common domain, a counterexample when the exact centre is lost, a correction to the schematic join in the first paper's Figure 5 and a closure label for its Figure 7. The new Figure 5 illustrates the interior minimum of the cubic. Figure 8 shows the finite-query gap. The [prior-work comparison](sources.md) includes the classical differentiation estimates and earlier bilinear recovery results.

## Evidence

The local reproduction tree used the prior research and test files plus this revision, Python 3.12.16 and SymPy 1.14.0. On 27 December 2026 the following commands succeeded.

```text
python -B -m unittest discover -s tests -p 'test_null_cross*.py' -v
Ran 27 tests in 0.783s
OK
python -B -m unittest discover -s tests -v
Ran 163 tests in 17.285s
OK
python -B research/null_cross/check_tensor.py
Double-null metric: 16 Einstein components, both flux laws, both affine axes and radial norm verified.
Radiation FLRW: 16 Einstein components, both affine null geodesics, focusing and crossing mass 1/16 verified.
```

The 13 added tests cover 20,736 combinations of signed estimates and error bounds, a second construction of the integrated-budget adversary for 24 deterministic transcripts (126 replies), six conjugate exponents, mixed observations, a tangent envelope, 2,304 ordered signed-location pairs, and finite independent boxes. Some algebraic test inputs are outer bounds that need not correspond to positive profiles. The original integer grid and symbolic scripts were retained. The evidence does not prove existence or historical priority.

PDF SHA-256 `56f0abb925ca33bf429647e3170b31c595593d027cc316e3cd01c93db277336a`. The scoped attempt used three assistants, no new paid service and a 50-minute allowance. The numerical scripts ran within the recorded limit. Aggregate tool and inference resource measurements are unavailable.

## Status

Verification consists of written arguments, symbolic identities and finite checks. No formal verification or independent human endorsement is claimed. The physical statement is conditional on calibrated light rays and local spherical geometry. The proposed originality concerns the recoverable set of slopes, the resulting product risk and the minimum sample counts, including the integrated endpoint. Priority is unestablished. This is a public working paper, with no journal submission or acceptance asserted.

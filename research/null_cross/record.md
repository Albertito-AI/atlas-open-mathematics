# Research record · ATLAS-NULL-CROSS-01-A1

[Issue 40](https://github.com/Albertito-AI/atlas-open-mathematics/issues/40) · [Revision 1 of the target](https://github.com/Albertito-AI/atlas-open-mathematics/blob/34ade83c436f41d699dba7f253a653a419626353/research/null_cross/problem.json) · [Source review](sources.md)

## Assignment

Project direction by Albert Tan Sin Hon. OpenAI Codex (GPT-6) and three parallel research assistants from the same model family prepared and checked the calculations and text. No independent human assessment is represented. Source state `303974b3f2532178cfe5adac5d8e45e199a29104`. The initiating question concerned the relation between space, time and energy. The recorded interpretation fixes spherical symmetry and asks an inverse question about finite areas and affine intervals.

The primary target remained unchanged. The concentration, stability and noisy optimal-design results were developed as extensions. The universal arguments are in the paper. The computational work tests selected consequences and tensor identities. No previous record is superseded.

## Checks performed

Local environment on 27 December 2026 used Python 3.12.16, SymPy 1.14.0 and Node.js 24.24.0. The baseline was assembled from exact revision files needed by the test suite through the GitHub connector, including the original Olympiad archive. There were 136 tests before this addition.

```text
python3 -B -m unittest discover -s tests -p 'test_null_cross.py' -v
Ran 14 tests
OK

python -m unittest discover -s tests -v
Ran 150 tests in 19.709s
OK

python3 -B scripts/replay_research.py
Q0001: replay exactly matches research/agent-attempts/0002/finite-evidence.json
Q0004: replay exactly matches research/agent-attempts/0003/evidence.json
Q0002-calibration: replay exactly matches research/agent-attempts/0004/calibration.json
Finite evidence and calibration only; no new theorem or learner outcome.

python3 -B research/null_cross/check_tensor.py
Double-null metric: 16 Einstein components, both flux laws, both affine axes and radial norm verified.
Radiation FLRW: 16 Einstein components, both affine null geodesics, focusing and crossing mass 1/16 verified.
```

The product check enumerates 576 ordered grid pairs, 678,976 integer slope quadruples counting multiplicity across grids. It compares the maximum over every permitted integer pair with the formula for both experiments. This verifies those finite cases only. The symbolic script works before imposing the differential equations. Neither test proves smooth existence or priority.

The illustrated PDF has seven figures. SHA-256 of the distributed PDF is `5a59b08cbfa9c8edcccdfb9c3f0bd0b471f71e0d69bc1f03d9b1ab17466f756f`. The browser edition was tested independently at seven viewport widths between 320 and 1440 pixels with Playwright 1.62.0 and Chromium 158.0.8127.0. The 201 slider settings per axis give 40,401 pairs. Finite visual checks are separate from physical observations.

## Objections and scope

* Linear interpolation creates corners. The smooth construction uses a prescribed curvature moment and leaves linear neighbourhoods at the nodes. Consecutive secants 2, 2, 1, 1 disprove the broader sufficiency of weakly decreasing slopes.
* Checking radial concavity alone would leave an unproved converse. A direct extension with nonzero mixed stress was set aside in favour of the two-stream construction, which is vacuum near the central sphere in the exact-data examples.
* Positivity at the five cuts alone cannot exclude passage through a centre. The entire segments must avoid one. A faulty substitution of conformal time for affine length also fails on a valid radiation cosmology.
* Worst-case equality of designs does not imply equal information for every report. With zero noise and positive focusing bound, an optimal finite spacing may exist only as a limit. The full-profile and endpoint proofs use different constructions.
* The claim is local. An event horizon, a regular global centre, a global collapse solution or an astronomical observing protocol would require extra arguments. Historical priority and independent mathematical review remain open.

The target allowed at most 55 minutes, three parallel assistants, 180 local numerical CPU seconds and zero external spend. The initial research and local checks occupied about 20 minutes of elapsed session time. Exact aggregate CPU, inference and tool usage across workers are unavailable. No paid service was commissioned. No formal proof assistant or observational dataset was used.

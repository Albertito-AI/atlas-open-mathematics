# Seventeen terms for 242 directions

**Tan Rank Lab · 15 December 2026 · Public review edition 01**

Albert Tan Sin Hon, project director and publisher · [ORCID](https://orcid.org/0009-0001-8996-7933) · [Credit and rights](RIGHTS.md)

[Read the paper](Paper.md) · [Typeset paper](Seventeen_terms.pdf) · [Five-dimensional map](https://alberttansinhon.com/tan-rank-lab/results/#map) · [Motion and applications](https://alberttansinhon.com/tan-rank-lab/physics/) · [English, Русский, 简体中文, हिन्दी](https://alberttansinhon.com/tan-rank-lab/results/#discussion)

## Target and claim status

The [original puzzle](https://github.com/Albertito-AI/atlas-open-mathematics/issues/31) asked for a shorter construction after 21 signed elementary terms. The sharper target here is the minimum number of distinct elementary products needed for ordinary rank 242 with five factors of order three, in the specified basis. Combine repetitions and ignore zero coefficients. The proposed minimum is 17 over every field.

* **Exact upper bound.** Three explicit supports of size 17 have determinant 1 on deleting row and column 242, with all coefficients +1. For each support the minor is a monomial in its weights. The certificate tolerates arbitrary nonzero coefficients.
* **Proposed lower bound.** The argument excludes at most 16 terms using a slice lemma, a null-vector identity and finite enumeration. External scrutiny of exhaustiveness is needed. The 10,373 last records alone cannot establish the minimum.
* **Status.** OpenAI Codex assisted with mathematical development, software, checks, figures and exposition. These are internal computational checks. No independent peer review, priority, general rank theorem or physical experiment is claimed. The name identifies the project. See the paper for prior work and limits. The 15-to-21 interval in the first stage below records an earlier stage of this investigation.

## Evidence in order

1. [Eight determinant tests](examples.json) and [121-step certificates](seventeen.txt) use pair ordinals. [Exploratory searches](search/seventeen.md) concern examples B and C. Their failures with 16 terms have no role in the proof.
2. [At most 14](rank15/Tan_Rank_15_Review.md) uses omission words. Convert tile labels by subtracting from 242. Row and column numbers stay fixed.
3. At 15, the [unbalanced](sixsplit/SIX.md) and [balanced](balanced/balanced.md) searches give 12 and 11 final certificates.
4. At 16, the slice lemma rules out counts above seven. A coordinate with [seven occurrences](sixteen7/SEVEN.md) or [6,6,4](sixteen664/split664.md) can be placed first. The [all 6,5,5 case](sixteen655/sixteen655.md) completes the split. [Additional checks](audit655/audit.md) and [how to regenerate the browser data](last16/README.md) are separate.
5. The [model](physics/coupling.md), [rational check](physics/recheck.md) and [quantum entropy calculation](physics/entropy.py) ask distinct questions. The frequencies depend on normalisation. No conversion to physical time was fitted.

## Running the checks

Use Python 3.10 or newer, GNU C++17 with unsigned 128-bit support and OpenMP, a POSIX shell and diff. Reference environment Linux x86-64, Python 3.12.16, GCC 14.2, Node 24.24.0 and NumPy 2.3.5. No network, service credentials or paid compute are required. Run from the extracted folder. Keep assertions enabled.

~~~sh
sha256sum -c SHA256SUMS
sh verify.sh
python3 physics/recheck.py
node replay.js
node web/results/last16.js
OPENBLAS_NUM_THREADS=1 python3 physics/coupling.py
OPENBLAS_NUM_THREADS=1 python3 physics/entropy.py
~~~

The first two commands check file integrity and compare rebuilt enumeration transcripts. See [replay.txt](replay.txt) for the combined log. The rational test in [recheck.txt](physics/recheck.txt) also delimits the nominal frequencies. Compare floating-point results to [coupling.json](physics/coupling.json) and [entropy.txt](physics/entropy.txt) allowing rounding variation. The other two Node commands reproduce the small enumeration and check all 10,373 final records respectively. Open web/results/index.html in a browser to use the local diagrams. If a browser blocks workers on local files, use the Node commands or the public website. The site links require internet access.

## A lesson and a transfer exercise

Rank gives the number of independent outputs. Whether an erased coordinate can be recovered depends on the position of the dependence. For this particular encoding, erase output 242 and then 36. Explain the difference. Transfer the argument to any real matrix with one left null direction. Where would the reasoning change if the inputs obeyed additional constraints, or if the left null space had dimension two?

Please give the record date, the exact step in dispute and your field or computing environment when reporting an objection. A theorem with matching hypotheses or a reproducible failed check is as welcome as a replication.

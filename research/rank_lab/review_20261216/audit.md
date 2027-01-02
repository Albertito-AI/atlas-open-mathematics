# Evidence trail | 16 December 2026

[Research note](README.md) · [Lesson](lesson.md) · [Scope recorded before lead tests](plan.txt)

## Checkpoint

Read the [manual at intake](https://github.com/Albertito-AI/atlas-open-mathematics/blob/3766f3c213646262b29e94c33627f5fa6f71e8df/research/rank_lab/manual.md), chapters 2–6, [internal reports](../REVIEW.md), [receipts](../../receipts/README.md), [issue 31](https://github.com/Albertito-AI/atlas-open-mathematics/issues/31), [PR 34](https://github.com/Albertito-AI/atlas-open-mathematics/pull/34#issuecomment-7710901689) and [PR 35](https://github.com/Albertito-AI/atlas-open-mathematics/pull/35). The manual's signed 21-term puzzle is historical. The [archived 17-term working note](https://doi.org/10.5281/zenodo.25220541) and the later seven-factor material are different records. The [review revision](https://github.com/Albertito-AI/atlas-open-mathematics/tree/6ab6fe8dbfa7b779104186d74a89e3f6f49949b9/research/rank_lab) includes the ordered reconstruction, 49-term examples and a proposed lower bound. No new inline or formal review appeared on PR 35 at intake. The requested objections concern projections, symmetry and possible lost completions. [PR 26](https://github.com/Albertito-AI/atlas-open-mathematics/pull/26) on induction remains separate.

[Rank discovery run 49575644367](https://github.com/Albertito-AI/atlas-open-mathematics/actions/runs/49575644367), 15 December, attempt 1, job 152652790893, succeeded at [66bb9267](https://github.com/Albertito-AI/atlas-open-mathematics/commit/66bb92673c197de73d69a61af1a672afd29b4fb5). Seed 49575644367. Verified ZIP 16898021203 against upload SHA-256 `73d5b40d2c5bc53e43dfe322df1d3fc760d1d867c0fd4669241b4f9b30c2ca15`, then verified internal checksums and the Node receipt. Root `754b4b08001bb8a2fa5a6c4528e35469096efa8ccfd4505fdc702874bdda8e5f` is retained for comparison. The 20-term search tested 3,502 distinct supports in 12,288 proposals, best binary rank 240, no exact trials. Its separate three-term extrapolation failed 92 times and its four-term check gave ranks 4 and 6 at the same support. No implication for the minimum at sixteen. This review adds no scheduled discovery job.

## Literature and criticism

Checked 16 December 2026, including skirting, total domination of products of triangles, ternary boxes, covering tori, inverse football pools, skew matrix spaces and weighted support. A search on the small covering numbers led via [OEIS A086676](https://oeis.org/A086676) to the earlier literature. The indexed sequence served as a lead. Primary passages control the comparisons below.

* David Brink, [The Inverse Football Pool Problem](https://cs.uwaterloo.ca/journals/JIS/VOL14/Brink/brink3.pdf), Journal of Integer Sequences 14 (2011), 11.8.8. Definition on p. 1 and Lemma 3 on p. 3 use distance exactly n. Theorem 4, pp. 3–6, gives 29 at seven and 44 at eight. Table 1 and Theorem 5 on p. 6 give the earlier values and classification up to equivalence through seven. Brink credits earlier upper bounds to Veikkaaja. We transcribed the p. 8 seven-row array into omission labels and checked coverage independently. A sphere here consists of words differing at every coordinate, exactly the active rows. The contribution under review is a rank calculation on that published support.
* Sam Adriaensen, Ferdinand Ihringer, William J. Martin and Ralihe R. Villagrán, [Skirting the n-tuples](https://arxiv.org/pdf/2602.01080#page=4), 1 February 2026, §3, p. 4, table and first four-by-eight array. Their interval 28–30 contains the earlier exact value. Do not use that interval as evidence that the seven-digit covering number is unsettled.
* Emil Kolev and T. Baicheva, [About the inverse football pool problem for 9 games](https://www.moi.math.bas.bg/oc2013/a21.pdf#page=2), September 2013, Definition 1, PDF p. 2. Their equivalence action uses coordinate permutations and independent symbol permutations. Colin Defant and Sumun Iyer, [Domination and Upper Domination of Direct Product Graphs](https://arxiv.org/pdf/1708.01305#page=2), version 2, 28 June 2018, pp. 1–2, distinguish total domination, which requires a neighbour even for a selected vertex.
* Peiru Kuang and Yan Wang, [Covering the ternary cube by binary subcubes](https://arxiv.org/abs/2608.13252), 13 August 2026. The indexed abstract defines the same cover and gives an asymptotic bound. Direct full-text access failed here. No further claim rests on the abstract.
* Yinan Li, Youming Qiao, Xin Wang and Runyao Duan, [Tripartite-to-bipartite Entanglement Transformation](https://arxiv.org/pdf/1612.06491#page=9), revision 13 November 2017, Theorem 12 and equation (7), pp. 9–10. The one- and two-copy skew-space results do not evaluate this particular weighted seven-copy support.

Searched the lab name, working title, DOI and review terms in English with additional Chinese, Russian and Hindi searches. No substantive independent account or criticism was verified. No qualifying author, outlet or report to list. Self-publication, the repository, prior mathematical papers and catalogue records are not independent reporting on this lab. Indexing delay, unindexed material and inaccessible full texts limit the screen. No claim of novelty or external endorsement follows.

## Reproduction

The scripts use CPython 3.12.16 on Linux, standard library only. Run without optimisation in this directory, one command at a time, with a two-minute limit per process and no external services. For the archived comparison supply a local copy of the exact PR 35 revision. From a repository containing that Git object, set REPO to its absolute path. Use a fresh temporary directory. No JavaScript in last16.js is executed.

~~~sh
set -eu
scratch=$(mktemp -d)
rev=6ab6fe8dbfa7b779104186d74a89e3f6f49949b9
for name in moments control checkbr direct walk exchange
do
    timeout 120 python3 -I "$name.py" > "$scratch/$name.txt"
    diff -u "$name.txt" "$scratch/$name.txt"
done
git -C "$REPO" show "$rev:research/rank_lab/dec15/web/results/last16.js" > "$scratch/last16.js"
timeout 120 python3 -I orbit.py "$scratch/last16.js" > "$scratch/orbit.txt"
diff -u orbit.txt "$scratch/orbit.txt"
git -C "$REPO" show "$rev:research/rank_lab/dec15/seventeen.py" > "$scratch/seventeen.py"
echo "44b2f824ad98e62f076dc1e2fa3f29b980b1fa6b01b46c291693d33d8b10a5a6  $scratch/seventeen.py" | sha256sum -c -
timeout 120 python3 -I "$scratch/seventeen.py" > "$scratch/seventeen.txt"
grep 'give determinant 1' "$scratch/seventeen.txt"
git -C "$REPO" show "$rev:research/rank_lab/fortynine/determinant.py" > "$scratch/determinant.py"
echo "e9a316c1dc6a01cd659ce874253dfba95db1daf8236eb7ee5b401ccfc87d0bbe  $scratch/determinant.py" | sha256sum -c -
timeout 120 python3 -I "$scratch/determinant.py" > "$scratch/upper.txt"
diff -u upper.txt "$scratch/upper.txt"
sha256sum -c SHA256SUMS
~~~

The original [check_thirty.py](https://github.com/Albertito-AI/atlas-open-mathematics/blob/6ab6fe8dbfa7b779104186d74a89e3f6f49949b9/research/rank_lab/seven_factors/check_thirty.py) also reproduced the recorded 615,472 joins and 1,322 frequency-and-coverage candidates. Its output is in the closing section of [the previous report](https://github.com/Albertito-AI/atlas-open-mathematics/blob/6ab6fe8dbfa7b779104186d74a89e3f6f49949b9/research/rank_lab/seven_factors/report.txt). The stronger frequency test for 32 was read but not independently repeated. This review does not certify the full earlier computations.

The [receipt](receipt.json) commits to the labelled SHA256SUMS file with the discovery root as previous. Compare its root to the separately recorded pull request value. From here set EXPECTED to that value and run

~~~sh
prior=754b4b08001bb8a2fa5a6c4528e35469096efa8ccfd4505fdc702874bdda8e5f
python3 -I ../../receipts/receipt.py verify receipt.json --previous "$prior" --root "$EXPECTED" checksums=SHA256SUMS
node ../../receipts/verify.mjs receipt.json --previous "$prior" --root "$EXPECTED" checksums=SHA256SUMS
~~~

A checksum can expose changed bytes. It cannot establish priority, authorship, scientific acceptance or an independent timestamp.

## Separation and disagreements

The first internal verifier received the basis and rank targets without the proposed proof. Its deterministic seeded walk uses at most 100 × 12,000 proposals and evaluates modular rank only at a small row defect. Its independent lower-bound argument on coverage motivated the moment check. A separate critic read the proofs, tested gaps in the covering reductions and coded the bipartite alignment search. The lead checked their outputs and wrote the orbit, exchange, moment and direct Brink tests. Reviewer scripts were reformatted and replayed. The first verifier's 29 concerns coverage and the critic's 32 concerns rank. They are compatible.

After locating Brink we added a clearly exploratory test of his table. The lead found binary rank 1,714 and a structural ceiling of 1,780 by singleton propagation, then refined that ceiling by matching. Coefficients one gave 1,746 modulo 65,521. Coefficients t+1 reached 1,758. A separate arithmetic verifier received the labels, coefficient rule and prime without the proof or lead code. The review task identifier contained the target number, so this final comparison should be treated as a reconstruction with a potentially visible target. Both paths agreed. They share the transcribed data, sign conventions and Python runtime. All reviewers were internal AI agents. No external peer review is represented.

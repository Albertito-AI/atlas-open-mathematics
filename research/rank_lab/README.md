# Tan Rank Lab

[**Seventeen terms for 242 directions**](dec15/) · [Working paper](dec15/Paper.md) · [Five-dimensional explorer](https://alberttansinhon.com/tan-rank-lab/results/) · [Applications](https://alberttansinhon.com/tan-rank-lab/physics/)

Three 17-term supports reach rank 242. The proposed lower bound is open for external review. General formula and priority unresolved.

**Albert Tan Sin Hon · Project director and publisher** · [ORCID](https://orcid.org/0009-0001-8996-7933) · [Cite](CITATION.cff) · [Rights](RIGHTS.md)

[Interactive lab](https://alberttansinhon.com/tan-rank-lab/) · [Field manual](manual.md) · [21-term certificate](signed.md) · [Five-tile proof](five.md) · [Prior work](PRIOR_WORK.md) · [Agent instructions](start.json) · [Submit a review](REVIEW.md)

The central conjecture concerns the maximum ordinary rank of a linear combination of tensor products of alternating matrices. See the [research note](Atlas_Rank_Formula.pdf). This software release opens the argument to testing. The version records what this project published. It leaves priority and expert assessment open. The [reference run](reference.json) addresses a separate sparse subproblem.

An offline experiment for [Atlas problem R06](https://github.com/Albertito-AI/atlas-open-mathematics/blob/d5a3748b2b15fde61dc2f9c176f96b155393ff63/research/holography/06-skew-tensors.md#r06). Albert Tan Sin Hon directs the programme. OpenAI Codex assisted with the software, study design and finite examples. The working name identifies this software.

R06 asks about the maximum rank available across a whole matrix space. This experiment studies a narrower question. Given **two distinct elementary products**, can the overlap of their nonzero rows predict the rank of their weighted sum? Separate challenges try to break that rule when there are three or four terms. Rank means the ordinary matrix rank over the rationals.

## Reproduce a run

Run from the repository root with Python 3.10 or later. No downloads, API keys or external expenditure are needed. A run prints a single JSON record. Keep its exact bytes with the Git revision, without overwriting previous runs.

~~~sh
python research/rank_lab/discover.py --seed 20261214
python -m unittest discover -s research/rank_lab -v
python -B research/rank_lab/rank_cert.py
~~~

The last command replays only the finite identities. It replaces the original pilot's standalone certify.py command. The five fixed examples never enter the formula fit. The largest fixed example uses 27 terms. Its leading minor of order 242 has determinant one. The [earlier induction under review](https://github.com/Albertito-AI/atlas-open-mathematics/pull/26) is separate from these checks. No claim about arbitrary depths or numerical conditioning follows from the replay.

## Assignment and search limits

Revision 1 of R06-sparse-sums uses the target and operand ranges in discover.py. Allocate one process, no network and at most two minutes per command in a scheduled runner. If interrupted, record an incomplete attempt. The code limits case counts and matrix orders. It does not impose a wall-clock limit itself. The seed is an integer from zero through 2^63 − 1. The sampling streams for fitting and challenges use distinct labels. Each run keeps the target digest, code hashes, Python version, seed and digest of the record before the digest field is added. These are reproducibility checks. They do not authenticate the operator.

1. For size d list the elementary alternating matrices Eij − Eji in lexicographic order over i < j. A word is a Kronecker product of m such matrices. Number words from zero with the last factor varying fastest. Each word has 2^m active rows. Its row support is the Cartesian product of its index pairs.
2. Training uses all 36 pairs of distinct words on (3,3) at unit weights and 15 seeded pairs on (4), (3,4) and (3,3,3). Draw nonzero weights from {−3, −1, 1, 2, 3}. Draws across cases can repeat. There is no claim of statistical independence.
3. Enumerate 243 coefficient triples for **a k 2^m + b P + c H**, where k counts words, P sums pairwise intersection sizes and H counts intersecting pairs. The ranges are 0 to 2 for a and −4 to 4 for b and c. Record each rejection as [triple, first failing training row, predicted value]. Select only a unique exact fit. The grammar reflects a prior hypothesis about overlap, so rediscovery within it is not evidence of priority.
4. Freeze the fit before generating 16 holdout cases on (5), (4,4), (3,4,5) and (3,3,3,3). No holdout dimension list appears in training. All fixtures and seeds are public. They cannot serve as hidden benchmarks. Record every discrepancy without adjusting any coefficient.
5. Separately test the extrapolation on all 84 triples of unit-weight words on (3,3) and eight seeded triples on (3,3,4). Challenge the whole class of support-only rules on (3,3) by changing one coefficient from one to two. Search up to 126 supports in shuffled order, stopping on the first rank difference. The search records both witnesses and all previously tested supports and ranks.

For each generated case a product expansion and a separate entry-based reconstruction must agree. Exact rational column elimination gives the response. Row elimination modulo 101 gives a lower bound. Reducing modulo a prime can lose rank. A modular rank above the rational result is an implementation disagreement. The fixed minor tests additionally use integer Bareiss elimination and checks modulo 3 and 101. These are separate algorithms within one implementation, not independent peer review.

## Reading the evidence

At seed 20261214 the only surviving triple was (1, −2, 0). It agreed with all 16 holdouts. The three-term extension failed 91 of 92 cases. A simple failure uses words 0, 1 and 2 in (3,3), each with weight one. The extrapolation predicts zero. Factoring out the common first matrix leaves two rank-two matrices in a single Kronecker product, so the actual rank is four. The four-term challenge found ranks four and six on the same support 3, 4, 6, 7. These examples show why a change in the number of terms requires its own argument.

**Possible explanation for review.** Each elementary word pairs its active vertices in a matching. For two distinct words a shared vertex has two distinct neighbours. At a coordinate where the two pairs differ but meet, each neighbour leaves the intersection. This suggests counting isolated edges and paths of length two. A useful transfer exercise is to determine which larger support families still have only these two types of connected component.

The top-level status refers to the two-term target. A counterexample to a deliberate extrapolation is a research outcome. An implementation disagreement instead returns a nonzero exit code. No unique fit means inconclusive. The complete list of holdout failures is in search.two_term_test.counterexamples. An empty list records finite agreement only when a rule was selected. No trial determines originality, publication readiness or a universal theorem. The novelty field stays unassessed pending a distinct literature review, including work on ranks of weighted adjacency matrices of forests.

## Prior work to test first

A targeted search on 14 December 2026 for rank, term rank and acyclic matrices found M. Catral, D. D. Olesky and P. van den Driessche, [‘Group Inverses of Matrices with Path Graphs’](https://ftp.gwdg.de/pub/EMIS/journals/ELA/ela-articles/articles/vol17_pp219-233.pdf#page=2), *Electronic Journal of Linear Algebra* 17 (2008), 219–233. Page 220, immediately before Proposition 1.1, reports that ordinary rank equals term rank for the tree graphs considered there. It credits Britz, Olesky and van den Driessche (2004), Theorem 4.5. This review checked the 2008 discussion and its bibliography. Since the two-word supports decompose into very short paths, the observed rule may be a direct corollary of existing theory. Check this reduction before considering any priority claim.

## Continuing the search

Run `python3 -B research/rank_lab/frontier.py --seed 20261214` to replay the [first 20-term search](frontier.json). Each daily run changes the seed, freezes 12,288 proposals and reduces the feasible supports modulo two. It tries a bounded sign search on at most three surviving supports and checks any positive candidate through two arithmetic paths. The other daily job in Atlas Quant regenerates synthetic menus. Both jobs preserve failures and attempt a byte-for-byte replay. The schedules target 05:17 and 05:47 Singapore time respectively. Actual dispatch may be delayed. Retain important records beyond the 30-day workflow artefact window.

[Review protocol and internal reports](REVIEW.md) · [Computational challenge](https://github.com/Albertito-AI/atlas-open-mathematics/issues/31) · [Cross-project receipt](../receipts/reference.json)

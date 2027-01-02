# Six rows suffice for the archived sixteen-term cases

**Tan Rank Lab · 30 December 2026, Singapore · Internal research draft**

[Lesson](lesson.md) · [Methods and independent checks](audit.md) · [Literature](sources.md) · [Discovery runs](runs.csv) · [Plan](plan.txt)

The previous review found too few independent columns across the whole matrix. How little of the matrix must a reader inspect to rule out rank 242? For **each of the 10,373 archived finalists**, between three and six rows suffice once we use the known kernel. Six is sometimes necessary for this particular neighbourhood test. A simpler path search handles them all if we allow eight rows.

This shortens the final rejection step of the [five-factor review](https://github.com/Albertito-AI/atlas-open-mathematics/pull/35). It relies on the upstream generation of candidates. It neither establishes the general conjecture nor claims priority.

## Why losing one dimension locally is enough

Use five or seven factors. Each digit of a word t omits one index of a three-by-three elementary alternating matrix. On the other two indices put +1 above and −1 below the diagonal. A term is the Kronecker product of the factors. Combine identical terms first, with s distinct nonzero coefficients a(t) over a field. Digits are ternary, most significant first, starting at zero.

A term touches r if the digits differ everywhere. Its column c uses the third digit in each place. The [signed kernel argument](https://github.com/Albertito-AI/atlas-open-mathematics/blob/8c51148db64af7d1b2f9142b3fe62cbc7e3ef887/research/rank_lab/review_20261223/README.md) gives a left relation supported on exactly s rows. Put the value (−1) raised to the digit sum of t, multiplied by a(t), at index t and zero elsewhere. In the matrix-vector product interchange t and c at fixed r. The two coefficient products are equal and the signed factors reverse at each coordinate. An odd number of reversals gives cancellation, including in characteristic two. Transposition supplies the left relation.

Suppose k rows together can use at most k − 1 columns and k < s. Those rows alone are dependent. Extending their relation by zero gives another left kernel vector. It cannot be proportional to the first because it has smaller support. The nullity is at least two. In odd order N this gives rank at most N − 2, or **N − 3** by evenness of alternating rank. Thus the five-factor cap is 240 from this test. The earlier full matching calculation gives a stronger numerical cap of 238 on the same finalists. The gain here is brevity of the obstruction.

## Exactly how small?

| Smallest such row set | Labelled records | Classes under position and digit permutations |
|---:|---:|---:|
| 3 | 10,203 | 849 |
| 4 | 146 | 14 |
| 5 | 0 | 0 |
| 6 | 24 | 2 |

Two searches agree. One enumerates unions of column sets. The other independently groups the supports under symmetry and grows connected sets of rows. The sizes are minimal for the test counting neighbours, without using the values of the entries. They need not be minimal supports of actual linear relations for specialised weights.

The blind first pass sought two missing dimensions directly on six or fewer rows. It left 583 unresolved at that depth, while a longer elimination found two losses everywhere. Using the existing relation explains why asking for just one local loss closes the gap. [Blind output](blind.txt) · [All split counts](local.txt) · [Symmetry check](symmetry.txt)

Shared tails were allowed throughout. Among the 610 records with repeated final four digits across first-digit groups, 594 require three rows, 14 require four and two require six. A blanket overlap ban removes all representatives of 30 classes, including one four-row class.

## A path that almost gives the shortest proof

Mark each column used by a row with one entry. Join two columns whenever a row uses precisely that pair. A simple path between two distinct marked columns, with h edges, gives h + 2 rows using only h + 1 columns. Take the two marking rows and one row for each edge. This needs no coefficient search.

At the [six-row cap](capped.txt) this method misses 18 records. [Extending the search](paths.txt) finds an eight-row path in every missed record. All 18 are images of one class. The following omission support represents it.

    4 35 39 76 78 91 101 111 133 140 150 162 166 179 199 236

Here is its shorter proof. Check each row against the sixteen terms. For every touch the column index is 363 − r − t.

| Row | All available columns |
|---:|---|
| 35 | 237 |
| 78 | 86, 119, 194 |
| 91 | 194, 237 |
| 140 | 24 |
| 168 | 119 |
| 199 | 24, 86 |

Row 78 connects three branches. Six rows see five columns, and the missing dimension is independent of the relation on sixteen rows. A path-only rule would overlook this particular certificate. The other six-row class has six labelled records and admits a six-row path.

## Limits of the five-factor inference

The [23 December generation](https://github.com/Albertito-AI/atlas-open-mathematics/pull/39) checked 772, 673, 574, 664 and balanced 565, where digits count terms grouped by the omitted symbol in a chosen coordinate. This review accepts its reduction to these cases as a dependency. It cross-checks the exact archived records against the [ordered search digest](https://github.com/Albertito-AI/atlas-open-mathematics/blob/6ab6fe8dbfa7b779104186d74a89e3f6f49949b9/research/rank_lab/ordered16/report.txt). Reclassifying a list cannot detect a whole missing orbit. No counterexample using at most sixteen terms was found. A smaller support giving rank 242 could be extended to sixteen over the rational function field by assigning fresh terms coefficient z. The successful minor would retain a nonzero constant term. This reduction needs an exclusion valid over arbitrary fields.

Each of the three seventeen-term controls again gave determinant one. Existence remains distinct from the proposed minimality. A discriminating next test is to bound the distance between marked columns **before** the final joins, or find a surviving partial configuration for which every completion evades that bound.

## Separate seven-factor test

Exactly seven local 48-term variants of list B survived last week's coverage and singleton screens after removing four words and adding three. [Their new short certificates](local.txt) use just three rows in six cases and four in one. For example inserting 1222, 1455, 2033 after removing 1086, 1286, 2032, 2113 leaves rows 806, 1436 and 2186 confined to columns 9 and 1818. Use 3279 − r − t here. No six-row witness was found against either original 49-term list, as expected from the determinant controls.

The two sign choices for each list again gave coprime determinants. A suitable choice therefore works over each field. The separate PR 35 lower-bound calculation repeated 615,472 joins and 1,322 tests, all with forced multiplicity four. Conditional on the reduction requiring at least 13 terms in every two-coordinate slice, counting requires 20 in a one-coordinate slice. Excluding 20 raises this to 21, hence at least 32 terms by double counting. We reused the slice implementation. The assumptions behind its alignments and the separate proposed balance condition still need review. The minimum remains open. Can the path filter screen 48-term variants retaining only 44 entries without imposing a false unconditional eight-row bound?

Albert Tan Sin Hon directs and publishes this programme. OpenAI Codex prepared the internal calculations, criticism and teaching material. [Rights and credit](../RIGHTS.md) apply. Prior editions and contributors' terms remain unchanged. No external review, priority or authorship determination is asserted.

# Four rows, two columns. A proposed lower bound of fourteen

**Tan Rank Lab · Research record R06-S14 · 15 December 2026, Singapore**

Albert Tan Sin Hon, project director and publisher · [ORCID](https://orcid.org/0009-0001-8996-7933) · [Public review](https://github.com/Albertito-AI/atlas-open-mathematics/issues/31) · [Credit and verification terms](RIGHTS.md)

## Precise question

Let the factors be elementary alternating matrices of order three. For each omitted digit $a$ in $\{0,1,2\}$ let $B_a=E_{ij}-E_{ji}$ where $i<j$ are the other digits. For a word $t$ of length $m$ a tile is the Kronecker product of the $B_{t_i}$. Use arbitrary nonzero coefficients on a set of distinct tiles over any field. Count **coefficients in this basis**, with no changes of basis before counting. Here subscripts are the omitted digits. To read the ordinal convention of the [upper construction](signed.md), replace every digit $a$ by $2-a$.

**Proposition for scrutiny.** On five factors a sum of at most thirteen tiles has ordinary matrix rank at most 241. Hence rank 242 requires at least fourteen. Together with the existing unit minor, this would give $14 \leq s \leq 21$ for the minimum support $s$. The problem of minimising the number of unrestricted product summands is different.

The argument needs a finite classification on four factors. The [verifier](fourteen.mjs) reconstructs the classification from scratch and checks each case. The [original bound](thirteen.md) and the associated release remain unchanged.

## Why a thin slice would suffice

Rows are digit strings. A tile touches a row if its omission differs from the row in every coordinate. In such a row it uses the unique column obtained by replacing each digit with the third digit, distinct from both the row digit and the omission.

Partition 243 rows according to the first digit. Each tile survives in exactly two of the three slices. With at most thirteen tiles there are at most 26 incidences between tiles and slices. One slice has at most eight surviving tiles. Since the other two slices contain 162 rows in total, a matrix of rank 242 would need rank at least 80 in that slice.

Fix its first row digit. Only the two other first column digits can occur. Delete the resulting zero column block. We have an 81 by 162 matrix, the horizontal concatenation of two blocks of order 81. Every surviving tile places a single four-factor product in one of these two blocks, with a possible sign absorbed by its coefficient.

## The two-block lemma

**At most eight such summands give rank at most 79.** If they touch at most 79 rows we are done. Suppose they touch 80 or 81.

Write $b_m$ for the fewest distinct tiles that can touch all but at most one row in $m$ coordinates. In two coordinates any two two-by-two squares meet, so they cover at most seven cells and $b_2\geq3$. Slicing gives $2b_m\geq3b_{m-1}$, because each slice must itself miss at most one row. Erasing a coordinate can identify tiles, which can only decrease the distinct count. Thus $b_3\geq5$ and $b_4\geq8$.

We therefore need exactly eight distinct four-digit tails, even if a tail could have appeared in both blocks. In the next split by first digit, at most three tiles can omit any digit since every slice needs at least five survivors. Frequencies must be $3,3,2$ in some order. Relabel the omitted digits to put the two-element group last. Call the three sets of three-digit suffixes $A,B,C$ in this order. Every size-five projection $A\cup C$ and $B\cup C$ contains five distinct suffixes, since otherwise it covers at most 25 of the 27 required rows.

### Exhaustion of the possibilities

1. Visit each of the 80,730 five-element subsets of the 27 suffixes. Of these, 54 cover every row and 648 miss one. Ignore the rest.
2. For each five-element set retain **all ten** choices for its marked pair $C$. Group the records by that pair. Match every ordered pair of records in the same group, including the possibility of identical sets. Remove the marked pair to recover $A$ and $B$. Further overlap of $A$ with $B$ is permitted.
3. Add the missing-row counts of $A\cup C$, $B\cup C$ and $A\cup B$. Keep totals of at most one. This reconstructs every possible family, because any admissible family supplies these records with its actual group $C$. Deduplication yields 324 sets. Rotating the first digit yields 972 labelled sets, all covering every row.

Every one of these 972 sets contains four distinct rows, each touched by precisely one tile and all pointing to the same **suffix column**. This is the decisive finite check. Here is one representative, in omitted-digit notation.

~~~
0101  0110  0222  1122  1201  1210  2000  2011
~~~

| Row | Only touching tile | Suffix column |
| --- | --- | --- |
| 0101 | 1210 | 2022 |
| 0110 | 1201 | 2022 |
| 1201 | 0110 | 2022 |
| 1210 | 0101 | 2022 |

For a cross-check, independently permute the three labels at each coordinate and permute the four coordinates. The representative generates all 972 sets. Relabelling only permutes the support and may reverse signs. The checker tests the four-row property directly for every set before checking the orbit.

Regardless of how we assign the tiles to the two blocks, these four rows can occupy at most two columns, one per block. Their span has dimension at most two. The remaining 77 rows contribute at most 77, proving the lemma. Adding the other 162 rows gives at most 241, as required.

### Is 79 sharp for the slice alone?

Yes. In the displayed example place 0101, 0222 and 2000 in the first block and the other five in the second. Take all coefficients to be one. Repeatedly choose a row or column with exactly one nonzero entry among those remaining and remove that row and column together. The checker obtains 79 pivots of absolute value one. The submatrix on the paired rows and columns has determinant of absolute value one by successive expansion. This works over every field. It does not settle whether fourteen terms can attain rank 242 in the original problem.

## Replay, provenance and limits

Run from the repository root with Node.js 18 or later. The script has no dependencies, file access or network operations. It uses no randomness. Compare its output with [the transcript](fourteen.txt). A fresh implementation should test the projected covers with one missing row, including shared suffixes, before using any symmetry.

~~~sh
node research/rank_lab/fourteen.mjs
~~~

The target was to rule out rank 80 in a two-block slice with at most eight summands. A second internal agent, given the definition and question without this code or its outputs, reported the same counts and a matching upper bound of 79 over all assignments modulo block exchange. That report shares a model family and is not a second archived verifier. The reproducible certificate here needs no matching implementation.

OpenAI Codex developed this extension, code and exposition. The computation has been replayed internally. Historical novelty remains unassessed and independent mathematical assessment is requested. Compare the [literature screen](PRIOR_WORK.md), and look also for equivalent classifications of small covers by products of two-element sets. An earlier classification would be material to priority even if it does not mention matrices.

# How do we know the search kept the right cases?

**Tan Rank Lab · 15 December 2026 · Supplement for external review**

A second run can give exactly the same answer for exactly the same wrong reason. In this check we changed how the search finds cases. We also compared the lists themselves. If one set had gone missing and another had slipped in, the totals alone could have concealed the substitution.

[Read the hand proof](slice.md) · [Inspect the search](ordered.cpp) · [Check the comparison](compare.py) · [Read the output](report.txt) · [Original working paper](../dec15/Paper.md)

## What was found

The new program starts with the digits 0, 1 and 2. It reads no cases, representatives or counts from the earlier calculation. It recovers all 10,373 final records of the sixteen-term search after a specified change of order in 404 records. For every record we exhibit a loss of at least five dimensions by counting available columns. **This last figure concerns only the surviving records.** The earlier filters need only exclude rank 242.

| First-coordinate group sizes A, B, C | Surviving sets | Of these, sets sharing a tail across groups | Smallest certified loss among survivors |
|---|---:|---:|---:|
| 7, 7, 2 | 0 | 0 | No survivors |
| 6, 7, 3 | 2 | 0 | 23 |
| 5, 7, 4 | 1,358 | 88 | 5 |
| 6, 6, 4 | 931 | 80 | 5 |
| 5, 6, 5 in the chosen order, balanced throughout | 8,082 | 442 | 5 |
| **Total** | **10,373** | **610** | **5** |

The 610 records matter. Two terms may have the same final four digits if their first digits differ. A rule banning that overlap would silently drop valid cases from the test. The count is of labelled records in these searches. Further equivalences are possible.

## Why exactly sixteen is enough to test

Use the fixed basis in sections 1 and 5 of the paper. Each tile is a Kronecker product of five elementary alternating matrices of order three. Index a tile by the digit omitted in each factor. This is the omission convention, which reverses the paper's pair ordinal n to 242 − n. A support is the set of distinct tiles with nonzero coefficients.

Suppose that over some field F a smaller support attains rank 242. Select a nonzero minor of order 242. Add distinct unused tiles until there are sixteen, giving each new term the coefficient z in the field of rational functions F(z). The same minor is now a polynomial in z with nonzero constant term. It remains nonzero in F(z), and every new term has nonzero coefficient. The sum is still alternating of odd order 243 and so has rank at most 242. This would give a sixteen-term example over a field.

Thus a uniform exclusion of sixteen over **all fields** also excludes smaller supports. One must allow passage to an extension field in this argument. There is no presumption that a nonzero polynomial has a nonzero evaluation at a nonzero element of a given small field. This step shortens the route through the proof. It preserves the earlier small searches as additional checks.

## Which cases have to survive?

The [hand proof](slice.md) shows that every slice of 81 rows requires at least nine surviving terms. Hence each omitted digit occurs at most seven times in a coordinate. If a seven occurs, move that coordinate first. The other counts sum to nine, producing the first three lines of the table. If every count is at most six, a coordinate of type 6,6,4 may be moved first whenever present. Otherwise all coordinates have counts 6,5,5 up to order. Only this last branch needs the extra balance check on the remaining four positions.

For a word t, a row r and a column x the three symbols at each position must be distinct to give a possible nonzero entry. Two different tiles cannot cancel at the same position. Write v(t) as the coefficient of tile t multiplied by (−1) to the sum of its five digits, taking zero for unused tiles. In the product Mv the contribution of a pair x,t is v(x)v(t) times the product of five permutation signs for the triples (rᵢ,xᵢ,tᵢ). Swapping x,t changes the sign, so paired contributions sum to zero, including in characteristic two. Thus v is a right and left null vector with sixteen nonzero entries.

At rank 242 all left null vectors would be proportional to v. An empty row would give a relation on one row. Two rows confined to the same single column would give a relation on at most two. Either condition therefore rules out rank 242.

## How the second implementation works

1. **Representatives.** Relabel the four tail coordinates and the digits within each. Every permutation of three digits has the form x ↦ ax + b modulo three with a equal to 1 or 2. There are 24 × 6⁴ = 31,104 transformations. Build each sorted minimum by extending shorter minima. If a prefix could be made lexicographically smaller, applying that transformation to the entire set and sorting would make the full set smaller too. Count the transformations fixing each minimum to obtain its orbit size.
2. **A separate count.** [Burnside's lemma by direct cycles](burnside.py) counts invariant subsets as unions of cycles. [A second calculation](powers.py) uses fixed points of powers of a transformation without constructing its action on all 81 words. Both give 4, 20, 144 and 1,245 classes at sizes two through five. These numbers test the symmetry step. They say nothing by themselves about the joins below.
3. **Completions.** Fix C. For A, then separately for B, choose the first k−2 members in increasing numerical order. Precompute the 3,240 possible terminal pairs. Keep pairs larger than the prefix in both entries, intersecting the lists of pairs that cover each remaining gap in C's coverage. Every sorted k-set has one such prefix and one terminal pair. No choice depends on selecting a particular uncovered row to branch on. Each new group starts with the entire set of 81 tails.
4. **Joins.** Require A+C, B+C and A+B to cover the three row slices. Test singleton collisions in each slice and across them. A singleton due to A in the A+C slice must land in column block C, and likewise for the other five ordered group pairs. Within a block the column tail has index 120 − t − r because the four digit sums are all three. In the 6,6,4 branch the two groups of size six may be exchanged. We order these lexicographically. Exactly 404 archived records had the opposite order. No other relabelling was needed to compare the full lists.
5. **Rank certificates.** The Python check rebuilds all allowed positions from the five digits. It removes every current singleton column in a batch and repeats. Let R be all rows now empty. Recompute the whole neighbourhood N(R) from the original matrix. Those rows together can have rank at most |N(R)|. The loss is at least |R| − |N(R)| even if the procedure that selected R were imperfect. The program requires a loss of at least two for each survivor. It also tests that this obstruction does not reject the known seventeen-term construction.

**Reader exercise.** Why does the ordering rule for the two groups of six preserve the obstruction? Try reusing the same rule when group sizes differ. Interchanging the groups then changes the prescribed first-coordinate counts in their chosen order.

## Reproduction

From this directory in the review checkout, with Python 3.10 or later, GCC with OpenMP and 128-bit unsigned integers, and a POSIX shell, run

~~~sh
sha256sum -c SHA256SUMS
OMP_NUM_THREADS=6 sh replay.sh > my-report.txt
diff -u report.txt my-report.txt
~~~

The script uses a temporary directory. It needs the adjacent [dec15](../dec15/) reference for the comparison stage only. To retain the generated sets and counts, run the following from this directory in a fresh shell.

~~~sh
here=$PWD
work=$(mktemp -d)
cd "$work"
g++ -O3 -std=c++17 -fopenmp "$here/ordered.cpp" -o ordered
OMP_NUM_THREADS=6 ./ordered
python3 -B -I "$here/compare.py" "$here/../dec15"
~~~

The three-digit labels give the sizes of A, B and C. Each .counts row starts with the C representative and its orbit size. The remaining columns, also summed in the console output, are as follows.

* The first four counts give A+C covers, those passing the slice singleton test, B+C covers, and those passing their own slice test. B is enumerated only if some A passes.
* When B has seven members the last two counts are complete three-slice covers after the A+C test, and global survivors.
* For 6,6,4 the last three give unordered pairs covering A+B after the first two slice tests, those passing the common column-block test and global survivors.
* For 5,6,5 they give pairs covering A+B with the required balance after the first two slice tests, those passing the A+B singleton test and global survivors.

Each .sets line is a sorted sixteen-element support in omission indices. The digest in the report hashes the lexicographically sorted concatenation of these records, one byte per index. The comparison reads the archived JavaScript as data. No JavaScript is executed.

## Scope and record

* **Input and objective.** Task `rank-16-ordered-v1`, attempt `20261215-01`. Rebuild exactly the sixteen-term cases in sections 5–10 of [the reference revision](https://github.com/Albertito-AI/atlas-open-mathematics/tree/4c8e999c373d388d4f5c7092a43ef9cf3f4dbefc/research/rank_lab/dec15), retain shared tails and compare sets and intermediate counts. No earlier record is replaced.
* **Verification.** Deterministic internal computation on Linux, GCC 14.2.0 and CPython 3.12.16, six workers, 300-second replay limit, about 31 seconds observed, no new external spend. In temporary copies the checker rejected a duplicate 6,7,3 record, an altered 5,6,5 count and a deleted 6,6,4 record. It checks per-class counts in the two larger tables, aggregate counts for the sevenfold branches, and all final supports.
* **Limits.** The search method differs from the first implementation. Both use the same mathematical reductions and label conventions. The team knew the target counts. Shared assumptions can still be wrong. The hand argument removes one enumeration, while the five main searches remain computational. This is neither external peer review nor a formal proof in a proof assistant.
* **Novelty and publication.** Working supplement for review. The minimum is proposed for the specified elementary basis. Priority, wider formulae and unrestricted tensor decompositions remain separate questions. The [archived working paper](https://doi.org/10.5281/zenodo.25220541) is unchanged.
* **Credit.** Albert Tan Sin Hon directs and publishes Tan Rank Lab. OpenAI Codex assisted with the argument, implementation, internal review and writing. Complete model usage is unknown. [Credit and rights](../dec15/RIGHTS.md).

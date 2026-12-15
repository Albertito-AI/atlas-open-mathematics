# Can fourteen terms reach rank 242?

**Tan Rank Lab | Research note for public checking | 15 December 2026**

Albert Tan Sin Hon, project director and publisher · [ORCID](https://orcid.org/0009-0001-8996-7933)

**Proposed result.** In the fixed elementary basis below, a sum of at most 14 distinct terms has ordinary rank at most 240 over any field. A known construction in this project reaches 242 with 21 terms. At this stage, if the finite proof survives review, the minimum lies between **15 and 21 inclusive**. The exact minimum, historical priority and the general rank conjecture remain open here.

OpenAI Codex developed the argument and implementations for this review. Two implementations give the same exclusion. They share the mathematical setup and model family. No external peer review is implied.

## 1. The objects being counted

For each digit a in {0,1,2}, let i < j be the other two digits. Write B(a) for the 3 by 3 matrix with +1 in position (i,j), −1 in (j,i) and zeros elsewhere. A tile labelled by a five-digit word t is the Kronecker product of the five B matrices selected by its digits. There are 243 tiles. Work with a set of distinct tiles, with arbitrary nonzero field coefficients. Combine repeated tiles and discard zeros before counting.

All row, column and omission indices start at zero and use base three, most significant digit first. The label used here is the **omitted digit**. The [public challenge](https://github.com/Albertito-AI/atlas-open-mathematics/issues/31) labels each pair by its ordinal in (01, 02, 12). To translate a five-digit tile label between conventions, replace each digit d by 2−d, or replace its integer index t by 242−t. Row and column numbers stay fixed.

A tile t touches row r precisely when every digit of r differs from the corresponding digit of t. It then places an entry in just one column. Each column digit is 3 minus the corresponding row and omission digits. The column index is consequently 363−r−t. Different tiles touching a row occupy different columns. The calculation below uses only these positions.

## 2. A simple obstruction to high rank

Call a row forced if only one tile touches it. Let z count untouched rows, and let m(x) count rows forced into column x. Define

    D = z + sum over columns x of max(0, m(x) − 1).

For any coefficients, ordinary rank is at most 243−D. An untouched row contributes nothing. A group of m forced rows in one column, with m ≥ 1, contributes at most one dimension. All other rows contribute at most one dimension each. It suffices to prove D ≥ 2 or obtain an equivalent rank obstruction in a slice. Every matrix here is alternating, including in characteristic two since the diagonal remains zero. Alternating rank is even, by splitting off nonsingular two-dimensional blocks. A bound of 241 therefore gives 240.

## 3. Why only the split 5, 5, 4 matters

Fix a coordinate and a value of its row digit. These 81 rows form one slice. Rank 242 requires each slice to have rank at least 80, since the remaining 162 rows can contribute at most 162 dimensions. Each tile survives in two slices and lies within one of two possible column blocks in either slice.

**Eight-tile lemma.** With at most eight surviving tiles the slice has rank at most 79. This is the [earlier proposed lemma](https://github.com/Albertito-AI/atlas-open-mathematics/blob/bb38dd1dd156d967d23a6fdedcfd0d54b21ea954/research/rank_lab/fourteen.md), rechecked here by `slice.py`.

To see why the check is exhaustive, let b(k) denote the least number of distinct k-digit tiles covering all but at most one row. Two 2 by 2 squares in a 3 by 3 grid intersect, so they cover at most seven cells. Thus b(2) ≥ 3. Each of three slices needs at least b(k−1) surviving terms and each tile survives twice, giving 2b(k) ≥ 3b(k−1). Hence b(3) ≥ 5 and b(4) ≥ 8.

A four-digit slice touching 80 or 81 rows with at most eight terms therefore has eight distinct tails across the two column blocks. Otherwise it already has rank at most 79. On splitting those eight tails by their first digit, each group has size at most three, since five tails must survive in every slice. The sizes are 3, 3, 2. Write the three groups of suffixes as A, B, C, with C the pair.

The script visits every five-subset of the 27 three-digit suffixes. Of these, 54 cover all rows and 648 miss one. For each, it tries all ten choices of C. Two records sharing C give A and B. Their order is immaterial, and equality and shared suffixes are allowed. The three missing-row counts for A+C, B+C and A+B must sum to at most one. There are 162 retained cases after fixing the small group and ignoring the order of the two large groups. Every case covers all 81 rows. In every case, at least four distinct rows are forced into one suffix column. In the actual two-block slice that suffix has at most two possible columns. The four rows therefore lose at least two dimensions. This proves the lemma subject to the finite check.

With 13 or fewer terms at most 26 incidences are shared among three slices, so some slice has at most eight terms. With 14 terms all three need at least nine survivors. The survivor counts total 28, forcing 9, 9, 10. Subtracting from 14 gives omission counts 5, 5, 4 in every coordinate.

## 4. Eliminating fourteen terms

The main verifier, `cover.cpp`, needs the split in the first coordinate only. Write A, B, C for the four-digit suffix sets with first digits 0, 1, 2 and sizes 5, 5, 4. The same suffix can occur in different sets. The three row slices use B+C, A+C and A+B respectively. A hypothetical rank of 242 allows at most one missing row across all three slices.

**Symmetry.** Within the four suffix coordinates we may permute the positions and independently rename the three digits. This permutes rows and columns, preserving coverage and forced-row counts. To classify C, order its four words in each of 24 ways. Within each coordinate name the first digit encountered 0, the next new digit 1 and the remaining digit 2. Any unused labels may be assigned bijectively. Sort the four resulting coordinate columns and take the least representation. Each operation is allowed. Two sets giving the same representation can be carried to one another by undoing one transformation and applying the other. Conversely the minimum is unchanged under each allowed transformation. All 1,663,740 possible C sets reduce to 144 representatives.

**Enumeration.** For each representative, test every one of the 25,621,596 possible five-subsets A. Keep all choices for which A+C misses at most one of 81 rows. Use the same list for B. Test every unordered pair, allowing equality. Keep it when the three slices together miss at most one row. On each retained support, recompute D directly from all 243 row words. No assumption is made about how often a digit occurs in the last four coordinates.

| Rows missing | Choices of A for A+C across representatives | Retained triples across representatives | Minimum D on retained triples |
|---|---:|---:|---:|
| 0 | 3,189 | 9,668 | 13 |
| 1 | 25,001 | 9,824 | 12 |

The first numeric column counts a single slice. The last two refer to the whole support. Counts use one representative per C class and unordered A,B. They are neither counts of all labelled supports nor counts up to every symmetry. All 19,492 retained cases have D ≥ 12. Cases missing two or more rows fail immediately. The uniform conclusion established here is D ≥ 2 for the 5, 5, 4 split. Combining this with section 3 rules out rank 242 with at most fourteen terms.

## 5. Cross-check and upper bound

A second implementation, `independent.cpp`, enumerates all 31,104 allowed suffix transformations directly. It uses the necessary 5, 5, 4 counts on all coordinates, then tests bipartite row-to-column matchings. A nonzero minor of order k requires k entries in distinct rows and columns by the determinant expansion. The deficits of the three separate slice matchings must sum to at most one.

Only eight cases in this more heavily filtered enumeration pass the slice tests. Each has maximum matching size 218. The accompanying `independent.log` gives a set of 68 rows confined to 43 columns in each. The separate `witnesses.py` checks those eight neighbourhoods directly, certifying the upper bound 243−68+43 = 218 for these eight cases alone. This final check does not itself establish exhaustiveness.

For the [21-term construction](https://github.com/Albertito-AI/atlas-open-mathematics/blob/6186f40f2f3d60caac566850b2aa4bc5ca22a27b/research/rank_lab/signed.md), `upper.py` uses the original pair ordinals, constructs the leading minor of order 242, and computes its integer determinant by fraction-free elimination. It gives 25 with all signs positive and 1 after reversing the coefficient of ordinal 16. The signed minor remains nonzero over any field. Since the matrix is alternating of odd order 243, its rank is exactly 242.

## 6. How to challenge this result

Extract the archive on a system with Python 3.10 or newer, a POSIX shell, diff, and g++ supporting C++17 and unsigned 128-bit integers. Run `sh verify.sh` inside the extracted folder. The script builds in a temporary directory, invokes no network services and compares all five outputs with the supplied records. Tested with Python 3.12 and GCC 14.2. Check the file manifest with `sha256sum -c SHA256SUMS` on GNU systems.

A useful external review would reconstruct the four-digit lemma, check that the symmetry reduction preserves every case with overlapping tails, and redo the enumeration with a different representation. A single omitted admissible support would invalidate the exhaustion claim. A 14-term example with a nonzero minor of order 242 would refute the proposed lower bound.

For the next search, 15 terms yield 30 incidences. Applying the same nine-survivor condition permits only the omission patterns (5,5,5), (6,5,4) and (6,6,3) up to permutation in any coordinate. The separate search for a 20-term unit minor can proceed in parallel. Failure to find a sign pattern does not rule out arbitrary coefficients.

This note concerns the number of nonzero coefficients in a fixed elementary basis. It does not settle unrestricted tensor rank, optimality of the signed construction, the general formula or priority. The project’s [review thread](https://github.com/Albertito-AI/atlas-open-mathematics/pull/34) concerns the preceding 14-term lower bound. This extension is a working argument for review. See the parent research record for subsequent bounds.

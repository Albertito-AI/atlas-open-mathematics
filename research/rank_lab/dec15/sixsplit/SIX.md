# Fifteen terms with an unbalanced coordinate

Tan Rank Lab · Reproducibility note · 15 December 2026

**Proposed finite result.** For fifteen distinct elementary terms in the five-factor problem, any coordinate with multiplicities (6, 6, 3) or (6, 5, 4) precludes rank 242 over every field. The proof uses only positions of entries. It allows arbitrary nonzero coefficients. This check leaves the case of five evenly split coordinates to a separate argument.

## What is checked

Use five-digit ternary words in omitted-digit notation. In each position the row, omission and column digits must be three different digits. Thus a tile touches a row precisely when its digits all differ from those of the row. If it touches, its column is uniquely determined. All word indices in the supplied transcript are zero-based in base three, most significant digit first.

If a row is untouched it costs one possible dimension. If m rows each have just one possible column and all point to the same column, together they cost at least m−1 dimensions. Define the loss as the sum of these costs, using only nonempty groups of such singleton rows. This is a lower bound on the row deficiency. Loss of two already rules out rank 242 in dimension 243.

Move the unbalanced coordinate to the front. Rename its digits so that the three sets of suffixes A, B and C have sizes (6, 6, 3) or (5, 6, 4), respectively. The row slices starting with 1, 0 and 2 use A+C, B+C and A+B. Within A+C, tiles from A lead to columns starting with 2 and those from C lead to columns starting with 0. The other slices follow the same rule.

1. **Reduce C.** Permuting suffix coordinates and independently renaming their three symbols permutes rows and columns and preserves all tests. For each order of the words of C, name the distinct digits in each coordinate 0, 1, 2 in order of first occurrence, then sort the coordinate columns. Use the least such representation over all word orders. Equal codes describe equivalent sets because each operation can be reversed, extending unused symbol labels arbitrarily. Equivalent sets have equal codes since all word orders are considered. The 85,320 triples reduce to 20 representatives. The 1,663,740 four-sets reduce to 144.
2. **Extend C.** Enumerate all five- or six-subsets for A and B using the 81 tails. For a sixth word after five chosen words, start with all larger indices. Two masks track sixth words covering every residual row visited so far and all but at most one such row. On visiting row r, intersect the old full mask with the set touching r to obtain the new full mask. The new near mask is the old full mask union the intersection of the old near mask with that same set. This considers exactly the completions missing at most one row. Across distinct groups shared suffixes are allowed, including identical A and B when sizes permit.
3. **Test the three slices.** Keep A+C and B+C when their respective losses are at most one. Combine every compatible pair of choices for the same C, taking unordered pairs including the diagonal when A and B have the same size. Sum the two losses and count a further loss for each column used by singleton rows from both slices. This is exact for the singleton test since each column block receives contributions from only two row slices. Reject totals over one. Test whether the untouched rows in A+B fit the remaining allowance. Finally include its full loss and both remaining column overlaps.
4. **Check the survivors.** For each support with total loss at most one, rebuild its entire bipartite graph. A nonzero minor of order k requires k entries in distinct rows and columns by the determinant expansion. The program finds a maximum matching by augmenting paths and records a certificate for the upper bound. Starting at unmatched rows, take all neighbouring columns and add their matched rows until closure. The listed rows then have no entries outside the listed columns. The short Python checker reconstructs each neighbourhood independently, without using the matching algorithm.

## Counts from the supplied run

| Test, with one representative per C class | (6, 6, 3) | (5, 6, 4) |
|---|---:|---:|
| A+C missing at most one row | 41,226 | 28,190 |
| A+C passing its singleton test | 4,046 | 3,213 |
| B+C missing at most one row | 41,226 | 13,795,091 |
| B+C passing its singleton test | 4,046 | 3,014,351 |
| Pairs of retained sides | 1,048,922 | 264,659,607 |
| After combining losses on A+C and B+C | 2 | 144,714 |
| After A+B coverage | 0 | 927 |
| After full singleton test | 0 | 12 |
| Admitting a matching of size at least 242 | 0 | 0 |

The B+C counts for (5, 6, 4) omit any C with no retained A+C choice. These counts describe the enumeration after the stated reductions. Some surviving cases can be equivalent under further symmetries. Each of the twelve listed supports confines 104 rows to 75 columns, giving rank at most 243−104+75 = 214 for those twelve supports. For all remaining cases the uniform bound is 241, hence 240 by evenness of alternating rank. The figure 214 applies only to the twelve listed cases.

## Replay

Use Python 3 and g++ with C++17 and unsigned 128-bit integers. From this directory run the following commands.

~~~sh
g++ -std=c++17 -O3 six.cpp -o six
./six > replay.txt
diff -u result.txt replay.txt
python3 verify_six.py
~~~

Optional OpenMP builds with the additional flag `-fopenmp` use two threads. The transcript has lines starting with `Matching`. The T, R and X fields contain the omitted words, rows and their exact column neighbourhood. Testing the certificates alone verifies the twelve exclusions. The enumeration is necessary to verify coverage of all supports in these two splits.

OpenAI Codex developed this internal computational argument and software for Albert Tan Sin Hon’s research programme. External review and historical priority remain open.

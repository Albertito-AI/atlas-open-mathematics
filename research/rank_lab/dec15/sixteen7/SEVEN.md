# Sixteen terms with a digit occurring seven times

Tan Rank Lab · Reproducibility note · 15 December 2026

**Proposed finite result.** In the fixed elementary basis of five alternating factors of order three, rank 242 is impossible with sixteen terms if some coordinate has omitted-digit multiplicities (7, 7, 2), (7, 6, 3) or (7, 5, 4). The argument allows arbitrary nonzero field coefficients. It leaves (6, 6, 4) and (6, 5, 5) to be studied separately when every digit occurs at most six times per coordinate.

## The kernel gives two restrictions

Use zero-based five-digit ternary words. For omitted digit a, write B(a) for the elementary alternating matrix with +1 and −1 in the remaining ascending and descending pair, respectively. Put L(a) = (−1)^a B(a). Then L(a) at position (r,x) is the alternating symbol with indices (a,r,x), with the symbol of (0,1,2) equal to +1. Absorb the signs into the tile coefficients y(t), extending y by zeros off the support. This change leaves all nonzero positions unchanged.

Let M be the weighted sum of the fivefold tensor products of L. In row r, the expression for My is the sum over t and x of y(t)y(x) times the product of the five symbols. Interchanging t and x reverses the sign because five is odd. The diagonal terms vanish, and the remaining terms cancel in pairs over every field, including characteristic two. Thus My = 0. Since M is alternating, y is also in its left kernel.

If rank is 242, the left kernel is one-dimensional and every nonzero relation on the rows has support exactly the sixteen indices of y. In particular:

- There are no zero rows, since a zero row gives a relation supported on one index.
- Two singleton rows cannot share a column, since they would give a relation supported on two indices.

For distinct tiles no cancellation changes this support test. A tile t touches a row r precisely when every digit differs. Its column is forced to be the remaining digit in each position. For any fixed row distinct touching tiles give different columns.

## Exhaustion and a final elimination

Move the chosen coordinate to the front. Group the four-digit suffixes by first digit 0, 1, 2 into A, B, C respectively, with sizes (7, 7, 2), (6, 7, 3) or (5, 7, 4). A+C covers the row slice starting with 1. B+C and A+B cover those starting with 0 and 2. Repetitions of a suffix across groups are allowed.

1. Reduce C by permuting suffix coordinates and relabelling the digits in each coordinate. These operations permute rows and columns. For every ordering of the words of C, rename digits in each coordinate by their order of first appearance and sort the coordinate columns. Take the least code. The transformations are reversible after arbitrarily assigning unused digit names. Equal codes therefore describe equivalent sets. The minimisation and sorting give equivalent sets the same code.
2. For each representative C, generate all possible A touching every row missed by C. Reject A+C if its singleton rows have any repeated target column. For each retained choice, generate every B touching all rows missed by A **or** C. This is exactly the condition that both remaining slices have complete coverage. The generator starts each group with the full pool of 81 tails, keeping both orders of A and B when their sizes agree.
3. To generate k-subsets covering a prescribed set, pick the first uncovered row. Partition solutions by the least available word touching that row which the solution contains. Select it and exclude earlier touching words while retaining every available word not touching that row. If no rows remain uncovered, ordinary combinations finish the set. For the final word simply intersect the available pool with all remaining neighbourhoods. This recursion includes every completion exactly once for a fixed set of initial choices.
4. Test singleton collisions across all three slices. Columns are grouped by first digit. In a row slice supplied by two groups, a singleton via one group reaches the column block labelled by the other group. On the surviving supports rebuild all row and column lists directly from the five digits.
5. Whenever a row has a single remaining entry, expand along it as a rank pivot and remove that row and its one column. Indeed, clearing that column using the pivot row changes no other column. Every newly empty row therefore costs a dimension of rank. Count such rows without counting the pivot itself. A loss of at least two excludes rank 242. The argument needs no claim about the rank of the remaining matrix.

## Counting checks

| Group sizes A, B, C | (7, 7, 2) | (6, 7, 3) | (5, 7, 4) |
|---|---:|---:|---:|
| Labelled C sets | 3,240 | 85,320 | 1,663,740 |
| Representatives of C | 4 | 20 | 144 |
| Complete A+C covers | 8,903 | 4,177 | 3,189 |
| With distinct singleton columns in A+C | 992 | 714 | 500 |
| Full completions for those choices | 580,914 | 5,246,493 | 25,336,064 |
| With distinct singleton columns globally | 0 | 2 | 1,358 |
| Remaining after the pivot test | 0 | 0 | 0 |

The table counts the reduced enumeration, without quotienting by all remaining symmetries. All 1,360 final cases lost at least five rows in the pivot test. For a separate check, a nonzero minor of order k requires k entries in distinct rows and columns by the determinant expansion. The Python script computes a maximum matching in the bipartite row and column graph of each listed support. It checks the upper bound using a set of rows and all their neighbouring columns. For this list the largest matching size was 238. Neither that figure nor the minimum loss of five is a uniform bound on the supports rejected earlier.

## Replay

Use Python 3 and g++ with C++17 and unsigned 128-bit integers. The optional `-fopenmp` flag uses two threads. From the supplied directory run these commands.

~~~sh
g++ -std=c++17 -O3 seven.cpp -o seven
./seven --list > replay.txt
grep -v '^P ' replay.txt | diff -u summary.txt -
python3 verify_seven.py < replay.txt
~~~

The `P` lines contain the sixteen omitted-word indices, in ordinary base three with the first digit most significant. Without `--list` the program prints only the summary unless it finds an unresolved case. The matching check verifies the final list alone. The C++ enumeration and its coverage argument are needed for completeness.

OpenAI Codex developed this internal computational argument and software for Albert Tan Sin Hon’s research programme. External review and historical priority remain open.

# Sixteen terms with a 6, 6, 4 split

**Proposed finite exclusion.** In the five-factor problem over any field, a sum of 16 distinct elementary tiles with nonzero coefficients has rank at most 240 if **one coordinate** of the omitted words has digit counts 6, 6, 4 in any order. The other coordinates are unrestricted in this check. Other splits require separate arguments.

## Why every row must be touched

For digit t, use the elementary alternating matrix on the two remaining digits in increasing order. Write ε(t,r,x) for the sign of that permutation of 0, 1, 2, or zero on a repeated digit. The entry in row r and column x is (−1)^t ε(t,r,x). Label five-digit words in base three, most significant digit first. Extend the 16 coefficients a(t) by zero elsewhere and let v(t) = (−1)^(sum of the digits of t) a(t). For the sum M, the component of Mv in row r is

    sum over t,x of v(t) v(x) times the product over i of ε(t_i,r_i,x_i).

Swapping t and x reverses the sign, since there are five factors. Diagonal terms vanish. Cancellation works also in characteristic two. Hence v is a nonzero kernel vector with exactly 16 nonzero entries. As M is alternating, the same vector is in its left kernel.

Rank 242 would force the left kernel to be one-dimensional. A zero row or a pair of rows with their sole entry in the same column gives a dependence supported on at most two rows. Either would contradict that kernel condition. Each tile touching a row sends it to the unique column using the third digit in every position. Thus distinct tiles touching the row occupy distinct columns, and these tests only depend on the support.

## Enumeration

Put the split coordinate first and relabel its digits so that groups A, B, C have prefixes 0, 1, 2 and respectively six, six and four four-digit tails. Pure support tests are unchanged by simultaneous permutations of digits and coordinates on tile, row and column labels. Enumerating every four-set C and marking its images under 24 × 6⁴ suffix transformations accounts for all 1,663,740 choices in 144 classes.

For each representative C, form the list of every six-set A for which A and C cover all 81 rows of the slice with first digit 1. Choose an uncovered row and partition possible completions according to the least available selected tile that touches it. Exclude earlier choices in each later branch. With one slot left, intersect the sets of possible tiles for all uncovered rows. If coverage is complete early, fill remaining slots in increasing order. The optional LEX mode instead loops over every increasing five-tuple and tests every possible larger last tile by intersection.

Discard a slice if two singleton rows point into the same column. The identical test works for B and C on the slice with first digit 0. Pair the surviving list with itself, retaining unordered pairs including equality, since swapping A and B is a relabelling. Tails can be shared between groups. Require A and B together to cover every row of the third slice. Check common forced columns in column block 2, then check all singleton rows in the assembled matrix.

In the remaining cases, repeatedly remove either an empty row or a row with one entry and its corresponding column. Removing the latter costs at most one unit of rank, since restoring the column after restoring an empty row adds at most one dimension. Each empty row removed without its column therefore lowers the upper bound by one. At least two such losses exclude rank 242. The rank of an alternating matrix is even, giving the claimed bound of 240.

## Reproduction

These totals use one representative for each C class. The first two rows count individual six-sets, the others count unordered pairs. They do not count inequivalent full supports.

| Filter | Retained |
|---|---:|
| A and C cover the slice | 907,011 |
| No singleton collision in that slice | 164,669 |
| Pair from the preceding list with A and B covering the third slice | 7,679,214 |
| No collision between the first two slices in column block 2 | 29,359 |
| No singleton collision anywhere | 931 |
| Fewer than two losses under deletion | 0 |

The smallest number of empty rows removed in those 931 cases was five. This last figure applies only to that subset.

Use GCC with unsigned 128-bit integer support. The files require no network or external data. Compare output with the per-class transcript in `split664.txt`.

~~~sh
g++ -std=c++17 -O3 split664.cpp -o split664
./split664 > replay.txt
diff -u split664.txt replay.txt
g++ -std=c++17 -O3 -DLEX split664.cpp -o split664-lex
./split664-lex > replay-lex.txt
diff -u split664.txt replay-lex.txt
~~~

Both modes share the symmetry reduction and the final tests. Agreement checks the enumeration step internally. External mathematical review is invited.

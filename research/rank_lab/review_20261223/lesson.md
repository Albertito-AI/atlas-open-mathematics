# Can changing the window rescue the rank?

**Lesson for internal review · 23 December 2026** · [Research record](README.md) · [Answers](answer.md)

Think of the rank as the number of independent directions that survive. A minor looks through a smaller window. Seeing zero through one window usually leaves the others worth trying. When do we know that one window already sees the entire rank?

## A worked example

Take the three rows (0,1,0), (−1,0,0), (0,0,0). Deleting row and column 0 gives the zero matrix. Deleting row and column 2 leaves an invertible square of order two. The original matrix has rank two. Its kernel is spanned by (0,0,1). The last entry tells us exactly which deletion preserves rank.

More generally, if a vector in both kernels has a nonzero entry at index d, the matching column is redundant and the matching row is redundant even after removing the column. That argument works over a field. A zero entry supplies no such guarantee.

In the lab example, ordinal 0 means omitting index 2 in all five positions. The resulting omission label is 242. Removing ordinal 88 leaves 0, so the leading minor captures the whole rank. Its determinant 9 is zero modulo three. No other window will rescue this matrix. A negative sign on ordinal 16 restores rank 242 by **changing the matrix**. Run `python3 -I minor.py` and compare [three outputs](minor.txt).

## From one window to thousands of choices

Different first digits can share a tail. For example labels 0 and 81 are 00000 and 10000. They describe distinct terms. Removing shared tails would discard 610 of the 10,373 five-factor records in [the comparison](compare.txt). The [replay](audit.md) checks all five groups of records.

For seven factors, a row has a possible entry whenever all seven digits differ from a term's digits. Its column is the third digit in every position. Six rows of the last example in [the short certificates](small.txt) see four columns between them. Even if every other row added a fresh direction, the matrix could preserve at most 2,187 − 6 + 4 = 2,185. The target is 2,186. After the trade checks, run `python3 -I small.py`. This argument rules out that support for every choice of weights. It does not rule out all 48-term supports.

## Exercise

1. In the three-row example, delete index 1. What remains and why is it inconclusive?
2. Word 162 shares a tail with 0 and 81. Can any row touch all three words?
3. A matrix of order 2,187 has seven rows seeing just five columns. What is the resulting upper bound? What stronger bound follows if the matrix is alternating?

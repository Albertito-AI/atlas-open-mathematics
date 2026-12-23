# Two fixed digits give a seven-factor lower bound of thirty

**Tan Rank Lab · 15 December 2026 · Working argument for review**

Take sevenfold Kronecker products of the three elementary alternating matrices of order three, each specified by its omitted digit. Combine identical terms and discard zero coefficients. Over any field, if a weighted sum of these products has ordinary rank 2,186, then at least **30 distinct terms** occur.

We use only the [four-digit classification](../ordered16/slice.md) in the lab's hand proof. A word touches a row when they differ everywhere. The corresponding column takes the third symbol in every coordinate. A full cover touches every row. A permutation of coordinates or any independent renaming of symbols preserves these rules.

## The role of the null vector

Write s for the number of terms. On the seven-digit words t place the coefficient of t multiplied by (−1) to the sum of its digits, with zero elsewhere. This vector is in the left and right kernels. Indeed, as in section 5 of the [working paper](../dec15/Paper.md), in the matrix-vector product at a row r, the summand for a term t and column c is the product of the two signed coefficients times the seven permutation signs of (rᵢ,cᵢ,tᵢ). Interchanging t and c negates it. No touching pair has t = c, and the cancellation works also in characteristic two.

Each term has rank 128, so s ≥ 18 by rank subadditivity. At rank 2,186 the left kernel is one-dimensional, spanned by this vector with s nonzero entries. Thus every row is nonempty and no pair of rows can be dependent.

## Five free digits

Fix any two row coordinates and their digits. Each term surviving this choice leaves a five-digit tail. These tails must form a full cover. At least eight distinct words are needed for a full four-digit cover by the earlier hand proof. In each of the three single-coordinate slices of a five-digit cover the survivors must therefore number at least eight. Each word survives twice, so at least twelve words are needed.

Suppose exactly twelve terms survive in the original two-coordinate slice. Their five-digit tails must all be distinct. In any of the five positions each symbol occurs four times, because deleting any symbol must leave eight words. Write the terms as 0A, 1B, 2C according to the first of the five digits. Any two groups together, after dropping their initial digits, form a full eight-word cover. Up to relabelling, take A ∪ B to be the classified array H

    0101   0110   0222   1122   1201   1210   2000   2011.

No two of the twelve five-digit words agree in three or more positions. Otherwise choose a coordinate in which they differ, fix the row to the third symbol there, and obtain two words in a copy of H agreeing in at least three places. Inspection rules this out.

## A short classification

Join two words of H when they agree in two positions. The edges form a cycle 0101, 0110, 1210, 1201, 0101 and the two separate edges 0222 to 1122 and 2000 to 2011. Each edge joins A to B because the members of one group already agree in the initial digit.

Every choice of sides for these three components is equivalent. Swapping 0 with 1 in the first position and 1 with 2 in the second simultaneously exchanges sides on the cycle and the first separate edge. Swapping 0 with 1 in both final positions exchanges sides on the cycle and the second separate edge. Interchanging A and B exchanges sides on all three components. These three operations generate all eight choices. We may take

    A = {0101, 0222, 1210, 2000}
    B = {0110, 1122, 1201, 2011}.

Now join pairs agreeing in zero or two places. In H these edges form two disjoint complete graphs of size four. Each of A and B induces two disjoint edges. In the copy of H on A ∪ C, the two edges of A must therefore lie in separate complete graphs. Each member of C agrees in exactly one place with exactly two members of A. The same applies to B.

For ease of checking, the following table lists every possible four-digit suffix after eliminating those that agree in at least three places with a member of H. For each remaining candidate, count how many members of A, then B, agree with it in exactly one place.

| Counts in A, B | Possible suffixes |
|---|---|
| 0, 0 | 0200, 0211, 1100, 1111, 2022 |
| 0, 4 | 0002, 2220 |
| 1, 3 | 0021, 1020, 2102, 2212 |
| 2, 2 | 0020, 1012, 2121, 2202 |
| 3, 1 | 0012, 1002, 2120, 2221 |
| 4, 0 | 1021, 2112 |

Only the row with counts 2, 2 survives. Since C has size four it is determined.

## Six terms and four possible column prefixes

Number six of the resulting five-digit terms in this order

    1 = 00101    2 = 01210    3 = 11122
    4 = 12011    5 = 20020    6 = 22202.

For each pair i, j the table gives two rows. Among the twelve terms only i touches the first row and only j touches the second. Both yield the displayed column. These entries can be checked by comparing digits in the twelve words 0A, 1B, 2C.

| i, j | First row | Second row | Common column |
|---|---|---|---|
| 1, 2 | 21210 | 20101 | 12022 |
| 1, 3 | 11022 | 00001 | 22210 |
| 1, 4 | 12012 | 00102 | 21220 |
| 1, 5 | 21020 | 01101 | 12212 |
| 1, 6 | 22212 | 00111 | 11020 |
| 2, 3 | 12122 | 02210 | 20001 |
| 2, 4 | 12021 | 01220 | 20102 |
| 2, 5 | 20021 | 01211 | 12102 |
| 2, 6 | 22102 | 01110 | 10021 |
| 3, 4 | 02011 | 01122 | 20200 |
| 3, 5 | 20000 | 11102 | 02211 |
| 3, 6 | 22200 | 11120 | 00011 |
| 4, 5 | 20220 | 12211 | 01102 |
| 4, 6 | 20202 | 10011 | 01120 |
| 5, 6 | 12202 | 10020 | 01111 |

Restore the two fixed row digits. Each term prescribes a single column prefix there. Only four prefixes are possible, since each fixed coordinate admits two choices. Two of the six terms must have the same prefix. Their two rows in the table would then both be supported solely in the very same full column. This contradicts pairwise row independence.

Thus each of the nine slices obtained by fixing two row digits needs at least 13 terms. Each term survives four times. Consequently 4s ≥ 9 × 13 = 117 and **s ≥ 30**.

Equality would give two further tests. A one-coordinate slice needs at least 20 survivors because its three subdivisions along a second coordinate need at least 13 each, counting each survivor twice. At s = 30 each coordinate must therefore have omission frequencies 10, 10, 10. For any two coordinates let m be the number of terms with the prescribed pair of omitted digits. Exactly 30 − 10 − 10 + m terms survive when those digits are fixed in the row. Hence m ≥ 3. As each margin sums to ten, the 3 × 3 table of pair frequencies must consist of threes with an extra one in each row and each column.

This bound leaves attainability, the general minimum and historical priority open. It uses the fixed elementary basis and ordinary matrix rank throughout. No external review is assumed.

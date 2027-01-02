# How can 49 terms carry 2,186 independent directions?

**Tan Rank Lab · Seven factors · Review supplement · 15 December 2026, Singapore**

Can we save a term in the [50-term construction](../seven_factors/README.md)? Yes. Two different lists of 49 terms each work over **every field**. For each list we may need to choose a sign to suit the field. The minimum remains open.

## Read the lists

Number words of seven ternary digits from 0 to 2,186, most significant digit first. Keep leading zeros. Each digit tells us which index to omit. For the remaining two indices $i<j$, take the matrix $E_{ij}-E_{ji}$, where $E_{ij}$ has a single one at row $i$, column $j$. A word specifies the Kronecker product of its seven matrices. We count distinct words with nonzero coefficients in this fixed basis.

**List A**

~~~text
1 21 38 69 135 193 215 274 337 342
350 368 468 576 643 656 670 719 764 900
918 967 1052 1061 1116 1138 1233 1241 1242 1264
1309 1358 1368 1444 1458 1498 1543 1583 1619 1737
1773 1777 1822 1863 1880 1921 2006 2151 2159
~~~

**List B**

~~~text
11 25 139 190 234 249 311 344 387 445
529 540 633 655 672 698 777 789 825 857
949 968 1051 1084 1086 1097 1137 1190 1225 1247
1286 1366 1413 1463 1511 1539 1630 1653 1750 1766
1796 1834 1857 1983 2032 2099 2113 2128 2135
~~~

## Why two determinants settle each case

Every product has zero diagonal and transposing it reverses its sign seven times. Thus any sum is alternating, even in characteristic two. Alternating rank is even, so the largest possible rank in order 2,187 is 2,186.

Sum all 49 products with coefficient $+1$. Delete row and column $d$ from the completed sum. Repeat after changing just the coefficient of word $d$ to $-1$. Keep that word in both sums. The table gives the **positive square roots** of the resulting integer determinants.

| List | $d$ | All positive | One sign reversed |
|---|---:|---:|---:|
| A | 1 | 7655847734368162446403619271 | 6159632830654123881932851721 |
| B | 11 | 374270823 | 231667991 |

In each row the two determinants have greatest common divisor one. In characteristic zero either minor survives. In prime characteristic $p$, use the first unless $p$ divides it. In that case the second survives. In characteristic two both choices coincide and the determinants are odd. A surviving minor witnesses 2,186 independent directions, attaining the ceiling.

## Verify by two routes

From this directory run the following with Python 3.10 or later. No packages, input files or network are needed.

~~~sh
python3 -I determinant.py
python3 -I replay.py
~~~

1. [Integer calculation](determinant.py) · [Output](determinant.txt). Word $t$ touches row $r$ precisely when all seven digits differ. The column takes the third digit in each position. Each row digit exceeding its column digit reverses the sign. The program removes unit pivots by row operations, tracking determinant magnitude, then uses fraction-free Bareiss elimination with exact division checks.
2. [Rational calculation](replay.py) · [Output](replay.txt). Expand the Kronecker products directly. A pivot pair with off-diagonal entry $z$ contributes $z^2$ to the determinant. Eliminate its rows and columns by the Schur complement and repeat with exact fractions. The program also checks full-matrix binary rank. Both programs check the four integers, both gcds and small controls.

## How the lists arose

[A search](search49.py) · [Output](search49.txt). Start from the [earlier five-digit base](../seven_factors/search50.py), already reduced to 16 words. Delete 195, 133 and 195 respectively in three copies. Permute coordinates and rename digits, then append 00, 11 and 22 respectively. Add words 1, 21, 38 and 69. We fixed the first copy and constrained the other two by four anchor images each. Of 48 × 48 pairs, 18 survived the empty-row and singleton-collision screens. One attained binary rank 2,186. This family was selected after exploratory searches.

[B search](refine.cpp) · [Output](refine.txt). Starting from an explicit earlier near miss of binary rank 2,184, replace one word at a time. Removing forced pairs guides the search. Full binary elimination confirms success. The seeded walk examined 31,438 candidates passing the screens here. Floating-point choices may vary across systems. This optional replay covers the final search stage.

~~~sh
g++ -O3 -std=c++17 refine.cpp -o refine && ./refine
~~~

## Why start afresh?

Can a 49-word solution keep at least 47 words from the [published 50](../seven_factors/search50.txt)? Run `python3 -I compress50.py`. The [enumeration](compress50.py) groups candidates by their exact intersection with the original list. Deleting one word or exchanging two for one always leaves gaps. For each of 19,600 triples removed, one new word must touch the first gap. Intersect the choices for every remaining gap to find all possible second words. Count unordered pairs once.

Only [six covers](compress50.txt) survive. Every one has two rows whose only nonzero entries lie in the same column. For example, replacing 22, 31 and 859 with 4 and 130 forces rows 704 and 1604 into column 1023. These rows are dependent for all nonzero weights. Their dependence gives a left null vector supported on two rows, independent of the [one supported on all 49 terms](../seven_factors/seven_short.md). Thus none reaches rank 2,186.

## Can we save another term?

The [kernel argument](../seven_factors/seven_short.md) excludes empty rows and dependent row pairs at the target rank. For A, [remove any two words](trade49.py). In all [1,176 cases](trade49.txt), the uncovered rows display all three digits in at least one coordinate. Any replacement shares a digit with some uncovered row. Thus no single word repairs the loss, even with new weights. Larger changes remain possible.

**Try it.** Can one word cover the two-digit rows 00, 11 and 22? What changes if 22 becomes 10?

**Answer.** The first coordinate already excludes every digit in the first problem. In the second, the word 22 differs everywhere from all three rows. Coverage alone still leaves rank to check.

## Evidence and open questions

The earlier proposed exclusion still gives 32 as the working lower bound, conditional on its finite reductions. A [further necessary condition at 32](../seven_factors/frequency.md) specifies all pair frequencies. It leaves the balanced case unresolved. Under the hypotheses of the [proposed lift](../seven_factors/lift.md), substituting 49 in place of 50 gives the successive upper bounds 149 and 449 at nine and eleven factors. Those extensions assume an infinite field of characteristic other than two.

**Verification.** The exact certificates, searches and local obstructions were replayed on Linux with CPython 3.12.16 and GNU C++ 14.2.0 using one process per command, a two-minute limit, no external services and no spending. The replay commands and inputs are given above. **Novelty.** The savings refer to our earlier construction. Priority is unresolved. **Publication.** Working supplement for review, separate from the archived edition.

Albert Tan Sin Hon directs the programme. OpenAI Codex developed the searches, arguments, code and lessons and conducted internal checks. External peer review and historical priority remain unresolved. See [credit and rights](../RIGHTS.md).

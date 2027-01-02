# Sixteen terms with digit counts 6, 5, 5 in every coordinate

**Tan Rank Lab · Computational argument for scrutiny**

This verifier handles the case of **exactly sixteen** fixed elementary tiles for which each of the five omitted-digit coordinates has multiplicities 6, 5, 5, in any order. Other sixteen-term multiplicities need separate arguments. The proposed conclusion in this case is ordinary rank at most 240 over every field.

## Why every row must be covered

For a digit a, use the elementary alternating 3 by 3 matrix B(a) omitting a with positive entry above the diagonal. Let ε(i,j,k) be the sign of the permutation of 0,1,2 given by (i,j,k), or zero when digits repeat. Then B(a) at (r,x) is (−1)ᵃ ε(r,x,a).

Extend the nonzero tile coefficients c(t) by zero to all 243 words. Set v(t) = (−1) raised to the sum of the digits of t, times c(t). An entry of the five-factor sum M at row r and column x is

    M(r,x) = sum over t of v(t) times the product over j of ε(rⱼ,xⱼ,tⱼ).

Thus the sum for (Mv)(r) cancels in pairs on exchanging x with t, because there are five factors and terms with x = t are zero. The cancellation is valid in characteristic two as well. Since M is alternating, v is also a left null vector. This vector has exactly sixteen nonzero entries.

If M has rank 242, its left null space is one-dimensional. A zero row would yield a left null vector supported on one index. Two rows with only one entry apiece in the same column would yield a left null vector supported on two indices. Each contradicts that dimension. This is why the verifier rejects even one missing row or one repeated singleton column. This stronger argument uses the signed structure of M.

## Exhaustive enumeration

1. Relabel first-coordinate digits so that tiles with initial digits 0, 1 and 2 have suffix sets A, B and C of sizes 5, 6 and 5 respectively. Distinctness is required within each suffix set. Different sets may overlap.
2. The remaining four positions admit 24 coordinate permutations and 6⁴ independent permutations of the three digits. Each transformation preserves the occurrence of the pattern 6, 5, 5 and preserves the incidences under the same relabelling of rows and columns. The verifier marks every image of the first unseen C and continues until all 25,621,596 five-subsets have been marked. Its marks use the index of a sorted five-subset c₁ through c₅ given by the sum of choose(cⱼ,j), in zero-based colexicographic order. This counts smaller subsets recursively by their largest differing element. The enumeration has 1,245 representatives.
3. Fix C. In the rows with first digit 1 only A and C contribute, and they contribute to separate column blocks. Likewise B and C contribute on the rows beginning in 0. Generate all A for which A+C covers all 81 suffix rows. Then reject a repeated singleton column within this slice. If no A remains, move to the next C. Otherwise repeat for B+C.
4. To generate the choices in step 3, take the first still uncovered row and branch over the available tiles touching it. On each branch remove the chosen tile and the earlier tiles tried at this node from the available pool. Every valid completion uses at least one available tile touching that row and is assigned to the branch of its least such tile. No tile of that completion is excluded by this choice. When the last slot is reached a tile must cover all remaining gaps. If coverage is already complete, take the remaining tiles in increasing order. This includes all possibilities once. The coverage relation is symmetric in the row word and tile word, so the same bit masks serve both directions.
5. Pair A and B, requiring A+B to cover all rows beginning in 2. Require 6, 5, 5 in each suffix position. The verifier packs the twelve digit counts as base-32 digits, which cannot carry since there are only sixteen terms. It then checks repeated singleton columns within the A+B slice and finally across the full matrix.
6. Any nonzero minor of order 242 requires 242 entries in distinct rows and columns. For the surviving cases, an augmenting-path matching algorithm finds an upper bound by producing a deficient row set. Begin with all unmatched rows and add the matched row of every neighbouring column until the set stops growing. The verifier recalculates its entire column neighbourhood. The difference between row and column counts is the certified loss, checked against the number of unmatched rows. A loss of two or more rules out rank 242 even without using the kernel formula again.

## Counts

Totals use one C per class. They count choices under that convention. Additional symmetries of full supports are possible.

| Stage | Retained choices |
|---|---:|
| A+C covers all 81 rows | 693,506 |
| No repeated singleton in A+C | 136,154 |
| B+C covers all 81 rows, for C with at least one retained A | 129,648,476 |
| No repeated singleton in B+C | 36,824,633 |
| A+B covers all 81 rows and the remaining digit counts fit | 1,658,588 |
| No repeated singleton in A+B | 831,179 |
| No repeated singleton globally | 8,082 |
| Matching size at least 242 | 0 |

The least certified loss in the final 8,082 cases was five, giving a maximum matching size of 238 **within those cases**. Earlier rejections use the kernel argument. All cases rule out rank 242, and alternating rank is even, giving the claimed uniform bound of 240. There is no assertion of attainability of rank 240.

## Replay

Use GNU C++17 with unsigned 128-bit integer support. Keep assertions enabled. The OpenMP flag uses two worker threads. Omitting it gives a serial run.

~~~sh
g++ -std=c++17 -O3 -fopenmp sixteen655.cpp -o check655
./check655 > rebuilt655.txt
diff -u sixteen655.txt rebuilt655.txt
~~~

Each line of the transcript gives the representative, its class size, the eight counts and the minimum final loss for that representative. The placeholder 244 in the last column indicates that no case reached the matching stage.

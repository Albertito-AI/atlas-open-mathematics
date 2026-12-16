# Fifteen terms with all digit counts equal

**Tan Rank Lab · Computational argument for scrutiny**

We test a set of 15 distinct omission words in the five-coordinate ternary problem. In this part, each of the three digits occurs exactly five times in each coordinate. The proposed exclusion concerns the fixed elementary basis and holds for arbitrary coefficients over any field. The other distributions of digits require separate arguments.

## A necessary condition

Number omission words, rows and columns from 0 to 242 in base three. A tile touches a row if and only if the two words differ in every digit. Its column is the word completing the three distinct digits in each position. In integer notation its index is 363 minus the row and tile indices.

For any row group, count rows touched by no tiles. Then for each column that is the only possible choice for m rows, with m ≥ 1, add m−1. Call the sum the loss. The row rank of that group is at most its size minus its loss. The row groups have disjoint row indices, so their losses add as lower bounds on the loss of rank, even if they use overlapping columns. Rank 242 therefore requires a total loss of at most one. The same reasoning bounds the size of any matching between rows and columns.

## Why the search covers the balanced case

1. Split the 15 words by first digit into suffix sets A, B and C of size five. Within each set the four-digit suffixes must be distinct. Different sets may overlap or coincide.
2. Relabel the four remaining coordinates and their digits independently. Every such transformation preserves the incidence rule, the balance condition and the loss test. The verifier enumerates all 24 × 6⁴ = 31,104 transformations. It takes the first unseen C, marks all its images and repeats. There are 1,245 classes of C. Their sizes sum to 25,621,596, the number of ways of choosing five out of 81. The index of a sorted five-subset with entries c₁ through c₅ is the sum of the binomial coefficients choose(cⱼ, j). This counts the subsets before it when ordered by largest differing element, by first counting subsets with smaller maximum and then proceeding recursively.
3. For each representative C, try every one of the 25,621,596 choices of A. The 81 rows beginning in digit 1 use only A and C, in separate column blocks. Their suffixes must leave at most one row untouched. A mask of 81 bits tests coverage. Then calculate the loss on this slice. Only loss zero or one can survive. The same list works for B, because the slice starting with digit 0 uses B and C.
4. Join A and B by requiring their digit counts plus those of C to equal five in every suffix position and digit. The program represents these 12 counts as base-16 digits. Even three sets together contribute at most 15 to any digit, so there is no carry. Seeking the integer difference target minus counts of A and C finds every balanced B. Retain unordered pairs including equality, since A and B can be exchanged by interchanging first-digit labels 0 and 1.
5. The remaining 81 rows begin with digit 2 and use A and B. Check that the three slice losses sum to at most one. Recalculate the loss on all 243 rows together to account for repeated columns across slices.
6. For each remaining support, take two rows with multiple available columns, all of which are also sole columns of singleton rows. Add one such singleton row per distinct column in their union. The resulting row set has two more rows than available columns, excluding rank 242. The verifier prints the words, rows and columns of each such witness. It exits unsuccessfully if any surviving support lacks a witness.

## Reproducible counts

These are counts for the representative C sets. They do not count inequivalent full supports.

| Stage | Cases |
|---|---:|
| A+C covers at least 80 rows | 12,246,076 |
| A+C loss at most one | 2,632,647 |
| Of those, A+C loss zero | 136,154 |
| Unordered balanced joins | 16,748,662 |
| Total loss over the three separate slices at most one | 1,237 |
| Whole-matrix singleton loss at most one | 11 |
| No exclusion witness found | 0 |

The additional Python check reconstructs the 11 short witnesses directly using ternary tuples. In each of those cases it also finds a matching of size 231 and a set of 51 rows confined to 39 columns. This sharper numerical bound applies only to those final cases. The overall conclusion is that every balanced 15-term support has matching size at most 241. Evenness of alternating rank gives ordinary rank at most 240.

## Replay

Run in the folder containing the three accompanying files. GNU C++17 with unsigned 128-bit integers and Python 3.10 or later suffice. The optional OpenMP flag uses two worker threads. Without the flag the same work runs serially. Do not disable assertions.

~~~sh
g++ -std=c++17 -O3 -fopenmp balanced.cpp -o balanced-check
./balanced-check > rebuilt.txt
diff -u balanced.txt rebuilt.txt
python3 check_balanced.py
~~~

The final two totals before the certificates give counts with and without the C orbit weights. The last column on a representative line is the smallest whole-matrix singleton loss among its cases passing the three separate slice tests. A value of 244 means that none reached this stage. The Python check validates the recorded short witnesses. It does not replace the C++ enumeration.

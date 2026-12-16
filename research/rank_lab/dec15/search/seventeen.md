# Seventeen terms suffice in the five-factor problem

**Tan Rank Lab · 15 December 2026 · Albert Tan Sin Hon, project director and publisher**

Two finite constructions in the fixed elementary basis have rank 242. In each construction every nonzero choice of the seventeen coefficients works over every field. Both examples can be checked by repeatedly finding a row with one remaining nonzero entry. This establishes an upper bound. Optimality and priority remain open.

## Exact statement

Index rows, columns and tile ordinals from 0 to 242. Write each index as a five-digit ternary word, most significant digit first. The three elementary matrices are

    A(0) = E(0,1) − E(1,0)
    A(1) = E(0,2) − E(2,0)
    A(2) = E(1,2) − E(2,1).

For each ordinal t take the Kronecker product K(t) of the five matrices specified by its digits in order. The omitted-digit label of tile t is 242−t. The numbers below use pair ordinals.

Choose either support.

    S1 = 0 40 58 65 69 91 93 101 111 115 161 187 199 204 212 224 235
    S2 = 0 11 33 44 46 93 112 143 144 158 160 170 178 180 203 220 237

Form the sum of c(t) K(t) for t in the chosen support. Delete the last row and column, both numbered 242. The determinant of the resulting square matrix is the product of c(t) raised to the respective powers below, in the displayed order.

    S1 powers = 28 12 18 12 12 12 12 16 14 10 16 14 4 16 24 12 10
    S2 powers = 18 14 10 18 22 10 18 10 14 12 16 14 12 14 12 12 16

These two supports cannot be transformed into each other by permuting coordinates and renaming digits within each coordinate. In S1 two coordinates have multiplicities 7, 5, 5. Every coordinate in S2 has multiplicities 6, 6, 5.

## Why the certificate works

In any position of a tile, each row digit and column digit together determine the unique possible pair or rule out the position. Different tiles therefore cannot contribute at the same position. Each nonzero entry is a single coefficient with a sign. The five-fold product is alternating, including in characteristic two where its diagonal is still zero.

Suppose row i in the current principal submatrix has only one neighbour j. Move i and j to the first two positions by the same permutation of rows and columns, preserving the determinant. The first row begins with 0 and a, followed by zeros. Its first column begins with 0 and −a, followed by zeros. Expanding along the first row and then the surviving first column gives a² times the determinant left after removing i and j. Thus this step contributes exactly c(t)² for the unique tile t at (i,j).

Repeat with the lowest eligible i at each step. For S1 the first pair is (4,117), supplied by tile 0. The transcript in `seventeen.txt` gives all 121 pairs for each support. No rows remain, and the empty determinant is 1. Multiplying the factors gives the stated formulas. In particular, taking every coefficient equal to 1 gives determinant 1. Since the ambient alternating matrix has odd order 243, its rank is at most 242. The nonzero minor gives equality.

## Reproduce the result

Run `python3 seventeen.py` with Python 3.10 or later. It constructs every tile from the three pairs, verifies skew symmetry and disjoint positions, and checks each forced pair directly. Compare the output to `seventeen.txt`. No search, third-party library or network is required. A separate integer Bareiss computation also returned 1 for both all-positive minors.

## Discovery record

OpenAI Codex generated the supports and the finite checks for Tan Rank Lab. These are internal computations. The two searches used the same binary rank routine. The integer determinant calculation and the forced-pair check are distinct verification methods.

The optional `search17.cpp` reproduces the exploratory method. It optimises ordinary rank over the field of two elements, with penalties for uncovered and low-degree rows. The second variant additionally penalises isolated support vertices, unbalanced coordinate counts and repeated forced columns. Moves replace a tile, change one digit or exchange digits between two tiles. Trials start alternately from a shuffled subset of the earlier 21-term construction, a random subset and the current best. Each run permits at most 500 restarts. A success stops the run. The score, temperature schedule and acceptance rule are in the source.

| Run | Terms | Seed | Proposals per restart | Proposals through first success or limit | Best binary rank |
|---|---:|---:|---:|---:|---:|
| 1 | 17 | 18354 | 40,000 | 15,919,266 | 242 |
| 2 | 17 | 789 | 13,000 | 2,924,862 | 242 |
| 3 | 16 | 1179 | 40,000 | 20,000,000 | 238 |
| 4 | 16 | 1740 | 13,000 | 6,500,000 | 238 |

Proposals count rejected and repeated moves. They are not distinct supports. The two 16-term runs do not exclude a 16-term solution. A binary rank below 242 also leaves open a higher rank over another field.

Use a C++17 compiler with GNU builtins. The original environment used GCC 14.2 and its standard library on x86-64.

~~~sh
g++ -std=c++17 -O3 -march=native search17.cpp -o search17
./search17 1
./search17 2
~~~

The first run returned raw ordinals 226 82 31 190 92 84 129 203 76 178 242 152 195 133 60 18 56. The second returned 194 207 104 57 49 91 88 199 73 81 134 65 150 41 241 177 170. Each support is normalised by subtracting the smallest ordinal's digit vector coordinate by coordinate modulo three and sorting. This relabels the pairs. The normalised supports are checked afresh in the fixed basis. Shuffle implementations and floating-point arithmetic can change the search trajectory across systems. The certificates do not depend on reproducing that trajectory.

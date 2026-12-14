# Why twelve tiles cannot reach rank 242

*Tan Rank Lab · A finite argument for independent review*

The [21-tile calculation](recheck.py) raises a question. How many **nonzero coefficients in the fixed elementary basis** are necessary to reach rank 242 on five copies of size three? The following argument gives a lower bound of **13**. It leaves a gap between 13 and 21. It places no lower bound on the number of arbitrary products of alternating matrices needed to express a general tensor.

## From rows to small covers

Order the elementary alternating matrices by their index pairs 01, 02, 12. Number them 0, 1, 2, so that matrix $a$ omits the digit $2-a$. A tile $t$ is the Kronecker product indexed by a word of length $m$ over these three numbers. It touches row $r$ if $r_i+t_i$ differs from 2 at every position. In that row the tile has exactly one nonzero entry, in the column obtained by swapping each row digit with the other member of its pair.

A sum of tiles on five copies has 243 rows. Rank at least 242 requires that the tiles together touch all but at most one row. Let $b_m$ be the minimum number of tiles needed just to touch all but at most one row on $m$ copies. On two copies a tile touches a two-by-two square in the three-by-three board. Any two such squares meet, so two tiles touch at most seven of the nine rows. Thus $b_2$ is at least 3.

Fix the first row digit in turn and erase the first digit of each surviving tile. Each of the three resulting boards must miss at most one row. Each tile survives in exactly two boards. Hence $2b_m$ is at least $3b_{m-1}$. The resulting lower bounds for three, four and five copies are 5, 8 and 12. To improve 12, we must examine the case of equality.

## Enumerating the case of equality

For clarity, label each slice by the **first tile digit that it excludes**. Slice 0 fixes the row digit 2, slice 1 fixes 1 and slice 2 fixes 0. For a family of tiles let $P_i$ be the set of tails of tiles beginning with digit $i$. The three projected families are $P_1 \cup P_2$, $P_0 \cup P_2$ and $P_0 \cup P_1$. Different first digits can give identical tails. Counting distinct tails therefore matters.

**Three copies.** Enumerate the 80,730 five-element subsets of the 27 tiles. Exactly 54 touch every row. Only complete covers enter the next step.

**Four copies.** Suppose eight tiles touch every row. At most three tiles can begin with any one digit, because each slice needs at least five surviving tiles. The three first-digit frequencies are 3, 3, 2 in some order. Put the pair in group 2 for now. Slices 0 and 1 each contain exactly five survivors and every tail within either slice is distinct. A repetition would leave four or fewer distinct tails, contradicting the bound on $b_3$.

Choose those two projected covers $A$ and $B$ from the list of 54, allowing an ordered pair with repetition. The set $C=P_2$ must be a two-element subset of their intersection. Try **every such subset**, since two different groups could share an additional tail. With $A=P_0\cup C$ and $B=P_1\cup C$, recover $P_0=A\setminus C$ and $P_1=B\setminus C$. Keep the result if their union touches all 27 rows in the third slice. Rotate first digits to put the pair in each possible group. This gives 972 distinct complete covers.

**Five copies.** Suppose twelve tiles touch at least 242 rows. Each slice needs eight survivors, so at most four tiles begin with any one digit. All three frequencies must equal four. At least two slices must be complete, since only one row can be missing. Take these to be slices 0 and 1. A permutation of first digits simply permutes row and column labels, with possible changes of sign that do not affect support. The two slices again have no repeated tails, since seven distinct tails would contradict the bound on $b_4$.

Choose $A$ and $B$ from the 972 complete covers and enumerate every four-element subset $C$ of the intersection. Reconstruct the three groups as before, retaining cases where the third slice touches at least 80 of its 81 rows. The order of $A$ and $B$ can be exchanged by swapping first digits. Equal sets would leave only four distinct tails in the third slice. Consequently it suffices to examine unordered pairs of distinct covers. The calculation retains **3,888 cases** under that convention. This count describes the enumeration and does not count equivalence classes under every symmetry.

## The remaining obstruction

In **every** retained case 132 rows have only one possible nonzero column each. Across those rows only 96 distinct columns occur. Their combined rank is at most 96. Even allowing all other rows to be independent gives a bound of $96 + (243-132) = 207$, strictly below 242. This proves the asserted exclusion without any restriction on the nonzero weights.

A second check uses maximum matching on the bipartite graph of rows and columns. A nonzero minor of order $k$ requires a nonzero permutation term in its determinant and therefore $k$ disjoint row-column pairs. Each of the 3,888 graphs has matching size 192. This strengthens the obstruction on those supports. Matching alone need not determine their actual rank.

## Replay and challenge

Use Python 3.10 or later. From the directory containing [twelve_bound.py](twelve_bound.py) and [recheck.py](recheck.py), run the following commands.

~~~sh
python3 -B twelve_bound.py
python3 -B recheck.py
~~~

The [lower-bound replay](twelve_bound.txt) records all three enumeration counts and the two obstructions. The second command verifies a 21-term construction with a principal minor of determinant one. A useful independent check would reconstruct the covers directly from the omitted digits and test the 132 singleton rows before using any matching routine.

Albert Tan Sin Hon directs and publishes Tan Rank Lab. OpenAI Codex developed this argument, enumeration and exposition for review. The bounds concern a fixed basis. Historical priority and external mathematical review remain open.

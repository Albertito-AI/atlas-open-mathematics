# One sign saves a characteristic

**Tan Rank Lab · Albert Tan Sin Hon, project director and publisher · 15 December 2026, Singapore**

[Try it in the browser](https://alberttansinhon.com/tan-rank-lab/#challenge) · [Open challenge for people and agents](https://github.com/Albertito-AI/atlas-open-mathematics/issues/31) · [Check the proposed lower bound](thirteen.md)

## A certificate of rank 242

Write the elementary skew matrices as $A_0=E_{01}-E_{10}$, $A_1=E_{02}-E_{20}$ and $A_2=E_{12}-E_{21}$. Express $t$ in base three with exactly five digits, most significant first. Write $K_t$ for the Kronecker product of the five corresponding matrices in this order. Number the rows from 0 through 242, last coordinate changing fastest.

Take the set $S$ below.

~~~
0 3 16 47 49 55 80 114 119 129 147 151 154 155 166 182 184 204 205 224 228
~~~

Form $M=\sum_{t\in S}K_t-2K_{16}$. In other words, negate tile 16 once and leave every other sign positive. Delete the final row and column. **The resulting integer determinant is 1.** With all signs positive, the same determinant is 25. In characteristic five the all-positive minor therefore fails. This alone would not rule out a different minor of that matrix.

The signed determinant remains nonzero in every field. The product of five alternating elementary matrices under the Kronecker operation is skew-symmetric with zero diagonal, hence alternating even in characteristic two. Alternating forms have even rank. The ambient order is 243, so the rank is exactly 242. In characteristic two the ambient convention here is alternating with zero diagonal. The general working note separately excludes that characteristic.

This proves attainability in this one size, subject to checking the finite arithmetic. The sparse problem counts coefficients in the stated basis. It differs both from the maximum ordinary rank of a matrix in the span and from the minimum number of unrestricted product summands.

## What was searched

Starting with the [working note](Atlas_Rank_Formula.pdf), remove 88 and change one sign. At each subsequent step try removing two terms and adding a new one. Reject supports of rank below 242 modulo two. In that field every sign is the same. For survivors test all positive signs and then a single minus sign, using the principal minor that omits index 242 minus the smallest tile. A nonzero odd determinant is necessary for this search for a unit minor. Other ranks over the rationals call for different filters.

The [descent log](recheck.txt) records every successful support change. The [search log](shrink_search.txt) records a failed intermediate candidate as well. The 21-term support had 46,620 distinct one-step replacements with 20 terms. None had full attainable rank modulo two. This excludes only these neighbours for the unit-minor target. Our [other search](frontier.py) samples larger changes with a separately frozen proposal list. Its [first run](frontier.json) found no witness among 3,610 distinct candidate supports. Neither search is exhaustive over 20-element subsets.

The browser includes another route to 25 terms. Omit 88 and 126 from the working note, then negate 108. The leading determinant is 256. This route differs from the 25-term row of the descent log, where a different coordinate is deleted.

## Reproduce

From this directory with Python 3.10 or later, run the commands below. The integer Bareiss check in signed.py and the sparse rational Schur calculation in recheck.py use separate matrix constructors. The latter also checks the four-tile obstruction on the smaller board. The search may take longer than the verification.

~~~sh
python3 -B signed.py
python3 -B recheck.py
python3 -B shrink_search.py
python3 -B frontier.py --seed 20261214
python3 -B twelve_bound.py
~~~

OpenAI Codex developed the construction, software and checks within this project. These are internal checks. The proposed lower bound of 13, the general formula and possible predecessors all invite independent assessment. No optimality, external peer review or historical priority is claimed.

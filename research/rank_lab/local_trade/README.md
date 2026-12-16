# Can you trade two terms for one?

**Tan Rank Lab · 15 December 2026 · A puzzle for two readers**

Start with a square array of 243 rows. Seventeen patterns together give 242 independent rows, the most this kind of array permits. Suppose a player takes out two patterns and puts back one. Can a clever choice of replacement keep all 242 independent directions?

**Try one round before reading on.** Cross out 90 and 182 in this list and add 171.

```text
0  16  39  47  52  64  90  109  113  150  158  160  166  182  186  211  224
```

One player checks row 185. The other checks rows 118 and 134. Where can those three rows put an entry? Compare notes. One empty row would still leave 242 rows. What else goes wrong?

## Rules you can use with pencil and paper

Number rows, columns and patterns from 0 to 242. Write each number in base three with five digits, including leading zeros. A pattern digit 0 chooses the pair 01, digit 1 chooses 02 and digit 2 chooses 12. A pattern touches a row if the row digit belongs to the chosen pair at **every** position. Swapping each digit for its partner gives the column.

For instance, pattern 0 maps row 118 (11101) to column 3 (00010). A shortcut is to reject a pattern whenever a row digit and the corresponding pattern digit add to 2. For a surviving pattern numbered t and row r, the column is 121 + t − r. Each pair sums to one plus its label, and 11111 in base three is 121.

The array is a sum of products. For pair ij take a 3 by 3 matrix with +1 at (i,j), −1 at (j,i) and zero elsewhere. Each pattern is the Kronecker product of its five matrices in digit order. Give each selected pattern any nonzero weight in a common field. Two different patterns cannot use the same entry because its row and column digits determine the five pairs. The selected pattern numbers form the *support*.

<details>
<summary>Open the answer to the first round</summary>

Row 185 is empty. Row 118 can use only pattern 0, and row 134 (11222) only pattern 16 (00121). Both arrive at column 3. Whatever the weights, those two rows together contribute at most one independent direction. With the empty row, that costs at least two of the 243 dimensions. Rank 242 is impossible.

</details>

## Every trade from this list

Let S be the original list, construction A in [section 4 of the working paper](../dec15/Paper.md). Consider **exactly** the sets of 16 patterns that retain at least 15 members of S. There are 17 simple deletions. For each of the 136 pairs removed, a replacement outside S gives 226 choices. Putting back one of the two removed terms just repeats a simple deletion. Thus there are 17 + 136 × 226 = **30,753 distinct sets**.

In 30,750 of them at least two rows are empty. Only three need a second observation. In each row of the following table two different matrix rows have just one available column between them.

| Removed | Added | Empty row | Matrix rows | Sole column |
|---|---:|---:|---|---:|
| 90, 182 | 171 | 185 | 118, 134 | 3 |
| 90, 182 | 173 | 207 | 63, 127 | 167 |
| 182, 186 | 188 | 127 | 199, 201 | 80 |

Hence the rank is at most 241 in every case. Each product has zero diagonal and transposing its five factors introduces five minus signs. The sum is alternating over every field, including in characteristic two. Its rank is even, since any nonzero pairing splits off a nonsingular two-dimensional block and the argument repeats on its orthogonal complement. The bound therefore sharpens to **240**.

This leaves a useful starting rule for a counterexample search. A successful set of sixteen would have to discard at least three of the original seventeen terms. That rule concerns this particular list. There are 4,264,845,549,659,032,497,086,763 choices of sixteen from 243 before any reductions. This exercise cannot settle the [proposed global minimum](https://alberttansinhon.com/tan-rank-lab/results/#lower).

**A second round.** Start again with S. Remove 182 and 186 and add 188. Can you identify which patterns send rows 199 and 201 to the same column? Then try the same test on a different 17-term construction. The counts above need not carry over.

## Reproduce or challenge the count

Run `python3 -B -I trade.py` in this directory. The [short checker](trade.py) generates the entries from pair choices, counts distinct supports, and stops if any support lacks the required obstruction. No packages, downloaded data, random seed or global search tables are needed. To check it by a different route, use the digit-sum shortcut and record the first support for which the table or count fails.

```text
Distinct supports 30753
Counts for 0 through 12 empty rows 0 3 48 459 1948 4689 7531 7452 4739 2232 920 559 173
Removed, added, empty row, two rows, sole column
(90, 182) (171,) 185 118 134 3
(90, 182) (173,) 207 63 127 167
(182, 186) (188,) 127 199 201 80
```

### Research record

* **Question and input.** `local-trade-A`, revision 1, attempt `local-trade-A-20261215-01`. Test every support of size 16 with at least 15 terms in common with [the first list in seventeen.py at 841397c](https://github.com/Albertito-AI/atlas-open-mathematics/blob/841397cebfccc9632bea4e69b217613646eade3e/research/rank_lab/dec15/seventeen.py). The puzzle grew out of an exploratory deletion test. This record adds a bounded check and supersedes nothing.
* **Verification.** Internal finite check passed. A second internal implementation working from the definitions reproduced the distribution and found the same three exceptional supports. More than one pair can witness a loss. For example, in the 173 case rows 118 and 134 also share column 3. Both checks share the input and mathematical conventions. External review remains open.
* **Resources.** Deterministic enumeration, CPython 3.12.16 on Linux, 20-second limit for the recorded replay, under one second locally. No external spend. Complete model usage unknown. SHA-256 of trade.py is `37bf920f21efe486535b7204dfd488c1d99e55a058e375b92cc3745252b21f69`.
* **Novelty.** A teaching exercise in elementary linear algebra. Priority and the general formula remain unresolved.
* **Publication.** Supplementary working record on the [review branch](https://github.com/Albertito-AI/atlas-open-mathematics/pull/35). It is separate from the [archived paper and files](https://doi.org/10.5281/zenodo.25220541).
* **Credit.** Albert Tan Sin Hon directs and publishes Tan Rank Lab. OpenAI Codex assisted with the question, computation, internal checks and writing. [Credit and rights](../dec15/RIGHTS.md).

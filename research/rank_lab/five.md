# Can four tiles rescue 24 rows?

[Play Rank Rescue, round three](https://albertito-ai.github.io/Albertito-AI/math-arcade/rank/#3) · [Check the calculation](check_five.py)

The final round offers twelve tiles. Let us give the player every one of the 27 possible tiles, with any rational coefficient on each tile. Can four attain rank at least 24? **Five are necessary and sufficient.** This counts nonzero coefficients in a particular basis. It leaves open what happens if arbitrary products of skew matrices are counted as single moves.

A tile is a product of three matrices, each chosen from the ordered list of elementary skew matrices for pairs 01, 02, 12. For a pair ab the entry at (a,b) is 1, at (b,a) it is −1, and elsewhere it is zero. Take Kronecker products. A board row is a three-digit word over 0, 1, 2. Number the rows and the product tiles in their respective lexicographic orders starting at zero.

## Why four fail

Write a tile by the three digits it **omits**. For example, 011 denotes the pairs 12, 02, 02. It touches a row if all three digits differ from its omissions. The only column it uses in that row is obtained by swapping each digit for its partner. Each tile touches eight rows. To reach rank 24, the union must cover at least 24 rows. We can always extend a smaller collection to four distinct tiles.

Slice the board by the first digit. Each surviving tile covers a two-by-two square in a three-by-three slice, with arbitrary pairs of rows and columns allowed. One square covers four cells, two cover at most seven since they intersect, and three or more cover at most nine. Thus the multiplicities of first-digit omissions give these bounds, up to rearrangement.

| Multiplicities | Tiles surviving in the slices | Bound on covered rows |
|---|---|---|
| 4, 0, 0 | 0, 4, 4 | 0 + 9 + 9 = 18 |
| 3, 1, 0 | 1, 3, 4 | 4 + 9 + 9 = 22 |
| 2, 2, 0 | 2, 2, 4 | 7 + 7 + 9 = 23 |
| 2, 1, 1 | 2, 3, 3 | 7 + 9 + 9 = 25 |

In the last case, at least one of the two three-tile slices must cover all nine cells. To do so, each axis of the slice must have three distinct omissions. Otherwise a line missed by two tiles receives at most two cells from the third. Renaming digits independently on each axis, write the three tiles in that slice as **000, 011, 122**. The fourth must be **2xy**. Such renaming permutes rows and columns and may change tile signs, which has no effect on the support argument.

Both three-tile slices cannot be full. Full coverage by 000, 011, 2xy would require x = y = 2. Then 122 and 222 coincide on the two-tile slice and cover only four cells. Consequently, reaching 24 requires exactly 7 + 9 + 8. Seven cells from 122 and 2xy requires x and y both different from 2, since otherwise the squares overlap in at least two cells. Eight cells in the other slice requires x and y to differ, since 00 and 11 repeat existing squares. Only **201** and **210** remain as fourth tiles.

For either choice, the row 111 is touched only by 000 and the row 100 only by 011. Both rows point to exactly the same column, 222. They contribute at most one independent row between them. Even 24 covered rows therefore give rank at most 23.

## Why five work

Add tiles **0, 7, 13, 15, 20** in the original product ordering, each with coefficient one. Delete the rows and columns numbered 6, 16, 17. In the following order, each first row has just one nonzero entry left, in the paired column.

~~~
(1,12) (2,24) (4,9) (5,15) (7,21) (8,18)
(11,22) (14,19) (20,13) (0,26) (23,10) (3,25)
~~~

At each step simultaneously move the paired rows and columns to the front. Expanding along the first row and then the first remaining column contributes the square of the paired entry, which is one. Remove the pair and repeat. The determinant of the 24-by-24 restriction is one, certifying rank at least 24.

Run `python3 check_five.py` beside this note. A separate enumeration of all 17,550 four-tile supports finds 17,334 with fewer than 24 rows and 216 with exactly 24 but a forced row collision. The script checks each elimination pair in the five-tile example too.

Atlas Open Mathematics, directed by Albert Tan Sin Hon. This supporting exercise and its finite check were developed with OpenAI Codex. Independent review and priority assessment remain open. The argument does not depend on the proposed general rank formula.

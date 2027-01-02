# Can a different minor save the same matrix?

**Tan Rank Lab · 23 December 2026, Singapore · Internal research draft**

[Lesson](lesson.md) · [Replay instructions](audit.md) · [Sources and coverage](sources.md) · [Plan](plan.txt) · [Discovery ledger](runs.csv)

**No, for the all-positive example obtained by removing term 88 in the manual.** In characteristic three the whole matrix has rank 240. Changing which rows we inspect cannot restore the two missing directions. Changing one coefficient can.

The same distinction matters in two further tests. We recovered every archived finalist in the five-factor search, and found seven seven-factor supports that pass two preliminary tests yet cannot reach rank 2,186 for any weights. The proposed minima and the general formula remain under review.

## 1. A correction to the reading of the base case

[Manual, chapter 2, “The larger conjecture and its vulnerable steps”, point 3](../manual.md) leaves open whether another minor might succeed. The [27 pair ordinals](https://github.com/Albertito-AI/atlas-open-mathematics/blob/3d92f30dc1da80480d968c0926e6b1dc26acc588/research/rank_lab/recheck.py#L126-L127) include 0. Removing 88 leaves it in place. Use pair order 01, 02, 12. Its corresponding omission labels are 2, 1, 0. Thus ordinal 0 is omission word 22222, index 242.

For an odd number of factors of size three let a(t) be the coefficient at omission word t, zero off the support. Each factor contributes the elementary alternating matrix on the two indices other than its omitted digit, positive above the diagonal. Put

    v(t) = (−1)^(sum of the digits of t) a(t).

Then Mv = 0. In each row r the nonzero summands pair a term t with the column c completing all digit triples. Exchanging t and c reverses the signed contribution in each coordinate. The coefficient product is unchanged. An odd number of reversals cancels the pair, including in characteristic two. Transposition gives the left relation as well.

Whenever v(d) is nonzero, column d is a combination of the others. Delete it. The row relation survives, so deleting row d also preserves rank. **The principal submatrix obtained by deleting any supported omission index has exactly the rank of the whole matrix.** This conclusion requires neither a guessed nullity nor a genericity assumption.

Here d = 242 works. The earlier [determinant replay](https://github.com/Albertito-AI/atlas-open-mathematics/actions/runs/51217741956) gives 9 after removing 88. Modulo three this principal minor vanishes, so every minor of order 242 vanishes. Alternating rank is even, hence at most 240. Direct reduction and a separate two-pivot elimination both give equality. Extension to any field of characteristic three preserves this rank. Over the rationals the determinant remains nonzero.

| Pair ordinals | Leading determinant over the integers | Full rank modulo 3 |
|---|---:|---:|
| Original 27, all positive | 1 | 242 |
| Omit 88 | 9 | 240 |
| Omit 88 and negate 16 | 1 | 242 |

[Two modular calculations](minor.py) · [Output](minor.txt). The determinant controls and sign repair were already recorded. The correction concerns the fixed all-positive sum. It does not refute a maximum taken over other coefficients. The earlier manual is preserved.

## 2. Five factors | Could sixteen terms suffice?

Take arbitrary nonzero weights over any field, combining identical terms first. Indices are now **omission words**, most significant trit first, starting at zero. The ordinary rank target is 242 in order 243. A single term has rank 32. At the target the kernel is one-dimensional and the vector above has more than two nonzero entries. An empty row or two rows with only the same column available would give a second left relation. Both are impossible.

A word touches precisely the rows differing in every coordinate. For full coverage the minimum number of length-two words is at least three since two cover at most eight rows. In each successive dimension the three slices must be covered, with each term surviving twice. This gives at least five words in length three and eight in length four. In an eight-word four-cover the leading groups have sizes 2,3,3. No digit can appear four times because its complementary slice would have fewer than five words.

[The eight-tail test](eight.py) fixes one of the pair's length-three suffixes to 000. Rename and permute digits and positions to place its partner at distance 1, 2 or 3 with all differing entries equal to 1. Enumerate the two other triples independently, allowing common suffixes. [Only distance two completes](eight.txt). Four singleton rows force the same tail column. Restoring the fixed fifth coordinate allows at most two columns for those four rows. This loses at least two dimensions. Repeated tails among eight survivors would leave fewer than eight distinct tails. Thus each one-coordinate slice needs nine terms.

At sixteen terms no group can exceed seven. Choose an axis with largest symbol count. Seven gives 772, 673 or 574. With maximum six use 664 if any axis admits it. Otherwise all axes have frequencies 6,5,5 in some order and we choose 565. Digits in these labels count groups A,B,C in order.

| Split | Rebuilt finalists | Shared tails | Largest matching |
|---|---:|---:|---:|
| 772 | 0 | 0 | none |
| 673 | 2 | 0 | 220 |
| 574 | 1,358 | 88 | 238 |
| 664 | 931 | 80 | 238 |
| 565 | 8,082 | 442 | 238 |

[Exact comparison](compare.txt) with the [archived list](https://github.com/Albertito-AI/atlas-open-mathematics/tree/6ab6fe8dbfa7b779104186d74a89e3f6f49949b9/research/rank_lab/dec15/web/results) after reordering 404 records found no extra or missing cases. A nonzero determinant term must select distinct columns. The largest matching therefore bounds rank from above. The figure 238 applies to these finalists only. The earlier exclusions need only rule out 242. The [audit](audit.md) gives the independent orbit counts, search partition and a failed trial join.

If a smaller support achieved 242, adding fresh terms with common nonzero coefficient z over the rational function field would preserve a nonzero minor through its constant term. This would produce a sixteen-term counterexample over a field. The calculation supports the proposed exclusion, subject to scrutiny of the reductions and code. The [17-term unit minors](controls.txt) are a separate positive result.

## 3. Seven factors | How far must a repair move?

The [two 49-term lists](https://github.com/Albertito-AI/atlas-open-mathematics/tree/6ab6fe8dbfa7b779104186d74a89e3f6f49949b9/research/rank_lab/fortynine) again gave relatively prime determinant pairs, allowing the sign to depend on the field. The [earlier review](https://github.com/Albertito-AI/atlas-open-mathematics/pull/37) treated 48-term supports retaining at least 46 entries. We tested exactly 45. Remove four old words and add three distinct outsiders, permitting all retained coefficients to change.

| Starting list | Four-word cuts | Cuts admitting a cover | Covering triples across cuts | No singleton collision |
|---|---:|---:|---:|---:|
| A | 211,876 | 20 | 41 | 0 |
| B | 211,876 | 208 | 6,677 | 7 |

[Gain-ordered enumeration](trades.txt) and [first-hole replay](holes.txt) agree. No survivor reaches the target. For example, remove 1086, 1286, 2032, 2113 from B and insert 1222, 1455, 2033. The six rows 806, 927, 1261, 1307, 1436, 2186 together see just four columns, 9, 222, 319, 1818. This alone costs two dimensions.

[Short row certificates](small.txt) give a loss of at least two for all seven. The [larger certificates](hall.txt) give matching sizes from 2,172 to 2,180. The best uses 128 rows with just 121 neighbours. Binary ranks range from 2,168 to 2,178. Matching is an upper bound, since entries belonging to one term share a coefficient. These supports disprove the sufficiency of coverage plus singleton separation for this target. They leave open a more distant 48-term construction.

**Separate lower-bound check.** The [PR 35 argument](https://github.com/Albertito-AI/atlas-open-mathematics/tree/6ab6fe8dbfa7b779104186d74a89e3f6f49949b9/research/rank_lab/seven_factors/thirty.md) uses at least 13 survivors in every two-coordinate slice. Counting gives at least 20 in a one-coordinate slice. Replaying the 20-term exclusion gave 615,472 joins and 1,322 tested candidates, each with a forced multiplicity of four, matching the recorded section. If the reduction is sound each slice needs 21, so twice the support is at least 63. This supports the proposed lower bound 32. We reused its implementation and did not reconstruct all alignment arguments or the separate 21-term balance computation. Neither this replay nor the local trades determine the minimum.

## Questions for review

Can an independent proof remove the computer joins at sixteen? Does a differently normalised projection retain all overlapping tails? Can any 48-term support retaining exactly 44 entries of either list avoid the row deficits? Would a single sign pattern suffice uniformly across fields for either 49-term list?

Albert Tan Sin Hon directs and publishes the programme. OpenAI Codex prepared this internal review, code and lesson. Prior contributors retain their credits and terms. [Release rights](../RIGHTS.md) apply. No external peer review, historical priority, authorship certification or general theorem is claimed.

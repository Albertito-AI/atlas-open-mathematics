# How much rank survives a minimum cover?

**Tan Rank Lab · 16 December 2026 · Working supplement for review**

[Lesson and exercises](lesson.md) · [Sources, commands and review limits](audit.md) · [Lower-bound details](slices.md) · [Initial plan](plan.txt) · [Rights and credit](../RIGHTS.md)

A seven-digit word tells us which rows a term can reach. Twenty-nine words suffice to reach every row. Can a clever choice of coefficients turn that coverage into 2,186 independent rows? For the explicit optimal cover in David Brink's 2011 paper the best rational rank is **1,758**. Below we give both an obstruction and weights attaining it. The covering result belongs to the earlier literature.

The seven-factor question is separate from the five-factor minimum in [PR 35](https://github.com/Albertito-AI/atlas-open-mathematics/tree/6ab6fe8dbfa7b779104186d74a89e3f6f49949b9/research/rank_lab). Both use ordinary matrix rank in a fixed basis. For a digit, omit it from 0,1,2 and form the order-three matrix with +1 at the increasing remaining pair, −1 at the reversed pair and zero elsewhere. Multiply factors by Kronecker product. Words are base-three integers, first position most significant, with leading zeros. One term means one distinct word carrying a nonzero field coefficient. A row and a term meet if they differ everywhere. The column is the third digit at each position. These odd-fold matrices are alternating.

## Seven factors | A sharp bound on a prescribed cover

Take the 29 columns of [Brink, p. 8](https://cs.uwaterloo.ca/journals/JIS/VOL14/Brink/brink3.pdf#page=8) as omission words, from 0 through 2100 as listed in [the second replay](checkbr.py). We use three steps.

1. **A small obstruction.** Of 2,187 rows, 1,096 have exactly one entry. They use just 741 columns. For example, rows 3 and 661 both lead only to 1829. Even if every other row contributed a fresh pivot, these repetitions alone would cost at least 355 dimensions.
2. **A sharp obstruction.** The support graph has a matching of size 1,758. From the unmatched rows follow edges to columns and matched edges back to rows until the set stops growing. This gives 1,140 rows whose complete neighbourhood consists of 711 columns. Recount those neighbours directly. Whatever the coefficients, the remaining 1,047 rows can add at most 1,047 dimensions. Thus rank is at most 711 + 1,047 = 1,758 over every field. This upper bound needs only the exhibited row set and its neighbours.
3. **Attainment.** Give word t the integer weight t + 1. Modulo the prime 65,521, ordinary row elimination gives 1,758 pivots. Independently, alternating elimination gives 879 pivot pairs. Hence an integer minor of order 1,758 is nonzero modulo the prime and therefore nonzero over the rationals. The bound is attained in characteristic zero and in characteristic 65,521. The all-positive binary control has rank 1,714. No field-uniform attainment is claimed.

[Direct expansion and elimination](control.py) · [Output](control.txt) · [Independent replay](checkbr.py) · [Output](checkbr.txt)

Brink's Theorem 5 reports uniqueness up to permutations of coordinates and independent digit renaming at each position. Those operations permute row and column indices simultaneously, possibly reversing the sign of individual terms. Arbitrary nonzero coefficients absorb those signs. Subject to that published classification the same **maximum** applies to every minimum seven-digit cover. We have not rerun its entire uniqueness search. The particular integer recipe refers to the displayed labelling.

## Five factors | Could a shared tail have disappeared?

A term in one first-digit group can have exactly the same last four digits as a term in another. We tried to break the reduction by changing which digit is first. We used the [archived finalists](https://github.com/Albertito-AI/atlas-open-mathematics/tree/6ab6fe8dbfa7b779104186d74a89e3f6f49949b9/research/rank_lab/dec15/web/results) as data. The 10,373 records include 610 with shared tails.

[orbit.py](orbit.py) recovers **865 equivalence classes** among these records. For each unused representative, it tries each of the five first positions and all six orders of its symbols. It retains the search conventions 772, 673, 574 and 664, plus 565 only when every axis has frequencies 6,5,5 in some order. For 664 it sorts the two six-groups. For each admissible orientation it minimises the third group C under all 24 × 6⁴ tail maps. A minimum must contain 0000, since any one word can be sent there. Every transformation sending any member of C to zero is considered. **All** maps attaining the minimum are applied to the other two groups without deleting shared tails.

This lists the entire intersection of a symmetry orbit with the stated normal forms. No image was absent. Of 136 classes admitting a shared-tail record, 106 also admit an orientation without overlap. The remaining **30 classes would be lost** by deleting every shared-tail record in this file. For example, indices 0 and 162 in the first shared-only example have identical last four digits 0000. The image counts in [orbit.txt](orbit.txt) refer only to normalised records, not sizes of unrestricted orbits.

A nonzero determinant term requires distinct available columns. Maximum bipartite matching gives at most 238 columns per representative here, with four classes at 238. This is an upper bound on ordinary rank. It is invariant under all the relabellings above. The seventeen-term control clears the structural screen. All three 17-term constructions also replayed with 121 forced pivot pairs and determinant one on deleting row and column 242 at unit weights. The original script uses pair ordinals, converted to omission indices by t ↦ 242 − t. The [blind finite-field walk](walk.py) reached [232](walk.txt) among screened proposals. It used different supports and weights and supplies no upper bound.

A whole orbit omitted upstream would evade this test. We did not regenerate the full prefix search. To exclude smaller supports using a complete field-uniform exclusion at sixteen, one can pad with distinct unused terms of weight z over the rational function field. The original nonzero minor is the constant term. This explains why testing only a fixed finite set of weights could never justify that reduction. **The proposed minimum remains under review.**

## Seven factors | The local 48-term test

Both [49-term lists](https://github.com/Albertito-AI/atlas-open-mathematics/tree/6ab6fe8dbfa7b779104186d74a89e3f6f49949b9/research/rank_lab/fortynine) again gave binary rank 2,186. Replaying the four integer determinants gave gcd one within each sign pair, allowing a field-dependent choice of sign. The [lower-bound replay](slices.md) separately supports the proposed requirement of at least 32.

Can 48 terms suffice if we keep at least 46 from either list? Remove one, two or three old terms and insert respectively zero, one or two terms outside that list. Reweighting all retained terms is allowed.

| List | Cuts of each size | Covers after removing 1 / 2 / 3 | Covers with a forced collision |
| --- | --- | --- | ---: |
| A | 49 / 1,176 / 18,424 | 0 / 0 / 2 | 2 |
| B | 49 / 1,176 / 18,424 | 0 / 2 / 205 | 207 |

For the first uncovered row, branch over every available new word touching it. Delete earlier branch choices from later branches at this node. A completion belongs to the branch of its first such word. With one place left intersect the sets of words meeting every gap. If the gaps vanish early, include all remaining combinations. A new word covers only 128 rows. This justifies the capacity check in [exchange.py](exchange.py).

All 209 covering outcomes counted across the two searches force at least two singleton rows into one column. This creates a relation supported on just two rows in addition to the full coefficient relation proved in [the slice argument](slices.md). Thus none attains 2,186 over any field. [Transcript](exchange.txt). The result leaves open more distant changes, including a four-for-three trade.

## Review questions

Can an independent generator recover every five-factor class before any symmetry pruning? Can a seven-factor search derive an obstruction for balanced 21-term slices or find a 48-term support further away? Does older work on the inverse football pool problem or alternating matrix spaces already evaluate this weighted operator? The general rank rule remains conjectural. This review makes no priority claim.

Albert Tan Sin Hon directs and publishes the project. OpenAI Codex developed the computations, internal critiques, exposition and lesson. This is a draft for scrutiny, separate from the [archived edition](https://doi.org/10.5281/zenodo.25220541). Existing rights and contributors' credits are unchanged.

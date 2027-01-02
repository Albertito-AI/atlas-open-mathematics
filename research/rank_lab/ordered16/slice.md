# Why eight surviving terms cannot be enough

**Tan Rank Lab · 15 December 2026 · Working proof for review**

Fix one row coordinate and its value. Exactly 81 rows remain in view. A term survives when the symbol it omits at that coordinate differs from the chosen value. The other four symbols make its *tail*. We will prove that if at most eight terms survive, the rank of the slice is at most 79. As the other 162 rows together contribute at most 162, rank 242 would then be impossible.

The question concerns sections 6 and 7 of [the working paper](../dec15/Paper.md). We use omission words throughout. A word and a row are said to *touch* when they differ in every position. The possible column is then given by taking the third digit in each position. Permuting coordinates or independently renaming digits within each coordinate preserves this incidence rule.

## Why five words have a rigid form

Let b(k) be the least number of k-digit words touching all but at most one row. Two words of length two touch at most seven rows, since their two sets of four rows intersect. Thus b(2) ≥ 3. In each of the three slices of a given coordinate, the surviving words must touch all but at most one shorter row. Each word survives in two slices, so 2b(k) ≥ 3b(k−1). In particular b(3) ≥ 5 and b(4) ≥ 8. In any five-word near-cover of length three, no symbol occurs more than twice in any coordinate, and the frequencies are 2,2,1. For eight words of length four the corresponding frequencies are 3,3,2.

Any three two-digit words that touch every row use all three symbols in both positions. Indeed, a repeated symbol blocks two words at once, and the other position can block the third. Conversely, if both projections are bijective, a row can block at most two words.

Consider a full cover of the 27 rows by five words. Split by first digit, with two pairs and one singleton. Rename the singleton 222. The two slices in which only a pair and the singleton survive must each cover all nine rows, so in both pairs the last two positions use 0 and 1 once each. After permuting the symbols 0 and 1 in the last two positions if needed, normalise one pair of suffixes to 00,11. The other must be 01,10 since repeating 00,11 would leave rows 01 and 10 untouched in the slice that excludes 222. Thus every such full cover has the form

    F = {000, 011, 101, 110, 222}.

## Eight four-digit words

Suppose eight words touch at least 80 of the 81 rows. They are distinct by b(4) ≥ 8. Split them as 0A, 1B, 2C with three, three and two words respectively. The three row slices test the unions of the other two groups of suffixes. At least one of A∪C and B∪C covers all 27 rows, since two failures would lose two different rows. Swap A and B if necessary to have A∪C = F after normalisation. Within each of these two five-word unions all five words are distinct by b(3) ≥ 5, even if the union misses a row. No disjointness between A and B is assumed.

The four binary words of F have even digit sum. Interchanging 0 and 1 in any even number of positions acts transitively on these four words. Permuting the three positions then permutes the three nonzero binary words while fixing 000. Hence C has only two possible forms.

Write D for the three-digit rows touched by both A and C. As A∪C covers every row, a row outside D is touched by exactly one of A and C. If B misses that row, exactly one of the two remaining slices loses it. There can therefore be at most one such row.

### Case 1. C = {000, 222}

In every position B contains each symbol once. Indeed, the frequencies in B∪C are 2,2,1, so 0 and 2 occur at most once in B. The frequencies in all eight words are 3,3,2 and F already uses 1 twice, so 1 occurs at most once too.

Label the three words of B. At each coordinate, replace each row digit by the label of the unique word of B with that digit in that position. This is a bijection in each coordinate. A row misses all of B exactly when its three labels form a permutation. These six rows fall into two triples according to permutation parity. Within a triple any two permutations differ in every position, since the nonidentity even permutations of three letters are 3-cycles. This remains true in the original row digits.

A row in D avoids either 000 or 222 in every position. Its digits lie entirely in {1,2} or entirely in {0,1}. It must also differ everywhere from a member of A = {011, 101, 110}, each of which has two ones. Consequently it has either at least two twos or at least two zeros. Among any three such rows two have the same majority symbol, and those two agree in some position. Each of the two triples of rows missed by B therefore contains at most two members of D. At least two losses result, a contradiction.

### Case 2. C = {000, 011}

Now A = {110, 101, 222}. In the first of the three suffix positions, C already uses both available zeros in B∪C. The frequencies in all eight words allow B at most one 1 and two 2s in that position. Write B = {1uv, 2ab, 2cd}.

The four rows 200, 201, 210, 211 lie outside D. For a binary final pair, C touches only the equal pairs in these rows and A only the unequal pairs. Only 1uv can touch these rows among B. It must touch at least three, forcing uv = 22, since a binary digit in either position would block two rows.

For each final pair q in {02, 12, 20, 21, 22}, both 0q and 1q lie outside D. The first cannot be touched by C. In A, only 222 could touch the second, but q contains a 2. Neither row can be touched by 122. Consequently ab and cd must between them touch all five pairs, since failure for one pair loses two rows.

To touch 22 one of the two pairs, say ab, must be binary. It cannot touch a2 or 2b. Touching both forces c and d to be binary, with c = 1−a and d = 1−b. The choice {00,11} leaves 101 and 110 untouched by B, and neither row belongs to D because C misses them. The only remaining choice is {01,10}.

## The certificate

The eight four-digit words are thus forced, up to the stated symmetries, to be

    0110   0101   0222   1122   1201   1210   2000   2011.

This array is already present up to relabelling in Adriaensen, Ihringer, Martin and Villagrán, [*Skirting the n-tuples*, p. 4, first displayed four-row array](https://arxiv.org/pdf/2602.01080#page=4). Read down the columns, cycle the second digit by adding one modulo three, and exchange 0 and 1 in the third digit. Sorting gives the same eight words. We claim no priority for the array or its classification.

In this list, the four rows 0101, 0110, 1201, 1210 are touched solely by 1210, 1201, 0110, 0101 respectively. Each forces the same suffix column 2022. Restoring the fixed row coordinate leaves only the other two digits available in that column coordinate. The four rows therefore use at most two columns. Their rank is at most two over any field. The other 77 rows contribute at most 77, so the slice has rank at most 79.

If fewer than eight distinct suffixes survive, at least two rows are empty by b(4) ≥ 8 and the same bound holds. For rank 242 the 81-row slice needs rank at least 80, so every slice requires at least nine surviving tiles. This proves the slice lemma without enumerating any five-subsets or using the final sixteen-term search.

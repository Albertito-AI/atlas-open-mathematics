# What can one calculation prove?

**Atlas Open Mathematics · A Tan Rank Lab course for a pair of readers**

A club sends 243 numbers and loses one in transit. The sender can prove that the encoding has rank 242. Is that enough information to reconstruct the missing number? Choose an answer now. Return to it after lesson 4.

For a **15-minute club round**, try lessons 2 and 4. For a **50-minute seminar**, let each pair take a different lesson and exchange answers. For **research practice**, take lessons 5 and 6, then run the checks. Each answer includes a reason. Give one point for a calculation, one for its assumptions and one for saying where it stops.

## 1. Try to break a pattern

[Read the original experiment](research/rank_lab/README.md) and [inspect the seeded run](research/rank_lab/reference.json). In the two-term search a single rule survived and passed 16 held-back examples. Extending the rule to three terms failed 91 times in 92 trials.

Take the three elementary alternating matrices for pairs 01, 02 and 12. Each has two nonzero entries, equal and opposite. Add the three products in which the first factor always uses pair 01 and the second runs through all three pairs. The extrapolation predicts rank zero. Factor out the common first matrix. What rank do you get over the rationals?

<details>
<summary>Work it through</summary>

The first factor has rank two. The second is a nonzero alternating matrix of order three, also of rank two. The Kronecker product has rank four. One failure is enough to refute the extrapolation. Even 16 successful tests settle only those examples. For a further challenge, the recorded four-term examples on the same support give ranks four and six. Which input to the calculation changed? The weights changed.

</details>

## 2. Two players, one column

First try [Rank Rescue and the five-tile proof](research/rank_lab/five.md). Four tiles can touch 24 rows. If two rows have only one possible entry each and both entries are in the same column, what is the greatest possible number of independent rows among those 24? The five-tile construction gives a useful comparison.

Then try the [two-for-one trade](research/rank_lab/local_trade/README.md). Remove 90 and 182 from construction A and add 171. One player finds row 185 empty. The other checks which column rows 118 and 134 can reach.

<details>
<summary>Compare the two boards</summary>

The two rows are multiples of the same coordinate vector, so the first board has at most 23 independent rows. Five terms do achieve 24 by a minor of determinant one. On the second board, rows 118 and 134 both point solely to column 3. The empty row and the collision cost at least two directions. The 243-row matrix has rank at most 241, hence at most 240 by even rank. The local trade test cannot speak for supports far from construction A.

</details>

## 3. Why one sign matters

In the [21-term determinant puzzle](research/rank_lab/signed.md), the chosen minor has determinant 25 when all signs are positive. Changing the sign on **pair ordinal 16** makes the determinant one. Compute both remainders on division by five. Could the first calculation alone settle the rank of the full matrix in characteristic five?

<details>
<summary>Check the logic</summary>

The remainders are zero and one. The first minor fails in characteristic five. Another minor might still succeed, so full rank at the target remains undecided by that one test. The second minor works in every field. The [17-term construction](research/rank_lab/dec15/Paper.md) goes further. Each of 121 forced eliminations contributes a nonzero square for every choice of nonzero weights. Producing one working set gives an upper bound on cost.

</details>

## 4. Find the missing club score

Suppose the full set of possible messages consists of integer triples satisfying $2a-b+c=0$. Given $a=6$ and $c=5$, recover $b$. Now change the rule to $2a+c=0$. Given $a=6$ and $c=-12$, can you recover $b$?

For the lab encoding the analogous equation has just 17 nonzero coefficients. Compare losing output 242 with losing output 36, numbering from zero. See [sections 5 and 13](research/rank_lab/dec15/Paper.md).

<details>
<summary>Answer the opening question</summary>

The first equation gives $b=17$. The second permits any integer $b$. Both rules impose one constraint. Only one involves the missing entry.

In construction A the missing value is recoverable at 242 because its coefficient is one. At 36 the coefficient is zero. The leading determinant is one, so with unrestricted integer inputs all integer vectors satisfying the equation really are possible. Bounds on actual scores could change the answer. If a club simply needs to recover any one missing count, sending an extra total is a much simpler design.

</details>

## 5. Audit an exclusion

Two programs each report 10,373 final sixteen-term records. One exchanges two equally sized groups in 404 cases, and 610 records share a suffix between groups. Would matching totals convince you? Try making two different three-item lists with the same length, then compare [the actual lists and the argument](research/rank_lab/ordered16/README.md).

<details>
<summary>What a reviewer should demand</summary>

The lists 1, 2, 3 and 1, 2, 4 have equal lengths and differ. Align equivalent group labels, retain shared suffixes and check differences in **both** directions. The lab recovered matching lists after the stated relabelling. A common omission could survive both implementations. Read the [four-digit classification](research/rank_lab/ordered16/slice.md) and ask which cases were excluded before either program reached those lists. The proposed minimum of 17 remains a review question.

</details>

## 6. Two certificates, one field at a time

[The seven-factor construction](research/rank_lab/seven_factors/README.md) uses 50 terms to reach rank 2,186. Its two determinants are large. Start with 9 and 25 instead. In characteristics 3, 5 and 7, which of these integers are nonzero? Can any prime erase both? Repeat with 9 and 15.

Then read the [hand bound](research/rank_lab/seven_factors/seven_short.md) and the [finite extension](research/rank_lab/seven_factors/thirty.md). If every one-digit slice needs 21 terms, why are 31 terms insufficient? Does finding 50 settle the minimum?

<details>
<summary>Check the arithmetic and the quantifiers</summary>

Only 25 survives modulo 3. Only 9 survives modulo 5. Both survive modulo 7. Their greatest common divisor is one, so every prime leaves at least one available. The pair 9 and 15 fails together modulo 3. The successful sign choice in the actual certificate may depend on the field.

Each term occurs in two of three slices. With 31 terms the total is 62, short of the required 63. The working lower bound of 32 depends on the finite exclusion of a twenty-term slice. The gap up to 50 is open. As a transfer problem, use the [proposed lift](research/rank_lab/seven_factors/lift.md) to predict the cost at nine factors. It is at most 152 under the stated field assumptions. This neither settles the minimum nor proves the lift in characteristic two.

</details>

### Update to lesson 6 · 15 December 2026

The calculation above preserves the earlier 50-term result. [Two new constructions](research/rank_lab/fortynine/README.md) reduce the upper bound to **49**. In one of them the positive square roots of the two determinants are 374270823 and 231667991. How can you check the conclusion without squaring them? What happens at nine factors? Why might a search that keeps 47 words of the original 50 fail?

<details>
<summary>Check the new evidence</summary>

The Euclidean algorithm gives greatest common divisor one. A prime divides a square exactly when it divides its root. At least one determinant therefore survives in every field. The proposed lift gives at most $3(49)+2=149$ terms at nine factors under the same assumptions as before. The [exchange calculation](research/rank_lab/fortynine/compress50.txt) found just six covers keeping at least 47 old words, all with dependent rows. Replacing more terms can escape this obstruction. At the other end, the [pair-frequency exercise](research/rank_lab/seven_factors/frequency.md) gives a test any 32-term solution would have to pass if the reductions hold.

</details>

## 7. Choose a useful measurement

[Sections 11 to 14 of the paper](research/rank_lab/dec15/Paper.md) compare three idealised systems at equal squared matrix norm. The slowest periods for 21, 18 and 17 A are respectively 264.01, 1,946.55 and 51.25 reference cycles. Their largest connected groups contain 239, 217 and 225 coordinates. Which design wins if your concern is the slowest oscillation? What if you need the widest connected group?

<details>
<summary>Read the model critically</summary>

17 A has the shortest slowest period. The signed 21-term design has the largest connected group. All achieve rank 242. The simulations found no extra pair below the stated threshold in 768 perturbation trials. That is finite numerical evidence. It does not guarantee performance under different noise or in built equipment. In the quantum calculation, 17 A and 18 give different entropies at equal rank. A count of available directions does not say how evenly they are used.

</details>

## 8. What would convince another reader?

Choose one of the [ten Boundary Detective investigations](research/holography/experiments/README.md). Write down two candidate explanations, a measurement they share and one that could distinguish them. Save the claim, input and calculation separately. Read the [research receipt exercise](research/receipts/README.md). Suppose the calculation contains a mistake but the receipt matches exactly. What has been checked?

<details>
<summary>Example and marking guide</summary>

For spectra $(1/2,1/2,0)$ and $(2/3,1/6,1/6)$, both sums of squares are $1/2$. The sums of cubes are $1/4$ and $11/36$. An exact cubic reading separates these candidates. Matching a previously trusted receipt checks that the specified labelled bytes match the commitment. It does not establish the truth of the mathematics, the identity of the first discoverer or a publication date. Award the final point only if the reader names a check still needed.

</details>

## Keep the lessons useful

For each new finding or correction, link its exact evidence from the relevant lesson. Give one worked example, a changed assumption, an exercise with a separate solution and a condition under which the inference fails. Retain the earlier version when a result changes. Label simulated outcomes, numerical checks, proofs under review and unresolved questions distinctly.

Albert Tan Sin Hon directs the research programme. These teaching notes were prepared with OpenAI Codex for internal and public scrutiny. No classroom evaluation or external peer review is claimed. [Tan Rank Lab credit and rights](research/rank_lab/RIGHTS.md)

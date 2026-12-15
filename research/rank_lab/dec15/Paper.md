# Seventeen terms for 242 directions

**Tan Rank Lab · Working paper 01 · 15 December 2026**

Albert Tan Sin Hon, project director and publisher

## Abstract

A short list of instructions can make a large matrix. How short can the list be before the matrix loses information it could otherwise retain? We study five successive choices among three elementary alternating matrices. An explicit sum of seventeen of their products has a minor of order 242 with determinant one. Successive forced pairs explain why the same support works over every field for arbitrary nonzero weights. A separate computer-assisted argument proposes that no smaller support reaches this rank in the specified basis. The vulnerable step is the completeness of the finite search. We give the reductions, executable checks and intermediate counts for scrutiny.

There is a practical distinction behind the count. Three matrices of rank 242 produce quite different patterns of signal propagation. One can also recover some lost entries of an encoded list exactly while others are completely undetermined. These examples identify what rank measures and where a designer needs a different test.

## A question for the reader

A club sends 242 numbers in 243 places. One place is lost and everyone knows which one. Should the remaining numbers suffice? The answer depends on where the sender put the redundancy. For our main construction, the extra equation helps in precisely seventeen places. That answer follows from the same identity used in the lower bound.

## Scope and status

This is a public research proposal with exact calculations. The computer-assisted minimum awaits external review. The general formula and historical priority remain unresolved. OpenAI Codex assisted with the constructions, arguments, computation, diagrams and writing. The project’s own checks share assumptions. They supply no evidence of independent peer review.

[Interactive evidence and files](https://alberttansinhon.com/tan-rank-lab/results/#record) · [Explore the five coordinates](https://alberttansinhon.com/tan-rank-lab/results/#map) · [Try the club experiment](https://alberttansinhon.com/tan-rank-lab/physics/#missing)

---

# What is being minimised?

## 1. The experiment

Let E(i,j) have a single one at row i and column j. For the three ordered pairs 01, 02 and 12, in that order, write A₀, A₁ and A₂ for E(i,j) − E(j,i). Give each integer n from 0 to 242 its five base-three digits, most significant first. The tile K(n) is the Kronecker product of the corresponding five matrices. Write

    K(n) = A(n₁) ⊗ A(n₂) ⊗ A(n₃) ⊗ A(n₄) ⊗ A(n₅)
    M = ∑ c(n) K(n),   S = { n | c(n) ≠ 0 }.

The question is the smallest size of S giving ordinary matrix rank 242. A term means one specified elementary product. Combine repetitions before counting. Allow arbitrary nonzero coefficients on S. A general product of five linear combinations could cost many terms in this accounting. Changing the unit of cost would change the question.

Every tile reverses sign upon transposition and has zero diagonal. So does the sum. Its alternating rank is even over every field, including characteristic two. Indeed a nonzero entry splits off an invertible two-dimensional block by simultaneous row and column operations, and the argument repeats. An odd matrix of order 243 therefore stops at 242.

## 2. What the literature already gives

In their study of tripartite-to-bipartite entanglement, Li, Qiao, Wang and Duan relate matrix spaces to entanglement. Their [Theorem 12, pp. 9–10](https://arxiv.org/pdf/1612.06491#page=9) gives maximum Schmidt ranks d − 1 and d² for one and two copies of an odd-dimensional antisymmetric example. The question there is how large a rank a space permits. Here we count the elementary coefficients needed to realise an attainable rank in five copies.

A second literature concerns coverage. A word skirts another if they disagree in every position. Adriaensen, Ihringer, Martin and Villagrán report covering numbers 5, 8 and 12 for ternary words of lengths three, four and five in [section 3, p. 4](https://arxiv.org/pdf/2602.01080#page=4). The next page explains precisely where that problem enters ours. The earlier examples help identify the precise question for a priority search. Has the size of a support been minimised in this fixed basis with five factors, allowing arbitrary nonzero coefficients? Priority remains open.

---

# A construction one can check by hand

## 3. An earlier array and a stronger question

In the first four-row array on p. 4 of [Skirting the n-tuples](https://arxiv.org/pdf/2602.01080#page=4), read down the columns. Cycle the second digit by 0 to 1, 1 to 2 and 2 to 0. Exchange 0 and 1 in the third position. Sorting gives the following words.

    0101   0110   0222   1122   1201   1210   2000   2011

These are exactly the words in the [earlier lab example](https://github.com/Albertito-AI/atlas-open-mathematics/blob/bb38dd1dd156d967d23a6fdedcfd0d54b21ea954/research/rank_lab/fourteen.md). The example therefore has precedent. Covering every row leaves open whether those rows can be independent. Four rows may each be touched and yet be forced into just two columns. That distinction does the work in section 6.

## 4. The upper bound

Return to pair ordinals. Use the following seventeen terms with coefficient one. The index 0 is intentional.

    0  16  39  47  52  64  90  109  113
    150  158  160  166  182  186  211  224

Delete row and column 242. Row 15 has one remaining neighbour, 158, from tile 52. Permute those two indices to the front in both axes. The determinant is unchanged. Expanding along the first row and the surviving first column gives the square of that entry times the remaining determinant. Remove the two indices. Row 16 now pairs with 218, then row 20 with 148.

Choosing the least available forced row works for 121 successive pairs and leaves the empty determinant, which is one. Each nonzero position belongs to a unique tile because the two digits in each coordinate determine the pair. Thus with variable weights the determinant is a monomial. Its exponents, in the order above, are

    14  10  24  16  4  14  16  10  14  16  12  12  18  12  12  12  26.

They sum to 242. Every nonzero choice works. The file seventeen.txt gives every step. The program certificates.py also evaluates the integer minor by fraction-free elimination.

---

# A dependence hidden in the coefficients

## 5. The null vector

For counting purposes label a tile by the digit it leaves out in each position. The omission word t has integer index 242 − n. Row and column numbers keep their usual values. Write b(t) = c(242 − t) and put v(t) = (−1) raised to the sum of the digits of t, times b(t). Missing coefficients are zero.

Let ε(i,j,k) denote the sign of a permutation of 0,1,2 and give it value zero if two arguments coincide. Inspecting the three elementary matrices shows that omitting digit a contributes the sign (−1) raised to a, times ε(r,x,a). Multiplying the five entries gives

    M(r,x) = ∑ v(t) ∏ ε(rⱼ,xⱼ,tⱼ).

In the product Mv, every summand contains v(t)v(x). Exchanging t and x reverses the sign of each of the five factors. The two summands cancel, and the terms with t = x vanish. This also works in characteristic two. Hence v is a right null vector and, by transposition, a left null vector.

If rank were 242, every left dependence would be proportional to v. At support size sixteen, a zero row would give a dependence with one nonzero entry. Two rows forced to use the same single column would give one with two entries. Neither can be proportional to v. The sixteen-term searches use both exclusions.

## 6. Why a slice needs nine tiles

Fix one coordinate of the row and one of its three values. The resulting 81 rows need rank at least 80 because the other 162 rows can contribute at most 162. We claim that eight surviving tiles allow at most 79.

Let bₖ count the minimum number of k-digit omission words covering all but at most one row. Two two-dimensional tiles touch at most seven positions, since their two-by-two squares overlap. Thus b₂ is at least three. Every tile survives in two slices, giving 2bₖ ≥ 3bₖ₋₁. Hence b₃ ≥ 5 and b₄ ≥ 8. Eight survivors that touch at least 80 rows must therefore have distinct four-digit tails, even across the two column blocks.

---

# Where the finite search enters

## 7. Finishing the slice argument

Among eight distinct tails, at least five must survive in each slice of the next coordinate. Its digit counts are therefore 3,3,2 up to order. Name the corresponding sets of shorter tails A,B,C. To check A+C and B+C, visit each five-subset of 27 words. Exactly 54 cover all rows and 648 miss one. Try each choice of the shared pair C. Join the resulting records, permitting equal or overlapping A and B. Require at most one missing row across the three slices, including A+B.

There are 162 unordered cases. All cover every row. In each, four or more rows are forced into one suffix column. There are only two possible column blocks in the original slice. Four rows confined to two columns cost at least two dimensions. This completes the proposed eight-tile lemma subject to the small enumeration. A second check counts 324 ordered cases.

## 8. Exhausting the possible splits

With s terms every omission count is at most s − 9. The three counts sum to s. Thus s ≥ 14. At fourteen only 5,5,4 remains. At fifteen, move a coordinate of type 6,6,3 or 6,5,4 to the front if either occurs. Otherwise every coordinate is 5,5,5. At sixteen, any count seven leaves 7,2 or 6,3 or 5,4. Without a seven, a 6,6,4 coordinate can be moved to the front. The only remaining case has 6,5,5 everywhere.

The reduced searches classify one small group C under suffix-coordinate permutations and independent digit relabellings. These permutations preserve incidence. For sizes two through five, there are 4, 20, 144 and 1,245 classes respectively. Other groups can share tails. Relabelling does not justify deleting those overlaps.

To generate covers, one may select an uncovered row and branch over remaining tiles that touch it. Assign a completion to its least such available tile, discarding earlier choices only in that branch. If the row set is covered early, fill all remaining slots in order. The alternative enumerators use increasing subsets and masks for residual rows. The individual notes specify precisely which reduction each uses.

---

# What was checked, and what could fail

## 9. Tests of the proposed lower bound

A zero row costs one dimension. If m rows each have a single possible nonzero in the same column, they cost m − 1 dimensions together. More generally, r rows confined to c columns cost at least r − c when r exceeds c. A matching in the row and column graph bounds the size of a nonzero minor because such a minor needs distinct positions in its determinant expansion.

At fourteen terms, 9,668 complete covers and 9,824 cases missing one row reach the last simple test. The least losses are 13 and 12. At fifteen, twelve unbalanced cases confine 104 rows to 75 columns. Eleven balanced cases confine six rows to four columns. The stated 23 certificates are the survivors of earlier filters.

At sixteen, the sevenfold, 6,6,4 and all 6,5,5 searches leave 1,360, 931 and 8,082 records respectively. On these records alone, repeatedly remove a singleton row and its column or discard an empty row. Restoring a removed column can increase rank by at most one. At least five empty rows were discarded in every record. Earlier filters only need to exclude 242. Alternating parity then gives the proposed uniform upper bound of 240 for at most sixteen terms.

## 10. How to find a mistake

The principal risk is missing an admissible case. The final records alone cannot answer that objection. Rebuild the symmetry classes, permit repeated tails across groups and compare intermediate counts before checking the finalists. Our alternate order for 6,5,5 shares the original code. A lexicographic run for 6,6,4 shares the final tests. Separate implementations of a last step cannot exclude a common error in the reduction.

A single support of size at most sixteen with a nonzero minor of order 242 refutes minimality. Give the field, coefficients, deleted row and column, and exact arithmetic. A zero for one chosen minor proves little. A failed random search proves still less. The exploratory runs in the search folder are included so that their role is clear.

[Download all checks and their recorded outputs](https://alberttansinhon.com/tan-rank-lab/results/#record)

---

# What the matrix can tell a designer

## 11. A controlled comparison

Take real amplitudes x and let their rate of change be Jx. Choose J proportional to M and set the sum of its squared entries to 242. This is the lossless case in van der Schaft and Maschke, [Generalized port-Hamiltonian DAE systems, p. 32, equations (1)–(2)](https://pure.rug.nl/ws/portalfiles/portal/77024376/1_s2.0_S0167691118301695_main.pdf#page=3) with identity energy matrix. Skew symmetry keeps half the squared length of x constant. The one-dimensional kernel gives one stationary direction. The other directions form 121 rotating pairs.

Each tile adds sixteen undirected links. With seventeen tiles the scale is the square root of 242/544. Coordinates 36 and 85 form an isolated pair. Starting from a unit pulse at 36 gives cos(at) at 36 and −sin(at) at 85, where a is the scale. Every other amplitude remains zero. A real instrument could test the prediction by recording leakage outside that pair, with an extra known link as a control.

At equal squared norm, the slowest periods of the signed 21-term, positive 18-term and positive 17 A matrices are 264.01, 1,946.55 and 51.25 reference cycles respectively. One reference cycle is 2π model time units. The largest connected groups have 239, 217 and 225 coordinates. The design with the fastest slowest mode and the design with the largest connected group are different.

## 12. Sensitivity

For each design, 256 trials independently varied every tile weight by a uniform factor between 0.99 and 1.01 before a common rescaling. The sixteen links of a tile vary together. The seed was 20261215 plus the term count. Across all 768 runs no additional pair fell below the numerical threshold of 10 to the power −10. For 17 A the nominal smallest positive angular frequency lies strictly between 0.01951105 and 0.01951107 by a separate rational inertia calculation.

This is a model comparison. Real periods, construction cost, damping and noise require measurements. There is no general inference that removing a term improves performance.

[Move the pulse and introduce damping](https://alberttansinhon.com/tan-rank-lab/physics/#pair)

---

# A teaching test and a research agenda

## 13. Return to the club

Append a zero to 242 numbers and form y = Mx using construction A. The leading square block has determinant one. The first 242 columns therefore generate every vector satisfying the one equation vᵀy = 0, over the reals and also over the integers. For integers, solve first in the leading block using its integer inverse. The last entry is then forced because v(242) = 1.

A lost output is recoverable exactly where v is nonzero. Add the known signed entries and divide their negative sum by the missing coefficient. Only seventeen positions qualify. Elsewhere even changing the erased number by one leaves the equation intact. This conclusion allows unrestricted integer inputs. Known bounds on the original counts could add information.

A club concerned solely with one known erasure should send its original counts and their sum. That simpler check covers all positions. Here the sparse solution answers a different design question. The exercise asks students to find the precise point at which an impressive rank ceases to answer their practical question.

## 14. Connectivity and quantum information

In a model with five three-level coordinates, ask whether a seventeen-term support of rank 242 can connect all 243 vertices. A candidate needs both a rank certificate and a spanning tree. The three examples in this study do not decide that existence question by enumeration.

Divide the entries of construction A by the square root of 544 and treat them as amplitudes for two registers. Its Schmidt rank is 242 by the [matrix correspondence, p. 5](https://arxiv.org/pdf/1612.06491#page=5). For the normalised state, let p denote each positive squared singular value. Summing −p log₂ p gives 7.26427 bits for 17 A and 7.27669 for 18, below the equal-weight value of 7.91886. Rank cannot tell us how evenly the occupied directions are used. These are numerical results from entropy.py. Physical preparation remains untested.

## Reproduction and discussion

The [research record](https://alberttansinhon.com/tan-rank-lab/results/) links the evidence, proof notes and software. The [applications page](https://alberttansinhon.com/tan-rank-lab/physics/#fields) separates proposed tests from measurements. Readers can compare the [original challenge](https://github.com/Albertito-AI/atlas-open-mathematics/issues/31) and report counterexamples, prior work or replication failures with enough detail to repeat the check.

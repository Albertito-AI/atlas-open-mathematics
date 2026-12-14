# What would count as an earlier result?

**14 December 2026 · First literature screen · Priority unresolved**

This record accompanies the Atlas rank and emissions experiments. OpenAI Codex assisted with retrieval and comparison. The findings below distinguish related work from a theorem that entails the entire claim. An earlier result under different terminology would matter just as much as an exact title match.

## Matrix rank

The comparison concerns the **largest ordinary matrix rank in a linear span** of Kronecker products of alternating matrices. Matrix rank of one pure product, minimum tensor decomposition length, border rank and asymptotic rates answer different questions.

| Earlier source and passage checked | Consequence for the claim |
|---|---|
| Li, Qiao, Wang and Duan, [Theorem 12, pp. 9–10](https://arxiv.org/pdf/1612.06491#page=9) | The identical odd-size one- and two-copy cases have precedent. Pairing invertible two-copy examples settles even numbers of identical copies. |
| Briand, Luque, Thibon and Verstraete, [§ IV, eq. (55), pp. 9–10](https://arxiv.org/pdf/quant-ph/0306122#page=9), and Di Trani, de Graaf and Marrani, [§ 7.1, p. 18](https://arxiv.org/pdf/2305.01270#page=18) | The three sums in the exceptional triple are the established normal-form directions. The latter paper identifies their span as a Cartan subspace. In the Atlas contraction, distinct sums pair to zero through coordinate agreement. This makes a three-dimensional kernel on the generic family unsurprising. Treat the rank-24 argument as a derivation from known structure. |
| Abuaf and Boralevi, [eq. (6.6), p. 28](https://arxiv.org/pdf/1312.0963#page=28), and Andrade, Marchesi and Miró-Roig, [Example 3.7, p. 13](https://arxiv.org/pdf/1803.11237#page=13) | Earlier full-rank block constructions also arise in orthogonal bundle theory. The second example uses factors of sizes five and four. Unequal sizes alone give a weak basis for claiming novelty. |
| Lundqvist and Nicklasson, [Proposition 4.4 and proof, p. 11](https://arxiv.org/pdf/1803.03563#page=11) | A related exceptional kernel occurs for multiplication in the exterior algebra on nine generators. Compare the ambient space and the restricted map before transferring a rank. |
| Atlas Open Mathematics, [earlier second-order induction, fixed revision](https://github.com/Albertito-AI/atlas-open-mathematics/blob/3caaf55e75a3ff6c8f82967ff1006abcfa31fd73/research/holography/experiments/second_order_induction.md) | The proposal for equal sizes three at odd depths from five in characteristic zero predates this software release. |

**Priority question.** Does earlier work imply the exact finite maximum for arbitrary lists of sizes at least three over every infinite field of characteristic other than two? Particularly useful leads would establish the odd powers from five or supply an equivalent general construction. This screen did not resolve that question. A small determinant certificate supports a lower bound. Its existence, sparsity and historical priority are separate issues.

## Emissions bonuses

| Earlier source and passage checked | Consequence for the claim |
|---|---|
| George P. Baker, [*Incentive Contracts and Performance Measurement* (1992), abstract](https://ideas.repec.org/a/ucp/jpolec/v100y1992i3p598-614.html) | The difference between the contractual measure and the principal's objective is well established. |
| Robert A. Ritz, [*Linking Executive Compensation to Climate Performance* (2022), abstract](https://cmr.berkeley.edu/2022/05/64-3-linking-executive-compensation-to-climate-performance/) | Climate-related executive pay design already has a substantial practical context. |
| Haoyang Li and Nan Wu, [*Emission pricing, emission rebound, and the coverage scope of incomplete regulations* (2022), abstract](https://ideas.repec.org/a/eee/jeeman/v113y2022ics0095069622000389.html) | Their model generates a U-shaped aggregate response to pricing under incomplete coverage. The regulated share of firms and the weight on suppliers in a manager's contract have different meanings. |
| Minjia Li, [*Climate-linked Pay and Supply Chain Management*, 27 November 2023, seminar abstract](https://www.hkubs.hku.hk/event/climate-linked-pay-and-supply-chain-management/) | The abstract reports an association between pay metrics and outsourcing of emissions. It cannot establish the particular switch in the fictional Atlas ledger. |
| Atlas Open Mathematics, [*When does an emissions bonus reward the worse proposal?*, fixed revision](https://github.com/Albertito-AI/atlas-open-mathematics/blob/3caaf55e75a3ff6c8f82967ff1006abcfa31fd73/docs/BOARDROOM_WHITE_PAPER.md) | The original fictional ledger, ranking reversal and weighted measure predate the search. |

**Priority question.** Has an earlier threshold-contract model already characterised the precise coverage interval in which raising a target changes the chosen project, increases total emissions and preserves the bonus at both targets? An equivalent inequality in a different application counts. Different numerical examples alone do not constitute distinct discoveries. A prediction about people requires behavioural evidence.

## Search record and remaining risks

The first pass used public web search and full-text arXiv retrieval. Selected query strings follow.

- `"maximal Schmidt rank" "skew-symmetric" power alternating tensors generic matrix space qutrits 24 rank`
- `"tensor powers" Werner-Holevo channel maximum output rank qutrit antisymmetric subspace tensor rank odd 27`
- `"three qutrits" "centralizer" "Cartan subspace" classification`
- `orthogonal instanton bundles of maximal rank tensor product alternating matrices odd all dimensions quadrics Segre embeddings Pfaffian`
- `"partial coverage" emissions outsourcing carbon regulation leakage supplier "non-monotonic" economics carbons accounting performance pay threshold`
- `"tightening" "threshold" goals contractual incentive nonmonotonic reward distortion unintended consequences multitasking threshold contract metrics tasks gaming performance measurement objective modal economics`

Coverage was selective and English-led. Mathematics entries identify inspected passages. Economics entries identify abstracts only. A full citation-chain review, specialist database search, working-paper version comparison and independent evaluation remain open. For a priority lead, give the earliest verifiable version, precise page or theorem, assumptions and a translation into the present variables. Preserve negative as well as positive findings.

## Review of the generated two-term rank rule

**Assessment on 14 December 2026.** The search with seed `20261214` fitted coefficients `[1, -2, 0]`. The two-term rule follows from a familiar forest calculation. It is useful for testing discovery software. No priority claim is warranted.

Let $m$ be the number of factors. A word chooses one elementary skew matrix $E_{ij}-E_{ji}$ in each factor. Its active coordinates form a box of $2^m$ vertices. In each box, every vertex pairs with its opposite, obtained by switching all chosen digits. This gives a perfect matching. For two **distinct** words with **nonzero** coefficients, let $t$ count their common active vertices. The predicted rank is

$$
2^{m+1}-2t.
$$

**Proof.** If the boxes meet, some factor uses two distinct pairs with just one common digit. Flipping the common digit in either word leaves the other box. Consequently each shared vertex and its two neighbours form a separate three-vertex path. Together the two matchings have $2^m$ edges, of which $2t$ belong to these paths. The remaining edges are isolated. Each isolated edge gives a matrix block of rank two. Each path block also has rank two because its two leaf rows are proportional and its central row is independent of them. Unused vertices give zero rows and columns. Adding ranks gives $2(t+2^m-2t)$, as claimed. This argument allows unequal nonzero edge weights in opposite directions.

**Failure beyond the fitted domain.** In dimensions $(3,3)$, take the zero-based words 0, 1 and 2 with unit coefficients. They sum to $A_{01} \otimes (A_{01}+A_{02}+A_{12})$, where $A_{ij}=E_{ij}-E_{ji}$. Each factor has rank two over the rationals, so their product has rank four. All three pairwise overlaps equal two. The extrapolation gives $12-2(2+2+2)=0$. This counterexample concerns the extension to three terms. The maximum over all linear combinations is a different question.

**Prior work.** The search included `skew rank of tree twice the matching number graph theorem skew rank trees`. Fan, Wang and Wang, [Lemma 2.1, p. 3](https://arxiv.org/pdf/1107.0400#page=3), give the signed-forest nullity identity. Wang and Zhou, [Theorem 3.3, pp. 7–8](https://arxiv.org/pdf/1206.3409#page=7), give the corresponding skew-rank identity over a field for connected graphs with no even cycles. The block argument above covers both parities of the number of factors directly.

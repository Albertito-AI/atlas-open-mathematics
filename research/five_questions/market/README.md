# Can one rotating plan rescue any two traders?

**F05 · Combinatorial design and markets · White paper for review · Revision 1 · 15 December 2026**

Nine traders sit around a circular market. Two traders discover that they cannot work from their assigned stalls today. All nine stalls are sound. Each affected trader needs to exchange places with someone unaffected. The organiser has printed one card with two swaps. She may turn it round the circle by any number of places. Everyone named on the rotated card must carry out the indicated swap.

Write **0 with 1, 2 with 4** on the card. Will that really deal with all 36 possible emergencies? And could a market with 49 traders manage with four swaps?

The answers under the rules below are yes and, on our finite evidence, no. The obstruction at 49 is a trader who can appear on the card but can never be given a suitable partner.

## The question

Let $q\ge3$ be odd, $n=q^2$, and label the stalls $0,\ldots,n-1$ with arithmetic modulo $n$. A card selects $k$ distinct positions and partitions them into pairs. Its $n$ translations add the same offset to every position. Only one translation is used after the two affected traders become known. Assume all swaps with unaffected partners are feasible and no outside preference information is available.

1. For every two affected positions there must be a translation containing both, paired with **different, unaffected** people.
2. Across the printed schedule of all translations, no unordered pair may be assigned to swap twice.

The second rule spreads commitments across partners. It is a design choice. We measure the cost of a card by its longest swap, using circular length $\min(|a-b|,n-|a-b|)$. Set $k=q+1$ and let $\rho(q)$ be the least such cost, or infinity if no card works.

**Are there infinitely many odd $q$ with $\rho(q)\le2q$?** In other words, can we handle all emergencies while moving the fewest possible people and keeping every individual journey within twice the square root of the market size? Even the existence question without the distance cap deserves attention. At $q=9$ the cap of 18 is already less than half the circumference.

## Why the card must have at least this many names

One translation protects all unordered pairs of selected people except the swap partners themselves. It protects exactly

$$
\binom{k}{2}-\frac{k}{2}=\frac{k(k-2)}{2}
$$

emergencies. Multiplying by $n$ and comparing with $n(n-1)/2$ gives $(k-1)^2\ge n$. At $k=q+1$ equality holds. Every emergency must then have exactly one solution.

On the nine-stall card, the protected pairs are 02, 04, 12 and 14, with lengths 2, 4, 1 and 3. A pair of length 3 such as 7 and 1 is therefore helped by rotating 14 by six places. The card now swaps 6 with 7 and 8 with 1.

## Turn the schedule into one picture

An unordered pair of each fixed length visits all $n$ pairs of that length exactly once as it rotates. No nontrivial rotation can interchange the endpoints, since $n$ is odd. There are $(n-1)/2$ lengths. It follows that the protected pairs on the original card must use each length exactly once. The partner pairs must have distinct lengths by rule 2.

This gives a test on a selected set of $q+1$ positions.

- Each length must occur once or twice among **all** its pairs. Exactly $(q+1)/2$ lengths occur twice.
- For each doubled length, choose one of its two pairs as a swap. The choices must use every selected position exactly once.

These conditions suffice. Removing the chosen pairs leaves one protected pair of each length and the swaps never repeat across translations. In particular the largest doubled length is the cost, so $\rho(q)\ge(q+1)/2$. The cost depends only on the selected set once some matching exists.

## The missing partner at 49

For a 49-stall market consider the following eight positions.

$$
X=\{0,1,2,5,24,33,36,44\}.
$$

Check the 28 distances. They include all 24 possible lengths. These are the only repetitions.

| Length | First pair | Second pair |
|---:|---|---|
| 1 | 0 and 1 | 1 and 2 |
| 3 | 2 and 5 | 33 and 36 |
| 5 | 0 and 5 | 0 and 44 |
| 18 | 2 and 33 | 5 and 36 |

Position 24 is absent from this table. Any partner we assign it will take away the only protected pair of some length.

Why does one example settle the entire search? The finite enumeration below finds precisely 336 sets through zero passing the distance test. It compares them as sets, element by element, with the images

$$
\{a(x-b)\bmod49:x\in X\},\qquad b\in X,\quad 1\le a<49,\quad 7\nmid a .
$$

The two collections agree. Multiplication by a unit permutes the classes of differences up to sign. This preserves which lengths are repeated and hence the obstruction at the image of 24. It need not preserve the **numerical** lengths. That is why we do not use this symmetry to minimise cost. Every candidate set can be translated through zero, so none works at 49.

## Finite checks

| $q$ | Sets through 0 passing the distance test | Valid paired cards through 0 | Minimum cost | Example swaps |
|---:|---:|---:|---:|---|
| 3 | 36 | 24 | 2 | 0 with 1, 2 with 4 |
| 5 | 960 | 240 | 6 | 1 with 2, 9 with 12, 0 with 6 |
| 7 | 336 | 0 | Impossible | No card |

These are counts with labels retained. Each search grows increasing subsets, stopping a branch at a third copy of a length or more than $(q+1)/2$ doubled lengths. Neither defect can disappear as positions are added. At a full set these tests force every length to occur, by the total pair count. The remaining search tries both possible edges at each doubled length.

- [Python](check.py) · [output](report.txt). Require positions 0 and 1. Every solution has a protected pair at distance one and can be rotated accordingly. The counts of sets become 14, 204 and 50. For every valid matching the code actually rotates the card, counts protected pairs and tests repeated commitments.
- [C++](f05_orbit.cpp) · [output](orbit.txt). Require only 0. This implementation records the full cost distribution and verifies the 336-set identity. Both implementations rely on the same mathematical reduction.

Run these commands in this directory on Linux. Reference runs used CPython 3.12.16 and GNU C++ 14.2.0, one process per command, a 120-second limit, no downloads or spending. The results for the three sizes motivated the distance question.

~~~sh
python3 -B -I check.py
g++ -std=c++17 -O3 f05_orbit.cpp -o orbit
./orbit
~~~

## Educational thesis

Having enough possibilities in total may conceal a person with no feasible assignment. Ask learners to check the distances first and the people second. A correct answer must explain why preserving one copy of every length leaves a further matching problem.

**Transfer exercise.** On positions 0, 1, 2, 4 in the nine-stall market, could the organiser have paired 1 with 2 instead?

<details>
<summary>Worked answer</summary>

Length one occurs on 01 and 12. Length two occurs on 02 and 24. Using 12 blocks both length-two options through their common endpoint 2. Thus 01 is forced, followed by 24. If the partner repetition rule were removed, the general argument limiting each length to two occurrences would need reconsideration.

</details>

## Literature and next test

The 15 December 2026 screen covered difference bases, almost difference sets, cyclic graph designs and cocktail party graphs.

- Banakh and Gavrylkiv, [*Difference bases in cyclic groups*, p. 1](https://arxiv.org/pdf/1702.02631), study covering a group by differences. The first stage of our problem also limits multiplicities.
- In [Nowak's terminology, p. 2](https://arxiv.org/pdf/1409.0114#page=2), the selected positions must form a $(q^2,q+1,1,q^2-q-2)$ almost difference set. Each doubled circular length supplies two repeated directed differences.
- The protected graph is the complete graph on $q+1$ vertices with a perfect matching removed, often called a cocktail party graph. [Rosa's cyclic decomposition criterion, Theorem 1 in this account](https://ajc.maths.uq.edu.au/pdf/49/ajc_v49_p061.pdf#page=4), locates the protected-edge condition in classical graph labelling. Here the deleted matching also has distinct lengths and a cost.

A useful attack is to bound how many vertices the doubled lengths can touch. An infinite family of sets satisfying the distance counts alone would still leave the assignment problem. This is a mathematical allocation model. No evidence of trader behaviour or real market gains is claimed.

**Verification.** Two internal finite searches and a proposed reduction. **Novelty.** Equivalent design results and priority remain unresolved. **Publication.** Working paper for review. Albert Tan Sin Hon directs the programme. OpenAI Codex assisted with formulation, proofs, checking and writing.

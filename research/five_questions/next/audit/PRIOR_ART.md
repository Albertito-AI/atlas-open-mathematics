# What survives a change of language?

**F01 and F02 · Literature check · 15 December 2026**

The most useful match came from thinking of a ruler as a coloured path. An older theorem then settles the question of perfect identification without errors. The required margin when readings can be wrong still needs a separate argument.

## The ruler

Give the path on $L+1$ vertices the labels $0,\ldots,L$. Colour the marks red, including both endpoints, and the other vertices white. Graph distance along this path is ordinary distance on the ruler. For any internal mark $x$, the counts of red vertices at successive positive distances are exactly the missing-distance counts $H_x$ in F02. The total list of readings after the loss is the intact list minus those counts.

1. **Identification without errors.** [Marcelo, Tolentino, Garciano, Ruiz and Buot, *On the Vertex Identification Spectra of Grids*, 2022, p. 82, Lemma 1](https://www.rs.tus.ac.jp/jcdcggg/JCDCG3-2022Proceedings%28r2%29.pdf#page=82) show that for a path on more than four vertices, an asymmetric colouring with red ends distinguishes every vertex by its counts. This implies identification of every internal deletion on an asymmetric ruler. At the omitted size $L=3$, the requirement of at least four marks forces the full symmetric path. Conversely, a symmetric ruler with at least four marks has a reflected pair of distinct internal marks giving identical lists. The zero-error conclusion already follows from this literature and reflection.
2. **Terminology.** [Hakanen and Yero, *Complexity and Equivalency of Multiset Dimension and ID-colorings*, §2, Theorem 2.1, pp. 317–318](https://arxiv.org/pdf/2303.06986#page=3) formalise the equivalence of these graph codes and distance multisets. All our candidate centres are marked, so adding distance zero adds exactly one identical entry to every record. In contrast, the [outer resolving condition of Gil-Pons and colleagues, Definition 2.1](https://arxiv.org/pdf/1902.03017#page=2) compares vertices outside the landmark set.
3. **Error correction.** [Kovačević and Vincent Y. F. Tan, *Codes in the Space of Multisets*, pp. 3–4, equation (2) and Theorems 1–2](https://arxiv.org/pdf/1612.08837#page=3) supply the half-$\ell_1$ distance and the strict threshold $d>2e$ for correction of $e$ substitutions. To use a finite alphabet here, pool all out-of-range readings in a single extra symbol. Every valid record has zero multiplicity there, so this leaves its distance to a received record unchanged. Identical records for two deletions must first be treated as a failed design.

The F02 questions that merit further checking are the numerical count of runs after reflection and the least span when the required separation grows with the number of marks. The zero-error lemma and the coding threshold should carry no priority claim.

## The clocks

[Zhi-Wei Sun, *A local-global theorem on periodic maps*, Theorem 1.1(ii), preprint p. 2](https://arxiv.org/pdf/math/0404137#page=2) gives a general version of the fixed-range step in the first F01 argument. When the integer quotient ranges stay fixed, extend each congruence indicator to the entire integer line. The resulting sum of periodic maps is forced to be constant if it is constant on sufficiently many consecutive integers. The required length counts the distinct fractions furnished by the periods. With periods $1,\ldots,p$ it is at most $1+p(p-1)/2$. The arithmetic still has to supply such a block. A change in a quotient cutoff can invalidate the periodic extension outside the block. The theorem by itself does not decide growth of the first collision.

## Search record and limits

Searches covered unordered remainders, unknown modulus correspondence, shuffled residue labels, periodic maps on consecutive integers, multiset codes for permutation channels, distance-degree sequences, multiset resolving sets and asymmetric identification colourings of paths. They included web-indexed arXiv, MathOverflow, Mathematics Stack Exchange and OEIS material. The prefixes checked through web search were $2,4,8,10,30,32,49,114,172$ and $4,7,8,11,11,14,16,19,20$. Direct OEIS sequence-query pages were inaccessible during this check. There is no claim of a complete database search.

**Verification.** The cited statements and their scope were checked in the linked texts. **Novelty.** No source inspected settled either principal asymptotic question. Equivalent results under other terminology remain possible. **Publication.** Internal literature note for public review. Albert Tan Sin Hon directs the programme. OpenAI Codex assisted with searching and comparison.

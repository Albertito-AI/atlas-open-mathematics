# What can a boundary observer know?

[Run the ten experiments, compare mutations and play Boundary Detective](experiments/README.md).

A boundary measurement can reveal a fifth compact dimension, miss the order of two material layers or transmit every classical symbol perfectly while erasing quantum coherence. Each outcome depends on what the observer may vary and what is held fixed. These ten proof challenges and ten research problems develop that question through geometry, probability, algebra and quantum information.

Maldacena's treatment of bulk and boundary, compact internal spaces and restricted observers supplies the point of departure. Each challenge specifies a mathematical model in which the question can be answered. Each research problem changes a hypothesis, states the resulting equation and identifies a calculation, obstruction or counterexample that could decide it. [Primary texts and mathematical precedents](sources.md)

| Proof challenge and worked solution | Theoretical research problem | Research queue |
| --- | --- | --- |
| [C01 · What do three labelled radial exponents reveal?](01-radial-spectrum.md) | [R01 · Metric recovery from twisted heat traces](01-radial-spectrum.md#r01) | Q0007 |
| [C02 · How can tiny dimensions add up to four?](02-thermal-dimension.md) | [R02 · Resolution of compact radii on a finite time band](02-thermal-dimension.md#r02) | Q0008 |
| [C03 · Can a boundary force distinguish the first layer?](03-layered-response.md) | [R03 · Noisy recovery of deeply buried matrix layers](03-layered-response.md#r03) | Q0009 |
| [C04 · Which four-terminal entropies admit a graph cut?](04-entropy-cuts.md) | [R04 · Maximum monogamy violation per internal bit](04-entropy-cuts.md#r04) | Q0010 |
| [C05 · Can any two shares recover a quantum secret?](05-erasure-tree.md) | [R05 · Critical correlations in a recursive erasure code](05-erasure-tree.md#r05) | Q0011 |
| [C06 · How do two singular tensor layers reach full rank?](06-skew-tensors.md) | [R06 · Odd tensor powers and stability of transmission](06-skew-tensors.md#r06) | Q0012 |
| [C07 · Which surfaces contribute to a sixth moment?](07-large-n-topology.md) | [R07 · A two-block crossover at the spectral edge](07-large-n-topology.md#r07) | Q0013 |
| [C08 · How noisy is dimension measured by causal order?](08-causal-diamonds.md) | [R08 · Recovering a torus from pair and triple order](08-causal-diamonds.md#r08) | Q0014 |
| [C09 · How much entropy can equal purity conceal?](09-replica-moments.md) | [R09 · The number of replicas needed for entropy density](09-replica-moments.md#r09) | Q0015 |
| [C10 · Can a perfect classical signal conceal dephasing?](10-channel-tests.md) | [R10 · Circuit depth and worst-case channel certification](10-channel-tests.md#r10) | Q0016 |

For a first encounter, try C03 with a scalar spring on either side of an unseen joint. Both orders give the same static response. Then turn on the internal restoring term and see which spring the boundary detects. C06 and C10 take the same question in opposite directions. Correlated choices can recover rank lost in a single layer, whereas measurements in a favourable basis can hide a complete loss of coherence.

Two comparisons reach across the collection. R01, R02 and R08 use phase twists, diffusion times and causal order to interrogate compact dimensions. A positive reconstruction result for one observable would have to be proved afresh for the others. R04 and R09 use different fragments of entropy data. Agreement for every singleton or for one integer replica leaves calculable freedom in a joint state.

## Run the finite checks

From the repository root, with Python 3.10 or later and its standard library, run

```sh
python -m unittest discover -s tests -p test_holography.py -v
python research/holography/rank_certificate.py
```

The rank script prints

```text
3 copies: leading 24 by 24 minor modulo 101 = 96
3 copies: rational rank = 24
5 copies: leading 242 by 242 minor modulo 101 = 64
```

A nonzero determinant modulo 101 certifies a nonzero integer minor. For five copies, skew symmetry supplies the matching upper bound of 242. For three copies, the exact row reduction determines the rank of the particular input. The checks for C02 and the phase gates in R10 use floating-point comparisons. The other fixtures use integers and rational arithmetic. The tests enumerate all order permutations through seven events and check all three erasure positions at alphabet sizes 3, 5 and 7. [Test source](../../tests/test_holography.py)

## Research record

| Attribute | Record |
| --- | --- |
| Assignment and inputs | [Atlas issue 22](https://github.com/Albertito-AI/atlas-open-mathematics/issues/22), revision 1. Starting repository commit `905e537942bcff1f78eb15041711c5d698ddeec7`. The ten research statements have stable [queue entries](../../data/research_queue.json). |
| Verification | Worked derivations and finite checks. Python 3.12.16 was used locally. A second calculation constructed each matrix entry from its row and column indices and used SymPy 1.14.0 over the field of 101 elements. It reproduced 96 and 64 and the three-copy rational rank 24. The standard-library script is the retained witness. |
| Novelty | The educational treatments were written for this repository. The sources identify established results. The research targets and the finite witness carry no priority claim. |
| Publication | Public working collection. The general research questions await independent mathematical review. |
| Direction and preparation | Project direction by Albert Tan Sin Hon. Research design, drafting and computational checks used OpenAI Codex (GPT-6). The finite experiments are deterministic. |

An attempt at a research problem should identify its queue ID, the observable, the assumptions on the hidden system and the range of parameters tested. Proofs, counterexamples and tighter bounds are welcome under the [research protocol](../../docs/RESEARCH_PROTOCOL.md).

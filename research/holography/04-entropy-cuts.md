# When does entanglement admit an area description?

## C04 · Three-party information from four boundary terminals

Let $G$ be a finite undirected graph with nonnegative edge capacities and four terminals $A,B,C,D$. For a terminal set $X$, define $S_0(X)$ as the minimum capacity of edges separating a vertex set $W$ from its complement under $W\cap\{A,B,C,D\}=X$. For any set function $S$ put

$$
I_3(S)=S(A)+S(B)+S(C)-S(AB)-S(AC)-S(BC)+S(ABC).
$$

Show $I_3(S_0)\le0$ for every such graph. Compare a unit-capacity four-leaf star with the four-qubit state $(|0000\rangle+|1111\rangle)/\sqrt2$. Can all single-terminal and three-terminal entropies agree while the sign of $I_3$ differs?

<details>
<summary>Hint and worked solution</summary>

Choose minimising cuts for $AB,AC,BC$. Give each vertex its three membership bits in this order. To construct four candidate cuts for $A,B,C,ABC$, map the resulting labels as follows.

| Input | Output |
| --- | --- |
| $000$ | $0000$ |
| $110$ | $1001$ |
| $101$ | $0101$ |
| $011$ | $0011$ |
| Every odd-weight input | $0001$ |

The four terminals have exactly their required output memberships. Every edge of the binary three-cube joins an even-weight input to an odd-weight input. Its outputs differ in one bit. By the triangle inequality no Hamming distance increases. Each graph edge contributes its capacity times the Hamming distance of its labels to the sum of cut costs. The four candidate costs therefore sum to at most the three input minima, and minimising each output can only lower this sum. This proves the inequality.

In the star $S_0(X)=\min(|X|,4-|X|)$, so $I_3=3-6+1=-2$. Every proper nonempty reduction of the displayed quantum state has two equal nonzero eigenvalues. With logarithms base two, $I_3=3-3+1=1$. The two descriptions agree on all four singletons and all four triples. Joint measurements of pairs distinguish them.

</details>

<a name="r04"></a>

## R04 · How much can quantum entropy move a graph beyond monogamy?

Let each internal vertex $u\in U$ carry a finite Hilbert space of dimension $d_u$. Give their joint system a pure state $\rho$. For $\lambda>0$ set

$$
S_\lambda(X)=\min_{W\cap\{A,B,C,D\}=X}
\left[c(\partial W)+\lambda\,S_\rho(W\cap U)\right],\qquad
H_*=\sum_{u\in U}\log_2 d_u>0 .
$$

Here $S_\rho(V)$ is the von Neumann entropy of the indicated tensor factors in bits, and $c(\partial W)$ is the cut capacity. The area-plus-entropy rule allows the minimising cut to change separately for each boundary subset.

**Research question.** What is the sharp universal constant

$$
C_*=\sup_{G,\rho,\lambda}\frac{\max\{I_3(S_\lambda),0\}}{\lambda H_*} \, ?
$$

Can different optimal cuts for the seven boundary subsets produce a larger ratio than a single four-party entangled state pinned to the terminals?

**Bounds to beat.** Give each terminal a private internal $d$-level system, connect each pair by an edge of capacity $M>\lambda H_*$ and use the pure state $d^{-1/2}\sum_{j=1}^d |j,j,j,j\rangle$. Each minimum follows its pin since a zero-cut assignment costs at most $\lambda H_*$. This yields $I_3=\lambda\log_2 d$ and $C_*\ge1/4$. Conversely, purity gives $S_\rho(V)\le H_*/2$ for every $V$, using the smaller log dimension on the two sides. Evaluating on a classical minimiser gives $0\le S_\lambda-S_0\le\lambda H_*/2$. Four positive and three negative terms in $I_3$, together with C04, give $C_*\le2$.

**First decisive test.** For four internal qubits catalogue all cuts and their changes of minimiser as capacities vary, starting with the pinned state above. A single finite graph and pure state with a certified ratio greater than $1/4$ defeats the pinned-value hypothesis. A sharper universal bound needs control of the overlaps among minimisers.

The classical inequality and the transfer of bulk entropy inequalities to a quantum extremal surface model are established results. The proposed optimisation fixes the total internal log dimension and asks for a quantitative violation. [Sources and pinpoints](sources.md#entanglement-reconstruction-and-tensor-rank)

## Replay the experiment

`python -m atlas_math boundary-lab r04` reproduces this investigation from the repository root. [Read the calculations](experiments/networks.md) · [Compare all ten experiments](experiments/README.md)

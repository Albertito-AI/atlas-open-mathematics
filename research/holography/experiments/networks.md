# Changing the cut, correlating the erasures and measuring the handle

These experiments use the area-plus-entropy observable, ternary erasure decoder and two-colour Gaussian moment defined in the [research collection](../README.md). The exact finite computations, seeded sampling and proposed asymptotic derivation answer different parts of those questions.

## Frozen search domains

| Experiment | Choices set before running the search | Quantities retained |
| --- | --- | --- |
| R04, Q0010 | Four labelled terminals each pinned to its own internal qubit with capacity $0,1/2$ or $5/4$. Each of the four edges of the internal square is absent or has capacity $3/4$. Use all $2^6$ simple graph states on the four qubits and $\lambda=1$. | Minimise all seven terms over all sixteen internal sides. Count signs, best and worst signed ratios, and disjoint classical and corrected minimiser sets. |
| R05, Q0011 | At $e=1/4$, bisect the whole $\kappa$ axis to at most 17 dyadic levels. Iterate up to 4,096 layers with outward rounding on a $2^{-40}$ grid. For the separate floating-point evolution, use six $e$ values, $\kappa=j/50$, and eleven selected correlations at $e=1/4$. | Return the full interval cover, unresolved intervals, depth-256 grid and selected depths through 1,024. Simulate 8,192 complete depth-four ternary trees per correlation at $\kappa=0,.84,.87,1$, using seeds 20261203 through 20261206. |
| R07, Q0013 | Enumerate all pairings of $2k$ labelled sides for $2\le k\le7$. Evaluate $u=0,1/4,1/2,3/4,1$. | Keep every genus count, complete genus-one length polynomials and each sorted triple of nonempty lengths. Retain full all-genus moments at $N=4$ for $k\le5$ and compare both exact endpoints. |

After inspecting orders two through seven we set aside $k=8$ to test a proposed formula. Its prediction and exhaustive outcome appear separately below.

## R04. How often does the quantum term actually change the cut?

For a four-qubit graph state, the entropy of an internal set $W$ equals the binary rank of the adjacency block from $W$ to its complement. The nonzero eigenvalues of the reduced state are equal. Classical cuts and corrected cuts can therefore be evaluated with integer quarter-bit costs. Here $H_*=4$. [Problem and definitions](../04-entropy-cuts.md#r04) · [Hein, Eisert and Briegel, Proposition 3, equations (41) to (43)](https://arxiv.org/pdf/quant-ph/0307130#page=7)

There were 1,296 capacity assignments and 64 labelled states. Eighteen distinct entropy profiles sufficed to compute all 82,944 results while retaining multiplicity. The signs of $I_3$ were positive in 25 cases, zero in 69,038 and negative in 13,881. Twenty positive results had $I_3=1/2$ and five had $I_3=1$ bit. The signed ratio $I_3/H_*$ spanned $[-5/8,1/4]$. In 48,867 graph/state pairs at least one boundary term forced a different minimiser. Across all 580,608 boundary terms there were 165,908 such switches. A switch requires disjoint sets of optimal internal sides, so a different tie-breaking choice alone cannot cause one.

| Internal state | Positive $I_3$ | Zero | Negative | Range of $I_3$ in bits |
| --- | ---: | ---: | ---: | --- |
| Product | 0 | 1,244 | 52 | $[-1,0]$ |
| Four-qubit GHZ, in its star graph basis | 5 | 1,050 | 241 | $[-5/2,1]$ |
| Bell pairs $AC$ and $BD$ | 0 | 1,084 | 212 | $[-5/2,0]$ |
| Cluster path $ABCD$ | 0 | 1,040 | 256 | $[-5/2,0]$ |

A maximum uses all four pins at $5/4$, no square edges and the GHZ star centred on $A$. A minimum uses those same pins, square edges $AB,BC,CD$ and state-graph edges $AB,AD,BC$. State-mask bits follow $AB,AC,AD,BC,BD,CD$. Among these finite examples no ratio exceeded the pinned benchmark $1/4$. Continuous capacities, other graph topologies and general pure states remain available in the universal optimisation. [R04 and the bounds $1/4\le C_*\le2$](../04-entropy-cuts.md#r04)

The mutation fixes the classical minimiser for boundary singleton $A$ with half-bit pins and no square. Its internal singleton costs one bit after adding GHZ entropy. Emptying the internal side costs only half a bit, which wins the corrected minimisation. This also supplies a hand-verifiable failure of frozen-cut evaluation.

## R05. An entire correlation slice within one dyadic cell

Write $a=x_{k,0}$ and $b=x_{k,1}$. At $e=1/4$ the stationary observable is $p_k=(3a+b)/4$. The following statements concern the physical initial state $(0,1)$ and every parameter in each indicated interval. [Decoder and transition matrix](../05-erasure-tree.md#r05)

| Correlation range | Conclusion |
| --- | --- |
| $0\le\kappa\le111571/131072$ | $p_k\to0$ as $k\to\infty$. |
| $111571/131072<\kappa<111572/131072$ | The interval certificates leave this open interval unresolved. |
| $111572/131072\le\kappa\le1$ | $p_k\ge27/128$ for every depth. |

The two bounds on $\kappa$ are approximately $0.8512191772$ and $0.8512268066$. Their separation is $1/131072$. The proof does not require a unique transition or monotonicity of $p_k$ as a function of $\kappa$.

**Interval proof.** Write $f(z)=z^2(3-2z)$. The map preserves coordinate order $a\le b$ and is increasing in each coordinate. The weights on $b$ in its two rows are $(1-\kappa)/4$ and $(1+3\kappa)/4$. On a closed cell $[l,h]$ the largest first row uses $l$, the largest second row uses $h$, and the two smallest rows use the opposite endpoints. Integer rational evaluation followed by upward or downward rounding yields enclosing component bounds for every parameter in the cell. Rounding maintains order because the largest possible first-row weight is $1/4$ and the smallest possible second-row weight is $1/4$.

If an upper iterate has maximum $m<1/2$, every subsequent maximum is bounded above by the scalar iterates of $f(m)$. Those iterates decrease to zero. For persistence, fix $b_*=27/32$ and obtain a candidate $a_*$ by making 24 downward first-row updates from zero with $b_*$ fixed. Check *both* lower row values at $(a_*,b_*)$ and require each to dominate its input. Also require the first lower iterate of $(0,1)$ to dominate $(a_*,b_*)$. These two inequalities propagate componentwise for every later depth. Depth zero itself has $p_0=1/4$. The resulting lower bound is $b_*/4$. As a hand check, $\kappa\ge23/27$ gives $(1+3\kappa)b_*/4\ge3/4$, so $f(3/4)=27/32$ sustains the second coordinate by itself.

Adaptive subdivision terminated with eleven recovery cells, six persistence cells and one unresolved cell. The slowest recovery certificate, $[111570,111571]/131072$, took 1,317 layers before its upper maximum passed below $1/2$. For comparison, ordinary floating-point iteration at $\kappa=.851$ gives $p_{64}\simeq .215550$ and $p_{256}<10^{-12}$. At $\kappa=.852$ it gives $p_{64}\simeq .219231$ and $p_{1024}\simeq .218991$. A short apparent plateau does not establish the eventual basin.

**Independent simulation.** Every generated child is conditionally independent of its siblings given its parent bit. Every tree receives a new stationary root. Decoding proceeds bottom up and requires at least two surviving children. The simulation samples the 121-node tree directly, without using the probability recursion as a sampler.

| $\kappa$ | Failures among 8,192 trees | Observed fraction | Depth-four recursion |
| ---: | ---: | ---: | ---: |
| 0 | 5 | .000610 | .000454 |
| .84 | 1,907 | .232788 | .229849 |
| .87 | 1,964 | .239746 | .239028 |
| 1 | 2,064 | .251953 | .250000 |

For independent Bernoulli trials, Hoeffding's bound and a union bound give simultaneous coverage at least $99\%$ using half-width $\sqrt{\log(800)/(2\cdot8192)}\simeq .020199$, clipped at zero and one. All four predicted probabilities fall inside these intervals. The seeded generator supplies reproducibility. At $\kappa=1$ true descendants share their root bit and $p_2=1/4$. The mutation drops that conditional dependence and obtains $f(f(1/4))=1075/16384$. [Hoeffding, *Probability inequalities for sums of bounded random variables* (1963)](https://doi.org/10.1080/01621459.1963.10500830)

## R07. Lengths inside a genus-one Wick pairing

Glue the sides of the rooted polygon in opposite directions according to the pairing $\pi$. The cycles of $\gamma\pi$, with $\gamma=(1\,2\,\cdots\,2k)$, give the quotient vertices. Euler's formula gives $g=(k+1-|V|)/2$. For a quotient graph define $w_\pi(u)=\sum_F u^{|F|}$, summing over all even-degree edge subsets. Loops and parallel edges are individual edges. Let $h_{k,\ell}$ count pairs $(\pi,F)$ of genus one and length $\ell$, including the empty subset. [Wick model, spin expansion and normalisation](../07-large-n-topology.md#r07)

| $k$ | All pairings | $h_{k,0},h_{k,1},\ldots,h_{k,k}$ | Mean nonempty length | Mean $w_\pi(1/2)$ at genus one |
| ---: | ---: | --- | --- | --- |
| 2 | 3 | 1, 2, 1 | $4/3$ | $9/4$ |
| 3 | 15 | 10, 15, 12, 3 | $8/5$ | $167/80$ |
| 4 | 105 | 70, 84, 84, 36, 6 | $64/35$ | $1103/560$ |
| 5 | 945 | 420, 420, 480, 270, 80, 10 | $128/63$ | $2525/1344$ |
| 6 | 10,395 | 2310, 1980, 2475, 1650, 660, 150, 15 | $512/231$ | $17797/9856$ |
| 7 | 135,135 | 12012, 9009, 12012, 9009, 4368, 1365, 252, 21 | $1024/429$ | $127789/73216$ |

The initial scan covered 146,598 pairings, of which 14,823 have genus one. In that genus $w_\pi(0)=1$ and $w_\pi(1)=4$. For the full model through $k=5$ at $N=4$ the endpoint sums agree with the ordinary one-block moments at sizes four and two respectively. For example $M_4(4,0)=33/16$, $M_4(4,1/2)=137/64$ and $M_4(4,1)=9/4$. The mutated algorithm strips self-loops from the unique crossing at $k=2$. Its weight at $u=1/2$ drops from $(1+u)^2=9/4$ to $1$.

### A proposed all-order derivation for the genus-one sector

The argument applies a published bijection to the weighted observable in R07. Its length formula and limiting calculation are offered for independent mathematical review. The data at $k=8$ were held back from discovery. We make no priority claim.

Write $C_k=\binom{2k}{k}/(k+1)$ and $\epsilon_1(k)=C_k\binom{k+1}{3}/2$. The proposed coefficient formula is

$$
h_{k,0}=\epsilon_1(k),\qquad
h_{k,\ell}=\frac{k-1}{2}\,\ell\binom{2k}{k-\ell},\qquad 1\le\ell\le k.
$$

1. A rooted one-face map determines its polygon labels by traversal from its root, so pairings in this convention have the usual rooted-map multiplicities. Each genus-one map has two trisections. Distinguishing one gives a rooted plane tree with three distinct marked vertices. The forward map from the tree identifies these vertices and preserves every edge. A nonempty even subset of the quotient pulls back to an edge set in the tree with odd degrees confined to the three marks. There must be exactly two odd vertices, since parity forces an even number and a tree has no nonempty even subset. The unique path joining that pair has the required parity. Symmetric difference with that path is even and therefore empty. Conversely each pair of distinct marks supplies a nonempty path that becomes even in the quotient. A given pair of vertices in a $k$-edge tree admits $k-1$ choices for the third mark. Dividing by the two trisections gives $h_{k,\ell}=(k-1)B_{k,\ell}/2$, where $B_{k,\ell}$ counts unordered vertex pairs at distance $\ell$ across rooted plane trees. [Chapuy, *Advances in Applied Mathematics* 47 (2011), 874–893, Lemma 3, Proposition 1 and Corollary 1](https://arxiv.org/pdf/1006.5053) · [Published article](https://doi.org/10.1016/j.aam.2011.04.004)

2. Let $T=1+zT^2$ enumerate rooted plane trees by edge count. Put $P=zT^2=T-1$. A marked path from the root to a vertex at depth $j$ has series $TP^j$. Each ancestral vertex chooses a child, with arbitrary ordered forests on both sides. Count pairs at distance $\ell$ whose least common ancestor is the root. If the root is one endpoint, the contribution is $TP^\ell$. If the endpoints lie on two distinct branches, order the branches from left to right. For a fixed split $1\le j<\ell$ their contribution is $z^2T^3(TP^{j-1})(TP^{\ell-j-1})=TP^\ell$. The least common ancestor can have arbitrary depth, contributing $1/(1-P)$. Thus
   $$
   \sum_k B_{k,\ell}z^k=\frac{\ell TP^\ell}{1-P}=z(P^\ell)'.
   $$
   The last equality follows by differentiating $P=z(1+P)^2$. Lagrange inversion gives $B_{k,\ell}=\ell\binom{2k}{k-\ell}$.

3. Select a uniform genus-one pairing and one of its three nonempty subsets uniformly. Then
   $$
   \Pr(L=\ell)=\frac{2\ell}{k}\frac{\binom{2k}{k-\ell}}{\binom{2k}{k}},\qquad
   \mathbb E L=\frac{4^k}{2\binom{2k}{k}}\sim\frac{\sqrt{\pi k}}2.
   $$
   For the mean, use symmetry to sum the positive half of the second central moment of $\mathrm{Binomial}(2k,1/2)$. For $\ell/\sqrt{k}\to x$, the binomial ratio is $\prod_{j=0}^{\ell-1}(k-j)/(k+j+1)\to e^{-x^2}$. This follows by expanding the logarithm uniformly on bounded $x$. Each factor is at most $\exp(-(2j+1)/(2k))$, so the product is bounded by $\exp(-\ell^2/(2k))$. Riemann sums then yield a limiting density $2x e^{-x^2}$ on $x\ge0$.

4. With $k=\lfloor\tau N^{2/3}\rfloor$, set $u=1-\lambda N^{-\alpha}$ for fixed $\tau,\lambda>0$. The genus-one mean weight equals $1+3\mathbb E[u^L]$. For $\alpha>1/3$ it tends to $4$. For $\alpha<1/3$ it tends to $1$, using the absence of an atom at zero for $L/\sqrt{k}$. At $\alpha=1/3$ the proposed limit is
   $$
   1+3\int_0^\infty 2x\exp(-x^2-\lambda\sqrt{\tau}\,x)\,dx.
   $$
   The additive genus-one contribution to $M_{2k}/C_k$ has the extra factor $N^{-2}\epsilon_1(k)/C_k\to\tau^3/12$. Controlling all higher genera and the interchange with their sum remains necessary to answer the full research question.

**Held-back order eight.** The formula predicted coefficients $[60060,40040,56056,45864,25480,9800,2520,392,28]$. A separate enumeration using endpoint union-find and parity of all edge subsets of each genus-one quotient produced the same nine integers. Among 2,027,025 pairings, the counts by genus zero through four were $[1430,60060,570570,1169740,225225]$. The supplied Python replay labels quotient vertices by permutation cycles.

## Reproduction

The standard-library functions return the full finite histograms, signed extrema, floating-point evolutions, interval certificates, simulation counts, length triples, varied coupling values and mutation controls. Run the following from the repository root. The last command deliberately repeats the larger holdout. [Experiment source](../../../atlas_math/boundary_lab/networks.py) · [Independent oracles](../../../tests/test_boundary_networks.py)

```sh
python -m unittest discover -s tests -p test_boundary_networks.py -v
python -c "from atlas_math.boundary_lab.networks import r07_holdout; print(r07_holdout())"
```

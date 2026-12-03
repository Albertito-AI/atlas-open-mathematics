# When do a few measurements identify a hidden system?

These experiments ask what a short causal chain, a handful of moments, or two measurement bases reveal about a system. The calculations below use spatial dimension two, probability vectors of bounded support and a chain of local quantum gates, respectively. Each experiment includes an altered rule with a known counterexample. [Implementation](../../../atlas_math/boundary_lab/information.py) · [Tests](../../../tests/test_boundary_information.py)

## R08. Matched mean distance, different causal order

Consider flat rectangular two-tori with aspect ratios 1 and 4. When the periods are $2a,2b$, a shortest displacement between independent uniform points has absolute coordinates uniform on $[0,a]\times[0,b]$. Integrating its length gives

$$
\mathbb E d=\frac{\sqrt{a^2+b^2}}3+
\frac{a^3\operatorname{arsinh}(b/a)+b^3\operatorname{arsinh}(a/b)}{6ab}.
$$

One derivation integrates $\nabla\cdot((x,y)\sqrt{x^2+y^2})=3\sqrt{x^2+y^2}$ over the quadrant rectangle. Rescaling each torus to $\mathbb E d=1$ gives periods $(2.613710397,2.613710397)$ and $(0.942703075,3.770812299)$. The two shapes therefore share the leading large-duration coefficient of $1-P_2$ derived in the original problem. [Causal order and compact space](../08-causal-diamonds.md#r08)

For each duration, shape and chain size, 16,384 independent trials draw fresh events uniformly by volume. Draw $(t,x,y)$ uniformly in the centred spatial rectangle of side lengths $\min(T,L_x),\min(T,L_y)$ and time interval $[0,T]$. Accept precisely when $x^2+y^2\le\min(t,T-t)^2$. The bounding box contains the whole diamond in the centred fundamental domain. Conditioning a uniform draw on this membership test gives the required volume law. Sort the events by time, then verify consecutive comparisons with periodic distance. Transitivity suffices for the full chain. The twenty cells use separate recorded seeds.

| Duration | Square pair | Square triple | 4:1 pair | 4:1 triple |
| ---: | ---: | ---: | ---: | ---: |
| 0.4 | 0.227234 | 0.021912 | 0.228333 | 0.023376 |
| 1 | 0.234436 | 0.024414 | 0.231323 | 0.022156 |
| 2 | 0.231995 | 0.021912 | 0.349976 | 0.052612 |
| 5 | 0.484863 | 0.104065 | 0.539429 | 0.154541 |
| 16 | 0.865601 | 0.638977 | 0.867798 | 0.644409 |

At $T=0.4$, below both injectivity radii, the flat $1+2$ dimensional values $P_2=8/35$ and $P_3=4/175$ lie in all four nominal 95% Wilson intervals. For $k$ labelled events, multiply the ordered-chain volume coefficient $\chi_k$ by $k!$. [Roy, Sinha and Surya, equations 8 and 9](https://arxiv.org/pdf/1212.0631#page=5)

At $T=2$, the square pair count was 3,801 and the rectangular pair count was 5,734. Their pointwise intervals were $[0.225595,0.238520]$ and $[0.342708,0.357313]$. The corresponding triple counts were 359 and 862, with intervals $[0.019780,0.024268]$ and $[0.049297,0.056137]$. The intermediate duration distinguishes these two candidates in this experiment. Identifiability over all lattices and durations remains open. The seam mutation tests two points at spatial coordinates $+0.45,-0.45$ on a unit circle. They can communicate in elapsed time $0.2$ because their shortest distance is $0.1$. Omitting the wrap produces the wrong answer.

## R09. Spectra with the same moments and different entropies

Enumerate nonincreasing integer partitions of $S$ into at most eight positive terms and divide by $S$. Within each denominator and moment signature, the integer $Q=\prod_i w_i^{w_i}$ orders entropy exactly because $H=\log_2 S-S^{-1}\log_2 Q$. Comparing ratios of extreme $Q$ values by integer cross multiplication certifies the grid maximum. Displayed gaps use bits. The four denominator grids contain 31,500 entries in total, counting repeated spectra across grids. [Replica certification problem](../09-replica-moments.md#r09)

| Denominator | Spectra | Max gap through moment 2 | Through 3 | Through 4 |
| ---: | ---: | ---: | ---: | ---: |
| 12 | 70 | 0.4639830412 | 0 | 0 |
| 24 | 919 | 0.7098075649 | 0.1309376277 | 0 |
| 36 | 5,812 | 0.6808644529 | 0.1726645626 | 0.0376486686 |
| 48 | 24,699 | 0.7098075649 | 0.1797417344 | 0.0397076754 |

At $S=48$ the vectors $(17,16,8,4,1,1,1,0)$ and $(18,14,10,2,1,1,1,1)$ have equal integer power sums through degree four. After normalisation, 64 tensor copies give a gap of 2.54129122 bits at the same four matched orders. The four grids provide lower bounds for the unrestricted extremum.

Two constructions cover every tested $k=2,\ldots,8$. The first splits the integers from 0 to $2^{k+1}-1$ by parity of digit sum in base two. Its signed generating polynomial is $\prod_{j=0}^k(1-z^{2^j})$. The second splits the integers $r=0,\ldots,k+1$ by parity of $r$ and repeats each with multiplicity $\binom{k+1}{r}$, giving $(1-z)^{k+1}$. Both polynomials vanish to order $k+1$ at one. Applying $(z\,d/dz)^j$ at one proves equal sums of $j$th powers through $k$, including equal lengths $2^k$. Divide each list by its common first power sum. At $k=8$, the digit-parity and binomial gaps are 0.000032325120 and 0.000532191867 bits per copy. [Allouche and Shallit, section 5.1](https://cs.uwaterloo.ca/~shallit/Papers/ubiq15.pdf)

There is a positive entropy obstruction at every fixed $k\ge2$. Write $m=k+1$ and $Z=m2^{m-2}$ for the common weight sum in the binomial construction. The identity

$$
\sum_{r=0}^{m}(-1)^r\binom mr r\ln r
=\int_0^\infty \frac{(1-e^{-t})^m}{t^2}\,dt>0
$$

follows by substituting $x\ln x=\int_0^\infty[e^{-tx}-1+x(1-e^{-t})]\,dt/t^2$, with $0\ln0=0$. The mass and linear terms cancel. The two spectra therefore have a positive gap $\delta_k$ equal to this integral divided by $Z\ln2$. Tensor products preserve equality of power sums and add entropy. Padding $\lfloor(\log_2D)/k\rfloor$ copies with zeros gives $\liminf_{D\to\infty}W(D,k)\ge\delta_k/k$. The sharp joint dependence on $D,k$ remains open. The mutation accepts $(3,3,0)$ and $(4,1,1)$ as a third-moment match after checking two moments. Their third numerators are 54 and 66.

## R10. A coherent failure under overlapping gates

For an open chain and a nonempty set $D$ of flipped sites, define a diagonal Hamiltonian with $M$ summands by

$$
H_D=\sum_{j\in D} Z_j+
\sum_{\lvert\{j,j+1\}\cap D\rvert=1} Z_jZ_{j+1},\qquad
U_D=\exp\!\left(\frac{i\pi H_D}{2M}\right).
$$

Assign each single-site term to an incident bond. All gates commute and the odd and even bonds give two layers with disjoint supports within each layer. The all-zero string and the string flipped on $D$ have energies $+M$ and $-M$. Their equal superposition evolves to an orthogonal state. This certifies $\|\mathcal U_D-\mathrm{id}\|_\diamond/2=1$ for every circuit in the family. [Two-basis channel test and depth constraint](../10-channel-tests.md#r10)

Every computational basis label survives, so $F_Z=1$. Summing over independent uniform spins $s_j=\pm1$ gives $F_X=|\mathbb E e^{i\theta H_D(s)}|^2$ with $\theta=\pi/(2M)$. A two-component transfer along the chain computes the amplitude in linear time. Enumerating every nonempty mask for $3\le n\le10$ gives 2,032 circuits. The smallest defects $1-F_X$ found at $n=3,6,10$ are 0.4375000000, 0.2622649490 and 0.1608224346. The ten-qubit alternating mask gives a slightly larger value than the best mask. Minima in the code are ranked to twelve decimal places.

| Qubits | Alternating sites | All one-site gates | Bonds only | Variance bound |
| ---: | ---: | ---: | ---: | ---: |
| 3 | 0.43750000 | 0.57812500 | 0.75000000 | 0.61685028 |
| 8 | 0.19952331 | 0.26686656 | 0.29916616 | 0.22430919 |
| 32 | 0.05111743 | 0.07423723 | 0.07653988 | 0.05249790 |
| 128 | 0.01283482 | 0.01909244 | 0.01924133 | 0.01291833 |
| 256 | 0.00642154 | 0.00959205 | 0.00962948 | 0.00644230 |

The one-site comparator has defect $1-\cos^{2n}(\pi/(2n))$. The bond-only comparator gives the same formula with $n-1$, because the edge spin products on an open chain are independent uniform signs. For independent copies $H,H'$ of the alternating construction, each term is a distinct nonconstant Walsh character. Thus $\operatorname{Var}H=M$ and $1-F_X=\mathbb E[1-\cos(\theta(H-H'))]\le\theta^2M$. Flipping sites $1,3,5,\ldots$ gives $M=n-1+\lceil n/2\rceil$. In particular,

$$
a_{n,2}\le\frac{\pi^2}{4(n-1+\lceil n/2\rceil)},\qquad
\limsup_{n\to\infty}n a_{n,2}\le\frac{\pi^2}{6}.
$$

This construction gives an upper bound on the optimum. A universal lower bound for arbitrary local two-layer circuits remains open. The overlap mutation replaces the true joint trace by the product of the two gate traces at $n=3,D=\{1,3\}$. The correct fidelity is $9/16=0.5625$. The altered calculation gives $\cos^8(\pi/8)=0.5307900429$.

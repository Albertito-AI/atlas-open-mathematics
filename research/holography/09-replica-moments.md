# How much entropy can a handful of replicas conceal?

## C09 · Equal purities, different entropies

Let a Haar-uniform complex unit vector on $\mathbb C^a\otimes\mathbb C^b$ have reduced state $\rho_A$. Using two copies of the same drawn state, derive $\mathbb E\operatorname{tr}(\rho_A^2)$. Then construct two spectra on a three-dimensional system with the same purity and different entropy. Decide which quantities survive taking tensor powers.

<details>
<summary>Hint and worked solution</summary>

Both copies share the same random vector. The unitary-invariant second moment is the projection onto the symmetric subspace divided by its dimension, hence $(I+F_{AB})/[ab(ab+1)]$, where $F_{AB}=F_A F_B$ swaps both copies. This follows by unitary invariance on the irreducible symmetric square and unit trace. Tracing against $F_A$ gives $(ab^2+a^2b)/[ab(ab+1)]$, so

$$
\mathbb E\operatorname{tr}\rho_A^2=\frac{a+b}{ab+1}.
$$

This is the mean purity attributed to Lubkin. The mean von Neumann entropy studied by Page is a different observable. Two independent draws in the swap calculation would also change the answer.

Take $p=(1/2,1/2,0)$ and $q=(2/3,1/6,1/6)$. Both purities are $1/2$. Their third moments are respectively $1/4$ and $11/36$, and their entropies in bits are $1$ and $\log_2 3-1/3$. Tensoring each spectrum with itself $n$ times raises each power sum to its $n$th power and multiplies its entropy by $n$. Thus exactly matched purities coexist with an entropy gap $n(\log_2 3-4/3)$ in dimension $3^n$.

</details>

<a name="r09"></a>

## R09 · How many integer replicas certify an entropy density?

For probability spectra $p,q$ on at most $D\ge2$ states, pad with zeros and put $P_j(p)=\sum_i p_i^j$, $S(p)=-\sum_i p_i\log_2p_i$, with $0\log 0=0$. For $1\le k\le D$ set

$$
W(D,k)=\sup_{P_j(p)=P_j(q),\,1\le j\le k}
      \frac{|S(p)-S(q)|}{\log_2D}.
$$

**Research question.** For a prescribed $0<\varepsilon<1$, determine the sharp growth of $k_\varepsilon(D)=\min\{k:W(D,k)\le\varepsilon\}$. How does it change when power sums have absolute tolerances $\eta_j$? This is a question about exactly normalised finite spectra and an explicit measurement model. Analytic continuation from a few integers would silently supply extra information.

**Two baselines and an obstruction.** For $D=3^n$, C09 gives $W(D,2)\ge(\log_2 3-4/3)/\log_2 3>0$. At the other end, $W(D,D)=0$ by Newton's identities, which recover the characteristic polynomial and its multiset of roots. If $p$ and $q$ have equal first $k$ power sums, they give equal sums for every polynomial of degree at most $k$, including its constant term after padding. Thus, with $h(x)=-x\log_2x$,

$$
W(D,k)\le\frac{2D}{\log_2D}\inf_{\deg Q\le k}\|h-Q\|_{\infty,[0,1]} .
$$

For tolerances $|P_j(p)-P_j(q)|\le\eta_j$, a polynomial $Q=\sum a_j x^j$ adds at most $\sum_{j=1}^k |a_j|\eta_j$ to the unnormalised numerator bound. A good uniform approximation can consequently be a poor noisy measurement strategy.

**First decisive test.** Partition the integers $0,\ldots,2^{k+1}-1$ by the parity of their binary digit sums. Their signed generating polynomial is $\prod_{r=0}^k(1-z^{2^r})$, which has a zero of order $k+1$ at one. Applying $(z\,d/dz)^j$ proves equality of the two sums of $j$th powers for each $j\le k$. Divide the entries in each class by their common positive sum to obtain two spectra of length $2^k$. Compute their entropy gap before taking tensor powers. Equal algebraic moments alone do not quantify that gap.

The replica motivation comes from the Hawking-radiation literature. Polynomial approximation and moment matching in entropy estimation have a substantial prior literature with related statistical observation models. [Sources and pinpoints](sources.md#topology-causal-order-and-replicas)

## Replay the experiment

`python -m atlas_math boundary-lab r09` reproduces this investigation from the repository root. [Read the calculations](experiments/information.md) · [Compare all ten experiments](experiments/README.md) · [Play the associated case](https://albertito-ai.github.io/Albertito-AI/math-arcade/boundary-detective/?case=spectra&seed=7)

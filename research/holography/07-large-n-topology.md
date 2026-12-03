# When does a suppressed topology come back?

## C07 · Count the surfaces in a matrix moment

Let $X$ be a centred $N\times N$ Gaussian Hermitian matrix with covariance $\mathbb E[X_{ij}X_{kl}]=N^{-1}\delta_{il}\delta_{jk}$. Compute $M_6=N^{-1}\mathbb E\operatorname{tr}(X^6)$ exactly for every $N$. Explain why the powers of $N$ are even. Use the result to test a proposed extrapolation that only noncrossing contractions ever contribute.

<details>
<summary>Hint and worked solution</summary>

Set $\gamma=(1\,2\,\ldots\,2k)$. A Wick pairing $\pi$ is a fixed-point-free involution. Its Kronecker conditions leave one free matrix index per cycle of $\gamma\pi$. Each pair costs $1/N$ and the normalised trace costs another. Thus

$$
M_{2k}=\sum_\pi N^{\#\mathrm{cycles}(\gamma\pi)-k-1}.
$$

Glue the paired sides of an oriented $2k$-gon with opposite edge orientations. The resulting connected orientable surface has one face, $k$ edges and $\#\mathrm{cycles}(\gamma\pi)$ vertices. Euler's formula makes the exponent $-2g$. For six sides the five noncrossing pairings are planar. For a sphere the embedded quotient is a plane tree, whose boundary traversal pairs edges without crossings. The other ten of the fifteen pairings have $g=1$, the only other possibility with a positive vertex count. Hence $M_6=5+10/N^2$. At $N=1$ this gives the sixth moment 15 of a real standard Gaussian. The general fixed-$k$ planar count is the Catalan number $C_k=\binom{2k}{k}/(k+1)$.

</details>

<a name="r07"></a>

## R07 · A crossover in the large-order, large-size limit

Take even $N$ with exactly half the indices of each colour $\sigma_i=\pm1$. Multiply the preceding covariance by $1+u\sigma_i\sigma_j$, $0\le u\le1$. Every row has the same total variance. For a pairing with quotient graph $G_\pi=(V,E)$, summing the free indices yields

$$
M_{2k}(N,u)=\sum_\pi N^{-2g(\pi)}\,w_\pi(u),\qquad
w_\pi(u)=2^{-|V|}\sum_{\sigma:V\to\{\pm1\}}
              \prod_{vw\in E}(1+u\sigma_v\sigma_w).
$$

Loops and repeated edges count with multiplicity. Expanding gives the polynomial $\sum_{F}u^{|F|}$ over edge subsets of even degree at every vertex. The planar tree has only the empty such subset, so the entire planar answer is independent of $u$. At genus $g$ the binary cycle space has dimension $|E|-|V|+1=2g$, hence $w_\pi(1)=4^g$. The endpoints represent one Gaussian matrix of size $N$ and two independent Gaussian blocks of size $N/2$. Already $M_4=2+(1+u)^2/N^2$ detects the hidden blocks at finite size.

**Research question.** With fixed $\tau,\lambda>0$, put $k=\lfloor\tau N^{2/3}\rfloor$ and $u=1-\lambda N^{-\alpha}$. Determine whether there is a critical $\alpha>0$ for which

$$
F(\tau,\lambda)=\lim_{N\to\infty,\,N\ \mathrm{even}}
\frac{M_{2k}(N,1-\lambda N^{-\alpha})}{C_k}
$$

exists and depends nontrivially on $\lambda$. Identify the limiting function or exhibit incompatible subsequences. Classical one-colour enumeration supplies the endpoint comparison. It does not determine the distribution of lengths of the even subgraphs carrying the weights.

**First decisive test.** In genus one each graph contributes the empty subset and three nonempty even subsets. Record their lengths for all pairings at successive $k$. Derive their scaling from a pruned one-face graph before exchanging the limit with the sum over genera. Lengths of order $\sqrt{k}$ would single out $\alpha=1/3$ since $u^\ell$ then has a nontrivial limit. That exponent is a candidate to test.

Aharony and colleagues §1.2 explain topological large-$N$ counting in gauge theory. The polygon model follows Harer and Zagier. The Gaussian ensemble here fixes all details of the test without a strong-coupling assumption. [Sources and pinpoints](sources.md#topology-causal-order-and-replicas)

## Replay the experiment

`python -m atlas_math boundary-lab r07` reproduces this investigation from the repository root. [Read the calculations](experiments/networks.md) · [Compare all ten experiments](experiments/README.md)

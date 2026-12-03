# Can a boundary recover a secret after correlated loss?

## C05 · Recover a superposition from any two shares

For an odd prime $p$ let the basis labels lie in $\mathbb F_p$ and encode one $p$-level system in three by

$$
V|s\rangle=p^{-1/2}\sum_{t\in\mathbb F_p}|t,t+s,t+2s\rangle .
$$

Construct a coherent decoder from any two surviving shares. Prove that a single share has the same state for every logical input. Identify the failure at $p=2$. A decoder that recovers only classical basis labels earns a partial answer.

<details>
<summary>Hint and worked solution</summary>

Number the positions $0,1,2$. Let $i,j$ survive and $k$ be lost. From $a=t+is$, $b=t+js$ form

$$
s=(j-i)^{-1}(b-a),\qquad r=a+(k-i)s .
$$

Here $r=t+ks$ is the lost label. The change of basis $(a,b)\mapsto(s,r)$ is a permutation of all $p^2$ pairs and hence a unitary. In this basis, for arbitrary amplitudes $\alpha_s$, the encoded vector factors as

$$
\left(\sum_s\alpha_s|s\rangle\right)\otimes
        p^{-1/2}\sum_r |r\rangle|r\rangle_{\mathrm{lost}} .
$$

This also proves that the lost system is maximally mixed, including for inputs entangled with an external reference by linearity. At $p=2$ the survivors in positions $0,2$ always receive $(t,t)$. Their reduced states for logical basis inputs $s=0,1$ coincide. The inverse of $j-i$ does not exist for this pair.

</details>

<a name="r05"></a>

## R05 · A reconstruction transition on a correlated boundary

Concatenate C05 on a ternary tree of depth $k$ and decode recursively if at least two child blocks survive. Give each node a hidden environmental bit. Conditional on its bit, its three children evolve independently with transition matrix

$$
P=\kappa I+(1-\kappa)\mathbf 1(1-e,e),\qquad 0<e\le1/2,\quad 0\le\kappa\le1 .
$$

The root has the stationary distribution $(1-e,e)$. A leaf is erased exactly when its bit is one. Write $x_{k,a}$ for the probability of recursive decoding failure given bit $a$ at the root of a depth-$k$ subtree. The independence is conditional, so the recursion is

$$
x_0=(0,1)^\mathsf{T},\qquad x_{k+1,a}=f((Px_k)_a),\qquad
f(z)=3z^2-2z^3 .
$$

**Research question.** For $0<e<1/2$, determine the region of $(e,\kappa)$ in which the stationary failure probability $p_k=(1-e)x_{k,0}+e x_{k,1}$ tends to zero. Is its boundary a single critical curve? Does failure begin continuously along the whole curve? The physical coding assumption is a flagged erasure. A general noisy quantum channel requires a different decoder.

**Exact edges of the phase diagram.** At $\kappa=0$, after one step both components agree and iteration tends to zero for $e<1/2$. At $\kappa=1$, the root bit propagates unchanged and $p_k=e$. On the symmetry line $e=1/2$ write $m_k=x_{k,1}-x_{k,0}$, giving

$$
m_{k+1}=(3\kappa m_k-\kappa^3m_k^3)/2,\qquad m_0=1.
$$

This increasing map on $[0,1]$ drives $m_k$ to zero for $\kappa\le2/3$ and to $\sqrt{(3\kappa-2)/\kappa^3}$ for $\kappa>2/3$. Its positive fixed point attracts the decreasing sequence from one. Throughout this line $p_k=1/2$. The transition at $2/3$ measures persistent dependence on the root bit, a different observable from unconditional recovery.

There are also off-symmetry bounds. If $\kappa+(1-\kappa)e<1/2$, both coordinates after one step lie below $1/2$. Their maximum is subsequently bounded by scalar iteration of $f$, which tends to zero. At $(e,\kappa)=(1/4,9/10)$ the rectangle $[0,1/10]\times[9/10,1]$ is invariant. Its extremal inputs to $f$ satisfy $(Px)_0\le49/400$ and $(Px)_1\ge333/400$. Direct substitution gives $f(49/400)<1/10$ and $f(333/400)>9/10$. The initial point lies in this rectangle, so $p_k\ge9/40$ for every depth.

**First decisive test.** At $e=1/4$, classify the intervening interval from $\kappa=1/3$ to $9/10$. A positive fixed point alone is insufficient. Determine which basin contains $(0,1)$.

The three-qutrit threshold code is due to Cleve, Gottesman and Lo. Holographic code models motivate reconstruction from a subset of boundary shares. The correlated erasure law above specifies the new research task. [Sources and pinpoints](sources.md#entanglement-reconstruction-and-tensor-rank)

## Replay the experiment

`python -m atlas_math boundary-lab r05` reproduces this investigation from the repository root. [Read the calculations](experiments/networks.md) · [Compare all ten experiments](experiments/README.md) · [Play the associated case](https://albertito-ai.github.io/Albertito-AI/math-arcade/boundary-detective/?case=erasures&seed=7)

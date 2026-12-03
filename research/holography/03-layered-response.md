# How far into a layered interior can one measure?

## C03 · A boundary experiment that reads layer order

A boundary control $x\in\mathbb R^p$ drives two layers with real symmetric positive definite stiffness matrices $A,B$. The far end is fixed at zero. The internal displacement $y$ minimises

$$
2E_s(y)=(x-y)^\mathsf{T}A(x-y)+y^\mathsf{T}By+s\,y^\mathsf{T}y,\quad s\ge0.
$$

The measured force is $A(x-y)=K(s)x$. Derive $K(s)$, decide whether $K(0)$ reveals which layer came first, and give an experiment that resolves the order of any two distinct $A,B$. Test the noncommuting pair $A=\left(\begin{smallmatrix}2&1\\1&2\end{smallmatrix}\right)$, $B=\operatorname{diag}(1,3)$.

<details>
<summary>Hint and worked solution</summary>

Stationarity gives $(A+B+sI)y=Ax$. The Schur complement is

$$
K(s)=A-A(A+B+sI)^{-1}A .
$$

At $s=0$, the same force $f$ passes through both layers and $x=A^{-1}f+B^{-1}f$. Therefore $K(0)=(A^{-1}+B^{-1})^{-1}$ in either order, even when $AB\ne BA$. For the given pair the static response is $\frac1{14}\left(\begin{smallmatrix}9&3\\3&15\end{smallmatrix}\right)$. As $s\to\infty$, the middle displacement tends to zero and $K(s)\to A$. Interchanging the pair gives limit $B$. Measuring the full response matrix at sufficiently large $s$ distinguishes the orders. One scalar drive orthogonal to all differing response directions need not do so.

</details>

<a name="r03"></a>

## R03 · The depth at which boundary tomography becomes unstable

Use $n$ layers with $aI\preceq A_j\preceq bI$, $0<a<b$, a known common component basis, unit internal masses and a fixed far end. The boundary response of the subchain starting at $j$ obeys

$$
K_n=A_n,\qquad K_j=A_j-A_j(sI+A_j+K_{j+1})^{-1}A_j .
$$

Noiseless knowledge on an interval determines these rational matrix functions by continuation. The limit at infinity recovers $A_j$. Stripping the layer gives $K_{j+1}=A_j(A_j-K_j)^{-1}A_j-A_j-sI$. Repeating the argument gives exact identifiability at known $n$.

**Research question.** For a band $[S,2S]$ with $S>0$, define the smallest measurable signal for a change of at least $\eta$ in the deepest layer,

$$
\omega_n=\inf_{\|A_n-A'_n\|_{\mathrm{op}}\ge\eta}
\ \sup_{s\in[S,2S]}\|K_1(s)-K'_1(s)\|_{\mathrm{op}},
\qquad 0<\eta\le b-a .
$$

Both chains obey the same bounds. The shallower layers may be retuned. Determine the sharp dependence on depth $n$, component count $p$, band location $S$ and ellipticity $b/a$. Use these quantities to decide which depths can be distinguished at an experimental error $\varepsilon$.

**A tractable obstruction.** Hold the first $n-1$ layers identical and write $P=A_1\cdots A_{n-1}$. Subtract the two recursions using the resolvent identity. At each layer the inner difference is multiplied on both sides by resolvents of order $s^{-1}$ and by the layer stiffness. For fixed $n$,

$$
K_1-K'_1=s^{-2(n-1)}P(A_n-A'_n)P^\mathsf{T}
       +O(s^{-2n+1}) .
$$

This family supplies an upper bound on the weakest detectable signal for large $S$. A lower bound must also handle cancellations from retuning the nearer layers.

**First decisive test.** For $n=3,p=2$ allow the middle eigenspaces to rotate while the deepest layer changes. Use the exact rational recurrence on the whole band to bound the best attainable cancellation. Agreement at a few sample frequencies alone cannot establish a bound in the uniform norm.

The radial coordinate in Maldacena's lecture motivates the layer model. The established inverse-spectral comparison is block Jacobi coefficient stripping. [Sources and pinpoints](sources.md#compact-geometry-and-boundary-response)

## Replay the experiment

`python -m atlas_math boundary-lab r03` reproduces this investigation from the repository root. [Read the calculations](experiments/geometry.md) · [Compare all ten experiments](experiments/README.md) · [Play the associated case](https://albertito-ai.github.io/Albertito-AI/math-arcade/boundary-detective/?case=springs&seed=7)

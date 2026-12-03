# Three boundary measurements in finite geometric models

The experiments ask how much interior information survives a boundary measurement. R01 recovers a Fourier phase up to its natural symmetry. R02 quantifies how closely different circle products can agree on sampled time windows. R03 gives a uniform certificate for the reduction in a layered boundary signal. The accompanying [implementation](../../../atlas_math/boundary_lab/geometry.py) and [independent checks](../../../tests/test_boundary_geometry.py) use the Python standard library.

| Experiment | Finite design fixed before evaluation | Result |
| --- | --- | --- |
| R01 | Three labelled twists, six Fourier modes, four changes to the input | The quadratic measurement matrix has determinant $41/23040$. The signed cubic distinguishes a global sign change. |
| R02 | Two to four circles, five spacings, two windows of 161 readings each | The measured decay orders on the transition window are 1.9988, 2.9833 and 3.9828. |
| R03 | Three matrix layers, 33 rotations, 33 search frequencies, 256 certification cells | A middle-layer rotation reduces the whole-band signal by a factor exceeding 3.20. |

## R01. Which part of a Fourier phase can a heat observer recover?

On a marked square torus of side $2\pi$, put $g_\epsilon=e^{2\epsilon u}g_0$. Give the frequencies $p=(1,0),q=(0,1),p+q$ nonzero complex coefficients $a,b,c$, respectively. Give the three negatives their conjugates and all other frequencies coefficient zero. Write $\langle\cdot\rangle$ for the spatial average and $T=ab\bar c$. For fixed $\epsilon$, the leading heat coefficient satisfies

$$
A(\epsilon)=\lim_{t\downarrow0}\frac{4\pi t}{(2\pi)^2}Z_\epsilon(t,\theta)
=\langle e^{2\epsilon u}\rangle.
$$

Differentiate the resulting area function at $\epsilon=0$. Zero-mode extraction gives $A''=8(|a|^2+|b|^2+|c|^2)$ and $A'''=96\operatorname{Re}T$. This calculation takes the short-time limit first. The leading coefficient is independent of the flat twist since its local bundle rank is one. [Minakshisundaram and Pleijel, heat-kernel construction](https://www.cambridge.org/core/journals/canadian-journal-of-mathematics/article/some-properties-of-the-eigenfunctions-of-the-laplaceoperator-on-riemannian-manifolds/FEECF077D54D107796B4093F7F0B5515) · [Vassilevich, §4.1, equation 4.13](https://arxiv.org/abs/hep-th/0306138)

The original observer receives fixed-time derivatives of $Z$. These also recover $\operatorname{Re}T$, by a separate argument. For a labelled twist $\theta$ inside the open first Brillouin square, let $E=|\theta|^2$ and $d_k=|k|^2+2k\cdot\theta$. The flat ground eigenvalue $E$ is simple. The perturbed ground state satisfies $P_\theta f=\lambda e^{2\epsilon u} f$, where $P_\theta e_k=|k+\theta|^2e_k$. Normalise $\langle f\rangle=1$. Differentiation at zero gives $\lambda'=0$ and, for $k\ne0$,

$$
 f'_k=2Eu_k/d_k,\qquad
 f''_k=4E[(uf')_k+(u^2)_k]/d_k .
$$
$$
 \lambda''=-4E\langle u^2+u f'\rangle,\qquad
 \lambda'''=-E\big(8\langle u^3\rangle+12\langle u^2f'\rangle+6\langle u f''\rangle\big).
$$

For $j=2,3$, fixed-time trace derivatives determine $\lambda^{(j)}(0)$. Indeed $\int_0^\infty t e^{-st} Z_\epsilon(t,\theta)\,dt$ is the trace of the squared resolvent for $s>0$. Near $s=-E$ its isolated ground contribution is $(s+\lambda(\epsilon))^{-2}$. The complement is holomorphic there for small $\epsilon$. Since $\lambda'=0$, the coefficient of $(s+E)^{-3}$ in the $j$-th variation is $-2\lambda^{(j)}(0)$. This identifies an exact-data observable. Analytic continuation can be unstable with measurement error. [Kato, *Perturbation Theory for Linear Operators*, chapter VII, §§1–2](https://webhomes.maths.ed.ac.uk/~v1ranick/papers/kato1.pdf)

For twists $(1/4,0),(0,1/4),(1/4,1/4)$, the quadratic rows acting on $(|a|^2,|b|^2,|c|^2)$ are

$$
\begin{pmatrix}-7/12&-9/16&-8/15\\-9/16&-7/12&-8/15\\-4/3&-4/3&-7/6\end{pmatrix}.
$$

The first twist gives $\lambda'''=-(331/40)\operatorname{Re}T$. Thus these readings recover all three magnitudes and the cosine of the residual phase on this support. Translations can make $a,b$ positive. The two possible residual phases are exchanged by inversion. For $a=1+2i,b=3-i,c=2+3i$ the recovered powers are $5,10,13$ and $A'''=2400$. Translation and inversion preserve the cubic reading, multiplying $c$ by $i$ gives $-480$, and changing the sign of $u$ gives $-2400$. Other Fourier supports and noisy recovery remain open here.

## R02. How quickly do nearby scale profiles collide?

Put $\Theta(x)=\sum_{n\in\mathbb Z}e^{-xn^2}$, $H(v)=-2x\Theta'(x)/\Theta(x)$ for $x=e^v$. The heat slope of a product with log squared radii $a k$ is $\sum_k H(v-ak)$. The three left/right offset lists below have identical power sums through degrees one, two and three, respectively. Taylor expansion cancels those terms uniformly on each fixed compact time window. For the four-circle pair, symmetry removes every odd term and the difference is $120a^4H^{(4)}(v)+O(a^6)$. This supplies a fourth-order upper bound for these profiles. [NIST DLMF, theta transformation 20.7.32](https://dlmf.nist.gov/20.7.E32)

| Left and right offsets | First unequal power sum, left minus right | Sampled maximum at $a=1/128$, transition | Sampled maximum at $a=1/128$, late |
| --- | ---: | ---: | ---: |
| $(-1,1),(-2,2)$ | $-6$ | $2.49653\,10^{-4}$ | $6.69160\,10^{-10}$ |
| $(-7,0,7),(-5,-3,8)$ | $-360$ | $1.46397\,10^{-4}$ | $2.26093\,10^{-9}$ |
| $(-8,-1,1,8),(-7,-4,4,7)$ | $2880$ | $7.28026\,10^{-6}$ | $6.49539\,10^{-10}$ |

Use $1/a=8,16,32,64,128$. Each window samples log time uniformly, with offsets $[-1,1]$ and $[2,3]$ from $\log\pi$. Switching to the Poisson-dual sum below $x=\pi$ keeps the evaluated argument at least $\pi$. Eight positive modes suffice for theta and its scaled derivative with absolute truncation error under $10^{-100}$, before floating-point rounding. At error $10^{-6}$ per reading, uncertainty intervals intersect at every late-window grid point for all two-circle spacings and for the three- and four-circle pairs when $1/a\ge32$. Every transition grid contains a distinguishable reading. These noise conclusions concern the stated finite observations.

## R03. Can a middle layer hide a deeper change on a whole band?

Let the near, middle and far matrices be $\bigl(\begin{smallmatrix}2&1\\1&2\end{smallmatrix}\bigr),\operatorname{diag}(1,3),3I$. Change both off-diagonal entries of the far matrix to one, an operator-norm change of one. Rotate the middle eigenspaces by $\phi$ with $\tan(\phi/2)=k/128$, $-16\le k\le16$. Interior elimination starts with $K_3=A_3$ and uses $K_j=A_j-A_j(A_j+sI+K_{j+1})^{-1}A_j$. All arithmetic is rational before the final outward norm enclosure. [Damanik, Pushnitski and Simon, §2.3.2, coefficient stripping](https://web.ma.utexas.edu/mp_arc/mp_arc/c/07/07-278.pdf#page=30)

Minimising the maximum squared Frobenius discrepancy on 33 equally spaced points of $[1,2]$ selects $k=4$. Separately, the operator-norm supremum over the entire interval lies in $[0.022668337,0.024061525]$ before retuning and $[0.006639916,0.007071558]$ afterwards. To certify this, each response increases in Loewner order with $s$, since its quadratic form minimises spring energy plus $s$ times the squared interior displacement. On each cell $[l,r]$, the difference $D(s)=K_{\rm new}(s)-K_{\rm base}(s)$ lies between $K_{\rm new}(l)-K_{\rm base}(r)$ and $K_{\rm new}(r)-K_{\rm base}(l)$. Exact endpoint matrices and outward integer square-root bounds enclose the extremal eigenvalues. Endpoint discrepancies supply the lower bound. The search only compares the specified rotations.

Reversing the original stack preserves the static response, but changes its first diagonal entry at $s=1$ from $531/592$ to $651/592$. Three deliberately altered rules fail their independent checks. Discarding the cubic sign gives $2400$ for a $-2400$ control, deleting negative circle modes gives $260357$ instead of $500000$ parts per million at $x=\pi$, and omitting the restoring term gives a two-layer entry $9/14$ instead of $22/23$.

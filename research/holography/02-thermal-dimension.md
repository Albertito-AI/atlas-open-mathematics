# How many dimensions does a diffusion experiment see?

## C02 · When does a compact dimension disappear?

On $\mathbb R^d\times(S^1_R)^q$ use the scalar heat kernel with generator $\Delta$, circumference $2\pi R$ and diffusion time $t>0$. An observer measures the on-diagonal heat kernel per unit volume, $K(t)$, and reports $D(t)=-2\,d\log K(t)/d\log t$. Derive $D(t)$. Prove its short- and long-time limits for fixed $q$. Can a growing number of individually invisible circles leave a finite nonzero signal at long times?

<details>
<summary>Hint and worked solution</summary>

Write $x=t/R^2$ and $\Theta(x)=\sum_{n\in\mathbb Z}e^{-xn^2}$. Separation of variables gives

$$
K(t)=(4\pi t)^{-d/2}\left(\frac{\Theta(x)}{2\pi R}\right)^q,\qquad
D(t)=d+q h(x),\qquad h(x)=-2x\Theta'(x)/\Theta(x).
$$

Poisson summation gives $\Theta(x)=\sqrt{\pi/x}\,\Theta(\pi^2/x)$ and hence $h(x)+h(\pi^2/x)=1$. As $x\to\infty$, the two modes $n=\pm1$ give $h(x)=4xe^{-x}(1+O(e^{-x}))$. Consequently $D$ approaches $d+q$ at short times and $d$ at long times. At $x=\pi$, every compact dimension contributes exactly one half.

Now evaluate each geometry's log derivative at time $xR^2$ with $q=\lfloor e^x/x\rfloor$. The excess $D-d$ tends to **four**. Differentiating a heat kernel in which $q$ itself varies with $t$ would describe a different experiment. The fixed-dimension limit has failed to be uniform in the number of compact factors.

</details>

<a name="r02"></a>

## R02 · How many different radii can a finite band of diffusion times resolve?

Allow independent radii $R_j$. Fix a reference time $t_0$, set $u=\log(t/t_0)$, $s_j=\log(R_j^2/t_0)$ and $H(v)=h(e^v)$. The observed excess dimension on a compact interval $I$ of positive length is

$$
f_{\mathbf s}(u)=\sum_{j=1}^q H(u-s_j).
$$

Fix known $q\ge2$, $B>0$, separation $\delta>0$, and sorted $s_j\in[-B,B]$ with consecutive gaps at least $\delta$. For nonempty feasible pairs define

$$
\omega_{q,I,B}(\rho,\delta)=
\inf_{\|\mathbf s-\mathbf s'\|_\infty\ge\rho}
\|f_{\mathbf s}-f_{\mathbf s'}\|_{L^\infty(I)} .
$$

**Research question.** Find matching bounds on $\omega$ as $\rho,\delta$ decrease and determine the dependence on $q$ and the location of $I$. Two profiles within $2\eta$ in the observed norm can explain the same data with additive error at most $\eta$. This gives the bounds an operational meaning.

**A collision that every proposed bound must survive.** Set $q=2$ and compare radii in log coordinates $(s-a,s+a)$ and $(s-2a,s+2a)$ in the permitted interval. Their parameter distance is $a$ and each gap is at least $2a$. Uniform Taylor expansion on $I$ gives the difference of the profiles as $-3a^2 H''(u-s)+O(a^4)$ in the order written. A lower bound proportional to $a$, uniform as those gaps close, is impossible. At fixed $q$, even exact identifiability is a different question from the magnitude of $\omega$.

For three circles, take offsets $a(-7,0,7)$ and $a(-5,-3,8)$ about the same $s$. Both triples sum to zero and both have squared sum $98a^2$. Their cubic sums differ by $360a^3$. The first profile minus the second is $60a^3 H'''(u-s)+O(a^4)$ uniformly on $I$, although the sorted parameters differ by $3a$ and all gaps are at least $2a$.

**First decisive test.** Seek a matching lower bound for three circles when $\rho$ and $\delta$ are comparable. It must account for how weak the third derivative becomes when the observation band misses the radii.

The motivation is the compact factor in Maldacena's near-horizon geometry. The observable here is classical diffusion. Its normalisation and the exact self-dual time follow from the theta transformation. [Sources and pinpoints](sources.md#compact-geometry-and-boundary-response)

## Replay the experiment

`python -m atlas_math boundary-lab r02` reproduces this investigation from the repository root. [Read the calculations](experiments/geometry.md) · [Compare all ten experiments](experiments/README.md)

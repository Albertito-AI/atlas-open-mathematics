# Measuring dimension with causal order alone

## C08 · How noisy is a two-dimensional order measurement?

Sample $m\ge2$ events independently and uniformly in spacetime volume from a flat $1+1$-dimensional causal diamond. Let $C$ count unordered pairs in which one event can send a causal signal to the other. Derive $\mathbb EC$ and $\operatorname{Var} C$ exactly. What goes wrong if the $\binom m2$ pair tests are treated as independent coin tosses?

<details>
<summary>Hint and worked solution</summary>

Null coordinates $u=t-x$, $v=t+x$ map the diamond to a rectangle with constant density, and causal order is coordinatewise order. Sort by increasing $u$. The ranks of the $v$ coordinates form a uniformly random permutation, since the coordinates are independent and ties have zero probability. A pair is comparable exactly when it is a non-inversion.

Build a uniform permutation by inserting the $j$th largest label in a uniformly random position, independently at each step. The new inversions are independent uniforms on $\{0,\ldots,j-1\}$. Subtract their sum from $\binom m2$ to get $C$. Therefore

$$
\mathbb EC=\frac{m(m-1)}4,\qquad
\operatorname{Var}C=\sum_{j=1}^m\frac{j^2-1}{12}
=\frac{m(m-1)(2m+5)}{72}.
$$

Independent pair tests would predict $m(m-1)/8$. The formulas agree at $m=2$ and differ for $m\ge3$. The standard error of the measured pair fraction is of order $m^{-1/2}$ even though it uses quadratically many pairs.

</details>

<a name="r08"></a>

## R08 · Can causal order hear the shape of a compact space?

Let spacetime be $\mathbb R_t\times T_\Lambda$ with a flat spatial torus $\mathbb R^q/\Lambda$, unit signal speed, and geodesic distance $d_\Lambda$. The observer knows the elapsed proper time $T$ between endpoints $(0,0)$ and $(T,0)$. In the intervening causal diamond sample $k$ independent uniform events. Define

$$
P_k(T;\Lambda)=\Pr\{\text{the }k\text{ sampled events are totally ordered}\},
\qquad (t,x)\preceq(t',x')\iff t'-t\ge d_\Lambda(x,x').
$$

**Research question.** At fixed $q\ge2$, does the pair of functions $(P_2(T;\Lambda),P_3(T;\Lambda))_{T>0}$ determine the flat torus up to isometry? Which degeneracies survive if $T$ is known only up to a common scale? Uniform rescaling of both $T$ and the lattice is an immediate ambiguity in the latter experiment.

**Two limits of the observable.** If $T$ is less than the injectivity radius, all spatial displacements relevant to pair comparisons have their Euclidean representatives, so the small diamond has the flat $(q+1)$-dimensional order law. For a circle this gives $P_2=1/2$ by C08. At the other extreme, with independent Haar-uniform positions $U,V$ on any fixed torus,

$$
\lim_{T\to\infty}T[1-P_2(T;\Lambda)]=2\,\mathbb E\,d_\Lambda(U,V).
$$

To see the coefficient, write $D$ for the torus diameter and $v$ for its volume. The diamond contains a full spatial slice at every time in $[D,T-D]$, and its volume is $v(T+O(D))$. For fixed $x,y$ in the full slices, incomparable times satisfy $|t-t'|<d_\Lambda(x,y)$. The area of that strip in a square of side $T-2D$ is $2(T-2D)d_\Lambda(x,y)-d_\Lambda(x,y)^2$. Pairs involving the two end regions and still incomparable occupy only $O(v^2D^2)$ volume, since their times must be within $D$ of one another. Dividing by the squared diamond volume gives the limit. On a circle of radius $R$, the mean shortest distance is $\pi R/2$, so the coefficient is $\pi R$.

**First decisive test.** Compare rectangular two-tori with the same mean distance after rescaling. Follow $P_3$ through the first spatial wrap. Three comparable events share a middle event, so pair probabilities cannot simply be multiplied. A pair of nonisometric tori with identical full curves would defeat reconstruction. Matching only the leading large-$T$ coefficient would show the limits of that coefficient.

Maldacena's quantum-gravity lecture motivates the restriction to an observer's accessible region. Roy, Sinha and Surya derive chain-abundance observables for causal diamonds. [Sources and pinpoints](sources.md#topology-causal-order-and-replicas)

## Replay the experiment

`python -m atlas_math boundary-lab r08` reproduces this investigation from the repository root. [Read the calculations](experiments/information.md) · [Compare all ten experiments](experiments/README.md)

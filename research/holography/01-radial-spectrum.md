# Reading a compact space from radial decay

## C01 · Which dimension produced the exponents?

Take the product of Euclidean anti-de Sitter space and a round sphere with metric

$$
ds^2=L^2z^{-2}(dz^2+dx\cdot dx)+R^2d\Omega_q^2,\qquad
x\in\mathbb R^d,\quad z,L,R>0,\quad q\ge2.
$$

A scalar satisfies $(\nabla^2-m^2)\Phi=0$, where $m^2$ is a real parameter. Use modes independent of $x$ and sphere harmonics with eigenvalue $\ell(\ell+q-1)$ for the negative unit-sphere Laplacian. Derive both possible radial exponents and the second solution when they coincide. An observer knows $d=4$ and obtains the values $b_\ell=\Delta_\ell(\Delta_\ell-d)$ as $(-4,1,8)$ for the labelled modes $\ell=0,1,2$. Recover $q$, $L/R$ and $m^2L^2$. Explain which information made this inverse inference possible.

<details>
<summary>Hint and worked solution</summary>

Use the volume factor $z^{-(d+1)}$ in the radial Laplacian. For $\Phi=f(z)Y_\ell$, the equation becomes

$$
z^2 f''-(d-1)zf'-b_\ell f=0,\qquad
b_\ell=m^2L^2+\alpha\ell(\ell+q-1),\quad \alpha=L^2/R^2 .
$$

Thus $\Delta_\pm=d/2\pm\sqrt{d^2/4+b_\ell}$. At the double root the independent solutions are $z^{d/2}$ and $z^{d/2}\log(z/z_0)$ for any $z_0>0$. Below the double root the exponents form a complex conjugate pair. These are local solutions. A choice of global boundary condition is an additional piece of physics.

The first difference is $\alpha q$ and the second difference is $2\alpha$. The data give $\alpha=(8-2+(-4))/2=1$, $q=5$ and $m^2L^2=-4$. One labelled gap alone would leave the product $\alpha q=5$ undetermined as to its factors. Even all three data determine only a radius ratio and a dimensionless mass. The spectral formula used the round-sphere hypothesis.

</details>

<a name="r01"></a>

## R01 · Can twisted boundary spectra recover a deformed compact dimension?

On a marked torus $(\mathbb R/2\pi\mathbb Z)^q$, $q\ge2$, let $g_0$ be a known constant metric and $g_\varepsilon=e^{2\varepsilon u(x)}g_0$. The unknown real trigonometric polynomial $u$ has zero mean and known Fourier support within $\|k\|_\infty\le K$. A twist $\theta\in[0,1)^q$ prescribes phase $e^{2\pi i\theta_j}$ around cycle $j$. Suppose an observer can measure the radial exponents of every compact mode for small $\varepsilon$, with $m^2 L^2$ and $L$ known. Summing the inferred Laplace eigenvalues gives the twisted heat trace

$$
Z_\varepsilon(t,\theta)=\sum_j e^{-t\lambda_j(g_\varepsilon,\theta)},\qquad
\lambda_j=L^{-2}\Delta_j(\Delta_j-d)-m^2,\quad t>0 .
$$

**Research question.** Characterise the Fourier supports for which the second and third derivatives of $Z_\varepsilon$ at zero, for all $t$ and all labelled twists, determine generic $u$ up to translations and inversion. Here generic means outside a proper real algebraic subset of the allowed coefficients. Inversion preserves these measurements because complex conjugation exchanges opposite twists.

**What the first derivative loses.** On a flat torus a small twist selects the ground band $\theta^\mathsf{T}g_0^{-1}\theta$. Its Hessian reads off the inverse metric in the marked basis. Yet the first variation of the *trace* in direction $u$ is a translation-invariant linear functional. Averaging all translates replaces $u$ by its zero mean, so this variation vanishes at every twist and time. At second order only Fourier pairs $k,-k$ can occur. At third order only triples $k+l+m=0$ survive. Thus the phases of modes with no such connecting triples offer a direct obstruction.

**First decisive test.** In two dimensions use support $\pm e_1,\pm e_2,\pm(e_1+e_2)$. Translations remove two phases. Determine whether a cubic trace coefficient detects the real part of $\hat u(e_1)\hat u(e_2)\overline{\hat u(e_1+e_2)}$. Its imaginary sign is already identified by inversion. Translation symmetry allows this coefficient, but an explicit nonzero heat-kernel integral is needed before any reconstruction claim.

The bulk motivation comes from Maldacena §2 and the mass/dimension dictionary in Aharony and colleagues §§2.2.2 and 3.3.1. Twisted inverse spectral problems have an existing literature, including Gordon and colleagues on connections and potentials over even-dimensional flat tori. Their unknown is different from the conformal metric varied here. [Sources and pinpoints](sources.md#compact-geometry-and-boundary-response)

## Replay the experiment

`python -m atlas_math boundary-lab r01` reproduces this investigation from the repository root. [Read the calculations](experiments/geometry.md) · [Compare all ten experiments](experiments/README.md)

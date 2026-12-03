# Can a perfect classical signal conceal a failed quantum channel?

## C10 · An experiment that distinguishes symbols from coherence

In dimension $d\ge2$, let $\mathcal D(\rho)$ remove the off-diagonal entries in the computational basis. Define $\Phi_\eta(\rho)=\eta\rho+(1-\eta)\mathcal D(\rho)$, $0\le\eta\le1$. Calculate its basis-label success probability, entanglement fidelity to the identity and the trace norm of its partially transposed normalised Choi state. Which measurement detects *any* $\eta>0$ in this noiseless mathematical model?

<details>
<summary>Hint and worked solution</summary>

Every computational basis state is fixed, so the first success probability is one. Send half of $|\Omega\rangle=d^{-1/2}\sum_i|ii\rangle$ through the channel. The Choi state is

$$
J_\eta=\eta|\Omega\rangle\langle\Omega|+
        (1-\eta)d^{-1}\sum_i|ii\rangle\langle ii|,
\qquad
F_e=\langle\Omega|J_\eta|\Omega\rangle=\eta+(1-\eta)/d .
$$

Partial transposition on the second factor sends $|ii\rangle\langle jj|$ to $|ij\rangle\langle ji|$. The diagonal subspace contributes $d$ eigenvalues $1/d$. Each unordered pair $i<j$ contributes a two-dimensional block with eigenvalues $\pm\eta/d$. The trace norm is $1+(d-1)\eta$. A concrete measurement is the projection onto $|\Omega\rangle$. Any product vector has squared overlap at most $1/d$ by Cauchy–Schwarz, and so does any separable mixture. The observed probability $F_e$ exceeds that threshold for every $\eta>0$, certifying Choi entanglement. Finite-shot resolution would require a sample-size calculation.

</details>

<a name="r10"></a>

## R10 · How well can shallow circuits hide a worst-case failure?

On an open chain of $n$ qubits let $\mathcal U(\rho)=U\rho U^\dagger$ have depth at most $h$ with arbitrary one-site and nearest-neighbour two-site unitaries on disjoint supports in each layer, without ancillas. Let $F_B(U)=2^{-n}\sum_{b\in B}|\langle b|U|b\rangle|^2$ for the computational product basis $Z$ and the product Hadamard basis $X$. Define

$$
a_{n,h}=\inf_{\frac12\|\mathcal U-\mathrm{id}\|_\diamond=1}
             \big[2-F_Z(U)-F_X(U)\big]
$$

over these circuits. The constraint means that a single input, possibly with a reference, permits perfect discrimination from identity in one use.

**Research question.** Determine the asymptotic order of $a_{n,h}$ at fixed depth and when $h=h(n)$ grows. In particular, is there a constant $c_h>0$ such that $a_{n,h}\ge c_h/n$ for fixed $h\ge1$? The familiar two-basis fidelity bound controls average process fidelity. A worst-case input can concentrate its weight in a very small subspace.

**A shallow obstruction.** At depth one set $U=(e^{i\theta Z_1})^{\otimes n}$, where $Z_1=\operatorname{diag}(1,-1)$ acts on one qubit and $\theta=\pi/(2n)$. The two components of $(|0^n\rangle+|1^n\rangle)/\sqrt2$ acquire phases $+i,-i$, producing an orthogonal state. Yet $F_Z=1$ and $F_X=\cos^{2n}\theta$. Hence

$$
a_{n,1}\le1-\cos^{2n}\!\bigl(\pi/(2n)\bigr)
\sim\pi^2/(4n).
$$

**A different obstruction when depth is unrestricted.** Write $D=2^n$. The phase flip $U=I-2|0^n\rangle\langle0^n|$ has perfect worst-case discrimination using an equal superposition of the exceptional state and any other basis state. Every $X$-basis vector has diagonal amplitude $1-2/D$. Its two-basis defect is $4(D-1)/D^2$. A proposed lower bound uniform in depth must survive this exponential example.

**A matching order at depth one.** Include identity gates on idle sites and write $U=\bigotimes_j U_j$ on disjoint blocks of dimensions $d_j\in\{2,4\}$, so $\sum_j d_j=2n$. Write $F_j=|\operatorname{tr}U_j/d_j|^2$. A perfectly discriminating pure input including its reference has zero overlap with its output, hence $\|U-zI\|_{\rm op}\ge\sqrt2$ for every phase $z$. For each gate choose $z_j$ to align its trace. Its operator distance to $z_jI$ is bounded by its Frobenius distance $\sqrt{2d_j(1-\sqrt{F_j})}\le\sqrt{2d_j(1-F_j)}$. Telescope the tensor product and apply Cauchy–Schwarz to obtain

$$
\sqrt2\le\sum_j\sqrt{2d_j(1-F_j)},\qquad
\sum_j(1-F_j)\ge 1/(2n).
$$

Process fidelity multiplies across the blocks. Hofmann's two-basis bound and $1-x\le e^{-x}$ give $2-F_Z-F_X\ge1-\prod_j F_j\ge1-e^{-1/(2n)}$. Together with the construction, this settles the order $a_{n,1}=\Theta(1/n)$ for the full depth-one model.

**First decisive test.** At depth two, disjoint gates within one layer can overlap gates of the next. Establish a replacement for the product estimate or construct a family with two-basis defect $o(1/n)$. This is where the depth-one argument loses its essential hypothesis.

Shapoval and colleagues' implemented protocol motivates the distinction between a bit and a qubit. Hofmann bounds process fidelity from two complementary bases. Neither result asserts the depth-dependent diamond-distance bound posed here. [Sources and pinpoints](sources.md#channel-certification)

## Replay the experiment

`python -m atlas_math boundary-lab r10` reproduces this investigation from the repository root. [Read the calculations](experiments/information.md) · [Compare all ten experiments](experiments/README.md) · [Play the associated case](https://albertito-ai.github.io/Albertito-AI/math-arcade/boundary-detective/?case=circuits&seed=7)

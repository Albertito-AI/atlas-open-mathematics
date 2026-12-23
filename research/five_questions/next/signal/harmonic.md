# When the true clock lengths must be integers

**F01 · Advanced argument for review · 15 December 2026**

We propose the estimate $B(n)\gg n^{17/11}$, with an unspecified absolute positive constant. Here $A\ll B$ and $B\gg A$ mean $A\le C B$ for such a constant. This remains far from an exponential lower bound. The estimate below uses the [earlier quotient argument](note.md) and a classical exponential sum theorem. It needs no extra computations.

## 1. Counting possible quotients too generously

For a contradiction suppose there is a sequence $n\to\infty$ with collisions $x<y=o(n^{17/11})$. Put $a=\lfloor y/n\rfloor$, $b=\lfloor x/n\rfloor$ and fix $e=1/100$. As in the elementary argument, $a\to\infty$ and $y<[128(a+1)]^4$ eventually. Of the primes in $(a,(1+e^2/2)a)$ at least one, say $p$, does not divide $D=x-y$, since there are eventually at least five and their product exceeds $y$. Write $T=n/p$. Then

$$
p=o(n^{6/11}),\qquad \frac{p^{5/6}}{T}=\frac{p^{11/6}}{n}\longrightarrow0.
$$

In $R=[(1-e)n,(1-e^2)n]$ all $K$ integers $r\equiv y\pmod p$ occur at time $y$, with $K=e(1-e)T+O(1)$. At time $x$ every positive candidate quotient belongs to

$$
I=\{q\in\mathbb Z:b\le q<b+e(b+1)/(1-e)\}.
$$

The exclusions for $b=0,1$ in the elementary argument apply unchanged, since $K$ tends to infinity. Its short progression test for $b\ge2$ gives $K\le 1+e(b+1)/(1-e)$. Rearranging, we have
$$
b\ge ((1-e)K-1)/e=(1-e)^2T+O(1).
$$
In particular $b\ge T/2$ eventually. All of $I$ lies in $[1,2p)$ for sufficiently large $n$, and $|I|\le2eb<p$. Each $q\in I$ other than $p$ accounts for at most one of the required readings, since $q>K$ and $p$ is coprime to $q$. The quotient $p$ accounts for none.

To be useful a candidate $q$ has to admit an integer clock length $m$ with $qm=x-r$. Thus

$$
m\equiv D\bar q\pmod p,\qquad
\frac{x-(1-e^2)n}{q}\le m\le\frac{x-(1-e)n}{q},
$$

where $\bar q$ is the inverse modulo $p$. Put $X=x-(1-e)n>0$ and $\delta=eT/b\le 2e$. For every useful candidate the quantity

$$
\theta_q=\frac{D\bar q}{p}-\frac{X}{p q}
$$

lies within $\delta$ of an integer, by the displayed inequalities. Consequently at least $K$ terms of this sequence would have to fall near zero modulo one.

## 2. A short trigonometric test

Write $E(t)=\exp(2\pi i t)$, $E_p(t)=E(t/p)$ and take $H=\lfloor1/(2\delta)\rfloor$. Then $1/(3\delta)\le H<p$ eventually, since $b\le a<p$ and $T\to\infty$. For $t$ within $1/(2H)$ of an integer the elementary geometric sum gives

$$
F_H(t)=\frac1H\left|\sum_{h=0}^{H-1} E(ht)\right|^2
\ge\frac{4H}{\pi^2}>H/3.
$$

Indeed use $|\sin \pi Ht|\ge 2H|t|$ and $|\sin \pi t|\le\pi|t|$ after translation to the nearest integer, taking the limiting value at zero. Summing the nonnegative kernel and expanding the square gives

$$
K\le\frac{3|I|}{H}+6\max_{1\le j<H}|S_j|
\le18e^2 T+6\max_{1\le j<H}|S_j|,\qquad
S_j=\sum_{q\in I,\, p\nmid q}E(j\theta_q).
$$

Since $18e^2<e(1-e)$, it suffices to prove $|S_j|\ll p^{5/6}$ uniformly in this range.

## 3. Differencing

Fix $j$. Write $u(q)=E(j\theta_q)$ on the allowed indices and zero elsewhere on the integers. Set $P=\lfloor p^{1/3}\rfloor$. Write $P S_j=\sum_q\sum_{h=1}^P u(q+h)$ and apply Cauchy–Schwarz over the at most $|I|+P$ outer indices. Expansion gives

$$
P^2|S_j|^2\le (|I|+P)\left(P|I|+
2\sum_{s=1}^{P-1}(P-s)|C_s|\right),\qquad
C_s=\sum_q u(q+s)\overline{u(q)} .
$$

For $J=I\cap(I-s)$, this correlation is a sum over $q\in J$ of

$$
E_p\!\left(jD\left(\frac1{q+s}-\frac1q\right)\right) E(f(q)),
\qquad f(t)=\frac{jXs}{p\,t(t+s)}.
$$

The first factor uses inverses in the finite field and takes value zero at either pole. The second uses real division. For any integer $h$ the complete sum over all residues of the first factor times $E_p(hq)$ is $O(\sqrt p)$ uniformly. This is [D. H. J. Polymath, Lemma 4.2, p. 2096](https://msp.org/ant/2014/8-9/ant-v8-n9-p.pdf#page=72). The rational function has numerator degree at most three and denominator degree two. It has simple poles at $0,-s$ because $p\nmid jDs$. No function $g^p-g+c$ can have a simple pole, since every pole of a nonconstant such expression has order divisible by $p$.

Identify $J$ with its distinct residues modulo $p$ and set $w(q)=E(f(q))$ on $J$ and zero elsewhere. Define $\widehat w(h)=\sum_{q\in J}E(f(q)-hq/p)$. Finite Fourier inversion bounds $|C_s|$ by $O(\sqrt p)$ times $p^{-1}\sum_h|\widehat w(h)|$.

## 4. Bounding the Fourier weights

On the real interval spanned by $J$, $f'$ is monotone and $|f'|\le C s/b$ for an absolute constant $C$. Indeed $X\le(b+1)n$, $t\ge b$ and $j\le b/(2eT)$. The derivative of $1/(t(t+s))$ has magnitude at most $2/t^3$ and increases towards zero.

Represent $h$ by $|h|\le(p-1)/2$. For $|h|\le 2Cps/b$, Cauchy–Schwarz and $\sum_h|\widehat w(h)|^2=p|J|$ give

$$
\frac1p\sum_{|h|\le2Cps/b}|\widehat w(h)|
\ll \frac1p\sqrt{(1+ps/b)p b}\ll\sqrt s .
$$

For the remaining $h$ the successive phase increments $d_q=f(q+1)-f(q)-h/p$ are monotone with constant sign and satisfy $|h|/(2p)\le |d_q|\le 3|h|/(2p)\le3/4$. This implies $|\widehat w(h)|\ll p/|h|$. In detail, put $z_q=E(f(q)-hq/p)$ and replace each term except the last by $(z_q-z_{q+1})/(1-E(d_q))$. After telescoping, the endpoints and total variation of $1/(1-E(d_q))$ cost $O(p/|h|)$, since its real part is $1/2$ and its imaginary part is $\tfrac12\cot(\pi d_q)$, monotone between consecutive integers. Empty or single-term sums obey the same bound.

Summing these bounds gives

$$
|C_s|\ll\sqrt p(\sqrt s+\log p).
$$

Hence the differencing inequality gives

$$
|S_j|^2\ll p^2/P + p^{3/2}(\sqrt P+\log p)\ll p^{5/3}.
$$

This proves the required uniform bound. The short trigonometric test would now give $e(1-e)T\le18e^2T+o(T)$, a contradiction.

## Questions for review

Check the distinction between real and finite-field division, the use of one possible reading per quotient, and uniformity in $j$. In particular it is important that $j$ was allowed to grow only as $b/T$ and that $J$ is shorter than $p$. No numerical simulation can substitute for these estimates.

## Transfer exercise

Take $p=11$ and $q=3$. Compare $1/q$ over the reals with the multiplicative inverse of $q$ modulo $p$. Why would substituting the real reciprocal in the first factor of the correlation change the argument?

**Worked answer.** The real reciprocal is $1/3$. The modular inverse is $4$ because $3\cdot4=12\equiv1\pmod{11}$. The real reciprocal does not encode the congruence on the integer clock length. Substitution would also remove the rational function over the finite field to which the complete sum estimate applies.

**Verification.** Proposed analytic proof for specialist review, dependent on the earlier interval argument, the prime number theorem and the cited complete sum bound. This is a stronger, separate argument. The finite table and the explicit billion-period check do not depend on it. **Novelty.** Equivalent results and priority unresolved. **Publication.** Working note. Albert Tan Sin Hon directs the programme. OpenAI Codex assisted with reasoning, checks and exposition.

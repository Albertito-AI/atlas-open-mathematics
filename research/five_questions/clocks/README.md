# What time is it if the clocks lose their labels?

[**Further work, 15 December 2026**](../next/README.md) · [First repeats through period 46](../next/clockscan/README.md) · [A larger interval of certainty](../next/signal/note.md) · [Advanced argument](../next/signal/harmonic.md). See also [Sun's theorem on periodic maps](../next/audit/PRIOR_ART.md) for the earlier general result related to the fixed-quotient step below.

**F01 · Number theory and information · White paper for review · Revision 1 · 15 December 2026**

Two clocks start at zero. One counts 0, 1 and starts again. The other counts 0, 1, 2 and starts again. A wire carries both numbers to your desk. You cannot tell which clock sent which number.

At tick three you see 1 and 0. At tick four you see 0 and 1. If both readings arrive together, those times look identical. Would installing more clocks always give you a longer period of certainty?

It can cut that period nearly in half.

## The question

Take one clock of each period from 2 through $n$, with $n\ge2$. Keep the multiplicity of every reading, including zero. Let $D_n(t)$ be the sorted list of the least nonnegative remainders $t\bmod m$ over those periods. We see just one snapshot, with no earlier record.

$$
B(n)=\min\{y\ge1:\ D_n(x)=D_n(y)\text{ for some integer }0\le x<y\}.
$$

**Is there an absolute constant $c>0$ such that $B(n)\ge\exp(cn)$ for every sufficiently large $n$?**

A yes would mean that an exponentially long interval can be read from a single anonymous snapshot. To answer no, it would suffice to construct collisions for a growing sequence of $n$ with $\log(y)/n\to0$.

With labels, equal readings force every period to divide the time difference. Thus the first repeat is at the least common multiple of the periods, and this gives an upper bound without labels too. At the other end, two times below $n$ have different largest readings. Hence $B(n)\ge n$.

## What changes when a clock is added?

| Last period | Earlier tick | First ambiguous tick | Common snapshot |
|---:|---:|---:|---|
| 10 | 154 | 172 | 0, 0, 1, 1, 2, 2, 4, 4, 4 |
| 11 | 72 | 90 | 0, 0, 0, 0, 0, 0, 2, 2, 2, 6 |

At times 72 and 90 the first nine clocks differ by a single replacement. The earlier list has an extra 2 and the later one an extra 6. The new clock contributes 6 and 2 respectively. Try doing the divisions. An extra anonymous reading can conceal an old discrepancy.

Two exhaustive searches, one sorting remainders and one advancing the dials and counting frequencies, agree for every $2\le n\le26$. For example $B(25)=138691$ and $B(26)=21728$. The [complete table](report.txt) records the earlier witness too. The table alone says little about exponential growth.

## A proposed lower bound

For $n>128^{20}$ we obtain

$$
B(n)>(n/128)^{4/3}.
$$

The threshold is enormous. The point of the argument is that a sufficiently long stretch of identical frequency counts forces **specific prime divisors** of the time difference. No clock has to be identified first.

### Recover a hidden period in the counts

Write $h_z(r)$ for the number of times the positive reading $r$ occurs at time $z$. Apart from the case $z=r$, write $z=qm+r$ with positive quotient $q$. Each allowed quotient gives exactly one modulus $m=(z-r)/q$. The conditions $r<m\le n$ say precisely

$$
\max(1,(z-r)/n)\le q<z/r-1,\qquad r\equiv z\pmod q .
$$

If $z=r$ there are also the zero-quotient readings from all clocks longer than $r$. We shall delete that single position. On an interval where the allowable integer quotients stay fixed, the count is a sum of periodic signals in $r$.

Suppose $x<y$ collide and $y\le(n/128)^{4/3}$. We know $y\ge n$. Take any prime $p$ with $y/n<p\le y^{1/4}/4$. Look at integers $r$ strictly inside

$$
I=\left(\frac{y}{p+2},\frac{y}{p+1}\right).
$$

They lie below $n$. For $z=y$ the upper cutoff lies strictly between $p$ and $p+1$ and the lower cutoff allows $p$. Neither time can contribute a quotient above $p$. The interval length satisfies

$$
n>\Delta=\frac{y}{(p+1)(p+2)}\ge\frac{256p^2}{3}.
$$

Here $y<np$, $y\ge256p^4$ and $(p+1)(p+2)\le3p^2$. Each lower cutoff varies monotonically by less than one. The upper cutoff for $x$ varies by $x/y<1$. Each of these three cutoffs changes the integer range at most once. Deleting $r=x$ if necessary leaves at least $\Delta-2$ integers split into at most five consecutive blocks with constant ranges. One block therefore has more than $p^2$ consecutive integers.

### Remove every shorter period

On that block $h_y-h_x=0$. Write $Ef(r)=f(r+1)$. Apply

$$
\prod_{j=1}^{p-1}(E^j-1).
$$

The factor with $j=q$ kills a signal of period $q<p$. All factors commute. The largest forward shift is $p(p-1)/2$, leaving at least $p$ consecutive positions for which every input is inside the block. The surviving signal before filtering is

$$
g(r)=1_{r\equiv y\bmod p}-b\,1_{r\equiv x\bmod p},
$$

where $b$ is one or zero according as $x$ admits quotient $p$ throughout the block or does not. The filtered signal vanishes for a full period.

Take a primitive $p$th root of unity $\omega$. Weight a full period by $\omega^r$ and sum. A shift by $j$ multiplies this sum by $\omega^{-j}$. Thus

$$
0=(\omega^y-b\omega^x)\prod_{j=1}^{p-1}(\omega^{-j}-1).
$$

Every factor in the product is nonzero. We must have $b=1$ and $p\mid(y-x)$.

### Obtain too many divisors

Put $u=y^{1/4}/128$. Our hypothesis gives $y/n\le u$. By [Bertrand's postulate, opening statement](https://math.stanford.edu/~ksound/Math155W10/Bertrand.pdf), each of the five intervals $(2^j u,2^{j+1}u)$, $j=0,\ldots,4$, contains a prime. Apply the integer statement to $\lfloor2^j u\rfloor$. The largest endpoint is $y^{1/4}/4$. All five distinct primes therefore divide $y-x$. Their product exceeds $u^5>y$ since $y\ge n>128^{20}$. This contradicts $0<y-x\le y$.

The argument proves only a polynomial estimate if correct. The window for isolating $p$ shrinks like $y/p^2$ while our filter consumes roughly $p^2/2$ positions. Can several short windows substitute for one long one?

## Educational thesis

Information depends on the way observations are associated. Ask students to predict what an extra sensor can do, then let them repair their prediction by changing one detail of the instrument.

**Transfer exercise.** Keep the old clocks anonymous but mark the new clock's reading in red. Can the guaranteed interval now shrink? What happens for periods 2, 3 and a red 4?

<details>
<summary>Worked answer</summary>

Removing the red reading recovers the old list. A collision in the new instrument must therefore have been an old collision too. For periods 2 and 3 the only equal anonymous states at different residues modulo six occur at 3 and 4. Such a pair has odd time difference and cannot agree modulo four. All other coincidences require a multiple of six and of four. The first repeat is at 12. If all three readings are anonymous the first repeat is at 8, paired with 6.

</details>

## Sources and checks

The 15 December 2026 literature screen covered multisets of remainders, unlabelled Chinese remaindering, unknown correspondence and integer sequence searches. Two close problems illustrate why the information model matters.

- Goldreich, Ron and Sudan, [*Chinese Remaindering with Errors*, abstract](https://www.wisdom.weizmann.ac.il/~oded/PSX/crt.pdf), study errors among residues associated with known moduli.
- Li, Xia, Wang and Wang, [*A Robust Generalized Chinese Remainder Theorem for Two Integers*, p. 7491](https://www.eecis.udel.edu/~xxia/Xiaoping_Li_TIT.pdf), lose the association with individual integers within each modulus. Here there is only one integer and the modulus labels themselves are lost.

Run `python3 -B -I check.py` here and compare [the output](report.txt). The [program](check.py) stops at the first repeat or fails after tick 150,000 for each size. It also checks the quotient counts at witness times and short prefixes, and tests the shift filter on five small primes. A preliminary search through 200,000 ticks did not settle $n=27$. The exponential question grew out of exploratory data. Linux, CPython 3.12.16, one process, 120-second limit, no packages, network or external spend.

**Verification.** Exact finite calculations and an argument proposed for review. **Novelty.** Equivalent formulations and priority unresolved. **Publication.** Working paper. Albert Tan Sin Hon directs the programme. OpenAI Codex assisted with formulation, proof, checking and writing.

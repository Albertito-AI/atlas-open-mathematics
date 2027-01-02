# What the largest readings reveal

**F01 · Further argument for review · 15 December 2026**

The longest clocks leave a clue about time. A reading near the top of the scale can only have come from a long clock. At a fixed time those clocks have a narrow range of possible quotients. Count the readings produced by just one of those quotients and ask whether a different time could have produced them too.

We keep exactly the [original question and conventions](../../clocks/README.md). The first ambiguous snapshot occurs at tick $B(n)$, with one clock of each period from 2 through $n$. The following proposed bound improves the exponent from $4/3$ to $3/2$.

$$
\liminf_{n\to\infty}\frac{B(n)}{n^{3/2}}\ge 1.
$$

In ordinary terms, pick any constant $0<c<1$. For every sufficiently large $n$ all times through $c n^{3/2}$ have different snapshots. The threshold may depend on $c$. This leaves the exponential question open.

## The divisor test

Suppose instead that infinitely many $n$ admit a collision at times $x<y\le c n^{3/2}$. Work along this sequence and set

$$
a=\lfloor y/n\rfloor,\qquad b=\lfloor x/n\rfloor.
$$

By the [first paper's polynomial estimate](../../clocks/README.md), $n<128y^{3/4}$ eventually. Since $y<(a+1)n$, we have $y<[128(a+1)]^4$. In particular $a$ tends to infinity because $y\ge n$. Also $a\le c\sqrt n$.

Choose a fixed $0<e<1/10$ so small that

$$
(1-e)^2>c^2(1+e^2/2).
$$

Such a choice is possible by letting $e$ tend to zero. Consider the interval of readings and the prime range

$$
R=[(1-e)n,(1-e^2)n],\qquad a<p<(1+e^2/2)a.
$$

**Claim.** For all sufficiently large members of the sequence, every prime in this range must divide $y-x$.

First count the $K$ integers $r$ in $R$ congruent to $y$ modulo $p$. Every one is a reading at time $y$. Indeed $m=(y-r)/p$ is an integer smaller than $n$ and larger than $r$, since $(p+1)(1-e^2)<a$ for all large $a$. Its clock displays $r$. These readings occur at spacing $p$ and

$$
K\ge\frac{e(1-e)n}{p}-1,\qquad
\frac{K}{a}\ge\frac{e(1-e)}{(1+e^2/2)c^2}-\frac1a.
$$

Now consider any reading in $R$ at time $x$. A positive quotient $q$ in $x=qm+r$ satisfies

$$
b\le q<\frac{b+1}{1-e}-1=b+\frac{e(b+1)}{1-e}.
$$

The lower bound follows from $m\le n$ and $r<n$, giving $q>b-1$. The upper bound follows from $m>r$. The same argument applies to $y$, with $a$ in place of $b$.

Assume $p$ does not divide $y-x$. All candidate quotients are below $2p$. Quotient $p$ cannot produce any of our $K$ readings at time $x$. Every other positive candidate $q$ is coprime to $p$. It can account for at most one reading among any $q$ consecutive terms of the progression, since the residues in such a block run through every class modulo $q$ once.

### When the earlier quotient is small

If $b=0$, no positive quotient is possible in this interval. Quotient zero offers only the single reading $x$. If $b=1$, the only possibility is $q=1$. Then the available readings are consecutive integers, since $m=x-r$ must satisfy $r<m\le n$. To cover two consecutive terms of the chosen progression, the snapshot must cover all $p+1$ integers between and including them. At time $y$ each candidate quotient contributes at most two of those integers because its step is at least $a>p/2$. There are at most $1+e(a+1)/(1-e)$ candidates. Twice this quantity is less than $p+1$ for large $a$. Equal snapshots are impossible.

### Count only the first few terms

For $b\ge2$ let $m_b=1+\lfloor e(b+1)/(1-e)\rfloor$. The strict upper cutoff for $q$ gives at most $m_b$ candidates, possibly fewer. Moreover $m_b<b$ since $e<1/10$ and $1+(b+1)/9<b$ for $b\ge2$.

If $K>m_b$, consider just the first $m_b+1$ terms of the progression. There are at most $b$ terms in this short list. Each candidate $q\ge b$ can account for at most one of them. Covering them would require more candidates than are available. Hence equal snapshots would force

$$
\frac{K}{a}\le\frac{m_b}{a}\le\frac{1+e(a+1)/(1-e)}{a}.
$$

The right side tends to $e/(1-e)$. Our choice of $e$ makes this strictly smaller than the limiting lower estimate $e(1-e)/((1+e^2/2)c^2)$. This contradiction proves the claim.

## Five primes are enough

The [prime number theorem, Baker and Clark, Theorem 1, p. 1](https://people.math.harvard.edu/archive/113_fall_01/113pnt.pdf) gives $\pi(t)\sim t/\log t$ for the number of primes up to $t$. Subtracting at the two endpoints of our fixed-ratio interval gives asymptotically $(e^2/2)a/\log a$ primes there. Excluding endpoints changes the count by at most two. Eventually we may choose five distinct primes, all dividing $y-x$. Their product exceeds $a^5$, which in turn exceeds $[128(a+1)]^4>y$ for sufficiently large $a$. No positive difference less than or equal to $y$ can have these divisors.

## A concrete interval of certainty

With one clock of each period up to a billion, the same principle gives the proposed finite bound

$$
B(1\,000\,000\,000)\ge 30\,319\,000\,000\,000.
$$

Here there are $999\,999\,999$ clocks because the periods start at two. We can check the guarantee without printing a single snapshot. The proof uses integer arithmetic and does not need the prime number theorem.

Set $N=10^9$. The cases $y<N$ have different largest readings. For each $a=1,\ldots,30318$ test the entire band $aN\le y<(a+1)N$ at once. For selected primes $p>a$, establish that a collision would force $p\mid(y-x)$ by either test below.

1. **Shorter periods.** If $aN\ge256p^4$, use the [original shift argument](../../clocks/README.md). The two inputs needed for its interval and filter are $p>y/N$ and $y\ge256p^4$. The large threshold in the original conclusion is unnecessary here. It was used to supply enough primes.
2. **Largest readings.** Try $e=0.30$ or $0.04$ and set
   $$
   L=(1-e)N,\qquad U=\left\lfloor\frac{aN-1}{p+1}\right\rfloor,
   \qquad k=\left\lfloor\frac{U-L+1}{p}\right\rfloor.
   $$
   Write $K$ for the number of integers in $[L,U]$ congruent to $y$ modulo $p$. Then $K\ge k$. All of these are readings, since $(p+1)U<y$ and $y<(a+1)N\le pN$. Use the following tests only if $k\ge2$. Define $m_b=1+\lfloor e(b+1)/(1-e)\rfloor$. All candidate quotients lie in the $m_b$ consecutive positions starting at $b$, by the same upper cutoff as before. Require $a+m_a-1<2p$, $p<2a$ and $2m_a<p+1$. The first inequality ensures coprimality except for $p$ itself. The last two exclude $b=1$ by the consecutive-readings argument, since $m_1=1$. For $b=0$ the single possible value again cannot suffice.

For every $2\le b\le a$ with $m_b<b$, the first $m_b+1$ terms force the same contradiction as before. If $p$ fails to divide the time difference, equal snapshots would require $K\le m_b$. The only remaining case for these two widths is $b=m_b=2$. Indeed for $b\ge3$ we have $1+3(b+1)/7<b$. At $b=m_b=2$ only quotients 2 and 3 need consideration. In four consecutive progression terms, quotient 2 could cover only one parity of term indices. The two indices of the other parity differ by two, so quotient 3 cannot cover both. This leaves $K\le3$.

The program maintains the largest such upper bound over $2\le b\le a$ for each width. Accept the largest-readings test only if $k$ exceeds that bound, since $K\ge k$.

### Why the shorter test helps

An earlier version covered bands 1 to 29,452 by summing how many of the full $K$ terms each possible quotient might explain. For $m_b<b$ that gives

$$
K\le m_b(K/b+1),\qquad K\le\left\lfloor\frac{b m_b}{b-m_b}\right\rfloor.
$$

In the exceptional case the corresponding sum gives $K\le 2+K/2+K/3$, hence $K\le12$. Summing over the whole progression can give a looser bound because it ignores competition for the same initial terms. The [replay](certificate.py) retains this earlier calculation and then repeats the search with the same widths and prime budget, testing the first few terms instead. The stronger test adds 866 consecutive bands.

In every band the product of the distinct forced primes reaches at least $(a+1)N$. That exceeds the possible positive time difference. The program tries at most eighteen primes per band. This search limit can lead to an inconclusive band, never a certificate without a sufficient product. It does not assert that the next band contains a collision.

Run `python3 -B -I certificate.py` in this directory. Compare [the program](certificate.py) and [the recorded output](certificate.txt). The deterministic check used Linux and CPython 3.12.16, one process, a 120-second limit and no external spending, packages or network. The stronger test passed all 30,318 bands, so every time from zero through tick 30,318,999,999,999 has a distinct snapshot. The endpoints were selected after exploration.

## A lesson about capacity

Suppose ten of the required readings are equally spaced by eleven. At the earlier time the only candidate quotients are 7, 8 and 9. Could they cover these ten readings? What changes if the spacing becomes fourteen?

**Worked answer.** Each candidate is coprime to eleven. Among the first four terms, each can cover at most one. Three candidates cannot cover four terms. With spacing fourteen all ten terms have the same residue modulo seven. A single residue condition might then suffice. Actual clock periods would still need checking. The lesson is to bound how much each possible explanation can explain, including the exceptional cases.

**Verification.** Proposed hand proof, conditional on the argument in the first paper and the stated prime number theorem. The interval argument uses only presence of readings. The earlier estimate uses their multiplicities. **Novelty.** Priority and equivalent formulations remain unresolved. **Publication.** Working supplement for scrutiny. Albert Tan Sin Hon directs the programme. OpenAI Codex assisted with formulation and checking.

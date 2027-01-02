# Which mark went missing?

**Literature update, 15 December 2026.** The zero-error identification consequence below already follows from Marcelo and colleagues' 2022 path-colouring lemma. The substitution criterion is established multiset coding theory. [Read the source comparison](../next/audit/PRIOR_ART.md), [exact spans through 18 marks](../next/rulerscan/README.md) and [the improved proposed lower bound](../next/lower/ruler420.md). The original investigation follows.

**F02 · Discrete geometry and error correction · White paper for review · Revision 1 · 15 December 2026**

A machine reads every distance between the marks on a strip. It prints the numbers in increasing order and forgets which marks produced them. One internal mark rubs off. The machine reads the strip again and misprints one number. How short could we have made the strip and still be certain which mark disappeared?

An engineer might begin by giving every pair its own distance. Seven marks would then need at least 21 units of length. We can solve the stated seven-mark problem in **eleven units**. Repeated measurements can help identify a fault, provided we count how often the same number occurs.

For longer strips we ask that two possible deletions differ by at least half the largest possible number of substitutions, rounded up. Under that rule our proposed bounds place the limiting lower and upper ratios of span to mark count between 2 and approximately 2.83929. Whether the ratios converge remains open.

## The question

Choose a known set $A$ of $n\ge4$ distinct integers between 0 and $L$, including both endpoints. Only an internal mark can disappear. Let $D_x$ count each positive distance between surviving pairs after deleting $x$. A substitution replaces one printed number by any other positive integer. The number of readings stays fixed.

The fewest substitutions between two records is

$$
d(x,y)=\tfrac12\sum_{r\ge1}|D_x(r)-D_y(r)|.
$$

Indeed each excess reading can replace one deficit. Let $\delta(A)$ be the smallest such distance between different internal deletions. We can correct up to $e$ substitutions exactly when $\delta(A)>2e$. Sufficiency follows by the triangle inequality. Conversely a shortest sequence of at most $2e$ replacements has a midpoint within $e$ moves of either end.

Let $L(n)$ be the least span of an $n$-mark ruler satisfying

$$
\delta(A)\ge q_n=\left\lceil (n-2)/2\right\rceil.
$$

**Does $L(n)/n$ converge as $n$ grows, and what is its limit if it does?** The threshold is half the greatest possible separation, rounded up. We seek the cost of retaining that fraction when the labels disappear. A ruler with distinct pair distances always suffices. Powers of two, translated to begin at zero, give one such ruler because the difference of two powers determines the smaller exponent through its power-of-two divisor.

## Count the missing distances

Write $H_x(r)$ for the number of marks at distance $r$ from $x$ before deletion. Subtracting $H_x$ from the intact record gives $D_x$. Thus the distance between deletion records equals the distance between the much shorter lists $H_x,H_y$. Each contains $n-1$ entries and both include $|x-y|$, so $d(x,y)\le n-2$.

Consider the marks $0,1,2,3,5,9,11$. For deletions 1 and 2 the two missing lists are

| Lost mark | Missing distances |
|---|---|
| 1 | 1, 1, 2, 4, 8, 10 |
| 2 | 1, 1, 2, 3, 7, 9 |

Three entries match. Three substitutions remain. The same lower bound holds for all ten candidate pairs on this strip, as the [finite check](check.py) verifies.

## A reflection identity

For $x<y$ put $h=y-x$. Reflect the ruler about the midpoint of these two marks and keep only original marks lacking a reflected partner,

$$
S=A\setminus\{x+y-a:a\in A\}.
$$

**Claim.** The number of maximal runs in $S$ with step $h$ equals $d(x,y)$. A singleton counts as one run. Equivalently, count the $u\in S$ for which $u+h\notin S$.

For the proof let $f(t)=1_A(t)-1_A(x+y-t)$. Its positive entries occur on $S$. Its negative entries occur on the reflection of $S$. Since $f(x)=0$, pairing positions equally far from $x$ uses every nonzero entry once. At radius $r>0$ the paired sum is

$$
f(x-r)+f(x+r)=H_x(r)-H_y(r).
$$

Before pairing there are $2|S|$ units of absolute value. A positive entry at $u$ meets a negative one exactly when $2x-u$ lies in the reflection of $S$, or equivalently $u+h\in S$. Each such pair cancels two units. Dividing the remaining absolute sum by two proves the claim.

A nonempty finite set always has a final element. Consequently exact confusion occurs precisely when the ruler is symmetric about the midpoint in question. Its endpoints then force $x+y=L$. In particular, every asymmetric ruler identifies a single missing mark perfectly when all readings are correct.

## How much space is necessary?

There are $L+1-n$ vacant integer sites. For a pair of reflected internal marks with $x+y=L$, every mark in $S$ reflects to a different vacancy. Hence $\delta(A)\le L+1-n$. If no such pair exists, the $n-2$ internal marks occupy at most one site per reflection pair, with a possible fixed centre. This gives $n-2\le\lceil(L-1)/2\rceil$, hence at least $n-3\ge q_n$ vacancies. In either case

$$
L(n)\ge n-1+q_n.
$$

## Crowding near a group of marks

For long rulers a stronger obstruction comes from comparing many nearby centres at once. Record $H_x$ on two lines. On the first line tick each radius represented at least once. On the second tick those represented twice. Each centre uses exactly $n-1$ ticks. Two centres have at most $n-1-q_n$ ticks in common, since the ticks they share count precisely the overlap with multiplicities.

The first line for $x$ ends by radius $F(x)=\max(x,L-x)$. A second tick needs room on both sides of $x$, so the second line ends by $L-F(x)$. For any $m$ internal centres in an interval of span $h$, the total number of available positions on the two lines is therefore at most

$$
\max F+L-\min F\le L+h.
$$

Here the extremes are over the chosen centres. Moving the centre one unit changes $F$ by at most one unit.

Let $c_s$ count how many centres tick position $s$, identifying each position by its line and radius. We have $\sum_s c_s=m(n-1)$. The sum of the squares counts shared ticks over all ordered pairs of centres, including each centre paired with itself. Cauchy–Schwarz and the overlap bound give

$$
\frac{m^2(n-1)^2}{L+h}\le\sum_s c_s^2
\le m(n-1)+m(m-1)(n-1-q_n).
$$

It follows that

$$
L\ge\frac{(n-1)^2}{n-1-q_n+q_n/m}-h.
$$

To see the consequence, suppose $L\le 2n$, since longer rulers already satisfy the desired lower bound. Divide the $L+1$ sites into consecutive blocks of $\lceil\sqrt n\rceil$ sites, allowing a shorter final block. There are at most $2\sqrt n+2$ blocks. One contains at least $(n-2)/(2\sqrt n+2)$ internal centres, and their span is at most $\sqrt n$. For that group $q_n/m=O(\sqrt n)$ and the denominator above is $n/2+O(\sqrt n)$. Thus $L(n)\ge 2n-O(\sqrt n)$. This asymptotic estimate permits short examples with span less than twice the number of marks.

## A random construction

Here is a proposed upper bound for scrutiny. Let $\alpha$ be the unique root in $(0,1)$ of $2p-2p^2+p^3=1/2$. The polynomial increases strictly there. We obtain

$$
2\le\liminf_{n\to\infty}L(n)/n
\le\limsup_{n\to\infty}L(n)/n
\le1/\alpha\approx2.83929.
$$

Fix $0<p<\alpha$, take $N=\lceil n/p\rceil$ consecutive sites and occupy each independently with probability $p$. For any distinct sites $x,y$, even unoccupied ones, count the overlap $B$ between their positive-distance lists, summing the smaller multiplicity at each radius.

At radius $r$, each centre has zero, one or two possible neighbours. Except at the common midpoint the two neighbourhoods are disjoint. For a centre with $j$ possible neighbours, the probabilities of at least one and at least two occupied neighbours form a vector

$$
v_0=(0,0),\qquad v_1=(p,0),\qquad v_2=(2p-p^2,p^2).
$$

We have yet to condition on the centres being occupied. Even when a neighbourhood contains the opposite centre, independence of disjoint neighbourhoods makes the expected overlap at that radius $v_j\cdot v_k$. This is at most half the sum of their squared lengths. Write $b=2p^2-2p^3+p^4$. Direct substitution gives $\|v_j\|^2\le jb$. The neighbour counts sum to $N-1$ for each centre. Allowing two extra units for the exceptional radius gives $\mathbb E B\le (N-1)b+2$.

Changing one occupancy alters $B$ by at most two. The [bounded differences inequality, Theorem 9.1.3](https://ocw.mit.edu/courses/18-226-probabilistic-methods-in-combinatorics-fall-2022/mit18_226_f22_lec18-23.pdf) bounds an upward deviation $t$ by $\exp(-t^2/(2N))$. Since $b/p<1/2$, reaching $n-q_n$ requires a deviation proportional to $n$ for sufficiently large $n$. Even summed over all pairs, the failure probability falls exponentially.

Exactly $n$ occupied sites have probability at least $1/(N+1)$ because $n=\lfloor(N+1)p\rfloor$ is a binomial mode here. Indeed $n+p\le (N+1)p<n+2p<n+1$ since $\alpha<1/2$. Some such outcome therefore avoids every failure. Translate its first mark to zero. All overlaps are at most $n-1-q_n$, as required. Let $p$ increase towards $\alpha$.

## Evidence and next test

| Marks | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Least span | 4 | 7 | 8 | 11 | 11 | 14 | 16 | 19 | 20 |
| Optimal sets counting reflections separately | 2 | 2 | 6 | 6 | 2 | 2 | 4 | 2 | 12 |

Run `python3 -B -I check.py` in this directory and compare [the record](report.txt). The deterministic search enumerates every internal subset from span $n-1$ through the first successful span. It encodes multiplicities with two bit sets. Direct deletion independently checks every set through eight marks and every larger winner, including the reflection identity. On Linux with CPython 3.12.16 this took about 1.3 seconds within a 120-second limit, with no packages, downloads or spending. An initial test confused the four-mark target of one with an example's actual separation of two. The corrected control leaves the target unchanged.

Finite optima cannot prove convergence. To challenge a limiting constant, seek two infinite families with incompatible upper and lower bounds along different subsequences. A first practical test is whether unequal occupation probabilities near the ends improve the worst expected overlap.

## Educational thesis

Students should learn to ask which information survives a measurement. Keeping multiplicities makes an apparently global comparison local. As a transfer exercise, take marks $0,1,2,3,5,9,11$ and compare deleting 1 or 3. Why does counting unmatched marks alone mislead?

<details>
<summary>Worked answer</summary>

Reflection gives $S=\{0,5,9,11\}$. The step is two. Nine and eleven form one run, so the separation is three. Four unmatched marks yield only three changes. If an instrument reports each length only once, subtracting missing multiplicities from the intact record no longer works.

</details>

## Literature and standing

The 15 December 2026 search covered homometric sets, missing marks, noisy turnpike reconstruction, multiset resolving sets and Golomb rulers. The following primary passages locate adjacent questions.

- [Elder, Marçais and Kingsford, §1, pp. 20:1–2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol390-wabi2026/LIPIcs.WABI.2026.20/LIPIcs.WABI.2026.20.pdf) reconstruct an unknown point set from distances. Here the original ruler is known.
- [Simanjuntak, Siagian and Vetrík, p. 1 and Theorem 2.1](https://arxiv.org/pdf/1711.00225) distinguish vertices by distance multisets to chosen landmarks. Here the marks themselves supply the landmarks and the error margin grows with their number.
- [Carter, Hunter and O’Bryant, §1, pp. 1–2](https://arxiv.org/pdf/2310.20032) study the diameter of Sidon sets. Distinct differences require quadratic span. Our design deliberately permits repetitions.

**Verification.** Internal finite checks cover four through twelve marks. The two-line counting argument and the random construction give proposed asymptotic bounds for scrutiny. **Novelty.** Priority unresolved, including equivalent coding formulations. **Publication.** Working paper for review. Albert Tan Sin Hon directs the programme. OpenAI Codex assisted with formulation, proofs, checking and writing.

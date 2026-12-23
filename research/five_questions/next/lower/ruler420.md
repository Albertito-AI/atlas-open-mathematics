# A second count using reflected copies of the ruler

**F02 · Further argument for review · 15 December 2026**

Assume exactly the definitions of the damaged ruler in [the first paper](../../ruler/README.md). This improves the [first weighted estimate](lower.md) by reusing the same group of centres in a second count. In particular,
$q=\lceil(n-2)/2\rceil$ applies to all distinct internal deletions, the ruler $A$ has $n$ marks with endpoints $0,L$, and the original mark locations are known. We propose

$$
L(n)\ge \frac{472313933}{195130697}\,n-O(n^{2/3}).
$$

Here and below the precise asymptotic claim is $\liminf L(n)/n\ge472313933/195130697=2.42050041465\ldots$. A simpler set of weights already gives $65/27$. The stronger estimate uses no optimisation theorem or numerical approximation as evidence.

## Two restrictions, checked from the original premise

The multiset of positive distances from a mark $x$ to all others is $H_x$. Subtracting $H_x$ from the full pair-distance histogram gives the histogram after deletion. Subtracting two such records cancels the full histogram. Consequently two distance lists $H_x,H_y$ at distinct internal centres share at most $n-1-q$ entries, counting multiplicities.

For every integer $s$,

$$
|A\cap(s-A)|\le n-q.
$$

If two distinct internal marks $u,v$ sum to $s$, each mark $a$ in the intersection except $u$ gives a distance $|a-u|=|(s-a)-v|$ common to their lists. The correspondence $a\mapsto s-a$ is injective. The overlap bound proves the inequality. If there are no such $u,v$, every nontrivial reflected pair uses an endpoint. There is at most one such pair, since a reflection with $s<L$ cannot pair the right endpoint, a reflection with $s>L$ cannot pair the left endpoint, and at $s=L$ they pair together. Include at most one fixed point. This gives at most three marks, within $n-q$ for $n\ge4$.

Likewise for every nonzero integer $h$,

$$
|A\cap(A+h)|\le n-q.
$$

Reverse the sign if needed to take $h>0$. If $v=u+h$ for two internal marks, pair $a$ with $a+h$ whenever both are marks, excluding $a=u$. Again $|a-u|=|(a+h)-v|$ and distinct $a$ give distinct partners. Otherwise the only possible pairs at this difference have $0$ first or $L$ last, giving at most two pairs.

For any subset of $A$, replacing $A$ in either displayed inequality by that subset leaves the same upper bound $n-q$, with $n$ still the size of the original ruler. No separation condition for the smaller ruler is assumed.

## Retain a clean geometric partition

There is nothing to show for $L>3n$. Let $w=\lceil n^{2/3}\rceil$ and $k=\lceil n^{1/3}\rceil$. Bin internal centres according to their distance from $L/2$ in intervals $[jw,(j+1)w)$ beginning at zero. Take the first interval $[t,t+w)$ with at least $2k$ internal centres. Such a bin exists for all sufficiently large $n$ since there are $O(n^{1/3})$ bins and $O(n^{2/3})$ centres could fit at fewer than $2k$ per bin. Select $m\ge k$ of its internal centres on the same side of the midpoint, using either side for a midpoint centre. If needed reverse the entire ruler once so the chosen centres are on the left.

Write $a=\lfloor L/2-t\rfloor$, $g=L-2a\ge0$ and translate the ruler by $-a$, carrying the chosen centres along. We still write $A$ for the translated set. Each chosen centre $x$ now satisfies $-w\le x\le0$. All but $O(n^{2/3})$ marks belong to the following union of integer intervals,

$$
P=[-a,0]\cup[g,g+a].
$$

Indeed the discarded central gap contains only centres in earlier bins. Define $C=P\cap(-P)$, $U=P\setminus C$, $K=|C|$ and $T=|U|$. The geometry gives

$$
K+\tfrac32 T\le L+2 .
$$

For $g=0$ all $2a+1$ sites belong to $C$. For $g\ge1$ we have $|P|=2a+2$, $K=1+2\max(0,a-g+1)$ with the initial one counting zero. Thus $K+3T/2=3a+3-K/2\le 2a+g+2$.

For fixed slot assignments it is helpful to discard a small boundary region. From $A\cap P$ remove every mark within $2w$ of any endpoint of the four component intervals used to describe $P$ and $-P$, including the endpoint 0. Call the remaining set $A_0$. Its size $N=n-O(n^{2/3})$ since only a bounded number of bands of length $O(w)$ have been removed. None of our centres is retained as a mark in $A_0$. We still use all the chosen centres as observation points.

Write $b=|A_0\cap C|$. For each $z\in A_0$ and each chosen centre $x$, both $z-x$ and $z-2x$ have exactly the same membership in $P$ and $-P$ as $z$ does. This follows from the endpoint removal because both displacements are at most $2w$. In particular,

- if $z\in C$ then $z-x\in C$ and $2x-z\in C$,
- if $z\in U$ then $z-x\in U$ and $2x-z\in -U$.

Let $r_x=|A_0\cap(2x-A_0)|$ and $r=m^{-1}\sum_x r_x$. The reflected overlap bound gives $0\le r\le n-q\le n/2+1$. Also $0\le b\le n$.

## Two energies with the same ceiling

A slot may be occupied at most once by a given centre. For either assignment below, let $f_j$ be the fraction of the $m$ centres occupying slot $j$, and define the energy to be $\sum_j f_j^2$. This is average pairwise overlap over all ordered pairs of centres, including the diagonal.

**First assignment.** Use the positive distances from $x$ to $A_0$, ticking the first line once for any radius used and a second line for every repeated radius. No occupied radius is zero. The absolute values of elements of $U$ give $T$ distinct radii because $U\cap(-U)$ is empty. They cannot coincide with any absolute value from $C$. The nonzero absolute values in $C$ give at most $K/2$ radii. A repeated radius corresponds to two distinct marks reflecting to each other about $x$, so the exact number of second ticks is $r_x/2$. Thus the three classes of slots have the following capacities and average occupancies.

| Class | Number of slots, at most | Total of the fractions |
|---|---:|---:|
| Outside $C$, single ticks | $T$ | $N-b$ |
| Within $C$, first ticks | $K/2$ | $b-r/2$ |
| Within $C$, second ticks | $K/2$ | $r/2$ |

The lists are sublists of the respective original lists, so their overlaps cannot increase. The first energy satisfies

$$
E_1\le N/m+(1-1/m)(n-1-q)\le n/2+O(n^{2/3}).
$$

**Second assignment.** Take the actual positions $2x-A_0$ as slots, with each such position occupied once. They have the following classes.

| Class | Number of slots | Total of the fractions |
|---|---:|---:|
| $-U$ | $T$ | $N-b$ |
| $C\cap A_0$ | $b$ | $r$ |
| $C\setminus A_0$ | $K-b$ | $b-r$ |

For distinct $x,y$ the two reflected sets differ by translation through $2(x-y)\ne0$. Their overlap is bounded by $n-q$ by the translation restriction on the original ruler. Therefore

$$
E_2\le N/m+(1-1/m)(n-q)\le n/2+O(n^{2/3}).
$$

## Checkable integer weights

For any class of at most $s$ slots with fractions of total $M$ and any real $z$, summing $(f_j-z)^2\ge0$ proves that this class contributes at least $2zM-z^2s$ to its energy. This works even for an empty class, with no division by its size.

Try the first three weights $(p,c+d,c-d)$ and the second three $(p,u,v)$, in the orders printed above. The preceding inequality gives

$$
\begin{aligned}
E_1 &\ge 2p(N-b)+2c b+2d(b-r)-p^2T-(c^2+d^2)K,\\
E_2 &\ge 2p(N-b)+2u r+2v(b-r)-p^2T-u^2 b-v^2(K-b).
\end{aligned}
$$

A short certificate takes $(p,c,d,u,v)=(9,7,3,11,5)/16$. Multiplying by 256 gives

$$
\begin{aligned}
256E_1&\ge288N+32b-96r-81T-58K,\\
256E_2&\ge288N-224b+192r-81T-25K.
\end{aligned}
$$

Take seven times the first inequality plus the second. The $b$ terms cancel. Since $r\le n/2+1$, $N=n-O(n^{2/3})$ and $648T+431K\le432(L+2)$, we obtain

$$
1024n+O(n^{2/3})\ge256(7E_1+E_2)\ge2064n-432L-O(n^{2/3}).
$$

This proves the coefficient $1040/432=65/27$.

For a slightly better bound use $(p,c,d,u,v)=(541,427,162,615,288)/1000$. Set $E=(893E_1+107E_2)/1000$. Direct substitution gives

$$
10^9 E\ge
1082000000N-9067b-219354000r-292681000T-195130697K.
$$

Use $b\le n$ and $r\le n/2+1$, and note that $292681000<(3/2)195130697$. Then

$$
500000000 n +O(n^{2/3})
\ge 972313933 n -195130697 L-O(n^{2/3}).
$$

Subtract the left-hand main term and divide by $195130697$ to get the proposed bound. The weights were selected after numerical exploration. The two displayed certificates need only integer arithmetic to check.

## Finite controls and a transfer exercise

Run `python3 -B -I ruler420.py` and compare [the recorded output](ruler420.txt). The [checker](ruler420.py) verifies both rational certificates, then tests the geometric partition and the two energy inequalities. It screens all rulers on integer spans 3 through 14 with fixed endpoints and at least four marks. It finds 2,656 meeting the separation target. Across these rulers it checks 17,655 nonempty left-hand groups with bin widths 1, 2, 3 and 5. The controls test the finite steps at arbitrary widths. They do not require the asymptotic bin size.

The boundary removal can leave very few marks at small sizes. A second test uses 20 seeded 50-mark examples of span 251. Nineteen meet the separation target. The 1,516 groups tested across those examples include 38 with multiple centres and retained marks in both regions. The reference run used Linux, CPython 3.12.16, one process, a 120-second limit and no downloads or external spend.

**Exercise.** Let $a=4$ and $g=2$. Does $C$ have six sites? Why is $K/2$ still a safe upper bound for the number of its nonzero absolute values?

**Answer.** $C$ consists of zero and the six sites $\pm2,\pm3,\pm4$. Each of its three nonzero absolute values uses two sites. The slot capacity may therefore be rounded up from the exact three to $K/2=3.5$ in the inequality. Dropping zero from $K$ would miscount $T$. The draft was corrected to include zero explicitly.

**What to challenge.** The two energies share their centres. They need not be independent because we only add valid inequalities. The three areas most worth scrutiny are the use of a translated subset when its centres are no longer present, the stability of the boundary partition under two different shifts, and whether the leading constants survive integer rounding. A finite search does not settle convergence or historical priority.

**Verification.** Proposed proof with exact coefficient and finite geometry checks. **Novelty.** Equivalent results and historical priority unresolved. **Publication.** Working supplement. Albert Tan Sin Hon directs the programme. OpenAI Codex assisted with the proof, code and internal review.

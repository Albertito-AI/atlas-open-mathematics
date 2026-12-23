# Why the centre of a damaged ruler matters

**F02 · Analytic supplement for review · 15 December 2026**

Take the model in [Which mark went missing?](../../ruler/README.md). Write $n$ for the number of marks, $L$ for the span, and $q=\lceil(n-2)/2\rceil$ for the required separation between the records of any two internal deletions. The least possible span is $L(n)$. The following argument proposes a stronger lower bound than the two-line count in the first paper.

$$
L(n)\ge \frac{14+3\sqrt 3}{8}\,n-O(n^{2/3}).
$$

The coefficient is about 2.39952. In particular this would rule out a limiting span of two units per mark. It leaves both convergence and the exact constant open.

## A second copy costs less

For an internal centre $x$, list the positive distances from $x$ to every other mark of the original ruler $A$. Record a first tick at every radius that occurs and a second tick at each radius that occurs twice. No radius can occur three times. The number of shared ticks of two centres is the overlap of their distance lists with multiplicities. By subtracting the two lists from the same intact record as in the first paper, this overlap is at most $n-1-q$.

**Claim.** Every centre has at most $n/4$ second ticks.

Reflect the ruler about $x$. The number $R$ of marks whose reflections are also marks is one plus twice the number of second ticks. If two distinct internal marks $u,v$ reflect to one another, then $u+v=2x$. Each reflected mark other than $u$ contributes a distance from $u$ equal to the distance of its reflection from $v$. Reflection is one-to-one, so the overlap of the lists at $u,v$ is at least $R-1$, even with repetitions. Thus $R\le n-q$. If no such pair exists, at most one reflected pair besides the fixed point is possible. Indeed, for $2x<L$ only the left endpoint could have a partner, for $2x>L$ only the right, and for $2x=L$ the endpoints pair together. Then $R\le3\le n-q$ as well. In either case $(R-1)/2\le n/4$.

## Find a group near the central gap

There is nothing to prove if $L>3n$. Write $H=L/2$, $w=\lceil n^{2/3}\rceil$ and $k=\lceil n^{1/3}\rceil$. Sort the internal marks by their distance from $H$ into bins $[jw,(j+1)w)$ starting at $j=0$. There are at most $1+H/w$ bins. For sufficiently large $n$ some bin contains at least $k$ marks because $(1+H/w)(k-1)=O(n^{2/3})<n-2$.

Take the first such bin, with inner radius $t$. Let its $m\ge k$ marks be the centres. Ignore the $M$ marks closer than $t$ to the midpoint when making all $m$ lists. We have $M\le(1+H/w)(k-1)=O(n^{2/3})$. Every list retains $n-1-M$ ticks. Deleting entries cannot increase overlaps or create a new second tick.

When examining a centre we can reverse the orientation of the ruler so that the centre lies on the left. This does not change a single distance. The centre is now at $H-t-s$ with $0\le s<w$. Marks on its own side lie in $[0,H-t]$, and marks on the other side in $[H+t,L]$. Assign a midpoint mark, if present, to just one side. For the first set of marks, distances lie between zero and $\max(H-t-s,s)$. For the second, they lie between $2t+s$ and $H+t+s$.

The following two sets of **positive integers** give common ranges for all the lists.

$$
I=[1,H-t+w]\cap\mathbb Z,\qquad
J=[2t,H+t+w]\cap\mathbb Z_{>0}.
$$

All ticks on the first line lie in $I\cup J$. To obtain two equal distances one mark must be to the left of the centre and one to its right. If both come from the centre's own half, the shared radius is at most $s<w$. This last possibility matters at the edge of the bin. Accordingly allow second ticks in

$$
V=(I\cap J)\cup\{1,\ldots,w\}.
$$

Two marks both on the opposite side cannot yield a repeated distance.

## Count weighted ticks

Give first ticks weight one and second ticks weight $1/\sqrt3$. There are at most $n/4$ second ticks. The total weight on each list is therefore at least

$$
W=n-1-M-(1-1/\sqrt3)n/4.
$$

The sum of the squared weights of the available slots satisfies

$$
\begin{aligned}
C&=|I\cup J|+|V|/3\\
 &\le |I|+|J|-(2/3)|I\cap J|+w/3\\
 &\le 2(H-t)-(2/3)(H-3t)+O(w)\\
 &=2L/3+O(w).
\end{aligned}
$$

Here $|I|+|J|\le2(H-t)+2w+1$ and $|I\cap J|\ge H-3t-1$, also valid when the right side is negative. The weight was chosen to cancel $t$. A large empty region round the midpoint cannot evade the estimate.

For a slot $a$ let $c_a$ count the lists using it, and let $v_a$ be its weight. The sum of the squares of $c_a$ counts shared ticks over ordered pairs of lists, including equal pairs. For sufficiently large $n$, $W>0$, so Cauchy–Schwarz gives

$$
m^2 W^2\le\left(\sum_a v_a c_a\right)^2
\le C\sum_a c_a^2
\le C\{m(n-1-M)+m(m-1)(n-1-q)\}.
$$

Divide by $m^2$. The right side is at most $(2L/3+O(n^{2/3}))(n/2+O(n^{2/3}))$. The left side is $((3+1/\sqrt3)/4)^2 n^2+O(n^{5/3})$. Use $L\le3n$ and rearrange to obtain the stated coefficient $3((3+1/\sqrt3)/4)^2=(14+3\sqrt3)/8$.

## A lesson in checking an argument

**Question.** Could we save a line by putting all second ticks in $I\cap J$? Consider a ruler of span 24 with marks at 5, 6 and 7. Use $t=5$ and $w=3$. Focus on the centre 6.

**Answer.** Both neighbours are in the left half. They give two copies of radius one, yet $J$ starts at ten. The example tests a geometric step and need not meet the error-correction threshold. Adding the first $w$ radii to the second line repairs the argument at a cost smaller than linear in $n$.

## Check the counting steps

Run `python3 -B -I check_lower.py` here and compare [the output](lower.txt). The [checker](check_lower.py) examines all 130,918 rulers with fixed endpoints, at least four marks and span at most 17. It finds 14,424 meeting the separation threshold. For each such ruler it tests every nonempty bin for every integer width from one through $\lfloor L/2\rfloor+2$. This gives 280,308 groups, including very small groups that the asymptotic argument does not need. It compares the squared weighted counts exactly by isolating the square root and checking the sign before squaring. The command ran on Linux with CPython 3.12.16, one process, a 120-second limit, no downloads and no external spend.

**Verification.** Proposed hand proof with a finite check of the counting inequalities. **Novelty.** Priority and equivalent bounds remain unresolved. **Publication.** Working supplement for review. Albert Tan Sin Hon directs the programme. OpenAI Codex assisted with the argument, checks and exposition.

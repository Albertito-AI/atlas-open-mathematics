# How can eight stations finish before seven?

**F04 · Discrete dynamics · White paper for review · Revision 1 · 15 December 2026**

Give each station on a circular line zero, one or two tokens. There are just enough tokens for everyone to have one. Each neighbouring pair gets one turn per sweep to share its tokens equally. An odd token always goes to the clockwise station. You choose the order of turns. Someone else may cancel at most one turn per sweep and may never cancel the same turn in consecutive sweeps.

How quickly can you guarantee equality? The obvious guess is that adding a station cannot help. In this model the guess fails. With seven stations the best guarantee takes eight sweeps. With eight stations it takes six. At nine it rises to eleven. These are worst cases, including the choice of the initial arrangement. The unit of time is a sweep, so its length changes with the size of the ring.

## The question

Number the stations from $0$ to $n-1$, taking indices cyclically. Edge $i$ acts on stations $i,i+1$ in that order. If the pair holds $a,b$, replace it by

$$
\left(\left\lfloor\frac{a+b}{2}\right\rfloor,\left\lceil\frac{a+b}{2}\right\rceil\right).
$$

Fix a permutation $p$ of the edges before seeing the starting loads. Repeat it every sweep, using the latest loads at each turn. Choose at most one omission per sweep. The same edge cannot be omitted in two consecutive sweeps. Choosing no omission twice is allowed.

Let $T(p,x,e)$ count sweeps until every station has one token, including the sweep in which this first happens. An already balanced start takes zero. Allow infinity if balance never occurs. The target fixed before enumeration is

$$
B(n)=\min_p\ \max_{x,e} T(p,x,e),
$$

where $n\ge3$, each $x_i\in\{0,1,2\}$, $\sum x_i=n$ and $e$ ranges over all legal omission histories. **Determine $B(n)$ for every $n$.** In particular, does the apparent difference between even and odd cycles persist at arbitrarily large sizes?

The rule against consecutive omissions matters. Start with $2,0,1$. Cancel edge zero forever and the other two pairs are already in their preferred order. Nothing changes.

## Five stations by hand

Use order $0,1,2,3,4$. Omit edges $1,2,0,1$ in successive sweeps, then miss none.

| Sweep | Loads at the end | Comment |
|---|---|---|
| Start | 22100 | Two surpluses and two shortages |
| 1 | 22001 | The shortage moves past the single token |
| 2 | 21101 | One surplus meets a shortage |
| 3 | 21011 | The remaining shortage moves again |
| 4 | 12011 | The surplus advances |
| 5 | 11111 | Balance |

In sweep one, edge two changes $1,0$ to $0,1$. Edge three immediately acts on that new $1,0$. Counting only the number of surpluses misses both changes. The example proves that this particular order can require five sweeps. We still need to compare orders.

## A height argument for every size

Write $M=\lfloor n/2\rfloor$ and $D=\lfloor(n-1)/2\rfloor$. We propose the following bounds.

$$
\left\lceil\frac{\lfloor (n-1)^2/4\rfloor}{n}\right\rceil
\le B(n)\le 2(D+2M-1).
$$

Thus the time grows on a linear scale. There is room to improve both constants.

**Change the picture.** Draw integer heights $h_i$ with $x_i=1+h_i-h_{i-1}$. The heights close up because the total excess is zero. Any starting level works. Neighbours differ by at most one, so the initial height range is at most $M$. Direct substitution shows that edge $i$ changes just one height, by the rule

$$
h_i\gets\left\lfloor\frac{h_{i-1}+h_{i+1}}{2}\right\rfloor.
$$

Adjacent differences remain at most one because the loads stay in the allowed set. The minimum cannot fall and the maximum cannot rise. Equal loads mean a flat line.

**Find a permanent pair.** Two adjacent minima persist. Updating either averages a minimum with a neighbour at most one higher, then rounds down. Group sweeps in pairs, so every edge acts in each group. If the old minimum is still present at the end of a group, take a site at that level and inspect its last update. At least one neighbour was then also at the old minimum. The resulting adjacent pair has persisted ever since. Otherwise the minimum rose by at least one.

Consequently within $M$ groups the line is flat or such a pair has formed. In the latter case take the first group ending with a pair, subtract the minimum and let $H\ge1$ be the remaining maximum. At most $M-H+1$ groups have elapsed, since each earlier group reduced the range.

**Spread the bound.** For a site at distance $d$ from the permanent pair and an integer $0\le r<H$, its height stays at most $r$ after at most

$$
d+2(H-1-r)
$$

additional groups. Prove this by induction on that expression. Sites at distance zero already satisfy it. Else one neighbour is closer by one and the other has distance at most $d+1$. Ask the closer neighbour for a permanent bound of $r$ and the other for $r+1$. Both requests cost at least one fewer group by the displayed expression, with the bound $H$ automatic. One further group updates the site, rounding the average down to at most $r$. All later updates preserve the bound.

Set $r=0$ and use $d\le D$. Adding the two stages gives at most $D+2M-1$ groups, as claimed.

**Force a delay.** Start with each height equal to its distance from two adjacent sites. Those sites stay at zero. The sum of heights is $\lfloor(n-1)^2/4\rfloor$, by adding the two slopes of this tent. Each update reduces the sum by at most one and each sweep has at most $n$ updates. Reaching zero therefore takes at least the stated number of sweeps.

## Testing the conjectures

| Stations | Starting arrays | Order classes | Best guarantee | Worst guarantee |
|---:|---:|---:|---:|---:|
| 3 | 7 | 2 | 2 | 2 |
| 4 | 19 | 4 | 3 | 3 |
| 5 | 51 | 6 | 5 | 5 |
| 6 | 141 | 12 | 5 | 6 |
| 7 | 393 | 18 | 8 | 8 |
| 8 | 1,107 | 34 | 6 | 9 |
| 9 | 3,139 | 58 | 11 | 11 |

At eight stations, try $0,2,1,4,3,6,5,7$. Even the worst legal history ends within six sweeps. Only one of the 34 classes achieves this.

The [checker](check.py) groups permutations by the relative order of each pair of incident edges, allowing rotations. Disjoint turns commute. Two permutations with identical comparisons can be made identical by moving the first desired turn left past disjoint turns and repeating on the remainder. This argument survives deletion of any one turn. Rotation relabels every legal history bijectively.

One calculation takes the maximum remaining time recursively, remembering the previous omission. A second propagates reachable height arrays forward until every surviving path ends. The two methods share the initial arrays and order reduction. Through six sites the forward check also tries every labelled permutation. Run `python3 -IB check.py` here and compare [the output](report.txt). The deterministic replay used CPython 3.12.16 on Linux, one process, about ten seconds under a 120-second limit, no extra packages or expenditure.

A sharper conjecture is that **every order on $2k+1$ stations has worst time $3k-1$**. A single order with a different verified worst time would refute it. Eleven stations are the first untested odd case.

## What has already been studied?

Kashyap, Başar and Srikant, [*Quantized consensus*, section 4, p. 1194](https://tamerbasar.csl.illinois.edu/KashyapBasarSrikantAutoVol42Iss7_2007.pdf#page=3), select edges randomly and require a swap when loads differ by one. Here $0,1$ stays put and $1,0$ swaps. Sauerwald and Sun, [*Tight Bounds for Randomized Load Balancing on Arbitrary Network Topologies*, section 2.1](https://arxiv.org/pdf/1201.2715#page=7), describe periodic sequences of matchings. A fixed order without omissions fits that scheduling framework using single edges.

Integer averaging and periodic scheduling are established ideas. A targeted search on 15 December 2026 covered quantised consensus, balancing circuits, deterministic rounding and missed turns. The cited sections were inspected. The specific optimisation over orders with a constrained adversary remains a proposal. Equivalent formulations may exist.

## The educational thesis

A stalled count may hide movement. Ask learners to explain the first sweep twice, once by counting surpluses and once by following the heights. A convincing explanation should say why two adjacent minima matter and why one isolated minimum can disappear.

**Transfer exercise.** Suppose several turns may be missed together, provided every edge acts at least once in each three consecutive sweeps. What upper bound survives?

<details>
<summary>Check your argument</summary>

Group sweeps in threes. Both stages of the upper proof require only that every edge acts during a group. The resulting bound is $3(D+2M-1)$ sweeps. The old table need not survive a change in admissible histories.

</details>

**Verification.** Finite checks passed. The general proof awaits external scrutiny. **Novelty.** Priority unresolved. **Publication.** Working paper for review. Albert Tan Sin Hon directs the programme. OpenAI Codex assisted with formulation, proofs, computation and exposition.

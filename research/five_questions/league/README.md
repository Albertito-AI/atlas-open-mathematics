# How many matchdays prove who won?

**F03 · Mathematical sport · White paper and teaching thesis · Revision 1 · 15 December 2026**

Two leagues of twelve teams have the same fixtures and the same final table. In each, the champion won all eleven matches. Every other team won five. The organisers must show a sceptical reviewer that the champion finished alone at the top. They can submit the complete results of any selection of matchdays. One submitted result might have been recorded backwards.

In one league, nine sheets suffice. In the other, the reviewer needs ten. What makes an extra sheet indispensable when even the final scores agree?

## The research question

Let $n$ be an odd integer at least five. A league has $n$ rivals and a leader. Write $m(D)$ for the fewest complete matchdays that establish a unique champion under the rules below. Counting alone gives a lower bound

$$
b(n)=\left\lceil\frac{2n(n+2)}{3n-1}\right\rceil .
$$

**Can the extra evidence required grow without bound?** Precisely, for every positive integer $B$, do there exist an odd $n\ge5$ and an admissible pattern $D$ with $m(D)-b(n)\ge B$?

A proof of a uniform upper bound would answer no. A sequence of examples with provably divergent excess would answer yes. A search that finds no better selection at a handful of league sizes cannot decide between them.

## Build the league with a clock

Number both the rivals and the days from 0 to $n-1$. Work modulo $n$, so moving one place beyond the last number returns to zero. Choose one number from each pair $\{d,-d\}$ of nonzero residues. Those choices form $D$, of size $h=(n-1)/2$.

On day $r$ the leader beats rival $r$. For each $d\in D$, team $r-d$ beats team $r+d$. Each team plays once per day. Any two rivals meet on the unique day satisfying $2r=i+j$, because two is invertible modulo an odd number. Reversing a choice of $d$ changes winners without changing the pairings. Every rival wins $h$ games and loses $h$ to other rivals.

A win earns one point. The reviewer knows the fixtures and the submitted sheets. The reviewer **cannot assume** that the unseen results follow our construction. Every missing match can go either way. At most one submitted match can be reversed, including a match involving the leader. A tie for first place defeats the certificate. There are no draws or tie-breaks. The organiser chooses the sheets after the season.

## Count the losses that a rival cannot escape

For a selection $S$ of $k$ days, let $L_i$ count the recorded losses of team $i$ against other rivals. The losing dates for those games form the translated set $i-D$, so $L_i=|S\cap(i-D)|$.

**Claim.** A selection certifies the title precisely when

$$
k+L_i\ge n+2\quad\text{for every rival }i.
$$

An empty selection fails. Otherwise fix one rival. Give it every missing win and give the leader every missing loss. These choices agree when the two meet.

* If their match is reported, the leader has $k$ wins and the rival has $n-L_i-1$. Reversing their match costs the leader two points of margin.
* If their match is missing, the leader has $k$ wins and the rival has $n-L_i$. Reversing any reported leader victory costs one point of margin against this rival. No reported match can cost two because the two teams did not meet in those rounds.

Either way the smallest possible margin is $k+L_i-n-1$. Strict positivity gives the claim. Each rival is entitled to its own worst case. Disproving a guarantee needs only one.

Each selected round contributes $h$ losses against other rivals. Adding the inequalities gives $k(n+h)\ge n(n+2)$, proving the lower bound. The full set always passes because $h\ge2$.

## When counting is exact

Take $D=\{1,\ldots,h\}$. Each rival's loss dates form a consecutive arc of length $h$. Set $k=b(n)$ and select day $r$ when

$$
\lfloor (r+1)k/n\rfloor-\lfloor rk/n\rfloor=1.
$$

The differences repeat every $n$ days. Adding them cancels all intermediate terms, giving exactly $k$ sheets per season and at least $\lfloor hk/n\rfloor$ on every arc of length $h$, including arcs crossing zero. The counting inequality gives $hk/n\ge n+2-k$. Its right side is an integer. The selection therefore certifies the title. This proves $m(D)=b(n)$ for this entire family.

## When the average misleads

For $n=11$, choose $D=\{1,3,4,5,9\}$, the nonzero squares modulo eleven. Each pair of days shares exactly two losing rivals. To check it by hand, list the twenty ordered differences between distinct elements of $D$. Every nonzero residue occurs twice.

Nine sheets would require each rival to have at least four recorded losses to other rivals. Fix one omitted day. Its five losing rivals need at least twenty losses between them on the nine submitted days. Each submitted day contributes exactly two, giving only eighteen. Ten days suffice because each rival then retains at least four of its five losses, and the required number has fallen to three.

The obstruction extends to any prime $n\equiv11\pmod{12}$. Use the classical Paley difference set of nonzero squares. Since $-1$ is a nonsquare, this is an admissible pattern. Its translates meet in $\lambda=(n-3)/4$ points for each distinct pair. Indeed, scaling by a square and reversing ordered pairs preserve the counts of differences. Together these operations carry any nonzero difference to any other, giving $h(h-1)/(n-1)=\lambda$ occurrences each. Here $k=b(n)=(2n+5)/3$. Fixing one omitted day as before gives a shortfall of

$$
h(n+2-k)-k\lambda=\frac{n+13}{12}>0.
$$

Thus the counting bound fails throughout this family. The shortfall counts losses. It does **not** count sheets. Each extra sheet also reduces the number of losses required of every rival.

## Exact small cases

The [checker](check.py) enumerates every labelled pattern at the listed sizes. The final column gives the minimum followed by the number of patterns attaining it.

| Rivals | Counting bound | Minimum sheets and frequency |
|---:|---:|---|
| 5 | 5 | 5 for all 4 |
| 7 | 7 | 7 for all 8 |
| 9 | 8 | 8 for all 16 |
| 11 | 9 | 9 for 10, 10 for 22 |
| 13 | 11 | 11 for all 64 |
| 15 | 12 | 12 for all 128 |

Run `python3 -B -I check.py` in this folder and compare with the [recorded output](report.txt). The reference run used CPython 3.12.16 on Linux, one process, a 120-second command limit and no external spending, packages or randomness. The target was fixed before calculation. One search counts translated intersections. Another builds actual fixtures, starts with the complete scores and removes whole days. They share the worst-case margin argument. A third test at five rivals tries all 629,856 corrected score tables across patterns and selections, counting repetitions. An initial implementation of the second test missed the extra point of margin lost in a direct reversal. Disagreement at seven rivals exposed the mistake. The corrected code treats the two cases separately.

## Educational thesis

A guarantee depends on who can still gain from what is missing. Have one reader choose the sheets and another construct a tie. Then exchange roles. The point of the exercise is to distinguish a global budget from the local constraints it must meet.

**Transfer exercise.** With eleven rivals and the square pattern, suppose the submitted scores are certainly correct. Can nine days now suffice? Can eight?

<details>
<summary>Check the answer</summary>

If the direct match was reported, the requirement becomes $k+L_i\ge n$. Otherwise it becomes $k+L_i\ge n+1$. Nine days retain at least three losses per rival, enough in either case. Eight days would require at least three losses for eight rivals and four for the three omitted opponents. Orient an arrow from day $a$ to rival $b$ when $b-a\in D$. Among the three omitted labels each can receive at most one arrow, so they form a directed cycle. Translate and multiply by the inverse of a square to make its first edge $0\to1$. Both operations preserve arrows. The third label $x$ satisfies $x-1,-x\in D$, giving $2,6,10$. For $x=2$ rival 5 receives all three arrows. For $x=6$ and $x=10$ rival 4 does. In each case that rival receives all three arrows from omitted days and keeps only two losses. Eight days fail. The checker also tests all 165 choices of eight days and all 55 choices of nine.

</details>

## What the literature establishes

The literature screen on 15 December 2026 covered necessary winners, reversal margins, limited packings and cyclic difference sets. Three passages anchor the comparison.

* Aziz and colleagues, [*Possible and Necessary Winners of Partial Tournaments*](https://webspace.maths.qmul.ac.uk/felix.fischer/publications/abfo_partial.pdf), PDF page 11, Theorem 3, treat Copeland winners under completions. Here a tied lead is insufficient.
* Brill, Schmidt-Kraepelin and Suksompong, [*Margin of Victory in Tournaments*](https://arxiv.org/pdf/2012.02657), PDF page 3, section 2.2, define destructive and constructive reversals. Here one error is allowed inside selected whole rounds.
* Feng and Xiang, [*Cyclotomic constructions of skew Hadamard difference sets*](https://cse.hkust.edu.hk/faculty/cding/Seventy/fengxiang.pdf), PDF page 1, section 1, identify the classical square construction. Its overlap property is established mathematics.

**Next test.** Seek one admissible pattern for which even $b(n)+1$ days fail. Try combining constraints from several omitted days. This would overturn the tempting one-extra-day conjecture.

**Verification.** Hand arguments and bounded internal calculations. **Novelty.** The combined extremal question is proposed for investigation. Priority and equivalent formulations remain unresolved. **Publication.** Working paper for review. No external referee assessment or classroom evaluation is claimed.

Albert Tan Sin Hon directs the programme. OpenAI Codex assisted with formulation, proof, calculations and exposition.

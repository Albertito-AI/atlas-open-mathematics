# What an extra measurement can hide

**F01 and F02 · Research record 2 · Albert Tan Sin Hon · 15 December 2026**

The simplest experiment in this supplement takes a pencil. Begin with marks at 0, 1, 2, 3, 5, 9 and 11. Install a new mark at 6. Try to tell whether mark 2 or mark 9 disappeared using only the surviving distances. The new mark makes those two losses **harder** to distinguish. On the clocks, one extra anonymous reading can bring the first ambiguous time forward by nearly seventy million ticks.

The questions and success conditions in [the original papers](../README.md) are unchanged. We extended the exact tables and looked for stronger general bounds. We also found earlier work that deserves explicit credit. Read the [literature note](audit/PRIOR_ART.md) before drawing conclusions about priority.

## What has been checked

| Problem | Finite result within the model | How to inspect it |
|---|---|---|
| [Anonymous clocks](clockscan/README.md) | First collisions through last period 46. At 45 and 46 the first ticks are 176,754,134 and 107,142,444. | [All 45 pairs](clockscan/scan.txt) · [Search](clockscan/scan.cpp) · [Witness checks](clockscan/witness.py) |
| [Damaged ruler](rulerscan/README.md) | The least spans for 13 through 18 marks are 24, 24, 29, 29, 34 and 34. The two enumerations agree on all 106 optimal sets for 4 through 18 marks. | [All winners](rulerscan/spans.txt) · [Reflection search](rulerscan/spans.cpp) · [Overlap search](rulerscan/layers.cpp) |
| [Insertion experiment](rulerscan/insertion.txt) | For each equal-span step in the table, we tried adding one mark to every smaller winner in every possible place. All 612 attempts failed. | [Direct comparison of surviving records](rulerscan/insertion.py) |

There is a difference between reproducing a pair and establishing when the first pair occurred. The separate Python enumeration checks clock minimality through period 27. For periods 28 to 46, minimality relies on the exhaustive C++ search. The two ruler algorithms count 4,698,161,138 labelled sets in total across sizes, with symmetry or pruning. They need not visit each set individually. These are internal computational checks.

## Proposed arguments for scrutiny

1. **Clocks, first step.** [Count what the longest clocks can explain](signal/note.md). The proof proposes $\liminf B(n)/n^{3/2}\ge1$. A [separate finite calculation](signal/certificate.txt) uses 30,318 quotient bands to propose $B(10^9)\ge30\,319\,000\,000\,000$. This would guarantee a range of unique times. The first actual repeat at that size is unknown.
2. **Clocks, advanced step.** [Use integer clock lengths and a complete exponential sum bound](signal/harmonic.md). The proposed lower bound is $B(n)\ge Cn^{17/11}$ for some absolute $C>0$ for large $n$. Check the simple poles, the varying Fourier frequencies and the uniform estimate in the last section. The earlier step can stand or fall separately from this strengthening. The exponential question remains open.
3. **Ruler, first step.** [Weight first and second copies differently](lower/lower.md). Reflected marks constrain how many equal distances can occur around one centre. This gives a proposed lower coefficient of about 2.39952.
4. **Ruler, second step.** [Count distances and reflected locations together](lower/ruler420.md). This would raise the lower coefficient to $472313933/195130697$. Combined with the initial random construction, the proposed interval becomes

$$
2.42050\ldots\le \liminf_{n\to\infty}L(n)/n\le
\limsup_{n\to\infty}L(n)/n\le 1/\alpha
$$

The upper endpoint here denotes the reciprocal of the root defined in [F02](../ruler/README.md), approximately 2.83929. No proof of convergence is offered. These are large-size bounds. Multiplying the lower coefficient by 18 would give a false prediction about the shortest 18-mark ruler.

## A seminar for two readers

**First ten minutes.** Compare ticks 72 and 90 on periods 2 through 10. Then add period 11. On the ruler compare the two deletion records above. Why can an extra measurement reduce the separation in both problems?

**Next ten minutes.** One reader defends the claim that extra information cannot hurt. The other changes the instrument to show exactly when that claim fails. Then try this transfer question. If the old ruler's readings carry no labels but every surviving distance involving the new mark is printed in blue, can a single substitution still confuse two previously distinguishable old deletions?

<details>
<summary>Discussion key</summary>

Retaining a label lets us recover the old observation by discarding the new part. In the error-free case that preserves every old distinction. For the error question, assume the old records could already correct one substitution. Two different old losses then have distance at least three. Adding a separate colour class cannot reduce their distance, because the absolute differences in the two classes add. The enlarged records still correct one substitution between these two hypotheses. This says nothing about the loss of the new mark. If the original pair was merely distinct, a one-error guarantee was never established.

</details>

**Last ten minutes.** Choose one section of a proof and state what would invalidate it. In particular, check whether two counts are genuinely distinct, whether a large-size assumption is being used at a small size, and whether a proposed earlier result has the same hypotheses.

## Reproduce

From this folder use `sha256sum -c SHA256SUMS`, then `sh verify.sh` for the standard-library checks. Use `sh verify.sh full` to add the two C++ ruler enumerations and the partitioned clock search. The full run takes several minutes in total, one process at a time, with a separate 120-second cap for each invocation, using Linux, GNU core utilities, Python 3.12.16 and GNU C++ 14.2.0 on the reference machine. No accounts, downloads or external spending. A timeout is an incomplete replay.

**Verification.** Internal finite checks, proof drafts and a literature comparison. **Novelty.** Priority unresolved. The zero-error identification consequence already follows from a 2022 path-colouring result. **Publication.** Working record for open review, separate from any archival edition. Albert Tan Sin Hon directs the programme. OpenAI Codex assisted with formulation, computations, proofs, checks and teaching materials.

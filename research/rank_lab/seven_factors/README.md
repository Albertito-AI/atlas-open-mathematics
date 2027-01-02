# Can 50 terms carry 2,186 independent directions?

**Tan Rank Lab · Research exercise R06-sparse-seven · Revision 1 · 15 December 2026, Singapore**

Imagine 2,187 numbered inputs. A wiring rule connects some pairs, assigning equal and opposite signs to the two directions. Each of our rules connects 64 disjoint pairs. How few rules can we combine while losing only one independent direction?

[Start the lesson](../../../LEARNING.md) · [Try the search](search50.py) · [Inspect the two exact calculations](report.txt) · [Challenge the lower bound](thirty.md) · [Read the proposed extension](lift.md)

## A guide to the claims

| Question | Evidence | What remains open |
|---|---|---|
| Can 50 elementary terms attain ordinary rank 2,186? | Yes. Two integer minors have greatest common divisor one. The same support works over every field, with a choice of sign. | Whether one fixed set of integer weights suffices on this support |
| How many terms are necessary? | The [hand argument](seven_short.md) gives at least 30. A [finite case analysis](thirty.md) would raise this to 32. | Review the normalisations, completeness and code. Neither bound identifies the minimum. |
| Can a construction be extended? | The [proposed recurrence](lift.md) uses at most three times the previous number of terms plus two. | Its proof assumes an infinite field of characteristic different from two. It gives an upper bound only. |

The current **working interval is 32 to 50**, subject to review of the lower bound. A set of 49 terms or a proof excluding 32 would each advance this question. Neither the exact minimum nor a general minimum formula is claimed.

## Define the problem before counting

Take the alphabet 0, 1, 2. For digit $a$ use the elementary matrix with $+1$ in position $(i,j)$ and $-1$ in $(j,i)$, where $i<j$ are the other digits. All remaining entries are zero. A term is the Kronecker product specified by seven such digits. A support is the list of different terms with nonzero coefficients after collecting repeats. Count terms in this fixed basis. Arbitrary linear combinations inside individual factors would give a different cost.

Number rows, columns and omission words in base three, starting at zero with the most significant digit first. To convert an omission label $t$ into the pair ordinal used by the [five-factor paper](../dec15/Paper.md), take $3^n-1-t$ at length $n$. A term touches a row if they differ in every position. Its column contains the third digit in each position. Thus one term has $2^7=128$ entries and no entry belongs to two terms. Each product is alternating, including in characteristic two, since the diagonal is zero and transposition multiplies it by $-1$. Alternating rank is even. In order 2,187 the ceiling is therefore 2,186.

## The certificate

Use these 50 omission labels.

~~~text
17 22 31 62 107 162 229 279 310 368
504 540 652 656 684 738 756 828 859 863
1070 1161 1174 1187 1192 1197 1228 1241 1250 1273
1318 1368 1448 1552 1602 1664 1669 1682 1724 1732
1736 1755 1827 1858 1862 1888 2015 2034 2065 2178
~~~

Delete row and column **17** from the completed sum. Leave every coefficient positive one for the first run. In the second run change just the coefficient of term 17 to negative one. Deleting a row never means deleting a term. The two determinants are respectively

$$
389811818995530689971695162108081^2,\qquad
3406855407220996079253635933955631^2 .
$$

Take any field. In characteristic zero either integer remains nonzero. In characteristic $p$, both would vanish only if $p$ divided their greatest common divisor, which is one. Hence at least one minor survives. In characteristic two the two sign choices coincide and the determinant is odd.

[Ordinary elimination](determinant.py) builds entries by visiting each row. It clears unit pivots and finishes by integer condensation, checking exact division. It computes absolute determinants, sufficient here since an even-order integer alternating determinant is a square. The [second route](replay.py) instead expands the tensor products and removes simultaneous pairs using exact rational Schur complements. Each pivot contributes the square of its entry to the determinant. It also checks the full binary rank by bit operations. Both implementations share the problem definition and witness. They use separate constructors and elimination methods.

## Where the labels came from

Start with construction A of the [17-term certificate](../dec15/seventeen.py), convert to omission notation and remove 190. Its 16 terms would be inadequate in the original five-factor task. Keep one copy and relabel two more by permuting positions and the digits within each position, fixing the two five-digit labels 191 and 209. Add suffixes 00, 11 and 22 to the three copies respectively. Finally append 12 to 191 and 21 to 209. This uses $3\cdot16+2=50$ terms.

The [seeded search](search50.py) uses 5,000 relabellings, yielding 384 different sets, and permits 10,000 draws of pairs. Seed 67 yields the example at zero-based draw 6,223. It screens a block first and then tests the full binary matrix. The [saved search output](search50.txt) lets readers compare the labels. Search success supplies a candidate. The two exact integer calculations certify the field statement independently of search completeness.

An earlier 51-term support also passes the two-determinant test. A useful failed transfer is the 53-term control. Take all 17 omission labels $t$ of A with suffixes 00, 11, 22, add labels 511 and 77 and negate 1610 and 2038. After deleting row and column 77 the determinant is $2^{250}$. That minor settles odd characteristic. An actual binary elimination gives rank 1,960 for the full control. Its failure in characteristic two illustrates why the second calculation matters. Both examples are in [the replay](replay.py).

## Reproduce and challenge

Use this directory in a checkout containing the [earlier four-digit lemma](../ordered16/slice.md). Run the commands below with Python 3.10 or later. The recorded run used CPython 3.12.16 on Linux, one process per command, a two-minute limit per command and no downloads, paid services or additional packages. Use that Python version to reproduce the seeded trajectory. The determinant tests are deterministic.

~~~sh
set -e
sha256sum -c SHA256SUMS
python3 -B -I search50.py
for f in determinant replay block check_short check_thirty
do
    python3 -B -I "$f.py"
done
~~~

Compare the first program with [search50.txt](search50.txt) and the remaining output with [report.txt](report.txt). The [small-table checker](check_short.py) reads the actual tables in the hand proof. The [case analysis](check_thirty.py) checks the expected counts and fails if any surviving full cover escapes the stated obstruction. Try reconstructing the five-digit covers by directly covering the rows missed by each of two groups. To challenge the upper bound, start with the definition and compute either minor without importing these programs.

## Sources, review and credit

The original [working argument](https://github.com/Albertito-AI/atlas-open-mathematics/blob/3caaf55e75a3ff6c8f82967ff1006abcfa31fd73/research/holography/experiments/second_order_induction.md) treats rank. The present supplement asks what that argument costs in elementary terms. Li, Qiao, Wang and Duan, [Theorem 12, pp. 9–10](https://arxiv.org/pdf/1612.06491#page=9), give the one- and two-copy rank result in the complex setting. Adriaensen, Ihringer, Martin and Villagrán, [Skirting the n-tuples, p. 4](https://arxiv.org/pdf/2602.01080#page=4), study covers of words. Covering every row alone does not prevent forced column collisions. These passages were checked on 15 December 2026. The literature screen is incomplete.

- **Verification.** Exact finite calculations and internal critical review. The reduction to a finite list and the general lift need scrutiny beyond a rerun. No formal proof or external referee report is claimed.
- **Novelty.** Historical priority remains unresolved. Equivalent results may use different vocabulary.
- **Publication.** A working supplement in the review branch, separate from the archived five-factor edition.
- **Credit.** Albert Tan Sin Hon directs and publishes the programme. OpenAI Codex developed the candidate constructions, arguments, calculations and teaching material with several internal checking passes. See [credit and rights](../RIGHTS.md).

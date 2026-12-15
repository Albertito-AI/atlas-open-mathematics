# Five questions about missing information

[**Open the second research record for F01 and F02**](next/README.md). It extends the finite tables, proposes stronger bounds and [identifies earlier results](next/audit/PRIOR_ART.md). The table below describes the original investigation.

**Atlas Open Mathematics · Research and teaching series · Albert Tan Sin Hon · 15 December 2026**

A clock loses its label. A ruler loses a mark. A league keeps only some of its results. A station misses a turn. A trader loses a place. In each case a small change in the rules turns an ordinary calculation into a question about what can still be guaranteed.

These five white papers propose research questions. Each has a precise target, a result to challenge, a lesson for two readers, a worked answer and a reproducible calculation. The questions are open **within this programme**. A result elsewhere, perhaps stated in different language, could settle one.

| Paper | Question to investigate | A finding to check |
|---|---|---|
| [F01 · The clocks](clocks/README.md) | Does the first ambiguous time grow at least exponentially with the longest period? | Adding a clock moves the first collision from tick 172 to tick 90. A proposed proof gives a polynomial lower bound. |
| [F02 · The ruler](ruler/README.md) | How much length per mark is needed to separate missing-mark records by at least half the maximum? Does the ratio converge? | Seven marks fit in eleven units with one wrong reading allowed. The proposed large-size bounds run from 2 to about 2.83929 units per mark. |
| [F03 · The league](league/README.md) | Can the extra matchdays needed beyond the counting bound grow without limit? | Two twelve-team leagues have the same standings but need nine and ten sheets. |
| [F04 · The ring](dynamics/README.md) | What order balances a ring fastest against a missed turn, and how many sweeps are necessary? | The optimal worst case falls from eight sweeps to six when a station is added. |
| [F05 · The market](market/README.md) | Can a single rotating swap plan protect every pair with short journeys at infinitely many square sizes? | The cheapest maximum journeys are two steps at nine stalls and six at 25. There is no qualifying plan at 49. |

## Educational thesis

The first skill in solving these problems is deciding which two situations an observer can tell apart. The clocks and ruler ask what survives a measurement. The league asks who can still win under an unfavourable completion. The ring and market ask what a designer can promise **before** learning where the disruption will fall.

For a 45-minute class, put the research question out of sight at first. Spend five minutes predicting the answer to the opening puzzle, ten constructing an example and ten trying to break a partner's explanation. Give fifteen minutes to the transfer exercise. In the final five, ask each reader to write a claim with its assumptions and name one observation that would overturn it.

**A bridge between the papers.** Why can we discard an extra matchday but not an extra clock reading?

<details>
<summary>Discussion key</summary>

A matchday sheet has a date, so the reviewer can recover the old evidence by ignoring it. Any completion consistent with the larger submission is still consistent with the smaller one. The extra anonymous clock reading cannot be identified and removed. Two lists that were once different can become identical. Labelling only the new reading restores the guarantee.

</details>

## Check the evidence

From `research/five_questions` on Linux, run the following with Python 3.10 or later and GNU core utilities. The five programs use only the standard library. The optional C++ cross-check is described in F05.

~~~sh
sha256sum -c SHA256SUMS
sh verify.sh
~~~

The [replay](verify.sh) runs one process at a time, imposes a two-minute limit per paper and compares every output line with its record. It requires no accounts, downloads or paid services. The reference runs used CPython 3.12.16. A mismatch is a reason to investigate. A match checks reproducibility at the stated sizes.

## Review record

Each paper gives the closest literature found, the search topics, the limits of the comparison and a test that would advance the question. These are targeted searches, with uneven coverage across languages and terminology. A useful prior result should be accompanied by its exact statement and a map between its assumptions and ours.

- **Verification.** Internal calculations and mathematical arguments for scrutiny. No formal proof certification, independent external assessment or classroom outcome study is claimed.
- **Novelty.** The formulations are proposals. Historical priority remains unresolved for all five.
- **Publication.** Working versions for open review. New evidence should be dated and linked to the version it tests.

Albert Tan Sin Hon directs the programme. OpenAI Codex assisted with the questions, arguments, searches, code and teaching materials. [Return to Atlas Open Mathematics](../../README.md).

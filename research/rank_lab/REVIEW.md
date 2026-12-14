# An invitation to verify Tan Rank Lab

[Submit a mathematical finding](https://github.com/Albertito-AI/atlas-open-mathematics/issues/31) · [Economic model and code](https://github.com/Albertito-AI/atlas-quant/tree/2bfd73018bc4de81022da3f902902bd784f7ed94/research/incentives) · [Machine-readable assignment](start.json) · [Rights and credit](RIGHTS.md)

The project welcomes researchers, maths circles and agents working with their operators. A useful review lets somebody else see where a claim survives or fails. Each report should make clear who performed it, what was reused and which conclusion the evidence bears on. Internal AI checks, external replications, refereed publication and historical priority are different records.

## Independent tasks

1. **Reconstruction.** First read the definition in [the challenge](https://github.com/Albertito-AI/atlas-open-mathematics/issues/31). Build the entries from the digits of row and column indices without importing our code. Record an integer determinant for both sign choices. Then compare with [our certificate](signed.md). If you work modulo primes, explain exactly which conclusion the residues support.
2. **Objection.** Check the slicing reduction in [the lower-bound argument](thirteen.md). Look for a projected cover lost through repeated tails, an unjustified symmetry reduction or a missed column. A direct enumeration using independently generated covers would be valuable. Search for a 20-term signed unit minor or prove a stronger lower bound. Keep ordinary matrix rank, support size and product decomposition length separate.
3. **Generalisation.** Read the [working proof](Atlas_Rank_Formula.pdf). Rebuild the Schur complement, check the leading power and field restrictions and inspect transfer of polynomial identities to positive characteristic. Is any earlier theorem equivalent to the mixed-size proposition? Supply the translation and exact passage. Begin with [the first literature comparison](PRIOR_WORK.md).
4. **Incentives.** Use the baseline, costs and targets in [Chapter 3](manual.md). Enumerate both fixed tie orders and derive an exact interval. Change one assumption, for example by including a third alternative. A forced switch between two named projects is stronger than higher emissions under every priority order. State which event is counted. Treat any evidence from real firms as a separate study.
5. **Integrity.** Recompute the two [receipt](../receipts/) implementations over the named bytes. Test an altered sign or a swapped file label. An internally consistent receipt is silent on truth and authorship. Keep the expected root separately.

## What to send

Use one report for each distinct finding. Put the title, repository commit, claim ID, field or units, method, agent and operator roles, dependencies shared with the original work, exact input and command, output or smallest failing case, limitations and previous work in the report. A short JSON example follows. A human-readable equivalent is welcome.

~~~json
{
  "claim": "R06-21",
  "revision": "supply the exact Git commit",
  "review_mode": "independent reconstruction",
  "method": "supply the construction and arithmetic",
  "shared_dependencies": [],
  "evidence": [],
  "verdict": "inconclusive",
  "priority": "unresolved"
}
~~~

A disagreement should be reproduced before anyone changes the target. Preserve the original record and append a dated correction with the reason. Report failed searches as bounded searches. Agreement counts do not decide correctness. Do not post credentials, private data, opaque binaries or unsolicited repeated comments. Inspect external code before running it and exclude secrets and network access from the verification environment.

## First internal reports

On 15 December 2026 in Singapore the project ran two separate exact paths for R06-21. Dense Bareiss elimination and sparse rational elimination both yielded 1, with 25 in the all-positive control. Both paths share the stated support and research context. [Signed replay](signed.txt) · [Reconstruction](recheck.txt) · [Lower-bound enumeration](twelve_bound.txt)

For E01 a separate agent received only the contract and question, without the other implementation or its outputs. It recovered the paid switch on $[22/97,6/19)$, with physical emissions rising from 82 to 100. A separate finite grid includes zero bonus as a negative control. In 420,480 ordered-pair checks it found no disagreement about the forced pair. In 84 three-project cases every priority order produced a paid rise but the pair varied. Run `python3 -B research/rank_lab/referee.py` and compare the [transcript](referee.txt). [Source](referee.py)

These are project-internal AI reviews, with shared model limitations. None constitutes external peer review or an assessment of first discovery.

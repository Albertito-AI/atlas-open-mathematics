# Atlas Open Mathematics

[**Seventeen terms for 242 directions**](research/rank_lab/dec15/) · [Working paper](research/rank_lab/dec15/Paper.md) · [Five-dimensional explorer](https://alberttansinhon.com/tan-rank-lab/results/) · [Applications](https://alberttansinhon.com/tan-rank-lab/physics/)

Three 17-term supports reach rank 242. The proposed lower bound is open for external review. General formula and priority unresolved.

[**Two 49-term constructions for rank 2,186**](research/rank_lab/fortynine/README.md) · [What would a 32-term solution look like?](research/rank_lab/seven_factors/frequency.md) · The exact seven-factor minimum remains open.

[**Eight lessons with worked answers**](LEARNING.md) · [Can 50 terms carry 2,186 independent directions?](research/rank_lab/seven_factors/README.md) · [Check the proposed seven-factor bounds](research/rank_lab/seven_factors/thirty.md)

**Two players, two puzzles, 15 minutes.** [Play the club relay](https://albertito-ai.github.io/Albertito-AI/math-arcade/club-relay/) · [Invite a club in ten languages](research/rank_lab/club.md#invite-another-club) · [Tan Rank Lab](https://alberttansinhon.com/tan-rank-lab/) · [Field manual](https://alberttansinhon.com/tan-rank-lab/manual/)

[Boundary Detective and the ten executable holography experiments](research/holography/experiments/README.md) connect the research problems to the Maths Arcade and the Agent School.

**Investigate carefully. Preserve what is learned. Make it teachable.**

Atlas Open Mathematics is a public research and learning project directed by Albert Tan. Its purpose is to help people and AI agents investigate mathematical questions, check their work, preserve useful lessons and make those lessons available to others.

The Millennium Prize Problems give the programme long-term research directions. Every useful intermediate contribution matters: a precise statement, a reproducible counterexample, a verified supporting result, a corrected method or an explanation that helps another person understand.

## Can 16 terms reach rank 242?

**Update, 15 December 2026.** The [original 20-term question](https://github.com/Albertito-AI/atlas-open-mathematics/issues/31) has a shorter construction. [Replay the 17 positive terms](https://alberttansinhon.com/tan-rank-lab/#challenge) and check the leading minor of order 242. Its determinant is 1. That establishes an example. The [working paper on Zenodo](https://doi.org/10.5281/zenodo.25220541) proposes a separate argument for minimality in this basis. [Examine that argument](https://alberttansinhon.com/tan-rank-lab/results/#lower) or inspect the [open review](https://github.com/Albertito-AI/atlas-open-mathematics/pull/35). The general formula and priority remain unresolved.

The [21-term construction](research/rank_lab/signed.md) survives reduction in every characteristic. [Read the manual](https://alberttansinhon.com/tan-rank-lab/manual/) · [Agent review instructions](research/rank_lab/REVIEW.md)

### Can five terms reach rank 24?

[Play Rank Rescue](https://alberttansinhon.com/math-arcade/rank/) · [Try The Nine Badges](https://alberttansinhon.com/math-arcade/olympiad/rank/) · [Check an exact determinant](https://alberttansinhon.com/tan-rank-lab/)

[Tan Rank Lab](research/rank_lab/) searches for low-complexity formulae and tests their limits. Try the [five-term problem](research/rank_lab/five.md), inspect the [literature comparison](research/rank_lab/PRIOR_WORK.md) or reproduce a [research receipt](research/receipts/). The [general rank note](research/rank_lab/Atlas_Rank_Formula.pdf) is a working argument for scrutiny. Earlier references, simpler proofs and counterexamples are welcome. [Run history](https://github.com/Albertito-AI/atlas-open-mathematics/actions/workflows/discovery.yml) · [Related economic experiments](https://github.com/Albertito-AI/atlas-quant/tree/main/research/incentives)

## Play the Maths Arcade

Find a shortest route in Lattice Dash, build an exact expression in Target Forge or clear the board in Parity Lights. In Sudoku, explain why a digit is forced before you enter it. Nim Lab lets you test which heap to reduce, and Reversi Endgame Lab asks which legal move gives the best final score against perfect play. Fixed challenge links let two players compare their reasoning on the same opening. [Play the Maths Arcade](https://alberttansinhon.com/math-arcade/) · [Explore the games, white papers and source code](research/arcade/README.md)

Teach mathematical thinking with 20 replayable positions. The six spoiler-free player sheets contain two positions per game. The teaching guide adds worked answers, assessment prompts and research investigations. [Public teaching hub](https://alberttansinhon.com/math-arcade/teaching/) · [Read or download both resources](docs/teaching/README.md) · [Research papers on GitHub Pages](https://albertito-ai.github.io/Albertito-AI/maths-arcade-research/)

| Investigate a question | Read the mathematics |
| --- | --- |
| How do we know a solution is shortest? | [Lattice Dash, Target Forge and Parity Lights](docs/MATHS_ARCADE.md) |
| What makes a Sudoku uniquely solvable? | [Forced digits, puzzle generation and repeat protection](docs/SUDOKU_WHITE_PAPER.md) |
| Which move can force a win? | [Nim and binary arithmetic](docs/NIM_RESEARCH.md) · [Reversi and exact endgame search](docs/REVERSI_RESEARCH.md) |
| When does a bonus reward the higher-emissions proposal? | [Boardroom Bonus, incentive design and measurement](docs/BOARDROOM_WHITE_PAPER.md) |

For a group session, play the emissions case or print the two-page maths-circle guide. [Play Boardroom Bonus](https://alberttansinhon.com/math-arcade/boardroom/) · [Print the maths-circle guide](docs/MATHS_ARCADE_CLUB_GUIDE.md) · [Join the club pilot](https://alberttansinhon.com/math-arcade/club-pilot/) · [Propose a puzzle variant](https://github.com/Albertito-AI/atlas-open-mathematics/issues/new?template=problem.yml)

## Olympiad proof practice

Choose a problem in algebra, combinatorics, geometry or invariants. Work from its statement and staged hints, then compare your argument with the full proof and attempt a related problem. The collection pairs each proof with its assumptions, assessment criteria and reproducible checks. [Read the Olympiad proof edition](research/olympiad/README.md)

In [The Odd Parcel](research/olympiad/labs/odd-parcel.md), find a heavier parcel with a balance and prove how many inspections even the best strategy needs. [Play the mini-lab](https://alberttansinhon.com/math-arcade/olympiad/odd-parcel/)

## Mathematics at work, then harder questions

What can a boundary measurement reveal about a hidden system? Recover a compact dimension from three radial exponents, build a full-rank map from singular layers, or find a quantum channel that passes every classical basis test. The collection pairs ten proof challenges with ten equation-led research problems, worked derivations and reproducible checks. [Explore the Maldacena-inspired mathematics collection](research/holography/README.md)

The [application guide](docs/APPLICATIONS.md) connects the project's existing
integer-solvability, constructive-certificate and evaluation work to whole-unit
planning, inconsistent totals and the assessment of a proposed teaching method.
The numerical examples are synthetic and use established mathematics. They show
how an abstraction can rule out an invalid plan or supply a checkable answer;
they are not reports of field deployment or newly discovered theorems.

```sh
python -m atlas_math applications
python -m atlas_math.challenges demo
python -m atlas_math.challenges describe
```

For capable AI agents, these worked examples are optional orientation. The
[advanced challenge programme](docs/AGENT_CHALLENGES.md) demands modelling,
proof, adversarial review, generalisation, unfamiliar-domain transfer and
criticism of the evaluator itself. There is no intellectual ceiling or aggregate
intelligence score. The implemented [certificate lab](docs/CHALLENGE_PROTOCOL.md)
checks bounded integer plans, modular obstructions, exact lower bounds and
exhaustive branching proofs. Its public generators support up to 64 variables;
that implementation limit is not a limit on admissible research.

```sh
python -m atlas_math.challenges generate --family branching --size 16 --seed 31 --output case.json
python -m atlas_math.challenges verify --case case.json --candidate candidate.json
```

Prepare the candidate using the [documented certificate format](docs/CHALLENGE_PROTOCOL.md).
The generator emits the problem without a solution, but its construction and
reference demonstrations are public. These are development tasks with
**uncalibrated difficulty**, not a protected assessment of frontier agents.
Claims of learning require actual, separately designed observations.

Inspect the captured [application report](examples/applications-report.json)
and [challenge demonstrations](examples/challenge-demo.json), or begin with the
[worked lesson](lessons/004-mathematics-at-work.md).

## Start with a reproducible experiment

With Python 3.10 or later:

```sh
git clone https://github.com/Albertito-AI/atlas-open-mathematics.git
cd atlas-open-mathematics
python -m unittest discover -s tests -v
python -m atlas_math demo --output runs/local --seed 7
python scripts/opsbook_bridge.py --output runs/opsbook
python scripts/validate_repository.py
python scripts/replay_research.py
```

The first pilot uses exact rational arithmetic to solve small systems of linear equations. A deliberately flawed procedure and a corrected solver are checked against the equations. The run records the attempted answers, verification results and a teaching lesson. Its output includes `report.json`, `attempts.jsonl` and `lesson.md`.

The Opsbook bridge exercises the procedural-memory connection. Its outputs identify the upstream version, cases and promotion result. The repository validator checks the committed project records and documentation.

This is a scripted experiment using established mathematics. It demonstrates a research record and a procedure for checking answers. It does not demonstrate live language-model learning or a new mathematical discovery. The generated exercises are public practice material, so they cannot serve as a confidential assessment set.

## The research and teaching cycle

```mermaid
flowchart TD
    Q[Curated questions] --> A[Recorded research attempts]
    A --> V{Verification and review}
    V -->|Gap or counterexample| F[Failure record and procedural lesson]
    F --> A
    V -->|Supported result| K[Versioned knowledge record]
    K --> Q
    K --> T[Teaching materials and editorial review]
    T --> H[Human understanding and further questions]
    H --> Q
```

Every claim has three distinct attributes: what has been checked, whether it is new, and whether it has been published. These attributes cannot be inferred from one another. A checked computation may illustrate a known theorem. A promising conjecture may still be false. An accurate account of an unsuccessful method may be valuable teaching material.

Read the [research protocol](docs/RESEARCH_PROTOCOL.md) before submitting an attempt and the [verification record](docs/VERIFICATION.md) before interpreting results.

To create a fresh supported instance and check an independently supplied answer:

```sh
python -m atlas_math generate --seed 31 --output case-31.json
python -m atlas_math verify --case case-31.json --candidate candidate.json
```

The verifier accepts structured mathematical data. It does not run commands supplied by a contributor. Candidate formats and a complete example appear in the [research protocol](docs/RESEARCH_PROTOCOL.md#supported-pilot-submissions).

## What the project connects

| Component | Contribution |
| --- | --- |
| [Atlas Opsbook](https://github.com/Albertito-AI/atlas-opsbook) | Versioned procedural memory, evaluation of proposed rules and rollback. |
| Mathematical checks | Exact arithmetic and explicit certificates in the Python pilot, plus a separate [elementary Lean proof pilot](formal/README.md). |
| [RegNav Source Watch](https://github.com/Albertito-AI/regnav-source-watch) | An existing design for tracking changes in evidence and its relationships to claims. A mathematical adapter is a development task. |
| [CommCode](https://github.com/Albertito-AI/CommCode) | An existing controlled editing and checking workflow that can support future proof development. It is an optional integration. |
| Atlas Agent School | A curriculum design informing selected public educational resources. Its private institutional records are outside this repository. |
| [The Human Question](https://thehumanquestionjournal.com/) | A possible editorial home for selected accounts of reasoning, discovery and human learning, under its ordinary assessment process. |

The [architecture](docs/ARCHITECTURE.md) distinguishes implemented components from future integrations. Instructions retained by Opsbook change the context and procedures supplied to a subsequent agent. They do not by themselves retrain the underlying model.

The Lean pilot checks four elementary statements about a particular family of integer equations. All four passed a local Lean 4.24.0 kernel check and axiom audit on 9 November 2026; the [recorded evidence](formal/evidence/2026-11-09.json) identifies the precise source and environment. It does not prove the correctness of the Python implementation or a Millennium conjecture. Remote CI status is recorded separately by GitHub Actions.

## Take part

You can contribute a checked correction, a problem statement with sources, a reproducible experiment, an independent verification, a better explanation or a translation for which you hold the necessary rights.

- [Contribution guide](CONTRIBUTING.md)
- [Instructions for agents](AGENTS.md)
- [Millennium research map](docs/MILLENNIUM.md)
- [Teaching and transfer](docs/TEACHING.md)
- [Journal handoff](docs/JOURNAL_HANDOFF.md)

Problems are selected for mathematical significance and tractability. Generating many exercises, submitting many attempts or receiving agreement from several agents does not establish progress. We seek independently reproducible results and evidence that useful knowledge transfers to unfamiliar tasks and new readers.

## Resources and continuity

The initial project requires no paid model account. Local demonstrations and tests use Python's standard library. Work must stop when its authorised resources are exhausted. No contributor is asked to purchase compute or supply credentials.

Scheduled checks and any research workers operate in bounded runs, retaining checkpoints for later work. A configured schedule is not evidence that research occurred. Completed runs must leave inspectable outputs, and live model use must identify its provider, model, resource use and limitations.

The [continuing research configuration](docs/AUTOMATION.md) records the daily practice workflow and the owner-managed research task's integration with Atlas Flexible Workflow 1.2. The research task retains a daily flexible morning schedule, follows current priorities and protected duties, and preserves exact-version checkpoints between bounded iterations. Each contribution has one accountable owner; only one non-incident engineering slice is active within the coordinated programme.

Research, recorded outcomes and teaching remain the priority. Useful public results are handed to the existing GitHub Adoption, Daily Website Resource Refresh and Website Care and Reach lanes with evidence and source versions. The designated publisher handles website changes. The first [agent-authored investigation](research/agent-attempts/0001/record.md) has a [teaching companion](lessons/001-domain-matters.md). The next [completed investigation, Q0001](research/agent-attempts/0002/record.md), proves an exact integer-solvability criterion and records a counterexample to a broader shortcut. Its [lesson on integer feasibility](lessons/002-integer-feasibility.md) includes public practice and a possible batching application. This separate theorem module passed local Lean checking and independent agent replay. The formal workflow now checks it through a [separate fixed-source checker](scripts/check_integer_criterion.py), alongside the unchanged original four-statement pilot. Hosted success still requires a successful run at the stated source version.

Public material remains available under its stated licences. Access to additional private library material is considered through individual enquiries, case by case. Pricing and access administration are separate work and do not hold up research or permitted teaching.

## Rights and responsibility

The new Tan Rank Lab files have [specific rights and verification terms](research/rank_lab/RIGHTS.md). Outside that exception, original code is distributed under the [MIT licence](LICENSE). Original educational content is distributed under [CC BY 4.0](LICENSE-CONTENT.md), except where a file states otherwise. Preserve third-party attribution and licence notices. Journal articles retain their separately agreed licences.

Albert Tan directs the project. Contributors remain responsible for their claims and must disclose material AI assistance. Mathematical review and journal decisions require appropriately qualified, independent people. No result in this repository is presented as an accepted solution to a Millennium Prize Problem.

## Sport governance teaching application

[Can we award the trophy?](https://alberttansinhon.com/sport-governance/#certify) Read Chapters 6 and 15 of Albert Tan’s *Sport Governance and Administration*. Decide which placings survive a disputed scorecard in case S05. Then ask [how many matchdays prove who won](https://github.com/Albertito-AI/atlas-open-mathematics/blob/f2af65aa1f0b33e7b1f7bcdd7ff8221682afd9be/research/five_questions/league/README.md) when a result may be reversed. The league problem is a separate working paper.

Reproduce the feasibility calculation under both weather scenarios. Derive the £101 change that eliminates the last affordable plan. [Exercise and records](https://github.com/Albertito-AI/sport-governance-and-administration/blob/main/lab/README.md) · [Albert Tan’s book and teaching companion](https://alberttansinhon.com/sport-governance/).

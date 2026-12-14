# Tan Rank Lab

**A field manual for players, researchers and reviewers**<br>
Issue 1 · December 2026 · Reference seed 20261214

**Albert Tan Sin Hon** · Project director and publisher<br>
[ORCID 0009-0001-8996-7933](https://orcid.org/0009-0001-8996-7933) · [Project home](https://alberttansinhon.com/tan-rank-lab/)

## How to use this manual

Can four moves reach 24 rows and still leave a score of 20? Can a manager meet a tougher emissions target and choose a dirtier project? Both puzzles turn on a gap between what a measure counts and what a decision requires.

Play first if you want the surprise. Start with Chapter 4 if you want to reproduce the evidence. For the general conjecture, read the [working note](https://alberttansinhon.com/tan-rank-lab/Atlas_Rank_Formula.pdf) beside the [prior-work review](https://github.com/Albertito-AI/atlas-open-mathematics/blob/main/research/rank_lab/PRIOR_WORK.md).

**Research status.** The general proof awaits independent review. The economic examples are synthetic. The project name identifies this programme. Historical priority remains open. OpenAI Codex assisted with the research design, mathematical arguments, code, checks and writing.

**Suggested citation.** Albert Tan Sin Hon (project director and publisher), *Tan Rank Lab. A field manual for players, researchers and reviewers*, issue 1, December 2026. [alberttansinhon.com/tan-rank-lab/manual/](https://alberttansinhon.com/tan-rank-lab/manual/)

© 2026 Albert Tan Sin Hon. All rights reserved in this edition to the extent protected. Existing licences for other material remain in force. Readers are invited to test the claims independently, cite this edition and report corrections.

## Contents

1. Rank Rescue and The Nine Badges
2. How many directions can a matrix preserve?
3. When a tougher target pays for higher emissions
4. Run a search and audit its answer
5. What a cryptographic receipt can establish
6. How to challenge a claim before it travels

## 1. Rank Rescue and The Nine Badges

### A question to put to the room

If a board has 27 rows and you can reach 24 of them, have you earned 24 points? Ask everyone to vote before explaining the scoring. Keep the votes. By the end of the session, anyone who changes their mind should be able to point to two rows and explain why.

Allow 50 minutes. Spend ten on the first board, ten on the two harder boards, fifteen on the badge puzzle and fifteen comparing proofs. Pairs work well. One player predicts the effect of a move and the other operates the board. Exchange roles after each round. A pencil and a sheet of squared paper are enough for the written argument.

### First learn to read a tile

Open [Rank Rescue, round one](https://alberttansinhon.com/math-arcade/rank/#1). Tap a tile to add it. Tap it again to release it. **Undo** reverses a move. **Reset** clears the board. The first **Hint** suggests a strategy. Further hints guide you towards one possible solution. **Copy starting puzzle** gives a partner a fresh attempt. **Copy current position** preserves your chosen tiles so that a partner can investigate the same example.

Start with the tile labelled **01 · 02**. Its first pair allows the first digit of a row to be 0 or 1. Its second pair allows the second digit to be 0 or 2. The tile therefore touches 00, 02, 10 and 12. Open **Inspect the exact matrix**. Each touched row points to the column obtained by exchanging both digits for their partners. Row 00 points to 12 with a positive sign. Row 02 points to 10 with a negative sign. Count how many digits move from the larger member of a pair to the smaller. An odd count gives a minus sign.

Think of a row as a list of numbers. A tick means that scaling and adding earlier rows cannot produce this one. A wave marks a nonzero row that the earlier rows can already produce. A dot marks an empty row. The total number of ticks is the **rank**. Reordering rows can change which ones earn ticks, but the total stays the same.

### The square and the stretch

Try [the first three tiles across](https://alberttansinhon.com/math-arcade/rank/#1-0.1.2). Six rows light up. The rank is only four. Ask your partner to account for row 02. Subtract row 00 from row 01. The entries in column 12 cancel, leaving a minus one in columns 10 and 11. That is exactly row 02. A second subtraction explains row 12.

Now try [the diagonal](https://alberttansinhon.com/math-arcade/rank/#1-0.4.8). The rank rises to nine. Here is a short proof. Each of the six rows with unlike digits points to a different single column with unlike digits. The three remaining rows use only columns 00, 11 and 22. In that order their entries are (0, 1, 1), (1, 0, 1) and (1, 1, 0). If a combination of them is zero, each pair of coefficients sums to zero. Over the rational numbers this forces all three coefficients to vanish.

Change one assumption. If calculation takes place modulo two, then one plus one is zero. Adding those last three rows now gives zero. Two of them are still independent, so the same diagonal has rank eight. The board computes over the rational numbers. The change took place in our arithmetic.

In [round two](https://alberttansinhon.com/math-arcade/rank/#2), look for two tiles beginning with 12 whose final pairs split the four available digits between them. Try **12 · 03** and **12 · 12**. Complete the board with **01 · 01** and **02 · 23**. [Check the twelve-row solution](https://alberttansinhon.com/math-arcade/rank/#2-0.6.8.9). Ask which four rows beginning with 0 the last two tiles reach.

### The trap on the last board

Open [the four-tile position](https://alberttansinhon.com/math-arcade/rank/#3-0.7.10.11). Exactly three rows are empty. The 24 occupied rows earn only 20 points. Look at rows 102 and 120. Each contains just a minus one in column 211. Cover one of those rows with a finger. What information have you lost?

Challenge a partner to reach 24 using the six permitted tiles. Then remove one tile while keeping the score. [Here is a six-tile solution](https://alberttansinhon.com/math-arcade/rank/#3-0.2.4.7.8.10). Release **01 · 02 · 12**. [The five remaining tiles](https://alberttansinhon.com/math-arcade/rank/#3-0.4.7.8.10) still score 24. One row is now empty and two are dependent.

State carefully what the example proves. Five tiles suffice. To prove that five are necessary, one must rule out every smaller choice. Even that would leave a further question. Could someone using more tiles score higher than 24? The [Tan Rank Lab](https://alberttansinhon.com/tan-rank-lab/) considers the larger mathematical problem, in which coefficients can also vary. A win on the board supplies a lower bound.

### The Nine Badges

Open [the first tournament](https://alberttansinhon.com/math-arcade/olympiad/rank/#board-1). Imagine the same 27 row labels printed on badges. Each badge can be used once. Each team has three players. Team-mates must differ everywhere. Opponents must agree somewhere.

Team A holds 000, 111 and 222. Select badges for B and then C. The display explains rejected moves without disturbing your choices. After completing three teams, try to start a fourth. Then try [a different first team](https://alberttansinhon.com/math-arcade/olympiad/rank/#board-17). The selector offers 36 starts. Use **Link to this start** to send the same starting team to a partner.

The written challenge is to find the largest possible number of teams, decide whether the first team forces the others and count all largest rosters. Ignore team names and player order. Give the group three minutes before offering a hint. Ask what a badge needs in order to face 000, then repeat the question for 111 and 222.

### A proof that covers all 36 starts

A badge facing those three players needs a zero, a one and a two. Three spaces leave room for each exactly once. Only six permutations are available. They suffice for two further teams.

| Team | First player | Second player | Third player |
| --- | --- | --- | --- |
| A | 000 | 111 | 222 |
| B | 012 | 120 | 201 |
| C | 021 | 102 | 210 |

Every column within each team contains all three symbols. Compare 012 with the three badges in C. They meet it in positions one, three and two respectively. Rotating all strings one place cycles through B and permutes C, so the same argument covers the other comparisons.

At the maximum all six permutations must be used. Only 120 and 201 avoid 012 everywhere. Its team is forced. The remaining three badges must go together.

What if the organiser hands you an unfamiliar first team? Rename the symbols in each column separately so that the first player reads 000, the second 111 and the third 222. Each renaming is reversible because the three original digits in that column were distinct. Every agreement and disagreement survives. Solve the familiar puzzle and undo the renaming.

To count first teams, sort the players by their first digit. The other two columns can each be arranged in six ways. This gives 36 teams. Each belongs to precisely one largest roster. Each largest roster contains three possible first teams. There are therefore **12 largest rosters**.

### A final challenge for a maths circle

Use five symbols, five positions and five players per team. A player meets every member of another team somewhere. Each position supplies exactly one match against that team. With five positions to meet five opponents, each pair must agree exactly once. Consequently no two players anywhere can share the first two digits. There are only 25 prefixes, so at most five teams can play.

To attain five, number teams, players and positions from zero to four. For player i of team t, write i + jt in position j, taking the remainder on division by five. Within each team the digits in a column are distinct. Opponents i and k from teams t and u agree when j(t − u) equals k − i modulo five. Every nonzero remainder has a multiplicative inverse modulo five, so exactly one position works.

Try the recipe modulo four. Team 0 player 0 reads 0000 and team 2 player 1 reads 1313. They never meet. Close by asking the group which claim this defeats. It rules out that particular recipe. The possibility of a different construction remains.

### A solution for four symbols

Here is a construction that uses pairs of bits. Write 0, 1, 2, 3 for 00, 01, 10, 11. Add two symbols by adding their bits independently modulo two. Thus 1 plus 1 is 0, and 1 plus 2 is 3.

| Team | First player | Second player | Third player | Fourth player |
|---|---|---|---|---|
| A | 0000 | 1111 | 2222 | 3333 |
| B | 0123 | 1032 | 2301 | 3210 |
| C | 0231 | 1320 | 2013 | 3102 |
| D | 0312 | 1203 | 2130 | 3021 |

The first player gives the pattern of each team. Obtain every other player by adding a constant to that pattern. Team-mates disagree everywhere. Add any two different starting patterns position by position. Each result contains every symbol once. Two opponents therefore agree at the unique position where this sum equals the sum of their two constants. As in the five-symbol argument, the sixteen prefixes allow at most four teams.


## 2. How many directions can a matrix preserve?

Imagine a board with 27 switches and 27 lights. Each switch sends a signed signal to some of the lights. Two switches that always produce the same pattern give the operator just one independent control. Even when every switch produces a different pattern, a third pattern might be the sum of the first two. A count of working switches can therefore overstate what the operator can control.

**Rank** tells us how many independent output directions remain. A matrix of rank 24 on this board loses three input directions. Those lost directions can be combinations of switches. The distinction matters in the last round of Rank Rescue, where four carefully chosen moves can reach 24 rows and still fail.

### Three questions with different burdens of proof

Tan Rank Lab deals with three questions that are easy to confuse.

| Question | Evidence that would settle it |
|---|---|
| What rank does this particular matrix attain? | Exact elimination, or matching lower and upper bounds. |
| How few elementary products can reach rank 24? | An example at the proposed minimum and an argument excluding every smaller choice. |
| What is the largest attainable rank across an entire space? | A construction reaching that rank and an upper bound applying to all allowed coefficients. |

An example may answer part of all three questions. Ask which quantifier remains. A computer can try a million coefficient lists without exhausting even the rational choices for a single nonzero coefficient.

### Build a move by hand

Use the digits 0, 1 and 2. The matrix $A_{01}$ places +1 in row 0, column 1 and −1 in row 1, column 0. All its other entries vanish. The other two elementary matrices use the pairs 02 and 12. Each matrix swaps two coordinates with a change of sign and discards the third. Each has rank two.

A product combines these actions on several digits. Take $A_{01} \otimes A_{02}$. A row contributes only when its first digit belongs to 01 and its second belongs to 02. The four active rows are 00, 02, 10 and 12. Row 02 points to column 10 with sign −1 because only the second digit moves from the larger member of its pair to the smaller. Every active row points to a different column. The product has rank four.

The software calls a product a *word*. The game calls it a *tile*. Both use the pair order 01, 02, 12 and number the products from zero, changing the last pair fastest. On a board with two digits, word 0 uses 01 and 01. Word 1 uses 01 and 02. Word 4 uses 02 and 02. The numbers label products, independently of the row labels.

### What the search can discover

For two distinct words with nonzero integer weights, the software asks whether overlap predicts the rank of their sum over the rational numbers. With $m$ factors, each word touches $2^m$ rows. For a collection of $k$ words let $P$ be the sum of the sizes of all pairwise intersections of active rows. Let $H$ count how many pairs intersect.

The search considers expressions of the form $a k 2^m + bP + cH$. It tries three integer values for $a$, from zero to two, and nine each for $b$ and $c$, from −4 to 4. The designers chose the features and the ranges. The programme decides which of the 243 possible expressions agree exactly with the training cases. It abstains if several survive or none does.

At seed 20261214, 51 training cases left one expression, $k2^m - 2P$. For the two-word question this gives $2^{m+1}-2P$. The programme then opened 16 further cases with dimension lists absent from the training set. All agreed. Anyone can inspect these cases, so future users who tune against them should describe them as exposed examples.

The arithmetic is accessible without the software. Words 0 and 1 on the two-digit board share rows 00 and 10. Their predicted rank is $8-4=4$. Replace word 1 with word 4. The overlap shrinks to row 00, and the rank increases to six. Both calculations agree with exact elimination.

### Why overlap costs two directions

Draw an edge between an active row and its partner. A word uses each active vertex exactly once. If two distinct words share a vertex, some coordinate must use different pairs meeting at that digit. Switching the digit along either edge takes us outside the other word's active rows. Hence each shared vertex is the centre of a separate path with two edges.

An isolated edge contributes rank two. A two-edge path also contributes rank two. Its two end rows point to the same central column and are proportional. The central row supplies the second independent direction. Each shared vertex therefore replaces two rank-two blocks with one rank-two block. This accounts for the entire correction.

This calculation places the result close to established graph theory. Catral, Olesky and van den Driessche discuss [rank and term rank for tree graphs on page 220](https://ftp.gwdg.de/pub/EMIS/journals/ELA/ela-articles/articles/vol17_pp219-233.pdf#page=2). Wang and Zhou give a related [skew-rank result in Theorem 3.3](https://arxiv.org/pdf/1206.3409#page=7). The block argument here covers both the symmetric and skew-symmetric products. A successful search can recover a familiar fact. That makes this example a useful test of the programme and a weak basis for claiming priority.

### A useful failure

With three words, an intersection can be counted several times. Take words 0, 1 and 2 with unit weights. All three pairwise overlaps have size two. Applying the fitted expression gives $12-12=0$. Yet the sum factors as $A_{01} \otimes (A_{01}+A_{02}+A_{12})$. Both factors have rank two. The product has rank four.

In the reference run the extension failed in 91 of 92 cases. This refutes its unrestricted use beyond two terms. A second experiment held the four words 3, 4, 6 and 7 fixed. Their sum at unit weights had rank four. Doubling only the weight on word 7 raised the rank to six. No formula using only the identities of the active words can distinguish those two outcomes. The next investigation must account for coefficients or restrict the allowable supports.

### Can four tiles rescue 24 rows?

On the three-digit board a tile touches eight rows. Four tiles have 32 row appearances between them, which might seem ample. The difficulty lies in the repetitions. A direct check considers all 17,550 choices from the full set of 27 tiles, including choices unavailable in the game.

In 17,334 choices the union contains fewer than 24 rows. Each of the remaining 216 choices reaches exactly 24 rows. In every such choice at least two rows have only one possible nonzero entry each and both entries occupy the same column. Changing their weights can scale those rows or remove them. It cannot make them independent. Four tiles therefore fall short even with arbitrary rational coefficients. A smaller choice can always be enlarged to four positions by allowing zero weights.

Five tiles suffice. Use words 0, 7, 13, 15 and 20 with weight one. Delete rows and columns 6, 16 and 17. The resulting square submatrix has determinant one. The checker exhibits twelve successive pairs of coordinates. At each stage the first row of the pair has only one surviving entry, of magnitude one, in its partner's column. Skew symmetry supplies the corresponding entry in the first column. Expanding the determinant twice removes that pair and contributes a factor of one.

The [hand proof](https://github.com/Albertito-AI/atlas-open-mathematics/blob/main/research/rank_lab/five.md) gives the elimination order. The six-word example in the working note uses the first 24 rows and columns. The five-word example uses a different selection. Both can be correct. The five-word minimum concerns this particular elementary basis. Allowing a move to combine several basis products changes the problem.

### The larger conjecture and its vulnerable steps

Take $m$ factors of sizes at least three, with product $D$. The working note proposes full rank when $m$ or $D$ is even. When both are odd it proposes $D-1$, except that three factors of size three have maximum 24. The domain is an infinite field of characteristic other than two. Independent expert review and priority assessment remain open.

A referee can begin with three points. One useful comparison is the [Cartan subspace in § 7.1](https://arxiv.org/pdf/2305.01270#page=18) of Di Trani, de Graaf and Marrani.

1. **The exception needs an upper bound.** Skew symmetry alone permits rank 26. The proposed proof constructs a three-dimensional kernel on the family described by [Briand and colleagues, equation (55)](https://arxiv.org/pdf/quant-ph/0306122#page=9). A Jacobian determinant of −66,382,848 supplies a real open set after changes of basis. Every order-25 minor vanishes there. Because these minors are integer polynomials, their coefficients must vanish identically. That last step explains why the argument can transfer even to fields where the Jacobian determinant itself becomes zero.
2. **The induction must regain eight directions.** An invertible two-factor example is already known from [Li and colleagues, Theorem 12](https://arxiv.org/pdf/1612.06491#page=9). Tensoring it with a matrix losing one direction loses nine directions. The [proposed induction](https://github.com/Albertito-AI/atlas-open-mathematics/pull/26) perturbs the product. The first-order restriction vanishes. At second order the relevant eight-dimensional determinant is $1/16$. The resulting polynomial has a nonzero leading term, and an infinite field supplies a value away from its roots.
3. **The base case is finite.** The 27-term example at five factors has an order-242 minor of determinant one. Removing term 88 changes that determinant to nine. The smaller example still works over the rationals. Modulo three this particular minor now vanishes. A different minor might still succeed.

### What a change of sign buys

Start with the 27 listed indices in the working note’s five-factor example. Omit word 88 and give word 16 coefficient −1. Leave all other coefficients at +1. The leading minor of order 242 now has determinant one. Alternatively, omit words 88 and 126 from the original list and give only word 108 coefficient −1. The determinant becomes 256. Both examples retain their lower bound in every odd characteristic. To reach 24 terms, start again at 27. Omit 24, 66, 88 and 108. Add word 3 and change only word 80 to −1. The determinant is one.

**Can 20 terms suffice?** Try these 21 words instead. Take 0, 3, 16, 47, 49, 55, 80, 114, 119, 129, 147, 151, 154, 155, 166, 182, 184, 204, 205, 224 and 228. The leading determinant is 25 with all coefficients +1. Change only word 16 to −1 and the determinant falls to one. The same minor now works even modulo five. The [signed constructions](https://github.com/Albertito-AI/atlas-open-mathematics/blob/main/research/rank_lab/signed.md) leave the minimum number of terms open.

### Reproduce and challenge the investigation

Run these commands from the Atlas Open Mathematics repository root.

~~~sh
python research/rank_lab/discover.py --seed 20261214
python research/rank_lab/check_five.py
python research/rank_lab/signed.py
python -m unittest discover -s research/rank_lab -v
~~~

The first command retains rejected expressions and counterexamples in its JSON output. The second checks the exhaustive support count. The third checks the signed examples. The fourth tests the implementation. Save the source revision and output before changing the experiment.

**Exercise 1.** Why does the two-word rule need distinct words? Give the same word weights +1 and −1. The sum vanishes. Change both weights to +1 and the rank is $2^m$ over the rationals. The overlap alone cannot predict both answers.

**Exercise 2.** A colleague finds rank 24 in every sample with three factors of size three and claims a maximum of 24. Which part survives scrutiny? Any verified instance of rank 24 establishes attainability. The missing step excludes every larger rank. A single verified rank-26 example would defeat the claim. Repeated lower ranks cannot do so.

## 3. When a tougher target pays for higher emissions

A remuneration committee raises its emissions target from 3% to 5%. At its next meeting, the committee learns that the manager has met the new target and earned the bonus. The contract has worked exactly as drafted. Has the firm chosen the cleaner project?

The most useful document to request is the file on the project the firm declined. A payment register establishes what was paid. An emissions inventory describes what happened. The rejected proposal can show what the firm could have done instead. An economic claim about the effect of a contract needs a defensible comparison between those alternatives.

### Reconstruct the choice by hand

Consider a fictional firm choosing between making a component and buying it. Both projects deliver the same output over the same period. Own and supplier emissions cover all relevant activities exactly once. The first three numerical columns use common physical units. The last column measures the cost borne by the manager in the same monetary units as the bonus.

| Position | Own | Supplier | Total | Private cost |
|---|---:|---:|---:|---:|
| Baseline | 80 | 20 | 100 | Inapplicable |
| Make | 82 | 0 | 82 | 1 |
| Buy | 70 | 30 | 100 | 4 |

The baseline serves only as a comparison. The manager must choose one of the two projects. Meeting the target earns five. The manager maximises this payment less private cost. The contract counts all own emissions and one quarter of supplier emissions. Its baseline is therefore 85. Make measures 82 and Buy measures 77.5.

At 3%, the ceiling is 82.45. Both projects qualify. The manager earns four net units from Make and one from Buy. At 5%, the ceiling falls to 80.75. Make now yields a loss of one and Buy still yields a gain of one. The manager changes project. Physical emissions rise by 18 relative to Make and return to the historical baseline. Confusing these comparisons would turn an increase relative to a feasible alternative into an inaccurate claim about an increase over time.

### Find the exact point at which the result changes

Let w denote the share of supplier emissions counted by the contract. Write the baseline as 80 + 20w. Make qualifies at the lower target when 82 ≤ 0.97(80 + 20w). It loses eligibility at the higher target when 82 > 0.95(80 + 20w). Buy still qualifies when 70 + 30w ≤ 0.95(80 + 20w).

The three conditions give w ≥ 22/97, w < 6/19 and w ≤ 6/11. Together they give **[22/97, 6/19)**. At the left endpoint Make exactly meets the lower target. At the right endpoint it exactly meets the higher one and remains preferable. Rounding prematurely can change the answer.

Try both extremes. With zero supplier weight, Buy wins at both targets. At full weight, Make wins at both. A comparison confined to the two extremes misses the change inside the interval. A second qualification matters. Full coverage still permits a different adverse outcome if the tighter target makes the manager abandon the bonus altogether.

### Determine what the programme discovered

From the root of Atlas Quant, run the following commands with Python 3.11 or later. Both use the standard library and work offline.

```sh
python -B research/incentives/discover.py --seed 20261214
python -B -m unittest discover -s research/incentives -v
```

The first command prints a research record. Compare it with `research/incentives/reference.json`. Check the protocol, seed, code hashes and input digests before comparing results. The second command exercises the implementation, including altered rules and tests at equality.

The search examines ten predefined comparisons. It looks for the shortest combination that predicts a particular forced change on 160 two-project menus. A change is forced only if the same pair wins in the same sequence under every fixed way of breaking ties. The search fixes the candidate before generating the challenge menus.

In the reference run, one six-condition rule fitted all 1,000 training evaluations. The second project must emit more in total and cost more privately. The difference in private costs must be smaller than the bonus. The first project must meet the lower target and miss the higher one. The second must meet the higher target.

Each condition has an economic explanation. The second project was already eligible at the lower target. It could only have lost decisively then if it cost more. Once the first project loses eligibility, the bonus must more than cover the extra cost. If it covers the difference exactly, the priority order can decide the outcome.

The rule survived 416 fresh two-project evaluations. A separately derived calculation for larger menus agreed with direct choice on 1,474 evaluations across 192 menus, including the two-project challenges. The latter count contains the former. Fifty-two evaluations exhibited a forced adverse switch with payment retained. The generator deliberately favours situations involving displaced emissions. Dividing 52 by 1,474 would tell us nothing reliable about how often companies behave this way.

### Look for the missing alternative

The most instructive failure comes from ignoring competitors. The reference run recorded 41 false positive predictions at the level of ordered pairs and weights. Consider trial 20 among three-project menus. The baseline is 57 own units and 15 supplier units. The targets are 10% and 32%, the bonus is nine, and the supplier weight is zero.

| Project | Own | Supplier | Total | Private cost |
|---|---:|---:|---:|---:|
| A | 42 | 6 | 48 | 1 |
| B | 37 | 43 | 80 | 5 |
| C | 40 | 79 | 119 | 1 |

At the lower target all qualify. A and C tie. At the higher target only B qualifies. A manager who favours A over C moves from 48 to 80. One who favours C over A moves from 119 to 80. Omitting C changes a genuinely ambiguous prediction into an apparent certainty.

For a unique paid winner, every rival that costs no more must miss the target. The winning cost must also be less than the cheapest available cost plus the bonus. These conditions explain why evidence about the entire feasible menu matters.

### Try to falsify the result independently

Rebuild the choice calculation without importing the search code. For each target and project, compare 100 times its measured emissions with the baseline multiplied by 100 minus the target in percentage points. Use exact fractions. Award the bonus on equality. Subtract private costs and select the best project, keeping the same priority order at both targets. Repeat for all possible orders. Four projects require 24 orders.

Check every weight where a project exactly meets either target, both endpoints and one point between each consecutive pair of boundaries. Eligibility cannot change within any such open interval because each inequality is linear in the weight. Record the first disagreement with the menu, weight, winners and payoffs. A counterexample to the proposed rule and a coding error call for different corrections. Preserve the original run in both cases.

### Move from a model to evidence

The two-project example yields six predictions. Check them in the [interactive contract](https://alberttansinhon.com/tan-rank-lab/#emissions). The numbers in brackets are physical emissions.

| Supplier weight | Target of 3% | Target of 5% | Change |
|---|---|---|---|
| Zero | Buy (100) | Buy (100) | 0 |
| One quarter | Make (82) | Buy (100) | +18 |
| One | Make (82) | Make (82) | 0 |

Use the same output and time horizon in all six cells. A change of supplier that shifts some emissions beyond the reporting period could otherwise imitate a saving. A change of output could make an absolute reduction coincide with higher emissions per unit. Record both the physical inventory and the reward calculation.

A prospective study could randomise participants across two targets and three supplier weights, using real incentives and identical project information. Before collecting responses, specify the primary comparison, sample size rationale, exclusions and uncertainty estimates. The predicted increase in the share choosing Buy at one quarter should exceed the corresponding change at each extreme. A precise contrary result would challenge the behavioural assumptions. Participants might value physical emissions directly or distrust the supplier estimate. Record these explanations separately.

The general incentive problem has a substantial history. [George Baker’s abstract](https://ideas.repec.org/a/ucp/jpolec/v100y1992i3p598-614.html) addresses the divergence between performance measures and objectives. [Robert Ritz](https://cmr.berkeley.edu/2022/05/64-3-linking-executive-compensation-to-climate-performance/) examines climate-linked pay. [Minjia Li’s seminar abstract](https://www.hkubs.hku.hk/event/climate-linked-pay-and-supply-chain-management/) reports a relationship with outsourced emissions. The [earlier Atlas exercise](https://github.com/Albertito-AI/atlas-open-mathematics/blob/3caaf55e75a3ff6c8f82967ff1006abcfa31fd73/docs/BOARDROOM_WHITE_PAPER.md) supplies the original weighted measure. A priority review must still ask whether earlier work already entails the precise interval and the multiple-project conditions, even if it uses entirely different terminology.

## 4. Run a search and audit its answer

A colleague sends you the message ‘All checks passed’. You open the report and find 91 counterexamples. Both statements can be accurate. The search was instructed to try a two-term rule on three terms as well. Finding a failure and preserving it is exactly what a successful run should do.

### Give the agents a question

The two agents are deterministic search programmes. Each receives a number called a seed. It sets the sequence of generated examples. Repeating a run at the same revision with the same seed and environment should reproduce the result. The programmes need no model subscription or network access. People choose the question, family of possible answers and criteria for rejection.

The **rank agent** constructs matrices, tests expressions against exact ranks and records why alternatives failed. It challenges a unique surviving rule on other dimensions, then changes the number of terms. Its second construction builds entries separately. Rational elimination supplies the answer. Reduction modulo a prime can lose rank, so that check supplies a lower bound. A modular rank above the rational result signals a disagreement.

The **incentives agent** tries conjunctions of comparisons, starting with short ones. It locks the selection before opening new menus. A separate implementation tries every fixed way to resolve ties. It checks each point at which eligibility can change and samples each intervening interval. These checks are exhaustive over weights for the tested menus. The set of possible menus remains much larger.

### Prepare a reproducible workspace

Obtain [Atlas Open Mathematics](https://github.com/Albertito-AI/atlas-open-mathematics) and [Atlas Quant](https://github.com/Albertito-AI/atlas-quant) as sibling Git checkouts. Select the revisions under review and inspect the code. Begin with clean working trees. Run the examples as an ordinary user in an isolated workspace without secrets. The commands below assume a POSIX shell and Python 3.12.16, the interpreter used for the reference records. The experiments use only its standard library. Chapter 5 also uses Node.

### Capture both records

Start in the directory containing the two repositories. Run each block in the same shell. Stop at the first unexpected error and keep the temporary directory. A clean status command prints no file names. Store any modified source separately before comparing it with a release.

~~~sh
OUT=$(mktemp -d)
echo "$OUT"
python -VV > "$OUT/python.txt"
M=atlas-open-mathematics
Q=atlas-quant
git -C "$M" status --short
git -C "$Q" status --short
git -C "$M" rev-parse HEAD > "$OUT/math-commit.txt"
git -C "$Q" rev-parse HEAD > "$OUT/quant-commit.txt"
~~~

Test each implementation before collecting evidence. A nonzero exit requires investigation. The scripts print JSON to standard output. Each new run needs its own path.

~~~sh
A="$M/research/rank_lab"
B="$Q/research/incentives"
python -B -m unittest discover -s "$A" -v
python -B -m unittest discover -s "$B" -v
python -B "$A/discover.py" --seed 20261214 > "$OUT/rank.json"
python -B "$B/discover.py" --seed 20261214 > "$OUT/choice.json"
cmp "$A/reference.json" "$OUT/rank.json"
cmp "$B/reference.json" "$OUT/choice.json"
~~~

Both comparisons are silent if the bytes agree. If they differ, check the interpreter, source digests, seed and line endings before comparing values. The rank record includes the Python version. A version change can alter the record even if every mathematical output is identical. Never edit the record to force agreement.

### Read a result without overstating it

| Recorded status | What to do next |
|---|---|
| `finite_checks_only` | Inspect the cases covered. Seek an argument for any generalisation. |
| `candidate_refuted` | Rebuild the first failing case by hand. Identify the exact claim it defeats. |
| `inconclusive` | Check whether the search distinguished the alternatives or exercised both outcomes. |
| `implementation_disagreement` | Preserve the inputs and both calculations. Resolve the discrepancy before relying on the output. |

A missing record, abnormal exit or timeout can also reflect a failed run. The rank programme returns exit code 1 for a recorded implementation disagreement. The incentives programme returns 2 for a disagreement with its interval calculation. Invalid input can also produce exit code 2. Read the error stream and the record together.

### Decide what to repeat

Compare the rank record’s `summary` with Chapter 2 and the incentives record’s `challenge.counts` with Chapter 3. Read the witnesses as well. A future implementation could reproduce the totals while misclassifying particular cases. Both reference records say `novelty` is `unassessed`. The incentives record identifies its data as synthetic.

For a fresh test, record a new seed between zero and $2^{63}-1$ before inspecting the cases. Keep the code unchanged, use a new directory and run the same command twice. Compare the two new outputs with each other. Different seeds can legitimately produce different counts. Archive failed runs alongside favourable ones. A repaired rule needs a new challenge.

### Inspect a scheduled attempt

The repository workflows request daily runs at 21:17 UTC for [mathematics](https://github.com/Albertito-AI/atlas-open-mathematics/actions/workflows/discovery.yml) and 21:47 UTC for [incentives](https://github.com/Albertito-AI/atlas-quant/actions/workflows/discovery.yml). Check the actual run history for completion. Each job uses its run identifier as the seed, repeats the calculation and compares the outputs. Jobs have an eight-minute limit. Evidence uploads request 30 days of retention. Copy the record and source revision into your own archive before expiry.

A run can challenge an expression, find a counterexample and preserve a lead for a referee. It cannot decide whether another discipline has already published the argument. Give that question to a reader equipped with the exact statement, its strongest known predecessor and the smallest example that illustrates the gap.

## 5. What a cryptographic receipt can establish

A reviewer repeats an experiment and obtains a different answer. Both researchers say they used the same file. One opened it in a spreadsheet, saved it again and preserved its name. The other downloaded the original. Before investigating a mathematical disagreement, they need to establish which bytes each calculation received.

A research receipt gives them a way to answer that narrower question. The Atlas prototype combines several labelled files into a single 32-byte value called the root. Someone who retained the expected root independently can check a later package against it. The value of the exercise depends as much on custody of the expected root as on the calculation itself.

### Understand the commitment

A hash function maps a sequence of bytes to a fixed-length result. Atlas uses SHA-256, whose output occupies 32 bytes, usually displayed as 64 hexadecimal digits. [RFC 6234](https://www.rfc-editor.org/rfc/rfc6234.html) describes the hash algorithms and supplies reference material. The project uses the implementations provided by Python and Node.

Suppose three files hold a research question, a programme and an output. Assign each a stable label. The receipt binds the label, the exact length and the hash of each file. Moving a file to another directory is immaterial if the supplied label and contents stay the same. Swapping the contents under two labels changes what is committed. Saving a text file with different line endings also changes its bytes.

The programme sorts labels in ASCII order and forms a leaf for each file. Each leaf starts its hash input with the byte 00. An internal branch starts with 01 and combines two child digests. A final wrapper starts with 02 and binds the protocol version, file count, predecessor information and tree digest. These distinct prefixes separate the roles of the three calculations. Lengths use unsigned integers with the most significant byte first.

The tree follows the split in [RFC 9162, section 2.1.1](https://www.rfc-editor.org/rfc/rfc9162.html#section-2.1.1). For three leaves, combine the first two, then combine their result with the third. For five, combine the first four as a subtree and pair its result with the fifth. Python recursively splits the list. Node pairs neighbours in successive rounds and carries an unpaired last value forward unchanged. Agreement between these implementations is a useful check on the treatment of odd list lengths. Atlas defines its own file encoding and wrapper.

### Reproduce the same root in two environments

Start in the Atlas Open Mathematics repository root. Use a POSIX shell with Python 3.10 or later and a current Node installation. On Windows, a Bash environment with those commands available will work. Keep the same shell open throughout. The following commands create a new temporary directory and three small test files. The first contains precisely the letters abc, the second is empty and the third contains byte values zero and 255. A trailing newline on the first file would change the answer.

```sh
D=$(mktemp -d)
R=research/receipts
printf abc > "$D/a"
printf '' > "$D/b"
printf '\000\377' > "$D/c"
python -B "$R/receipt.py" build \
  a="$D/a" b="$D/b" c="$D/c" > "$D/first.json"
```

Use the following independently specified test value. Keeping it separate from the generated manifest allows the experiment to detect an incorrect implementation even if the manifest is internally consistent.

```sh
FIRST=b2fb0013c4788da635c0e018e1ec7f04f878e53e7b45c7c0ae50b20a500143c0
python -B "$R/receipt.py" verify "$D/first.json" --root "$FIRST" \
  a="$D/a" b="$D/b" c="$D/c"
node "$R/verify.mjs" "$D/first.json" --root "$FIRST" \
  c="$D/c" a="$D/a" b="$D/b"
```

Both commands should print the same root and exit successfully. The different argument orders are intentional. Both implementations reconstruct the expected manifest from the supplied files, then compare it byte for byte. A reformatter that adds spaces to the manifest changes its canonical representation and causes rejection.

### Check what the construction actually binds

For these labels the first two leaves form a branch. The third arrives alone on the other side of the tree. Count three leaf hashes, two branch hashes and one final wrapper, in addition to three hashes of file contents. Relabelling c as d changes the leaf hash even though both names sort last. Renaming the file while continuing to supply the label c leaves the receipt intact.

### Demonstrate an alteration and a correction

Create a second version of the first input. Keep the old version intact. Ask the Node verifier to compare the replacement against the original commitment.

```sh
printf abd > "$D/revised"
node "$R/verify.mjs" "$D/first.json" --root "$FIRST" \
  a="$D/revised" b="$D/b" c="$D/c"
```

This command should fail with a nonzero exit status. That is the expected outcome. The replacement has the same length and differs in only one letter. If the change reflects an authorised correction, preserve its reason in the research record. A fresh receipt can refer to the first one.

```sh
python -B "$R/receipt.py" build --previous "$FIRST" \
  a="$D/revised" b="$D/b" c="$D/c" > "$D/second.json"
SECOND=668588e3b4f9eb274cb3ac921a7fcde1ef4a7103ab5ca1002f6ad1785abcbecc
node "$R/verify.mjs" "$D/second.json" --root "$SECOND" \
  --previous "$FIRST" a="$D/revised" b="$D/b" c="$D/c"
python -B "$R/receipt.py" verify "$D/second.json" --root "$SECOND" \
  --previous "$FIRST" a="$D/revised" b="$D/b" c="$D/c"
python -B -m unittest discover -s research/receipts -v
```

Both verifiers should now print the second root. The link records the specified predecessor value. To examine the earlier evidence, revisit the first manifest and its original files. Two different successors could name the same predecessor. The prototype has no mechanism for deciding which successor an institution authorised.

### Test the custody assumption

Send a reviewer the original root through a separate trusted channel. Hand them the revised files and second receipt. Which claim can they test? They can verify that the new calculation names the original root as its predecessor. Without a trusted copy of the second root they cannot tell whether this is the successor the project meant to publish.

### Design an agent handover

For an actual study, include the question, assumptions, source revision, analysis script, input data permitted for that use, test log and result. A short text file can record the software environment, seed, resource limit and explanation of exclusions. Give each artefact a distinct lower-case label. The current format permits 1 to 128 labels of up to 64 ASCII characters, with a combined file limit of 64 MiB. A label must start with a letter or digit. Subsequent characters may also include a full stop, underscore or hyphen.

A research agent can produce the package. A custodian can retain the expected root through a separately controlled channel. A reviewing agent can then verify the files before running a trusted replay procedure. If the comparison fails, preserve both packages and resolve the discrepancy. If it succeeds, investigate the substantive claim. A perfectly preserved calculation can still use the wrong denominator.

The caller supplies all paths. Neither verifier reads instructions or file locations from the untrusted manifest. Work in stable directories with known ownership. The tools reject final symbolic links and impose size limits. They do not provide a sandbox for executing submitted code, or an atomic snapshot of files being edited concurrently.

### Decide whether a blockchain adds anything

An external ledger could give several institutions a shared place to observe a commitment. Under an agreed policy, each institution might retain the root, the transaction reference and the rules used to decide when the record became final. [NIST’s Blockchain Technology Overview, section 4](https://nvlpubs.nist.gov/nistpubs/ir/2018/NIST.IR.8202.pdf#page=29) explains why agreement on a ledger requires further machinery. The current prototype runs entirely offline. It creates no wallet, signs no transaction and claims no public timestamp.

Consider the adversary first. Someone able to replace every file, the receipt and the supposed trusted root can construct a coherent alternative history. Anyone who knows a short list of possible confidential inputs may be able to hash each candidate and identify a match. Keep sensitive labels and digests private unless disclosure is justified. Retain the source files separately because a digest cannot recover them.

A receipt offers evidence of consistency with a retained commitment. Authorship, priority, consent, independent review and the underlying mathematical result each need their own evidence. The rank research makes no claim to provide a new cryptographic security assumption.

## 6. How to challenge a claim before it travels

A useful reviewer should be able to make a result less impressive and more informative in the same report. Suppose the search recovers a formula, the formula survives every fresh example and a proof follows. An earlier theorem may still explain the whole result. Conversely, one failed extension can reveal exactly which assumption does the work. Record those outcomes separately.

### Freeze the sentence under review

Copy the claim into a dated record before testing it. Underline the words that determine what would refute it. In the rank experiment, *two distinct products*, *nonzero coefficients* and *over the rationals* all matter. In the economic experiment, *the same bonus*, *both targets* and *every fixed tie order* do comparable work. Write down the permitted inputs, the quantity measured, the proposed conclusion and one observation that would contradict it.

Assign a new revision if any of these changes. Preserve the earlier wording alongside the counterexample that prompted the change. A narrower claim can be sound even when its predecessor was false. A reader needs both versions to judge how much the search learnt from its own tests.

### Search for the strongest predecessor

Put the project name aside. Describe the same object in the vocabulary of another field. For the sparse matrices, begin with `forest adjacency rank matching number`, `skew rank tree weighted` and `acyclic matrices term rank`. For the larger problem, try `maximal Schmidt rank antisymmetric subspace` and `three qutrits Cartan subspace`. For incentives, try `threshold pay performance measure distortion`, `emissions outsourcing executive compensation` and `incomplete regulation emissions rebound`.

Search titles and abstracts, then inspect the relevant equations in full text. Follow the cited predecessors and later papers that cite them. Compare the earliest dated manuscript with its published version. Record the database, date, query, version, theorem or page, and any access limit. Where only the abstract is available, say so. A search that retrieves nothing supports a statement about the search's coverage. It cannot settle priority.

For each close match, translate its variables into the present notation. Establish whether the earlier result implies the claim directly, requires a short extra argument, covers a special case or merely shares a mechanism. Give the derivation where possible. A disagreement about priority often becomes tractable once both statements appear on the same page.

### A rank formula that deserves a modest verdict

The reference search recovered the rule $2^{m+1}-2t$ for two elementary products with $m$ factors and $t$ common active coordinates. A critic can reconstruct it without fitting anything. Each product pairs opposite vertices of its coordinate box. At a shared vertex the two partners are distinct. Each partner leaves the other box because at least one index pair differs. Consequently each shared vertex lies at the centre of a separate three-vertex path. The remaining edges stand alone.

There are $2^m$ edges altogether. The $t$ paths consume two edges each. Every path and every isolated edge contributes rank two, giving $2(t+2^m-2t)$. This calculation belongs beside [Fan, Wang and Wang, Lemma 2.1](https://arxiv.org/pdf/1107.0400#page=3) on signed forests and [Wang and Zhou, Theorem 3.3](https://arxiv.org/pdf/1206.3409#page=7) on skew rank. Credit the software for recovering a checkable pattern. The graph argument substantially weakens a claim to theoretical novelty.

Now take unit-weight words 0, 1 and 2 in dimensions $(3,3)$. The pairwise correction predicts zero. The common first factor can be taken outside the sum, leaving a single Kronecker product of two rank-two matrices. Its rank is four. Keep this failure visible. It refutes the extrapolation to three terms. It leaves the two-term argument intact and says little about the maximum over the whole space.

### Reproduce the computation and challenge its design

Start from a clean checkout at the recorded commit. Retain the Python version, command, seed, input and source hashes, output bytes, exit status and any interruption. Replay seed `20261214` first. Compare the actual witnesses as well as the headline counts. Where records differ, identify the first differing input or calculation before offering an explanation.

For a more independent check, build matrix entries directly from row and column digits. Reconstruct the economic payoffs from the underlying ledger and enumerate every fixed priority order. Check exact eligibility equalities and points on either side. Two implementations can agree because they share a mistaken definition. Compare both against the original statement.

A public seed is useful for regression testing. Ask a separate reviewer to choose and retain fresh challenges after the rule, features and error criteria are frozen. Report all attempts, including abstentions and negative results. Reusing a failed challenge to improve a rule makes that challenge part of development. Reserve another set for assessment.

### Separate a decision model from evidence about people

In the fictional Make and Buy example, increasing the target from 3% to 5% at a supplier weight of one quarter raises total emissions from 82 to 100. The manager earns the bonus at both targets. The extra 18 units are measured against Make. Buy equals the original baseline. Reporting an increase above baseline would therefore change the finding.

[Minjia Li's seminar abstract](https://www.hkubs.hku.hk/event/climate-linked-pay-and-supply-chain-management/) reports an association between climate pay and outsourced emissions. [Li and Wu's abstract](https://ideas.repec.org/a/eee/jeeman/v113y2022ics0095069622000389.html) describes a rebound under incomplete regulation. Neither abstract identifies this particular decision. The simulated menus deliberately favour cases of displacement, so their success rate cannot estimate how often firms behave this way.

A behavioural study could randomly assign one of the two targets and one of three supplier weights, zero, one quarter or one. Keep output and private costs fixed. Pay participants according to their decisions. Before recruitment, specify sample size and power, exclusions, the primary outcome and uncertainty estimates. Compare the change in the share choosing Buy at one quarter with the corresponding change at each endpoint. Report both contrasts and every cell. Even a clear result would concern decisions in this experiment. Real firms require evidence about feasible alternatives, discretion, implementation costs and reconciled supplier records.

### Return a verdict someone can use

End with separate findings on computational reproduction, mathematical validity, historical priority and empirical support. For each, identify the strongest evidence, the most serious remaining objection and what would change the verdict. A well-supported conclusion may read simply, ‘The calculation reproduces. The two-term argument follows from familiar graph structure. The extension fails. Behaviour in actual firms remains unmeasured.’

### Send a correction

Use the [mathematics issue tracker](https://github.com/Albertito-AI/atlas-open-mathematics/issues) or the [economics issue tracker](https://github.com/Albertito-AI/atlas-quant/issues). Identify the version and quote the smallest statement in doubt. Give the input, expected result, actual result and a way to reproduce the difference. For an earlier theorem, give a stable link, pinpoint and the substitution that connects it to this claim. Keep personal data, credentials and confidential manuscripts out of public reports.

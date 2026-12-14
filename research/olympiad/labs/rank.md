# The Nine Badges

**Atlas Math Olympiad · Combinatorics companion · 14 December 2026**

[Play the challenge](https://albertito-ai.github.io/Albertito-AI/math-arcade/olympiad/rank/) · [Explore Tan Rank Lab](https://albertito-ai.github.io/Albertito-AI/tan-rank-lab/) · [Olympiad collection](../README.md)

A tournament organiser has 27 badges, one for every three-digit string made from 0, 1 and 2. Leading zeros count. Each player gets a different badge. Each team has exactly three players.

1. Team-mates must differ in all three positions.
2. Opponents must agree in at least one position.

Find the greatest possible number of teams. Once the organiser fixes a legal first team, how many ways are there to complete a largest roster? Finally, count all largest rosters on the 27 original badges. Team names and the order of players within a team do not count.

## Hints for a maths circle

- Could you change the first team to 000, 111 and 222 by renaming the symbols in each column separately?
- How many digits does one badge need to meet all three members of that team?
- Having chosen 012, how many of the remaining badges can join it?

## Proof

**Normalise the first team.** Each column of a legal first team contains each digit once. Choose any ordering of its players. In each column separately, rename the first player's digit 0, the second player's 1 and the third player's 2. Apply each renaming to that entire column of all 27 badges. These three permutations are reversible and preserve every equality and inequality. We have reduced the first team to 000, 111 and 222.

**Find the bound.** To face 000 a badge must contain 0. To face 111 and 222 it must also contain 1 and 2. With just three positions, it must use each digit exactly once. This leaves six badges, enough for at most two further teams.

**Reach the bound.** The following teams work.

| Team | First badge | Second badge | Third badge |
| --- | --- | --- | --- |
| A | 000 | 111 | 222 |
| B | 012 | 120 | 201 |
| C | 021 | 102 | 210 |

Within each team every column contains all three symbols. Every badge in B or C meets each opponent in A exactly once. To check the other nine comparisons, the table gives the position of the single match, numbering positions from the left starting at one.

| B against C | 021 | 102 | 210 |
| --- | --- | --- | --- |
| 012 | 1 | 3 | 2 |
| 120 | 2 | 1 | 3 |
| 201 | 3 | 2 | 1 |

Thus **three teams** are attainable.

**Prove uniqueness.** At the maximum all six permutations are needed. Among them, only 120 and 201 disagree everywhere with 012. The team containing 012 is forced, and so is the remaining team. Reversing the column renamings proves that every legal first team belongs to exactly one largest roster.

**Count the rosters.** Sort any team by the first digit of its players. The second and third columns are arbitrary permutations, independently chosen. There are therefore 6 × 6 = 36 possible teams. Count pairs consisting of a largest roster and one marked team within it. Each possible team occurs once, and each roster occurs three times. There are **12 largest rosters**.

## Why a matrix problem uses these badges

Represent the displayed teams by the strings $(i,i+t,i-t)$, with all digits reduced modulo 3. The three choices $t=0,1,2$ produce A, B and C respectively. When two teams differ, the three digit differences form a permutation of the residues modulo 3. Exactly one is zero.

The same strings occur in the three-qutrit normal form described by [Briand, Luque, Thibon and Verstraete, section IV, equation (55), page 9](https://arxiv.org/pdf/quant-ph/0306122#page=9), after relabelling the indices. Each string labels a basis vector. Take the sum of the three vectors in each team. In the product of determinants on page 3 of the [working note](https://albertito-ai.github.io/Albertito-AI/tan-rank-lab/Atlas_Rank_Formula.pdf), any cross-team pair forces two equal columns in one determinant. Its product is zero. For two copies of the same team sum, alternation gives zero.

This explains the three kernel directions on the displayed family. Extending that bound to every input and attaining rank 24 each need a further argument. The tournament puzzle alone does not establish the general rank formula.

## Transfer to five symbols

Now use five positions, five players per team and five symbols. Every badge faces five players in another team. In each position it matches exactly one of them. All five opponents must be met, so each opponent is matched exactly once.

No pair of players can therefore share the first two digits, whether on the same or on different teams. There are only 25 such prefixes, giving an upper bound of five teams.

For team $t$ and player $i$, put $i+jt$ in position $j$, reducing modulo 5 and numbering teams, players and positions from 0 to 4. All digits occur once in each column of each team. Players $i$ and $k$ on different teams $t$ and $u$ agree precisely where $j(t-u)=k-i$ modulo 5. Since $t-u$ is invertible, there is exactly one such position. This reaches the bound.

The argument works for every prime number of symbols. With four symbols the same recipe fails. Team 0 player 0 has 0000, while team 2 player 1 has 1313. They agree nowhere. This only rules out the proposed construction.

**Further challenge.** Can you make four teams work by writing each symbol as a pair of bits and replacing ordinary addition modulo four by bitwise exclusive-or? What operation could replace multiplication by two?

## Teaching and verification

Allow two marks each for reversible normalisation, the upper bound, a construction checked against both rules, the uniqueness argument and counting without overcounting. An example that happens to win on screen earns the construction marks only when its validity is explained.

From the repository root run the following command with Python 3.10 or later.

~~~sh
python3 research/olympiad/labs/check_rank.py
~~~

[The checker](check_rank.py) enumerates all 2,925 possible triples from the 27 badges. It finds 36 legal teams and checks that each has exactly two possible opposing teams, which are also compatible with each other. It recovers the 12 maximum rosters without assuming the normal form. It also checks the construction at 2, 3, 5, 7, 11 and 13 symbols, and the failed pair at four. The prime-order statement relies on the argument above.

Albert Tan Sin Hon directs Atlas Open Mathematics. This educational companion was prepared with OpenAI Codex. It is separate from the four-problem Proof Edition and makes no claim of mathematical priority or affiliation with an external contest. Cite this title and the GitHub commit permalink. [Credit and verification rights](../../rank_lab/RIGHTS.md)

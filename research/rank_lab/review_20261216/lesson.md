# Every row gets a signal. Can every row tell us something different?

[Review record](README.md) · [Detailed arguments](slices.md) · [Answers](answer.md) · Internal lesson awaiting review

### 1. Two sensors, one wire

Imagine two sensors whose readings are both multiples of the same unknown voltage. Neither reads zero all the time. How many independent quantities can they measure?

In the 29-word seven-factor example, rows 3 and 661 have only column 1829 available. With omission indices the three digits in a position sum to three, so a row r and an active word t point to column 3279 − r − t. The active words are 1447 and 789 respectively. Whatever the nonzero weights, two multiples of one column contribute at most one dimension. Run `python3 -I moments.py` and then `python3 -I checkbr.py`.

**Try it.** In a 2,187-row matrix, 1,140 rows together see only 711 columns. What is the rank ceiling? A modular calculation reaches that value with integer weights. Explain why the same weights work over the rationals. Would a lower value modulo two disprove this?

### 2. Is repeated information disposable?

In two digits take 00, 10 and 21. With the first digit used to make groups, the suffix 0 occurs twice. Swapping coordinates gives 00, 01 and 12. The suffixes are now distinct. The board changed orientation, with a corresponding relabelling of rows and columns. The weights may absorb signs. This example illustrates labelling only.

**Try it.** The five-factor check finds 136 classes with a shared suffix in some recorded orientation. Of these, 106 also have a recorded orientation without one. How many classes disappear if we delete all overlapping records? Why is an intact symmetry check still insufficient to establish the minimum? Replay [orbit.py](orbit.py) as described in the [audit](audit.md).

### 3. Repairing gaps

Take list B in [exchange.py](exchange.py). Removing 1286 and 2032 and adding 1970 covers every row. Yet rows 355 and 491 are both confined to column 954. The untouched 47 terms are still present. Run `python3 -I exchange.py`.

**Try it.** Recover the unique active term for each of those rows. A matrix of odd order can afford to lose one dimension. Why does this collision nevertheless rule out rank 2,186? Could our search rule out a successful repair that keeps only 45 original terms?

### 4. Which conflicts can be coloured?

Read [the slice proof](slices.md). With two fixed row digits, a group fixing the second omitted digit has only two column prefixes available to its singleton rows. A triangle of pairwise conflicts requires three different prefixes. This rules out that assignment even before two groups are aligned.

**Try it.** Would a conflict cycle of length five pass this two-colour test? Would a cycle of length six prove existence of a rank-maximising matrix? Run `python3 -I direct.py` and explain the last two counts.

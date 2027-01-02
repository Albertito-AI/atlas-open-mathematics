# What would a 32-term example look like?

**Tan Rank Lab · 15 December 2026 · Computational argument awaiting review**

In the seven-factor puzzle a term omits one symbol at each of seven positions. Suppose the ordinary rank reaches 2,186 over some field. The [hand argument](seven_short.md) requires at least thirteen surviving terms whenever two row digits are fixed. The [twenty-term exclusion](thirty.md) would require at least twenty-one survivors for any one fixed digit. We test a consequence at equality. Our calculation would force **every slice with twenty-one terms to use each symbol exactly seven times at each of its six remaining positions**.

This does not exclude thirty-two terms. It tells a search exactly which pair frequencies to try at that size.

## A test for a proposed example

With 32 terms the three one-digit slices along any axis have 64 survivors in total. Each has at least 21. The counts are therefore 22, 21 and 21, giving omission frequencies 10, 11 and 11. In every coordinate name the less frequent symbol 0. Consider the table of omitted symbol pairs at any two coordinates. If the twenty-one-term balance test holds, deleting the row labelled 1 leaves column totals 7, 7, 7. Subtract those totals from 10, 11, 11 to recover the deleted row. Repeat for row 2 and use the column totals to recover row 0.

| First digit | Second digit 0 | Second digit 1 | Second digit 2 |
|---|---:|---:|---:|
| 0 | 4 | 3 | 3 |
| 1 | 3 | 4 | 4 |
| 2 | 3 | 4 | 4 |

**Exercise.** In how many of the nine two-digit slices do exactly 14 terms survive? At which slice are there more?

**Answer.** Subtract the two omitted counts from 32 and add back the corresponding table entry. The 00 slice has 16 survivors, and each of the other eight has 14.

## The twenty-one-term calculation

Fix one row digit and retain the six-digit tails of the 21 surviving terms. No symbol at any remaining position occurs more than eight times, since omitting it must leave at least thirteen terms. If the frequencies are unequal, some symbol occurs eight times. Bring that position first and denote the symbol by 2. Write the tails as 0A, 1B and 2C, with eight words in C. The sizes of A and B are 5 and 8 or 6 and 7 after an exchange.

Fixing the next row digit to 2 leaves A and B. Their thirteen five-digit words are distinct and equivalent to one of the five surviving types in the [earlier case analysis](thirty.md). This uses the same four-digit classification and the exclusion of a repeated five-digit tail at thirteen. Earlier counts alone do not prove completeness.

1. For each type, try all choices of A. Join two terms if each is the unique term meeting a different row and both force the same five-digit column. Within A, those terms already prescribe the same column digit at the second fixed position. Their column digits at the first fixed position must differ, since two full singleton rows in one column would be dependent. Only two choices exist. The graph on A must therefore be bipartite. The same holds for B. These tests retain 1,000 splits.
2. C must meet every five-digit row missed by A or by B. Indeed, fixing the next row digit to 1 leaves A and C, and fixing it to 0 leaves B and C. This union of missed rows is the target.
3. At each of the five positions and each row digit x, let t be the frequency of x among A and B. At least t words of C must avoid x, because the total frequency cannot exceed eight. Project the target rows with that digit onto the four remaining positions. Use an exact coverability test to ask whether at most t four-digit words can meet them all, then try t+1 and t+2 if needed. If all fail, use t+3 as a lower bound. Repetitions never help meet more rows. The three lower bounds at a position cannot sum to more than 16, because each of the eight words avoids two symbols. Only 71 splits remain. If the lower bound is m, at most 8−m words in C may use x there.
4. Search for C. Both searches choose an unmet row, try each available word touching it and remove earlier choices from later branches at that node. This partitions the sets by the earliest available word covering the chosen row. A word meets at most 16 rows in four digits or 32 in five. With n places and r unmet rows the five-digit search may discard a word meeting fewer than r−32(n−1) of them, or stop if even n times the largest contribution is less than r. Enforce the upper limits from step 3. The program finds 492 eight-word completions and seven early completions with exactly one place left. For each early completion try all 243 last words, including repeats. This covers possible multiplicities in C, since any repeated word would be redundant for coverage. The program stops with an error if more than one place remains.
5. For each resulting six-digit array, inspect all 729 rows. In every case three or more singleton rows force one six-digit column. Restoring the original fixed digit leaves two full columns, so some two rows lie in the same full column. The [null-vector argument](seven_short.md) excludes this. The numbers count search records and can include equivalent or repeated completions.

## Reproduction and limits

The program reads the five types from [report.txt](report.txt). Regenerate that section with [check_thirty.py](check_thirty.py) to test the dependency. In the directory containing these files, use GNU C++17 with libstdc++ on a platform supporting unsigned 128-bit integers.

~~~sh
g++ -std=c++17 -O3 -march=native frequency.cpp -o frequency
./frequency < report.txt
~~~

The [recorded result](frequency.txt) was

~~~text
Splits 1000, kept 71, covers 492, early 7, collision tests 2193
~~~

The replay is deterministic, uses no downloads or random choices and ran within a two-minute local limit. Check the split graph, the target union, the lower-bound direction in step 3 and the treatment of repetitions before relying on the restriction. Balance is only necessary. The balanced six-digit case, the exact minimum, historical priority and outside assessment remain open.

**Verification.** Internal finite computation, conditional on the earlier reductions. **Novelty.** Priority unresolved. **Publication.** Working supplement for review.

Albert Tan Sin Hon directs the programme. OpenAI Codex developed the working argument and software. See the [credit and rights notice](../RIGHTS.md).

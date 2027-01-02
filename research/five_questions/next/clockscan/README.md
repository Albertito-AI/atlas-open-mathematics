# What did the forty-sixth period hide?

**F01 · Computational supplement · 15 December 2026 · For review**

Each integer period from 2 through $n$ contributes one reading. At tick $t$ that reading is the least nonnegative remainder of $t$ modulo the period. The observer gets all the readings without their labels, including repeated values. Write $B(n)$ for the first tick whose list has occurred before.

The first collision moves from **176,754,134 to 107,142,444** when the longest period rises from 45 to 46. The [table](scan.txt) gives the longest period, the earlier tick and the first repeated tick, in that order. The first 25 rows reproduce the previous results through $n=26$. The next 20 rows extend the calculation.

| Last period | Earlier tick | First repeat |
|---:|---:|---:|
| 27 | 74,273 | 225,473 |
| 38 | 10,489,254 | 19,525,974 |
| 39 | 3,056,950 | 14,018,950 |
| 43 | 19,073,701 | 46,985,221 |
| 44 and 45 | 94,592,054 | 176,754,134 |
| 46 | 46,024,044 | 107,142,444 |

## How two clock readings make the difference

For two times that already agree, the new clock preserves agreement exactly when its period divides the time difference. On the other hand, suppose its arrival creates a first repeat earlier than $B(n)$. The two old lists must differ by precisely one replacement. Each of the two new readings must supply the value its list lacks. Neither can be $n$, since that value cannot occur on any old clock.

**Exercise.** At ticks 46,024,044 and 107,142,444, cancel the readings common to the two lists with periods 2 through 45. What is left? What does period 46 contribute? Could a teacher demonstrate the same effect with much smaller numbers?

<details>
<summary>Worked answer</summary>

The first list has an extra 26 and the second an extra 32. Period 46 supplies 32 and 26, respectively. The old first repeat at periods through 45 also disappears, since the readings at 94,592,054 and 176,754,134 on period 46 are 0 and 8. For a small example use ticks 72 and 90 with periods 2 through 10. The first list has an extra 2 and the second an extra 6. Period 11 supplies 6 and 2.

</details>

**A check by rewinding.** Suppose $0<x<y=B(n)$ are matching ticks. The sets of periods dividing $x$ and $y$ must be equally numerous, since both lists have the same count of zeros. Those sets must also differ. Otherwise, one tick earlier every positive reading would decrease by one, and each zero would become its corresponding period minus one. The same two lists would again agree, contradicting minimality. For $n=27$ the zero comes from period 17 at tick 74,273 and period 19 at tick 225,473. This test can disqualify a proposed first collision. Passing it alone cannot establish minimality.

## How to certify the search

The [C++ search](scan.cpp) examines ticks in order using the polynomial

$$
H(t)=\sum_{m=2}^n b^{t\bmod m} \pmod{2^{64}}.
$$

Every step increases every exponent by one except at a reset. For each period $m$ dividing $t$ the term that would have become $b^m$ instead becomes 1. Thus, for positive $t$,

$$
H(t)=bH(t-1)+\sum_{2\le m\le n,\ m\mid t}(1-b^m)\pmod{2^{64}}.
$$

Within a block of 32,768 ticks we visit multiples of each period to prepare these corrections. At the first two cycles of the longest period and at every block boundary the program also checks the formula directly.

Equal lists must have the same upper 32 bits of $H$. Equal upper bits only trigger a full comparison of multiplicities. All mismatching entries are retained, including those with identical upper bits. A control sets $b=1$, forcing all fingerprints to agree, and recovers the correct first repeat at $n=10$. Another control stops before it.

The low bits of the 32-bit tag partition the search into passes. The two times of any actual collision belong to the same pass. Each pass starts at tick zero. Once a repeat at tick $y$ has been verified, the remaining passes only need ticks below $y$. The table never discards old entries to save space. If it fills, the program exits with an error. The search ceilings were chosen after exploratory runs. They range up to 180 million ticks, inclusive, for sizes 44 and 45. A size with no collision by its ceiling would be marked with a greater-than sign.

## Reproduce

Use Linux, GNU C++ 14.2.0 and CPython 3.12.16 or compatible versions. From this folder run the following in Bash. The largest table is 256 MiB. Each invocation runs on a single CPU with a two-minute limit, no downloads and no external expenditure.

~~~sh
set -eo pipefail
timeout 120 g++ -std=c++17 -O3 -Wall -Wextra -pedantic scan.cpp -o ./scan
for group in small 44 45 46
do
    timeout 120 ./scan "$group" || exit 1
done | diff -u scan.txt -
timeout 120 python3 -B -I witness.py | diff -u witness.txt -
~~~

**Verification.** The [Python check](witness.py) sorts the actual readings for every reported pair, tests the rewind condition and independently enumerates all earlier ticks through size 27. See [its output](witness.txt). For sizes 28 through 46, minimality relies on the exhaustive C++ algorithm. The finite table leaves the general exponential question open.

**Novelty.** Priority unresolved. **Publication.** Working supplement for review. Albert Tan Sin Hon directs the programme. OpenAI Codex assisted with the calculation, argument and teaching exercise.

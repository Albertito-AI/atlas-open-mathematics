# Can we add one mark without moving any others?

**F02 · Exhaustive search and transfer lesson · 15 December 2026**

A seven-mark ruler and an eight-mark ruler can both fit into eleven units. Both must distinguish deletion records by at least three substitutions. Can we take the best seven-mark ruler and simply add a mark? The answer is **no**, even if we get to choose which optimal ruler to start with.

## Try a particular addition

Use the seven marks $0,1,2,3,5,9,11$. The instrument reports every distance between two marks, including repeats, without labels. The distances lost when one mark disappears are those from the missing mark to every other mark.

| Deleted mark | Distances lost | Extra distance lost if 6 has been installed |
|---|---|---|
| 2 | 1, 1, 2, 3, 7, 9 | 4 |
| 9 | 2, 4, 6, 7, 8, 9 | 3 |

The first two lists share 2, 7 and 9. Three substitutions separate them. After the addition they also share 3 and 4. The lists have grown by one but the overlap has grown by two. Only two substitutions now separate them. Subtracting both missing lists from the same intact measurements leaves that separation unchanged. One erroneous reading can now make the two deletions indistinguishable.

More generally, for fixed old marks $x,y$, installing a mark increases each missing list by one entry. Their overlap with multiplicities can increase by zero, one or two. The distance between their records therefore changes by at most one in either direction. There are also new pairs to check, involving deletion of the extra mark.

## What the search found

For $n$ marks require both endpoints and let only internal marks disappear. Require at least $q=\lceil(n-2)/2\rceil$ substitutions between the records of any two different deletions. Write $L(n)$ for the shortest integer span meeting this requirement. We extended the initial calculation through eighteen marks.

| Marks | Required separation | Least span | Optimal rulers including reflections | Labelled sets represented through that span |
|---:|---:|---:|---:|---:|
| 13 | 6 | 24 | 4 | 2,704,156 |
| 14 | 6 | 24 | 8 | 2,496,144 |
| 15 | 7 | 29 | 2 | 77,558,760 |
| 16 | 7 | 29 | 10 | 77,558,760 |
| 17 | 8 | 34 | 28 | 2,203,961,430 |
| 18 | 8 | 34 | 16 | 2,333,606,220 |

All optimal sets from four through eighteen marks appear in the [record](spans.txt). For successive sizes with equal least span, let $A$ and $B$ be optimal smaller and larger sets. The fewest old marks that must be relocated is the minimum of $|A\setminus B|$ over all such pairs, since placements cost one move per displaced old mark, irrespective of distance. We counted every way to add a mark to a vacancy of each smaller optimal ruler.

| Marks | Minimum moves | Insertions tried | Failed among old pairs and new pairs | Only old | Only new | Passed |
|---|---:|---:|---:|---:|---:|---:|
| 7 to 8 | 1 | 30 | 30 | 0 | 0 | 0 |
| 13 to 14 | 2 | 48 | 48 | 0 | 0 | 0 |
| 15 to 16 | 3 | 30 | 30 | 0 | 0 | 0 |
| 17 to 18 | 3 | 504 | 478 | 22 | 4 | 0 |

These are all four equal-span transitions observed through eighteen marks. In each the required separation stayed the same. At 17 to 18, testing only new pairs would have wrongly accepted 22 additions. Testing only old pairs would have wrongly accepted four.

## Why the two searches cover every candidate

1. [Reflection search](spans.cpp). At each span $L$ fix the endpoints, list the two half-rulers by their numbers of internal marks and choose the middle site separately if it exists. Reflection swaps the two halves, so order them by population, breaking ties by mask index. Count both orientations unless identical. For a pair $x<y$ reflect the set about $(x+y)/2$ and keep the marks $S$ whose reflections are absent. By the reflection identity of F02 the separation equals the number of $u\in S$ for which $u+(y-x)\notin S$. Test every internal pair until failure. Check direct surviving distances for every winner in both orientations and for every representative through ten marks.
2. [Overlap search](layers.cpp). Use a fixed centre-out order of internal positions. Choose the next mark from all later positions leaving room to finish. This visits each labelled subset exactly once unless an entire branch fails. For each chosen internal mark, one mask records radii seen at least once, another those seen twice. For a pair, add the sizes of the intersections of corresponding masks. This overlap cannot decrease when more marks are added. A completed set has separation $n-1$ minus the overlap. If the overlap already exceeds $n-1-q$, discard that branch and credit all its possible completions by the appropriate binomial coefficient. This route uses neither the reflection identity nor symmetry reduction.

At span $L$, there are $\binom{L-1}{n-2}$ labelled choices. Summing from $n-1$ to the first successful span $L(n)$ gives $\binom{L(n)}{n-1}$. Both searches check the counts. Their outputs agree for all 4,698,161,138 represented sets across the fifteen sizes in the sense that they report the same first spans and identical complete lists of optimal rulers. Counts alone would be insufficient to establish completeness.

A [third check](insertion.py) constructs the actual surviving records for every one of the 106 winning rulers and every insertion trial. See the [insertion results](insertion.txt).

## Replay

Run here with GNU C++17 and Python 3.10 or later. Use a temporary directory for the executables and output. On the reference Linux x86-64 system with GNU C++ 14.2.0 and CPython 3.12.16 the full searches took roughly 36 and 62 seconds respectively. Timings vary. Each reference command ran on one process within a two-minute budget with no downloads or spending.

~~~sh
set -eu
d=$(mktemp -d)
for program in spans layers
do
    g++ -O3 -std=c++17 -march=native "$program.cpp" -o "$d/$program"
    for n in 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18
    do
        timeout 120 "$d/$program" "$n" "$n"
    done > "$d/$program.txt"
    diff -u spans.txt "$d/$program.txt"
done
timeout 120 python3 -B -I insertion.py > "$d/insertion.txt"
diff -u insertion.txt "$d/insertion.txt"
~~~

## Transfer exercise

An engineer says the eight-mark design can be obtained with one relocation and one insertion. Is that compatible with the failed insertions? Give actual positions.

<details>
<summary>Worked answer</summary>

Start with $0,2,4,6,7,10,11$. Move 7 to 1, then insert 3. This gives $0,1,2,3,4,6,10,11$. Both appear in the record. The failure of all 30 insertions proves at least one relocation is necessary. The exhibited pair proves one suffices. The intermediate seven-mark set need not be optimal.

</details>

**Verification.** Two internal enumerations and direct measurements of the winners and insertions. **Novelty.** Priority unresolved. **Publication.** Working evidence for review. The data do not establish a pattern for larger sizes or a limiting ratio. Albert Tan Sin Hon directs the programme. OpenAI Codex assisted with the algorithms, calculations and lesson.

# Checking the final 10,373 sixteen-term supports

The browser button runs a deterministic rank obstruction on each listed support. It works offline once the page and script have loaded. It sends no data. A support is a set of 16 distinct elementary terms chosen from the 243 possible five-digit ternary words.

The three searches supply the supports remaining after the initial tests for row coverage and repeated singleton targets. The browser reconstructs the graph of each support and applies a fresh JavaScript implementation of singleton elimination. This checks the last step only. The reduction to these cases, the kernel argument, and the completeness of the enumeration still depend on the accompanying proofs and searches.

| Source | Case | Listed supports |
|---|---|---:|
| [seven.cpp](../sixteen7/seven.cpp) | A first digit occurs seven times, with the splits in [SEVEN.md](../sixteen7/SEVEN.md) | 1,360 |
| [split664.cpp](../sixteen664/split664.cpp) | The first coordinate has counts 6, 6, 4 | 931 |
| [sixteen655.cpp](../sixteen655/sixteen655.cpp) | Every coordinate has counts 6, 5, 5 in some order | 8,082 |

These records count the labelled supports retained by the specified reductions. Some may be equivalent under further relabellings.

## Why the check works

Write each index from 0 to 242 in base three with five digits, most significant first. For a term t and a row r, a possible matrix entry exists precisely when every digit of t differs from the corresponding digit of r. Each column digit is the one symbol left after removing those two digits from {0, 1, 2}. Hence each term has 32 allowed positions. Different terms touching the same row give different columns.

A row with one allowed column can contribute at most one rank. Remove it and that column. If its entry is nonzero, using the row as a pivot to clear the column changes no other column. If zero, the same upper bound follows by deleting a zero row and one column. Every other row left empty can be dropped without contributing any rank. Continue until no singleton row remains. If d nonpivot rows became empty, the rank is at most 243 − d over any field. Two such rows already exclude rank 242.

The script uses a queue of singleton rows. It tracks the number of remaining columns of each row and their bitwise exclusive OR. At degree one the latter equals the sole column index. Deleting a column updates each incident row. Each row can enter the queue only once. A queued row emptied by an earlier pivot is counted when it becomes empty and skipped when dequeued.

## Replay

From this directory, use Node.js 18 or later for the local check.

~~~sh
node ../web/results/last16.js
~~~

The JSON reports the total checked, the lowest empty-row count in each group in table order, and their overall minimum. The supplied data gave 10,373 supports and minima of 5, 5 and 5. The resulting upper bound of 238 applies only to these listed supports. A failed check exits with a nonzero status. To embed the local control use the following elements and script.

~~~html
<button type="button" id="check16">Check 10,373 supports</button>
<output id="out16" for="check16" aria-live="polite"></output>
<script defer src="last16.js"></script>
~~~

## Regenerate from the three searches

Run these commands in this directory with the three source folders alongside it. You need Python 3 and g++ with C++17 and unsigned 128-bit integer support. The build creates temporary serial copies of the searches. It uses the existing listing option of seven.cpp. For each other program it inserts a print statement at the final candidate counter, before peeling or matching. The temporary sources and executables are discarded. After removing the listing lines, each transcript must match its supplied reference.

~~~sh
python3 build.py --output rebuilt.js
cmp ../web/results/last16.js rebuilt.js
node rebuilt.js
~~~

The data are 165,968 bytes. Each consecutive block of 16 bytes gives the strictly increasing term indices of one support. Within each group the blocks are in lexicographic order. The three groups are concatenated in table order, encoded in Base64, and embedded in the template [checker.js.in](checker.js.in). The generation script [build.py](build.py) prints the SHA-256 digest of the raw bytes.

The expected SHA-256 digest of the 165,968 raw bytes is

~~~text
cde3f5476554b2203f6a5090773881834f43c470c7957d9f74b67d0eeaa734b4
~~~

OpenAI Codex prepared this internal computational check for Albert Tan Sin Hon’s Tan Rank Lab. External review and historical priority remain open.

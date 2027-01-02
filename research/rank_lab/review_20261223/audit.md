# Replay and limitations | 23 December 2026

[Record](README.md) · [Sources](sources.md) · [Plan](plan.txt) · [Lesson](lesson.md)

Base 7c6b99c67068ed84e4f40f8182604d1041ea9558. The previous checkpoint was 16 December. Seed 20261223 controls the blind exchange ordering. All other new enumerations are deterministic. No spending, external data collection during tests or manual workflow dispatch. Linux, CPython 3.12.16, GCC 14.2.0 with C++20 standard library. Commands below assume a fresh disposable copy of this directory and a separate checked-out [PR 35 snapshot](https://github.com/Albertito-AI/atlas-open-mathematics/tree/6ab6fe8dbfa7b779104186d74a89e3f6f49949b9/research/rank_lab) at 6ab6fe8dbfa7b779104186d74a89e3f6f49949b9. Set LAB to the absolute path of its research/rank_lab directory. Keep assertions enabled. Run offline. Each search process had a 120-second limit. Split seeds.dat into consecutive blocks of 250 lines on slower hardware and add the counters by group size. That replay also produced the same records here.

## Five factors

[Partition check](orbits23.py). Label k distinct tails as rows. Each digit column specifies a partition into at most three blocks, with blocks named by first appearance. Enumerate multisets of four such partitions that separate all rows. Factor out row permutations. This removes precisely the choice of row order, column order and digit names. To count labelled subsets multiply the size of the row orbit by the multinomial count of column orders and by the number of injections of each column's blocks into three digits. Divide by k factorial because digit-labelled rows are distinct. The [sums](orbits.txt) are the binomial coefficients for k = 2 through 5. Every archived group C of size four or five occurred once and every published five-tail weight matched.

[Nine-tail generator](nine.py). For C of size 2, 3 or 4 regenerate partition representatives. To compare with the original labels send every possible anchor to zero, trying every position order and both orders of the remaining digits. Keep the minimum C. The other groups use all 81 tails independently. Generate A covering the holes of C. At a gap branch on its first chosen covering word in numerical order. Earlier choices are unavailable only to later branches at that node. Every completion belongs to exactly one branch. Intersect masks for the last pair. If there are no gaps, fill unused places freely. The [rows of counts](nine.txt) give A,B,C sizes, covers, shared A/C tails, then survivors and shared survivors. Although 44, 27 and 54 shared cases enter, none survives within this slice.

[Seven-word completion](join.cpp). B must cover the union of the gaps of A and C. Use the same branch partition, with no restriction across groups. [Counts](join.txt) give complete joins then survivors. The [common mask routines](mask.hpp) test singleton columns. For a singleton produced by A in the A+B slice the column starts with B. Its tail is 120 minus the term and row tails.

**Failed check retained.** The first local implementation interchanged destinations for A+B, reporting 12 and 7,660 instead of 2 and 1,358 in 673 and 574. One false survivor was 41 52 70 72 77 92 93 109 114 121 131 160 162 166 170 198. Rows 132 and 184 both require column 65. The corrected code assigns the destination prefix of the other group. [Regression](small.py) checks the collision directly. This was a local error, not an error attributed to PR 35.

[Six-word completion](six.cpp). The extended pass after the original three branches takes only C labels from the checked tables. Its first parser rejected the descriptive numeric header of split664.txt. The corrected parser skips that header. Generate A and B separately against C. Join only if A+B covers. For 664, order the two equal groups. For 565 require the three counts on every axis to be at least five, equivalent here to 5,6,5 up to order. Singleton tests compare all six source and destination combinations. Each line of [six.txt](six.txt) gives C size, A covers and passes, B covers and passes when A survives, eligible joins, intermediate passes and final survivors. The intermediate screen checks common C columns for 664 and A+B singleton collisions for 565. The eight rows for size five are disjoint shards indexed by the table row number modulo eight.

[Comparison](compare.py) reads the archived data without executing JavaScript. It requires exact set equality, no duplicates, coverage and singleton separation on direct expansion. It counts shared tails and computes row neighbourhoods by alternating paths from unmatched rows. A matching witnesses a lower bound on matching size. The exhibited row deficit gives an equal upper bound on matching size and an upper bound on matrix rank.

~~~sh
set -e
export LC_ALL=C
D="$LAB/dec15"
X="$D/sixteen664/split664.txt"
Y="$D/sixteen655/sixteen655.txt"
run() { env -i PATH="$PATH" timeout 120 "$@"; }
run python3 -I orbits23.py "$X" "$Y" > orbits.out
run python3 -I eight.py > eight.out
run python3 -I minor.py > minor.out
run python3 -I nine.py > nine.out
for p in join six trades holes; do
  g++ -O3 -std=c++20 -pedantic-errors "$p.cpp" -o "$p"
done
run ./join <seeds.dat >sets.dat 2>join.out
run ./six 4 <"$X" >>sets.dat 2>six.out
for i in 0 1 2 3 4 5 6 7; do
  awk -v i="$i" '$1 ~ /^[0-9]+$/ && $1%8==i' "$Y" > shard.dat
  run ./six 5 <shard.dat >>sets.dat 2>>six.out
done
run python3 -I compare.py "$D/web/results/last16.js" >compare.out
for p in orbits eight minor nine join six compare; do cmp "$p.txt" "$p.out"; done
~~~

## Seven factors and controls

The blind verifier received the two lists and definitions, without the proposed search proof. In [trades.cpp](trades.cpp) sort outsiders by decreasing number of holes covered, breaking ties by shuffled position. For three ordered gains the first must be at least one third of the holes, the second at least half of what the first leaves, the third must cover the remainder. Include all later choices if no gap remains. We substituted standard C++20 bit operations for compiler intrinsics and removed elapsed time. Shuffle order can differ by library, so compare unordered trades and final counts.

The lead's [holes.cpp](holes.cpp) instead takes the smallest outsider touching the first hole, then the smallest eligible one touching the next gap, and checks every eligible third choice. It checks that a single new label never fills the initial gaps. It tries all permitted fillers if two already cover. The programs share the lists, trit rule and singleton criterion. They neither share enumeration code nor rely on an assumed rank. Both passed with identical seven trades and counts.

[hall.py](hall.py) reconstructs the survivors from the blind transcript, expands each term by Cartesian products and computes binary rank and matching bounds. [small.py](small.py) uses the second transcript and the first calculation's larger row sets. It independently recomputes neighbours digit by digit, greedily drops rows and rechecks the short deficits. It is a certificate check, not a blind selection of witnesses. The internal critic independently reconstructed the partition classes, first-stage nine-tail counts and reviewed the literature. The lead added the canonical ordering, joins and remaining checks. The two modular paths in [minor.py](minor.py) share coefficients and trit conventions but reconstruct entries separately. Internal agreement is not external replication.

~~~sh
run ./trades >trades.out
sed -n '/^const int [AB]\[/s/.*{\(.*\)};/\1/p' trades.cpp | tr ',' ' ' >labels.dat
run ./holes <labels.dat >holes.out
cmp trades.txt trades.out
cmp holes.txt holes.out
run python3 -I hall.py >hall.out
run python3 -I small.py >small.out
cmp hall.txt hall.out
cmp small.txt small.out
run python3 -I "$LAB/fortynine/determinant.py" >controls.out
run python3 -I "$LAB/seven_factors/check_thirty.py" >>controls.out
run python3 -I "$D/seventeen.py" >>controls.out
cmp controls.txt controls.out
sha256sum -c SHA256SUMS
~~~

The [controls](controls.txt) reuse the prior authors' implementations. Lines 14–24 match the last eleven lines of seven_factors/report.txt. Comparing against the entire file from line one initially differed because the report starts with a separate construction. The discovery ledger records source revisions, seed and run ID, job, archive ID, logged digest, outcome and receipt root for every checked run.

## Discovery and integrity

All eight [runs](runs.csv) through [51217741956](https://github.com/Albertito-AI/atlas-open-mathematics/actions/runs/51217741956) passed archive digest, internal SHA256SUMS, strict duplicate-key parsing, seed, revision and Node receipt checks. Digest-matched code from commit 3d92f30dc1da80480d968c0926e6b1dc26acc588 reproduced both JSON outputs byte for byte for all eight seeds. From its research/rank_lab directory use `python3 -B discover.py --seed 51217741956` and `python3 -B frontier.py --seed 51217741956`, substituting each seed in turn. These are different challenges. The latest discovery reports 90 failed three-term extrapolations. The separate frontier tested 3,552 distinct **20-term** candidates and peaked at binary rank 240. It supplies no sixteen-term exclusion. Hosted artifacts can expire or require sign-in.

The new receipt binds SHA256SUMS to the latest recorded discovery root. With PREVIOUS and ROOT copied from the draft pull request, run in this review directory

~~~sh
python3 -I ../../receipts/receipt.py verify receipt.json --previous "$PREVIOUS" --root "$ROOT" checksums=SHA256SUMS
node ../../receipts/verify.mjs receipt.json --previous "$PREVIOUS" --root "$ROOT" checksums=SHA256SUMS
~~~

These checks establish byte consistency relative to supplied values. They do not establish chronology, authorship or truth.

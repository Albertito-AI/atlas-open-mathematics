# Replay log | 30 December 2026, Singapore

[Record](README.md) · [Plan](plan.txt) · [Prior work](sources.md) · [Lesson](lesson.md)

## Scope and review sequence

Base 244e6d0c961a3f487fa68c19fb83516ea193d4b3. We checked [issue 31](https://github.com/Albertito-AI/atlas-open-mathematics/issues/31), [PR 35](https://github.com/Albertito-AI/atlas-open-mathematics/pull/35), [PR 37](https://github.com/Albertito-AI/atlas-open-mathematics/pull/37) at 892a662154f697bfbb2e6d2ab77b13ce912da49f and [PR 39](https://github.com/Albertito-AI/atlas-open-mathematics/pull/39) at 8c51148db64af7d1b2f9142b3fe62cbc7e3ef887. No new substantive objections appeared in the review threads. The scheduled tests did not supersede the 23 December candidate archive.

1. The blind internal verifier received the five-trit definitions and the supports as integers without a proposed proof. [blind.py](blind.py) preserves the deficiency-two search and backward closure, with the output reduced to counts. It groups rows by identical neighbourhoods and tests connected unions and pairs of disjoint single-loss components. A minimal two-loss set either has one connected component or splits into two single losses, since any component with no loss could be dropped. With a six-row limit, [583 cases](blind.txt) escaped that method. Separately it eliminates singleton rows and their columns. Reinstating each pivot row whose deleted column is needed lifts a residual relation back to the original row set. It verifies the original neighbourhood deficit directly.
2. The critic independently generated incidences and removed pairs consisting of a degree-one vertex and its neighbour. For an alternating matrix the pivot block is invertible and the leaf has no other coupling, so the remaining principal block is unchanged by elimination. [Both queue orders](peel.txt) agree. At least five isolates remain in every case. A nonempty residual core need not be nonsingular.
3. The lead added the signed-kernel test after seeing those reports. In [local.py](local.py), any smallest deficient row family is connected through shared columns, or one component would already be deficient. It has exactly one fewer column than rows, or a row could be dropped. Start at every row neighbourhood of size at most five, extending a union only by a row meeting it. Skip unions adding nothing because every row already contained is counted at once. Increasing column-set size gives the minimum. Empty rows are checked separately by assertion on the supplied inputs. For seven factors, the same search over the two 49-word controls and the seven local repairs uses the actual literals in the earlier determinant program.
4. [symmetry.py](symmetry.py) independently reconstructs the rows from Hamming distances. It colours each term by its sorted distances to every term, then each digit class by its multiset of term colours, then each axis by the sorted three class colours. The colours are invariant under allowed changes. For every tie it tries **all** orders, sorting words after each transformation. Equivalent sets therefore have the same minimum. Equality of minima also exhibits equivalence because each image comes from permitted permutations. One representative per class is tested by growing connected row sets directly, without the column-union algorithm. [Both totals match](symmetry.txt). The tuple after each six-row class size gives connected component sizes on the terms alone, joining terms that differ everywhere.
5. A later simplification tried paths only. [paths.py](paths.py) constructs the available columns directly and uses breadth-first search from each marked column. A duplicate mark already supplies two dependent rows. Otherwise a route ending at the next mark supplies a witness. Cap six was insufficient. The unrestricted search found paths of at most eight rows. Fifteen records have a five-row shortest path but a shorter branching witness. The unrestricted path lengths need not equal the minimum over all shapes.

The programs share definitions and archived supports. The blind verifier and critic obtained those supports from the same extraction. The lead knew the earlier target counts. These are internal AI checks. They give separate finite rejection methods and do not certify upstream completeness, priority or publication status.

## How to reproduce

CPython 3.12.16, Linux, standard library only, no spending. Set LAB to the absolute research/rank_lab directory of a trusted checkout at [6ab6fe8dbfa7b779104186d74a89e3f6f49949b9](https://github.com/Albertito-AI/atlas-open-mathematics/tree/6ab6fe8dbfa7b779104186d74a89e3f6f49949b9/research/rank_lab). Work in a disposable copy of this review directory. Inspect the three prior control scripts before execution. Each process was limited to 120 seconds. The JavaScript file is read as inert base64 data. The digest after normalising the two size-six groups is checked against ordered16/report.txt.

~~~sh
set -e
run() { env -i PATH="$PATH" timeout 120 python3 -I "$@"; }
run local.py "$LAB/dec15/web/results/last16.js" "$LAB/fortynine/determinant.py" > local.out
for item in symmetry blind peel; do run "$item.py" sets.dat > "$item.out"; done
run paths.py sets.dat 6 > capped.out
run paths.py sets.dat > paths.out
for item in local symmetry blind peel capped paths; do cmp "$item.txt" "$item.out"; done
run "$LAB/fortynine/determinant.py" > controls.out
run "$LAB/seven_factors/check_thirty.py" >> controls.out
run "$LAB/dec15/seventeen.py" >> controls.out
grep -E '^(A |B |Six-digit|All coefficients|Pair ordinals)' controls.out > summary.out
cmp controls.txt summary.out
sha256sum -c SHA256SUMS
~~~

[Controls](controls.txt) use the earlier implementations. The seven-factor inputs are separate from the five-factor shortlist. A failure to find a small witness does not establish high rank.

## Discovery and provenance

[Seven scheduled runs](runs.csv) since the previous checkpoint through [52658009011](https://github.com/Albertito-AI/atlas-open-mathematics/actions/runs/52658009011) all succeeded. Ledger entries include source revision, seed, job, artifact and archive digest. Upload digests, manifests, context, unique JSON keys, source hashes and Node receipts were checked. The two JSON outputs reproduced byte for byte using the matching source hashes at the review base. From research/rank_lab use `python3 -B discover.py --seed 52658009011` and `python3 -B frontier.py --seed 52658009011`, substituting the ledger seeds. The latest run recorded 90 three-term extrapolation failures. Its separate frontier tested 3,508 distinct twenty-term candidates and attained binary rank at most 240. It did not test the sixteen-term question. Hosted archives may require login or expire.

The new receipt binds the checksum file with the last scheduled root as predecessor. Copy PREVIOUS and ROOT from the review pull request, then run

~~~sh
python3 -I ../../receipts/receipt.py verify receipt.json --previous "$PREVIOUS" --root "$ROOT" checksums=SHA256SUMS
node ../../receipts/verify.mjs receipt.json --previous "$PREVIOUS" --root "$ROOT" checksums=SHA256SUMS
~~~

This checks consistency with the supplied roots. A receipt cannot prove correctness, chronology or authorship.

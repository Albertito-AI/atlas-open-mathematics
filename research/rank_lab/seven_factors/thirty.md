# Why a twenty-term slice would fail

**Tan Rank Lab · 15 December 2026 · Computational argument for review**

The [two-coordinate argument](seven_short.md) gives thirty as a lower bound for ordinary rank 2,186 in the fixed seven-factor elementary basis. Here we examine how many terms can survive when one row digit is fixed. The argument below and the accompanying finite search would raise the lower bound to **32 over any field**. Completeness of the reductions and their implementation invite independent checking. No construction attaining 32, general minimum formula or historical priority is asserted.

## The two constraints

Any one-coordinate row slice needs at least twenty terms, because its three subdivisions obtained by fixing a second coordinate require at least thirteen each, counting each surviving term twice. Suppose a slice has exactly twenty survivors. No digit can occur more than seven times in any of the remaining positions, since deleting it must leave at least thirteen terms. The frequencies in each position are therefore 6, 7, 7. Fixing another row digit leaves thirteen or fourteen terms.

When a five-digit row is touched by a single surviving term, the row is forced into one five-digit column. Join two terms if they individually force different rows into the same column. Such a pair must have different column prefixes when the two fixed digits are restored. Otherwise two full rows would be dependent, contrary to the null-vector argument. There are only four prefixes. Thus five mutually joined terms rule out the slice. The analogous test with one fixed digit rules out three singleton rows forced to one six-digit column.

In a thirteen-term slice every five-digit tail is distinct. At least twelve distinct tails are needed for coverage. If there are exactly twelve, the six mutually joined terms in the earlier proof lose at most one member when a tail is repeated. All singleton rows assigned to other members remain singleton. This leaves five mutually joined terms, which is impossible. A repeated six-digit tail in the twenty-term slice is likewise impossible because one can omit a digit of frequency seven different from its own first digit, leaving the repetition in a thirteen-term slice.

## Enumerating possible five-digit covers of size thirteen

1. Every digit occurs at most five times at each position, since the other terms must supply an eight-word four-digit cover. At least one symbol therefore occurs five times. Choose such a symbol in the first position and denote its group by 2C. The other groups 0A and 1B have sizes 4, 4 or 5, 3 in suitable order. Their suffixes together form the eight-word four-digit cover H of the earlier proof after relabelling. Try all these partitions. For equal sizes interchange A and B to put the first word in A.
2. Generate every labelled H by permuting positions and independently renaming symbols. Save the possible suffixes of its 2-part for every given pair of 0- and 1-parts.
3. At each remaining position j choose any digit x with total frequency five in the thirteen-term cover. The surviving eight terms, with position j deleted, must again form a labelled H. Groups A and B already specify the surviving 0- and 1-parts. Try all x and corresponding 2-parts in the table of step 2.
4. For each joint choice, any word in C must at every position j either use x or project into the specified 2-part after deleting that position. Enumerate the five-element subsets of this pool and verify exact agreement of all projections, including multiplicities. In every candidate check all 243 rows for coverage and test the obstruction of five mutually joined terms.
5. Group survivors by equivalence under coordinate permutations and independent symbol renamings. The check in the next section explains how the relabellings are determined.

The program finds 972 labelled versions of H. Among 553 candidate records, 140 fail coverage and 57 contain the five-term obstruction. The remaining 356 reduce to five types. Being kept means only that these tests did not exclude that type.

## Aligning the two thirteen-word covers

Split the twenty six-digit tails by first symbol as 0U, 1V, 2W of sizes 6, 7, 7. Both U ∪ V and U ∪ W are among the five types just found, up to relabelling. They have U in common. V and W may overlap. We need every way of putting both extensions into the same coordinate system.

For each type try all six-element subsets U. A word's profile within U is its sorted list of Hamming distances to all six words, including itself. Order the six words by profile and try all orders within ties. In each resulting array rename symbols in each column 0, 1, 2 in order of first appearance, then sort the five columns. Take the lexicographically least column list among the orders tried. This is a common form for equivalent U, since every allowed relabelling preserves the distances and the equality patterns within columns.

Retain **every** order yielding the least list and every permutation amongst tied columns. This includes every map to the common form. Indeed the row order transported from that form must respect the same profiles. Each column uses at least two symbols, because six identical digits would exceed the five-occurrence limit in the thirteen-word type. The corresponding symbol permutation is therefore fully determined, including any unused third symbol. Apply each map to the complementary seven words and retain all distinct images for this common U. In the previous step equivalence of two thirteen-word types is checked by the same method, fixing one profile-sorted order on the first type and trying all tied orders on the other.

For each U select two extensions from its pool, allowing the same extension twice. The order of the two is immaterial because the first symbols 1 and 2 can be exchanged. Form the actual set 0U ∪ 1V ∪ 2W. Discard any array failing the 6, 7, 7 frequencies or having any thirteen-word projection whose list of profiles differs from those of all five types. Agreement of lists is used only as a necessary condition. Inspect all 729 rows of every remaining array.

## Reproduction

Run `python3 -B -I check_thirty.py` with Python 3.10 or later. No external packages, files or network access are required. The program raises an exception if any surviving full cover fails the final obstruction.

| Stage | Count |
|---|---:|
| Common forms of U | 1,476 |
| Distinct extensions summed across these forms | 6,640 |
| Pairs of extensions with repetition | 615,472 |
| Arrays passing the frequency and profile tests | 1,322 |
| Of these, full covers with maximum forced multiplicity four | 1,322 |

Each of those 1,322 arrays gives four singleton rows in one six-digit column. Restoring the fixed row digit allows only two full columns, contradicting pairwise independence by the pigeonhole principle. The counts refer to this specific enumeration, which need not remove every repeated isomorphism type.

Subject to review of the classification, reductions and code, every one-coordinate row slice therefore needs at least 21 terms. Across its three possible digit values each term survives twice. Hence 2s ≥ 3 × 21 = 63, giving **s ≥ 32**. No arithmetic on matrix entries beyond the earlier null-vector argument is required.

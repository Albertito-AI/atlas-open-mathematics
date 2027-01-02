# Additional checks on two steps

The following checks use Python 3.10 or later with assertions enabled. Run from this folder with the sibling folder `../sixteen655` present. The alternative traversal uses GNU patch, GCC and OpenMP. It creates local replay files. The branch reversal modifies a copy, preserving the primary verifier.

~~~sh
python3 eight_audit.py
patch -o reversed.cpp ../sixteen655/sixteen655.cpp < reverse.patch
g++ -std=c++17 -O3 -fopenmp reversed.cpp -o reversed
./reversed > reverse.log 2> supports.txt
cmp reverse.log ../sixteen655/sixteen655.txt
python3 audit.py
~~~

The eight-tail check loops over all two-element and three-element groups of three-digit tails. It allows overlap across groups. With the size-two group fixed to prefix 2, it finds 324 ordered cases covering at least 80 rows. All cover 81. In every case the greatest number of singleton rows pointing into any one suffix column is four.

The six-five-five check reverses which uncovered row and which tile the C++ search tries first. This is a variation of the published traversal and shares its implementation. The transcript agrees line by line. It also exports each final support on standard error, allowing two separate Python checks.

* To classify each C, order its five suffix words in every possible way. For each ordering, rename symbols in each coordinate by order of first appearance and sort the coordinates. The least resulting pattern classifies the orbit. Its multiplicity among word orderings, times the permutations of identical normalised coordinates, times the permutations of unused digits in each coordinate, counts transformations to this pattern. Dividing the group order by that number gives the original orbit size. This cross-check confirms each of the 1,245 class weights and their sum of 25,621,596.
* For all 8,082 distinct surviving supports, compute the full incidence relation from the five-digit words. Check balance, coverage and the singleton condition. Delete a singleton row with its column and count newly empty rows. These losses alone exclude rank 242 for all 8,082 supports. The minimum is five. This uses a different obstruction from the matching implementation and does not independently regenerate the candidate list.

These are internal computational checks. Conventional external review remains open.

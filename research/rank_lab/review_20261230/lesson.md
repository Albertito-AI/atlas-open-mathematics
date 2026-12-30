# Can three rows settle a 243-row puzzle?

[Research record](README.md) · [Separate answer](answer.md) · Internal review draft

Imagine trying to give every row its own column. In the first support in [the transcript](local.txt), row 139 can use only column 24. Row 141 can use only 22. Row 227 can use 22 or 24. Three rows have just two places. Whatever the nonzero weights, those three row vectors have a linear relation.

Why does one relation matter if we already expected to lose one dimension? The earlier relation has a nonzero coefficient on **sixteen** rows. This new one has at most three. No nonzero multiple of the earlier relation can lose thirteen of its coefficients. They are independent, leaving rank at most 241. An alternating matrix has even rank, so the bound falls to 240. The target was 242.

You can check the columns without multiplying matrices. Write a row and a term as five base-three digits, retaining initial zeros. If they agree anywhere, skip the term. Otherwise subtract their indices from 363. For row 139, term 200 gives 24. Check all sixteen labels in the first example to rule out another column.

After [preparing the data](audit.md), run `python3 -I paths.py sets.dat 6`. Eighteen examples evade this path check. Run `python3 -I paths.py sets.dat` to see how many remain. The branching method in [the record](README.md) needs fewer rows on those examples. All conclusions concern the specified fixed basis and the supplied finalists.

**Exercise.** Rows 0, 73, 154 and 191 have respectively the options {206}, {206,96}, {15} and {96,15}. Order the four rows to form a path. Why would the independence argument need more evidence if the known relation had support of size four?

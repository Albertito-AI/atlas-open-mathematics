## Exact check of the 17-term model A

Run `python3 recheck.py` using the standard library and compare with `recheck.txt`. The verifier scans each coordinate pair independently. For distinct ternary digits u,v, the pair 01, 02 or 12 has ordinal u+v−1. Reversing either digit order in a factor changes its sign. This reconstructs the integer matrix M without numerical Kronecker products.

For B obtained by deleting row and column 242, the verifier computes det(BᵀB) = 1 by multiplying the pivots of symmetric elimination over the rationals. Therefore det(B)² = 1. Each nonzero real skew-symmetric two-dimensional rotation block has positive determinant, so det(B) = 1. In particular M has rank 242 over every field, since the unit minor survives reduction and alternating rank is even.

For the real normalised matrix J = √(242/544) M, the count of singular values below a positive threshold q equals the number of negative eigenvalues of 242 MᵀM − 544 q²I. The verifier uses exact rational pivots. Each step splits off a scalar by congruence and retains its Schur complement, preserving the total count of negative directions. A zero pivot aborts the calculation. All pivots at the four listed thresholds were nonzero. No singular value equals a tested threshold.

The counts 1, 3, 241 and 243 in `recheck.txt` give strict bounds 0.01951105 < ω_min < 0.01951107 and 1.9641759 < ω_max < 1.9641761 on the extreme positive angular frequencies. These bounds concern the nominal coefficients only.

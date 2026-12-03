# What can a layer of tensors transmit?

## C06 · Two singular layers with a full-rank joint contraction

Let $E_{ij}$ be the $d$-dimensional matrix units and $A_{ij}=E_{ij}-E_{ji}$ for $i<j$. Let $W_d$ be their complex span. For odd $d\ge3$, find the greatest rank of a matrix in $W_d$. Then find the rank of

$$
K_d=\sum_{i<j}A_{ij}\otimes A_{ij}\ \in W_d^{\otimes 2}.
$$

Explain how the answer changes if the coefficient tensor of the two layers is required to factor, so that only a single $A\otimes B$ is allowed. Distinguish ordinary matrix rank across the input/output split from the number of tensor product terms in the description.

<details>
<summary>Hint and worked solution</summary>

For odd $d$, transposition negates a skew matrix but preserves its determinant. The determinant vanishes. Filling $(d-1)/2$ diagonal blocks with an invertible $2\times2$ skew matrix attains rank $d-1$. Every product $A\otimes B$ thus has rank at most $(d-1)^2$, attained by two such choices.

Identify the basis vector $e_a\otimes e_b$ with $E_{ab}$. Expanding the four terms of each $A_{ij}\otimes A_{ij}$ yields $K_d(X)=\operatorname{tr}(X)I-X^\mathsf{T}$. Its eigenvalues are $d-1$ on the scalar matrices, $-1$ on the traceless symmetric matrices and $+1$ on the skew matrices. These spaces span all $d^2$ dimensions. Correlating the choice of skew generators therefore achieves full rank. This two-copy construction is Theorem 12 of Li, Qiao, Wang and Duan. [Paper and pinpoint](sources.md#entanglement-reconstruction-and-tensor-rank)

</details>

<a name="r06"></a>

## R06 · How much rank is lost in an odd number of layers?

For $n$ odd define

$$
r_n(d)=\max_{T\in W_d^{\otimes n}}\operatorname{rank}T,\qquad
\gamma_n(d)=\max_{\substack{T\in W_d^{\otimes n}\\ \|T\|_{\rm op}=1}}
     \sigma_{d^n-1}(T).
$$

Singular values are in descending order. Every such $T$ is skew under simultaneous transposition, so $r_n(d)\le d^n-1$ for odd $d$. Products with $K_d$ give the lower bound $(d-1)d^{n-1}$. The quantity $\gamma_n$ also sees directions that transmit with arbitrarily small amplitude as the number of layers grows.

**Research question.** For $d=3$, does $r_n(3)=3^n-1$ hold for every odd $n\ge5$? If so, can $\gamma_n(3)$ stay bounded away from zero through the odd depths? A counterexample to the rank target requires an obstruction for the whole matrix space. A single low-rank choice of coefficients supplies no such obstruction.

**A five-copy certificate.** Order the generators as $A_{01},A_{02},A_{12}$. Order their $n$-fold words lexicographically, starting at $j=1$, and take $c_j$ to be the least nonnegative residue of $j^7$ modulo $251$. Sum the generator words with these *integer* coefficients to form $T_n$. The leading $242\times242$ principal minor of $T_5$ has determinant $64\bmod101$. It is a nonzero integer. Hence this $243\times243$ skew matrix has rank exactly 242 over both $\mathbb Q$ and $\mathbb C$, proving $r_5(3)=242$. The coefficient modulus defines the input. The separate prime 101 checks the determinant.

At three copies the same rule gives a leading $24\times24$ determinant of $96\bmod101$ and exact rational rank 24. This is the rank of this input. The failed attempt to reach 26 with it illustrates why a vanishing minor over one prime could never certify a general upper bound. The deterministic certificate and the rational elimination can be rerun directly. [Reproduction script](rank_certificate.py)

**First decisive test.** Build a rank-preserving extension from $n$ to $n+2$. Simply tensoring with $K_3$ turns a one-dimensional kernel into a nine-dimensional one. A successful induction must remove eight kernel directions while preserving the last one. One can start by compressing an allowed perturbation to that nine-dimensional kernel and testing whether its skew form has rank eight. The size of the smallest nonzero singular value after normalisation would then have to be controlled uniformly in $n$.

The tensor-network analogy comes from Maldacena's 2014 lecture. The two-copy theorem and the matrix-space formulation have explicit prior art. Priority for the five-copy witness and the proposed extensions has not been assessed. [Sources and pinpoints](sources.md#entanglement-reconstruction-and-tensor-rank)

## Replay the experiment

`python -m atlas_math boundary-lab r06` reproduces this investigation from the repository root. [Read the calculations](experiments/README.md#a-nine-copy-rank-certificate) · [Compare all ten experiments](experiments/README.md)

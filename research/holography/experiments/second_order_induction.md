# A candidate second-order induction for odd tensor powers

**Status.** Working argument for separate mathematical review. The base case has an exact finite certificate. The induction below is a proposed proof. Priority has not been assessed. Its conclusion concerns maximum algebraic rank.

## Statement

Let $V=\mathbb Q^3$, let $W$ be the space of $3\times3$ skew-symmetric matrices over $\mathbb Q$, and let $W^{\otimes n}$ act on $V^{\otimes n}$ by the Kronecker product. The proposed conclusion is that $W^{\otimes n}$ contains a matrix of rank $3^n-1$ for every odd $n\ge5$. Extending scalars to $\mathbb C$ preserves the exhibited rank. Every matrix in this space is skew when $n$ is odd, so $3^n-1$ is also the upper bound. A uniform lower bound on a normalised singular value remains a separate question.

## Alternation gives both the kernel and the allowable couplings

Use the determinant trilinear form $\omega$ on $V$. With the tensor factors reordered, define on $V_n=V^{\otimes n}$ the trilinear form $F_n=\omega^{\otimes n}$. On decomposable inputs,

$$
F_n(a,b,c)=\prod_{j=1}^n \det(a_j,b_j,c_j).
$$

Let $C_n(x)$ represent the form $y^{\mathsf T} C_n(x)z=F_n(y,z,x)$ in the fixed tensor-product basis. The map $x\mapsto C_n(x)$ is a linear isomorphism from $V_n$ onto $W^{\otimes n}$. At one factor it maps the three coordinate vectors to the three elementary skew matrices up to order and sign. Taking tensor products preserves the isomorphism. For odd $n$, a transposition of two arguments multiplies $F_n$ by $-1$. It follows that

$$
C_n(x)x=0,\qquad C_n(y)x=-C_n(x)y.
$$

Suppose $T=C_n(x)$ has corank one. Its kernel is then $\mathbb Q x$. Choose a rational basis for any complement of $\mathbb Q x$ and put its basis vectors into the columns of $U$. Set $H=U^{\mathsf T}TU$. This alternating matrix is invertible. A vector in its radical would pair to zero with the complement and with $x$, hence would belong to $\ker T$ and the complement simultaneously.

For $A=C_n(y)$ the restricted coupling to the kernel is the column $w=U^{\mathsf T}Ax=-U^{\mathsf T}Ty$. Allowing $y$ to range over the complement already makes $w$ run over every rational column of dimension $3^n-1$, since $H$ is invertible. In contrast, $x^{\mathsf T}Ax$ vanishes for every $A$.

## Why the first order vanishes

Write $A_{ij}=E_{ij}-E_{ji}$ and $K=\sum_{i<j}A_{ij}\otimes A_{ij}$. With row-major vectorisation $K(X)=\operatorname{tr}(X)I-X^\mathsf{T}$, so $K$ is an invertible symmetric member of $W^{\otimes2}$. Start with $T\otimes K$ and add $tE$, where $E=\sum_{i=1}^4 A_i\otimes B_i$, $A_i\in W^{\otimes n}$, $B_i\in W^{\otimes2}$. Each $B_i$ is symmetric. The kernel of $T\otimes K$ is $\mathbb Qx\otimes\mathbb Q^9$. Compressing $E$ to this kernel gives zero because $x^{\mathsf T}A_i x=0$ term by term.

Use the complement first and the kernel last in a congruence change of basis. The full pencil is

$$
\begin{pmatrix}
H\otimes K+tD & tY\\
-tY^{\mathsf T} & 0
\end{pmatrix},
\qquad Y=\sum_i w_i\otimes B_i,\qquad w_i=U^{\mathsf T}A_i x .
$$

Here $D=(U^\mathsf{T}\otimes I)E(U\otimes I)$. Its entries do not enter the leading order. The upper diagonal block is invertible over $\mathbb Q(t)$ and its inverse is regular at $t=0$. The Schur complement of that block is $t^2Y^\mathsf{T}(H\otimes K+tD)^{-1}Y$. Its leading coefficient is

$$
M=\sum_{i,j}(w_i^\mathsf{T}H^{-1}w_j)\, B_i K^{-1} B_j .
$$

## An eight-dimensional nondegenerate restriction

The alternating form with matrix $H^{-1}$ is nondegenerate on a rational space of dimension at least four. Select the $w_i$ to form two symplectic pairs with pairings $w_1^\mathsf{T}H^{-1}w_2=w_3^\mathsf{T}H^{-1}w_4=1$ and all cross-pairings zero. This requires only rational arithmetic. Select one nonzero vector, choose a partner with nonzero pairing and scale it, then repeat in the pair's orthogonal complement. The surjectivity above gives all four $A_i$.

In the specified order use

$$
B_1=A_{01}\otimes A_{01},\quad B_2=A_{01}\otimes A_{02},\quad
B_3=A_{02}\otimes A_{01},\quad B_4=A_{02}\otimes A_{02}.
$$

Thus $M$ is the sum of $B_1K^{-1}B_2-B_2K^{-1}B_1$ and $B_3K^{-1}B_4-B_4K^{-1}B_3$. To verify its entries one can use $K^{-1}(X)=\frac12\operatorname{tr}(X)I-X^\mathsf{T}$. With zero-based row-major indices, $2M$ has six nonzero entries above the diagonal.

|Indices|$(0,5)$|$(0,7)$|$(1,6)$|$(2,3)$|$(4,5)$|$(7,8)$|
|---|---:|---:|---:|---:|---:|---:|
|Value|1|−1|−2|2|−1|−1|

The leading $8\times8$ restriction has a single nonzero perfect matching, on pairs $(0,7),(1,6),(2,3),(4,5)$. Its Pfaffian in $2M$ is $-4$, hence the corresponding determinant in $M$ is $16/2^8=1/16$. The companion exact rational check constructs $K$ and its inverse directly. [Reproduce the finite identity](schur_certificate.py)

## Specialisation and induction

Retain all $9(3^n-1)$ complement coordinates and the first eight kernel coordinates. In this basis the determinant of that restricted pencil has leading term

$$
t^{16}\det(H\otimes K)/16 .
$$

Indeed, each of the eight rows of the restricted Schur complement supplies a factor $t^2$, and the remaining matrix at $t=0$ is precisely the leading $8\times8$ minor of $M$. The resulting determinant is a nonzero polynomial before any specialisation. All but finitely many rational $t$ therefore supply a matrix in $W^{\otimes(n+2)}$ of rank at least $9(3^n-1)+8=3^{n+2}-1$. A congruence change of basis preserves rank. Odd-dimensional skew symmetry gives equality. A rational witness suffices for the next induction step, and denominators can be cleared if an integer witness is desired.

The retained five-copy case has a $242\times242$ integer minor nonzero modulo 101. Starting from that input would complete the rank induction for odd $n\ge5$, subject to review of the above steps. The induction produces witnesses for each depth. It makes no prediction that the particular coefficient rule $j^7\bmod251$ succeeds at all depths. The determinant argument also permits arbitrarily small new singular values.

## Verification and provenance

The seed belongs to the Atlas [R06 working record](https://github.com/Albertito-AI/atlas-open-mathematics/blob/d5a3748b2b15fde61dc2f9c176f96b155393ff63/research/holography/06-skew-tensors.md). Li, Qiao, Wang and Duan, Theorem 12, give the one- and two-copy skew-matrix rank result used for $K$. A targeted search for odd powers found the matrix-space and Kronecker-power literature, including a separate body of results on tensor rank and border rank. Those are different invariants. A priority search and independent proof review remain outstanding. [Matrix-space paper, Theorem 12](https://arxiv.org/pdf/1612.06491#page=9)

Project direction by Albert Tan Sin Hon. The proposed argument and companion check were prepared with OpenAI Codex (GPT-6). Verification of the nine-dimensional identity and the finite seed is distinct from independent validation of the induction.

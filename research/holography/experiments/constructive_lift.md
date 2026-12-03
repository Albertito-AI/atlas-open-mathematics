# Candidate explicit integer lift for odd tensor powers

This supplement to the [second-order argument](second_order_induction.md) gives four fixed elementary couplings and a prescribed integer parameter at each step. The finite five-to-seven-copy checks have been executed. The all-depth conclusion is proposed for independent proof review.

## A normalized seed

Use the preceding notation $T=C_n(x)$, $d=3^n$, and $A_{ij}=E_{ij}-E_{ji}$. Assume $n\ge5$ is odd, $T$ is integral, and the coefficient of $A_{01}^{\otimes n}$ is one. Assume the determinant $D_n$ of its leading $(d-1)$-square principal submatrix is nonzero. The five-copy rule $c_j=j^7\bmod251$ satisfies both hypotheses. Its leading determinant is $64\bmod101$.

In the coordinate tensor basis $C_1(e_0)=A_{12}$, $C_1(e_1)=-A_{02}$, and $C_1(e_2)=A_{01}$. Consequently the final coordinate of the integral kernel vector $x=C_n^{-1}(T)$ is one. Let $U$ comprise the first $d-1$ coordinate vectors and put $H=U^\mathsf{T}TU$. It follows that $\det H=D_n$. Below, a word $s$ of length $n$ stands for the basis vector $e_s$. Exponents on individual digits mean repetition.

## Four elementary perturbations

Choose
$$
y_1=e_{0^n},\qquad y_2=-e_{1^n},\qquad
y_3=e_{0^{n-1}1},\qquad y_4=e_{1^{n-1}0},\qquad A_i=C_n(y_i).
$$

Every pair of basis words from different displayed pairs has an equal digit in some position. Hence its matrix entry in $T$ is zero. The ordered words $0^n,1^n$ use $A_{01}$ positively in every position, giving entry $1$. The ordered words $0^{n-1}1,1^{n-1}0$ give entry $-1$ from the reversed last digit. Taking the sign in $y_2$ into account, $y_1^\mathsf{T}Ty_2=y_3^\mathsf{T}Ty_4=-1$.

Writing $Y_i$ for the first $d-1$ coordinates of $y_i$ gives $w_i=U^\mathsf{T}A_i x=-HY_i$ by alternation. Thus $w_i^\mathsf{T}H^{-1}w_j=-y_i^\mathsf{T}Ty_j$. The four perturbations furnish exactly the two symplectic pairs used in the companion argument.

Let $K=\sum_{i<j}A_{ij}\otimes A_{ij}$ and use the $B_i$ in the displayed order.
$$
A_{01}\otimes A_{01},\quad A_{01}\otimes A_{02},\quad
A_{02}\otimes A_{01},\quad A_{02}\otimes A_{02}.
$$

Define $T_{n+2}(t)=T\otimes K+t\sum_i A_i\otimes B_i$. Its coefficient of $A_{01}^{\otimes(n+2)}$ stays equal to one. Each $A_i$ contains a factor from $\{A_{12},A_{02}\}$, and the $A_{01}\otimes A_{01}$ term of $K$ has coefficient one.

## An integer identity for the designated minor

Retain all $9(d-1)$ vectors $U\otimes e_j$ and the eight vectors $x\otimes e_0,\ldots,x\otimes e_7$ in the second-factor product order. These are a basis of the original leading $9d-1$ coordinate subspace. Relative to its coordinate basis, the change of basis is block unit triangular because the last coordinate of $x$ equals one. The determinant of this particular restricted pencil is therefore exactly the original leading principal determinant $\mathcal D_{n+2}(t)$.

The effective second-order form in the companion calculation has leading $8$ by $8$ determinant $1/16$. On scalar, symmetric trace-free and skew matrices, $K(X)=\operatorname{tr}(X)I-X^\mathsf{T}$ has eigenvalues $2,-1,1$ with multiplicities $1,5,3$. This gives $\det K=-2$. The Schur determinant yields the integer-polynomial identity
$$
\mathcal D_{n+2}(t)=t^{16}\big(2^{d-5} D_n^9 + t Q_n(t)\big),
\qquad Q_n(t)\in\mathbb Z[t].
$$
Indeed the leading coefficient is $\det(H\otimes K)/16=D_n^9(-2)^{d-1}/16$. Integrality of the original pencil places the remainder in $\mathbb Z[t]$.

## A prescribed integer specialization

Set $p=101$ and denote the exponent of $p$ in $D_n$ by $r_n$. Choose
$$
s_n=9r_n+1,\qquad T_{n+2}=T_{n+2}(p^{s_n}).
$$

The constant term in parentheses has $p$-adic valuation $9r_n$. The other term has valuation at least $s_n$, with the usual valuation $+\infty$ for zero. Their sum therefore has valuation $9r_n$, and the specialized leading minor has
$$
r_{n+2}=16s_n+9r_n=153r_n+16.
$$

In particular its determinant is nonzero and it meets the induction hypotheses at the next step. Starting with $r_5=0$ gives the explicit choices $t_5=101$, $r_7=16$, and $t_7=101^{145}$. This growing integer construction certifies algebraic rank. The singular-value question remains open.

## Executed five-to-seven-copy comparison

In the ordered factor alphabet $(A_{01},A_{02},A_{12})$, the four signed perturbation words for $n=5$ are $+2222200,+1111101,-2222110,+1111211$. Direct paired-pivot elimination on the leading $2186$ by $2186$ minors gives the following residues.

| Matrix or scaled minor | Field | Pfaffian | Determinant |
|---|---:|---:|---:|
| Five-copy seed, order 242 | $\mathbb F_{101}$ | 8 | 64 |
| Seven-copy specialization at $t=101$ | $\mathbb F_{103}$ | 87 | 50 |
| Same seven-copy minor after dividing its determinant by $101^{16}$ | $\mathbb F_{101}$ | 82 | 58 |

For the final row, the program forms the integral kernel-basis matrix after dividing each of the eight kernel rows and each of the eight kernel columns by $t$. Reducing that matrix modulo $101$ retains the two coupling blocks and eliminates the perturbation term in the complement block. Its directly evaluated determinant agrees with $2^{238}64^9\equiv58\pmod{101}$, giving an independent finite check of the stated valuation. [Run the finite check](verify_constructive_lift.mjs)

Project direction by Albert Tan Sin Hon. This candidate and its finite checks were prepared with OpenAI Codex (GPT-6). Priority and the proposed induction remain subject to expert review.

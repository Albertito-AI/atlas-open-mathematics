# What does it cost to add two factors?

**A proposed argument for review.** This is the sparse version of the [earlier second-order argument](https://github.com/Albertito-AI/atlas-open-mathematics/blob/3caaf55e75a3ff6c8f82967ff1006abcfa31fd73/research/holography/experiments/second_order_induction.md). The earlier question concerned rank. Here the new constraint is the number of nonzero coefficients in the chosen elementary basis.

Let $n\ge 5$ be odd and $N=3^n$. Over an infinite field of characteristic other than two, suppose $s\ge 4$ elementary terms give ordinary rank $N-1$. We propose that **at most $3s+2$ terms suffice at $n+2$**. The [seven-factor certificate](README.md) then gives

$$
s_{7+2k}\le 51\cdot 3^k-1,\qquad k=0,1,2,\ldots
$$

where $s_d$ is the smallest support attaining rank $3^d-1$ over that field. The first three upper bounds are 50, 152 and 458. This formula counts terms in a construction. The minimum could be smaller.

## Where two of the four corrections come from

Let $\varepsilon(i,j,t)$ be the sign of the permutation of $0,1,2$, or zero for repeated digits. Define

$$
C(x)_{rj}=\sum_t x_t\prod_{a=1}^n\varepsilon(r_a,j_a,t_a).
$$

For the coefficient $b_t$ of an omission word, put $x_t=(-1)^{\sum_a t_a} b_t$. Then $T=C(x)$ is the required matrix. Swapping two slots changes sign because $n$ is odd. Thus $Tx=0$ and $C(y)x=-Ty$.

Join two words in the support of $x$ when they differ in every place. This graph must be connected. Indeed, restrict $x$ to any component and multiply by $T$. Any nonzero product $x_t x_j$ in a row would require $t$ and $j$ to be adjacent. Both are in that component or both are outside it. Inside, the two orders cancel. Distinct components would give independent kernel vectors, contrary to rank $N-1$.

The first digit alone limits a clique to three words. Our graph therefore has a shortest path between nonadjacent vertices whose first three vertices $c,t,d$ have nonadjacent endpoints. Complete the pairs $(c,t)$ and $(d,t)$ to triples of distinct digits, coordinate by coordinate, obtaining $c'$ and $d'$ respectively.

Within the words avoiding $t$, every digit has two options. Each word has exactly one partner differing everywhere, its coordinatewise complement in those options. Hence $c,c',d',d$ are distinct. All cross entries between the pairs vanish. The entries on the pairs themselves are nonzero, supplied by term $t$ alone. Scale the four corresponding basis vectors to obtain $y_1,\ldots,y_4$ such that

$$
-y_1^{\mathsf T}Ty_2=-y_3^{\mathsf T}Ty_4=1.
$$

The important economy is that $y_1$ and $y_4$ point to terms already in use.

## The calculation

Put $A=E_{01}-E_{10}$, $B=E_{02}-E_{20}$, $D=E_{12}-E_{21}$ and $K=A\otimes A+B\otimes B+D\otimes D$. In row-major order, $K$ sends $X$ to $\operatorname{tr}(X)I-X^{\mathsf T}$. Its inverse sends $X$ to $\operatorname{tr}(X)I/2-X^{\mathsf T}$. This is where characteristic two is excluded.

Take $(B_1,B_2,B_3,B_4)=(A\otimes A,A\otimes B,B\otimes A,B\otimes B)$. Use the matrix

$$
T\otimes K + z\sum_{i=1}^4 C(y_i)\otimes B_i .
$$

The first and last corrections only change existing coefficients. The middle two add at most two terms to the $3s$ terms of the unperturbed matrix.

Take any basis $U$ for a complement to the kernel, written in columns, and put $H=U^{\mathsf T}TU$. The restriction is invertible since the kernel of $T$ is exactly the line through $x$. Write $y_i=Uv_i+\alpha_i x$. Then

$$
w_i=U^{\mathsf T} C(y_i)x=-Hv_i,\qquad
w_i^{\mathsf T}H^{-1}w_j=-y_i^{\mathsf T}Ty_j.
$$

Apply the basis change $[U,x]\otimes I_9$ by congruence. The upper left block is $P(z)=H\otimes K+zL$ for a constant matrix $L$. The upper right block is $zY$ with $Y=\sum_i w_i\otimes B_i$. The lower left block is its negative transpose. The last block is zero by alternation.

Since $P(0)$ is invertible, the Schur complement $z^2Y^{\mathsf T}P(z)^{-1}Y$ has leading coefficient

$$
M=B_1 K^{-1}B_2-B_2 K^{-1}B_1+B_3 K^{-1}B_4-B_4 K^{-1}B_3.
$$

With zero-based indices, the nonzero upper entries of $2M$ are $(0,5,1),(0,7,-1),(1,6,-2),(2,3,2),(4,5,-1),(7,8,-1)$, as triples of row, column and value. The first eight rows and columns of $2M$ give determinant 16. [Check the integer products and the permutation expansion](block.py). Dividing by $2^8$ gives $1/16$ for the corresponding restriction of $M$.

In the changed basis keep all of $P$ and the first eight kernel coordinates. This determinant has leading term

$$
z^{16}\det(H\otimes K)/16 .
$$

It is a nonzero polynomial. Over an infinite field some choice of $z$ avoids its finitely many roots. The rank is then at least $9(N-1)+8=9N-1$, and alternation gives equality. Even if two old coefficients cancel, $3s-2\ge 4$, so the argument can be repeated. A nonzero polynomial may vanish at every element of a finite field. The two explicit integer determinants in dimension 2,187 avoid that problem at seven factors only.

## A question for a second reader

What fails if one simply takes $T\otimes K$? Its kernel has dimension nine. The corrections vanish on the kernel block to first order. They restore eight independent directions through the off-diagonal blocks at second order. A proof for characteristic two would need to address the singularity of $K$ itself. Checking a few more odd primes cannot resolve that issue.

# An initialized block algorithm for the shared tail

The actual correction in the [dyadic selector identity](dyadic-selector-shared-tail.md)
can be acquired without forming a quadratic convolution or returning the
unevaluated parent coefficient. Its retained coefficients satisfy an
initialized recurrence with a fixed-size polynomial matrix. The existing
monic block construction therefore improves this correction's direct
$O(m)$ baseline to $\widetilde O(\sqrt m)$ ring operations. This does not
improve the square-root baseline already available for the parent selector,
and does not prove polynomial work in the input bit length.

## 1. The actual retained coefficients

Let $N=pq$ for distinct odd primes $p<q$, let $R=\mathbb Z/N\mathbb Z$,
and assume $m\ge1$ and $2m<p$. For a public $y\in R$, put

$$
u_i=\frac{2^i(y)_i}{i!},\qquad
v_j=\frac{2^j(y+m)_j}{(m+1)_j},\qquad
U(z)=\sum_{i<m}u_i z^i,\quad V(z)=\sum_{j<m}v_j z^j.
$$

Here $(x)_k=\prod_{r<k}(x+r)$ and $(x)_0=1$. All displayed
denominators use integers at most $2m-1$, and hence are units.
Define the actual convolution coefficients and targets by

$$
h_k=[z^k]U(z)V(z),\qquad
T_b=\sum_{k<m}[z^k](1-2z)^bU(z)V(z),\quad b\in\{0,1\}.
$$

Only $h_0,\ldots,h_{m-1}$ are requested. In particular,

$$
T_0=\sum_{k<m}h_k,\qquad T_1=2h_{m-1}-T_0.
$$

The finite coefficient updates imply

$$
(1-2z)U'-2yU=-m f_m(y)z^{m-1},
$$

where $f_m(y)=2^m(y)_m/m!$, and

$$
z(1-2z)V'+[m-2(m+y)z]V\equiv m\pmod {z^m}.
$$

These are finite polynomial statements; no unrestricted binomial series
in characteristic $p$ is needed. Applying the product rule gives

$$
z(1-2z)(UV)'+[m-2(m+2y)z]UV\equiv mU\pmod {z^m}.
$$

The boundary involving $f_m(y)$ starts at degree $m$ and is outside
this retained range. Consequently, with $h_{-1}=0$,

$$
\boxed{\quad
(m+k)h_k-2(m+2y+k-1)h_{k-1}=m u_k,
\qquad 0\le k<m.
\quad}
$$

This derives the retained contraction from its actual coefficients.
It does not assume the final $T_b$ or divide by $f_m(y)$.

The [checked recurrence core](shared-tail-recurrence-formalization.md)
derives these retained operator coefficients and the recurrence from
the actual finite progression polynomials over a field. It also checks
the initialized scaled state, its step and both readouts below. The
complete matrix product, block construction, complexity and CRT remain
ordinary proofs.

## 2. A division-free initialized transfer

Set

$$
E_k=k!(m+1)_k,\quad F_k=E_k u_k,\quad H_k=E_k h_k,
\quad P_k=E_k\sum_{j=0}^{k}h_j.
$$

All four initial values at $k=0$ are one. For $0\le k<m-1$, define

$$
A_k=(k+1)(m+k+1),\quad
\alpha_k=2(y+k)(m+k+1),\quad
\beta_k=2m(y+k),\quad
\gamma_k=2(k+m+2y)(k+1).
$$

The actual updates are

$$
\begin{pmatrix}F_{k+1}\\H_{k+1}\\P_{k+1}\\E_{k+1}\end{pmatrix}
=
M_y(k)\begin{pmatrix}F_k\\H_k\\P_k\\E_k\end{pmatrix},
\qquad
M_y(X)=
\begin{pmatrix}
\alpha_X&0&0&0\\
\beta_X&\gamma_X&0&0\\
\beta_X&\gamma_X&A_X&0\\
0&0&0&A_X
\end{pmatrix}.
$$

Every entry is a polynomial of degree at most two in $X$. The first row
is the update for $u_k$, the second is the boxed recurrence, and the
third adds the newly acquired $h_{k+1}$ to its prefix. Thus the final
outputs are exactly

$$
T_0=P_{m-1}E_{m-1}^{-1},\qquad
T_1=(2H_{m-1}-P_{m-1})E_{m-1}^{-1},\qquad
E_{m-1}=(m-1)!(m+1)_{m-1}.
$$

Only this final normalization is inverted. It is a unit under $2m<p$.
For $m=1$, the empty update returns $T_0=T_1=1$.
The transfer itself uses only additions and multiplications on every
input. A proper gcd of the final normalizer with $N$ may return a factor;
if that normalizer is nonunit without a proper gcd, no inverse or target
value is asserted. Every accepted divisor is verified.

This particular engine also acquires the factor-bearing boundary. Its
last first coordinate gives

$$
f_m(y)=\frac{2(y+m-1)F_{m-1}}{mE_{m-1}}.
$$

The denominator is a known unit on the promise, so this is one further
scalar update, not a new acquisition. Equivalently, its gcd with $N$
is the gcd of the already acquired numerator $2(y+m-1)F_{m-1}$.
On the correct child of a separating parent this is a proper divisor;
the engine may return that verified factor instead of the corrections.

## 3. Paid block acquisition

For block length $b\ge1$, construct the ordered matrix polynomial

$$
\mathcal M_b(X)=M_y(X+b-1)\cdots M_y(X).
$$

Its entries have degree at most $2b$. Balanced polynomial multiplication
constructs it, and monic multipoint remainders acquire its sixteen entries
at the complete block starts $0,b,2b,\ldots$. Multiply those acquired
matrices in chronological order on the initial vector $(1,1,1,1)^T$,
then execute the fewer than $b$ remaining updates.

The [monic block construction](odd-product-residue-batching.md)
applies over $R$: it does not invert point differences, matrix
determinants, progression factors or the boundary coefficient $f_m(y)$.
With its fast polynomial arithmetic, the complete acquisition costs

$$
\widetilde O\bigl(b+m/b\bigr)\text{ ring operations},
$$

plus the final checked gcd/inverse and public scalar preparation.
Taking $b$ near $\sqrt m$ gives
$\widetilde O(\sqrt m)$ ring operations and the conservative bit bound
$\widetilde O(\sqrt m\,n^2)$, where $n=\mathrm{bitlength}(N)$.
Coefficient and acquired-value storage is
$\widetilde O((b+m/b)n)$ bits. This includes construction and evaluation
of the matrix blocks, rather than treating them as supplied oracles.

The result is an actual initialized contraction of the linked $UV$
prefix, or an earlier verified factor. It improves that contraction's
direct linear-work baseline. It does not acquire the parent selector
at a new asymptotic cost: the parent already has its own fixed-size
matrix block algorithm with the same square-root dependence. The full
four-state engine pays for its first coordinate and thereby acquires
the boundary just displayed; an alternative algorithm that returns only
the scalar $T_b$ need not expose that coordinate. A polynomial-bit
acquisition of the selector or a verified factor remains unproved.

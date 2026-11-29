# Growing integral blocks with independent private square roots

There is a polynomial expected-work source for arbitrarily large balanced
blocks of positive integer coefficients, with a genuine integral block
exponent and all of their independent private square-root fibers intact.
The construction uses a general Bézout certificate; it does not require
the two split coefficient polynomials to differ by a linear polynomial.

For every integer $k\ge2$, the source either factors the semiprime input
$N=pq$ or supplies $2k$ distinct positive integers $A_i,B_j$, together
with retained private roots of all their images modulo $N$, and an actual
integer polynomial $W$ satisfying

$$
 W\equiv Y^2\pmod {k_{A_i}},\qquad
 W\equiv1\pmod {k_{B_j}},\qquad
 k_c(Y)=Y^2+cY-1.
$$

Conditional on the entire public source transcript, the $2k$ retained
roots are independent uniform members of their four-root fibers.
The bit lengths of $A_i,B_j$ are $O(k^8(n+\log k))$, where
$n=\mathrm{bitlength}(N)$; the coefficients of $W$ also have
polynomial bit lengths. The complete source has polynomial expected
bit cost in $k,n$. This acquires a growing dense integral
exponent direction. It does not yet acquire a number-field component
with the required rank, or a probability of such component admission.
The cross-edge Bezout and divisor-support star arguments are
[Lean-checked](growing-block-cross-coprimality-formalization.md).
The integral ideal criterion, valuation-based CRT compatibility,
source law and complete costs remain ordinary proofs.

## 1. An exact scalar test for the general certificate

Let $A=(A_1,\ldots,A_k)$ and $B=(B_1,\ldots,B_k)$ be disjoint
lists of distinct positive integers. Write

$$
 P_A(X)=\prod_i(X+A_i),\quad P_B(X)=\prod_j(X+B_j),
 \qquad H_A(Y)=\prod_i k_{A_i}(Y),\quad
 H_B(Y)=\prod_j k_{B_j}(Y).
$$

The following four conditions are equivalent:

1. $Y^2-1\in(H_A,H_B)\subset\mathbb Z[Y]$.
2. $X\in(P_A,P_B)\subset\mathbb Z[X]$.
3. With $K=\prod_{i,j}|A_i-B_j|$, one has
   $K=\gcd(\prod_i A_i,\prod_j B_j)$.
4. For every $i,j$,

   $$
   \prod_j(B_j-A_i)\mid A_i,
   \qquad \prod_i(A_i-B_j)\mid B_j.
   $$

For the first equivalence, put $X=Y-Y^{-1}$. The ring
$\mathbb Z[Y,Y^{-1}]$ is a free rank-two algebra over $\mathbb Z[X]$:

$$
 \mathbb Z[Y,Y^{-1}]
 \simeq\mathbb Z[X][Y]/(Y^2-XY-1),
$$

with basis $1,Y$. In this ring $H_A=Y^kP_A(X)$,
$H_B=Y^kP_B(X)$ and $Y^2-1=XY$. Because $Y$ is a unit, the
first ideal-membership question becomes $X\in(P_A,P_B)$ after
extension. Extracting the coefficient of $1$ in the free basis shows
that extension does not change this membership question. Finally,
$H_A(0)=(-1)^k$ makes $Y$ already a unit modulo $(H_A,H_B)$, so
localizing at $Y$ does not change membership in that quotient.

For the scalar criterion, the additive group

$$
 T=\mathbb Z[X]/(P_A,P_B)
$$

has order $K$. Indeed it is the cokernel of multiplication by $P_B$
on the free rank-$k$ group $\mathbb Z[X]/P_A$, whose nonzero
determinant is the resultant. Evaluation at zero gives a surjection

$$
 T\longrightarrow\mathbb Z/c\mathbb Z,
 \qquad c=\gcd(P_A(0),P_B(0)).
$$

If $X\in(P_A,P_B)$, this map is an isomorphism, hence $K=c$.
Conversely, $K=c$ makes the surjection an isomorphism, so the class
of $X$ is zero. Evaluating an integer Bézout identity at $X=-A_i$
and $X=-B_j$ proves condition 4. Conversely condition 4 implies
$K\mid\prod_i A_i$ and $K\mid\prod_j B_j$. The displayed
surjection always gives $c\mid K$, so $K=c$ follows.

Thus the stronger products of cross differences, rather than just
their individual factors, are sufficient as well as necessary.
The criterion is acquired by products and gcds, without factoring
any of these integers.

## 2. Polynomial acquisition of the actual block unit

Once the criterion passes, solve the Sylvester linear system

$$
 U_0P_A+V_0P_B=X,\qquad \deg U_0,\deg V_0<k.
$$

The matrix is nonsingular over $\mathbb Q$. Its unique solution is
integral: from any integer identity, reduce the multiplier of $P_B$
modulo the monic $P_A$, and the resulting multiplier of $P_A$ also
has degree below $k$. Exact rational linear algebra therefore
acquires the required integer coefficients. The usual determinant
bounds on a matrix of size $2k$ give polynomial coefficient bit
lengths in the expanded input size.

Equivalently, after the proof in Section 1, one can directly solve
the nonsingular Sylvester system of size $4k$ for

$$
 U H_A+V H_B=Y^2-1,\qquad \deg U,\deg V<2k.
$$

The same monic reduction proves that this solution is integral.
All matrix entries and all output coordinates have polynomial bit
lengths. This is a constructive certificate, not an oracle for
integer ideal membership.

Set

$$
                         W=1+V H_B.
$$

Then $\deg W<4k$, and its remainders are $Y^2$ on the entire
$A$ block and $1$ on the entire $B$ block. In
$R=\mathbb Z[Y]/(H_AH_B)$ its multiplication determinant is one:
over $\mathbb Q$, the determinant is the product of the quadratic
norms of these remainders, each of which is one. Its adjugate thus
acquires an integral inverse in $R$. The common direction $Y^2$
is also an integral unit, since $H_AH_B$ has constant term one.
Consequently all signed exponent vectors

$$
                    e=b\mathbf1+\kappa\mathbf1_A
$$

have acquired integral representatives. Their expansion cost is
polynomial in the input heights and the numerical quantity
$1+|b|+|\kappa|$; it is not asserted to be polynomial in the binary
length of arbitrarily large exponents.

## 3. Cross-coprimality and the star CRT

Here is the integer construction underlying the source. Suppose
$d_1,\ldots,d_k$ are positive pairwise coprime integers, and
$q_1,\ldots,q_k$ are distinct positive integers with
$\max_jq_j<\min_i d_i$. Choose a positive $G$ divisible by

$$
 \prod_i d_i
 \prod_{\substack{i\ne h\\j\ne\ell}}
                  |q_\ell d_i-q_jd_h|.
$$

Every factor in the second product is nonzero. Otherwise
$d_i\mid q_jd_h$, hence $d_i\mid q_j$ by coprimality, contrary
to $0<q_j<d_i$. Also $G>\max_i d_i$, since $k\ge2$.
Put

$$
 E_{ij}=Gq_j-d_i>0,\qquad
 R_i=\prod_j E_{ij},\qquad S_j=\prod_i E_{ij}.
$$

If $i\ne h$ and $j\ne\ell$, then

$$
                    \gcd(E_{ij},E_{h\ell})=1.
$$

Indeed a common divisor divides
$q_\ell d_i-q_jd_h$, hence divides $G$, and then divides both
$d_i$ and $d_h$. No factorization is used in this argument.

The star CRT system is

$$
                M\equiv-d_i\pmod {R_i},\qquad
                M\equiv-Gq_j\pmod {S_j}.
$$

These congruences are compatible. To prove this, fix any prime dividing some $E_{ij}$.
Its support in the bipartite edge array contains no two disjoint
edges, so it lies in a single row or a single column. Consider a row
star, and let its edge valuations be $v_j>0$. The row modulus has
valuation $\sum_jv_j$, and its incident column moduli have
valuations $v_j$. The row residue and the $j$th column residue
differ by $E_{ij}$, with valuation $v_j$. Two column residues differ
by the difference of their edges, which has valuation at least the
minimum of the two edge valuations. All congruences are therefore
compatible at this prime. The column-star case is identical. A
single edge may be treated as either type of star.

The literal cross-edge Bezout identity, integer gcd consequence and
single-row-or-column support statement are
[formally checked](growing-block-cross-coprimality-formalization.md).
The prime-adic valuation argument in this paragraph is ordinary.

The generalized CRT, using only gcds and extended Euclidean
identities, now acquires $M$. Its modulus divides
$K=\prod_{i,j}E_{ij}$. For any positive such $M$, put

$$
                         A_i=M+d_i,\qquad B_j=M+Gq_j.
$$

These integers are positive and pairwise distinct. In particular,
every $B_j$ is larger than every $A_i$. The star CRT system gives
$R_i\mid A_i$ and $S_j\mid B_j$, exactly condition 4 of Section 1.
This proves growing balanced blocks for every $k$, not just a
bounded collection of small-degree examples.

## 4. Prescribing all square images

Let $N=pq$ with distinct odd primes. First trial divide through
$16k^4+1$. A proper divisor returns a factor. On the remaining
branch both prime factors exceed that cutoff.

Draw $2k$ independent uniform private units modulo $N$, retaining
their roots and publishing only their squares

$$
                         r_1,\ldots,r_k,\quad s_1,\ldots,s_k.
$$

Require all pair differences among these $2k$ images to be units.
Also require

$$
                     s_\ell r_i-s_jr_h
$$

to be a unit for every $i\ne h$, $j\ne\ell$. Each gate is an
ordinary gcd with $N$. A proper gcd returns a factor. A failed gate
with gcd $N$ discards the entire batch and restarts. All subsequent
choices depend only on the published squares.

Choose separated positive integer lifts

$$
 w_i\equiv r_i-1\pmod N,\qquad q_j\equiv s_j\pmod N,
$$

for example their canonical nonnegative representatives plus $2iN$
and $2jN$, respectively. Then $w_i,q_j$ are distinct within their
lists, positive, and at most $(2k+1)N$. Put

$$
                         L=\prod_{i<h}|w_i-w_h|.
$$

The difference gates ensure $\gcd(L,N)=1$. Acquire a positive $a$
by CRT with

$$
               L\mid a,\qquad a\equiv1\pmod N,
               \qquad a>\max_jq_j,
$$

and set $d_i=1+aw_i$. These integers exceed every $q_j$ and
satisfy $d_i\equiv r_i\pmod N$. They are pairwise coprime:
a common divisor of $d_i,d_h$ is coprime to $a$, divides
$w_i-w_h$, hence divides $a$, and is therefore one.

The integer

$$
 G_0=\prod_i d_i
 \prod_{\substack{i\ne h\\j\ne\ell}}
                   |q_\ell d_i-q_jd_h|
$$

is positive and coprime to $N$. The second statement follows from
the bilinear gates and the unit seed images. Acquire a positive
$G$ with

$$
                        G_0\mid G,\qquad G\equiv1\pmod N.
$$

Use Section 3 to form $E_{ij},R_i,S_j$. Each $E_{ij}$ is a unit
modulo $N$, since

$$
                      E_{ij}\equiv s_j-r_i\pmod N.
$$

Thus the star CRT system remains compatible after adjoining
$M\equiv0\pmod N$. Take a positive representative. Its final
coefficients satisfy exactly

$$
                         A_i\equiv r_i\pmod N,
                         \qquad B_j\equiv s_j\pmod N.
$$

The construction therefore preserves every prescribed image of the
accepted batch. It does not replace a last private root by a product
of earlier roots, or impose equality of the two block products.

## 5. Actual source law and complete cost

There are at most

$$
 T=\binom{2k}{2}+k^2(k-1)^2\le2k^4
$$

gates. At either prime $\ell\mid N$, a uniform unit square is
uniform on the $(\ell-1)/2$ nonzero squares. A pair-equality gate
vanishes with probability $2/(\ell-1)$. The same is true for a
bilinear gate: after conditioning on three of its four distinct seed
images, exactly one value of the fourth square is forbidden.
Independence among the different gates is unnecessary. The union
bound gives batch failure probability at most

$$
 \frac{2T}{p-1}+\frac{2T}{q-1}
 \le\frac{4T}{\min(p,q)-1}<\frac12.
$$

Consequently a full batch passes with probability at least $1/2$;
factor exits only help the factor-or-source operation. Uniform unit
acquisition by rejection and gcd has constant expected overhead
here. Trial division, all batch failures and all gcd work are charged.

For a fixed accepted public image tuple, every one of its
$4^{2k}$ root tuples had the same probability before the gates.
The gates, coefficient lifts, generalized CRT and linear algebra
depend only on that tuple and public choices. They therefore retain
the entire uniform product fiber. Previous failed batches and
publicly recorded retry counts do not change this conclusion. The
accepted public images need not be independent or uniformly
distributed after their public gates; the conditional private-root
fibers are independent. Later public-only selection retains this
law. Private seeds, their sampling coins and private signs are not
published or used to choose coefficients.

Here are conservative bit bounds for the actual arithmetic. Write
$\ell_0=n+\log k$. The initial $w_i,q_j$ have $O(\ell_0)$ bits.
The product $L$, a suitable CRT choice of $a$, and every $d_i$
have $O(k^2\ell_0)$ bits. For example one may choose
$a=L(\tau+(2k+2)N)$, where $1\le\tau<N$ and
$L\tau\equiv1\pmod N$. Each nonzero bilinear integer has
$O(k^2\ell_0)$ bits, and there are fewer than $k^4$ of them.
Thus $G_0,G$ and every $E_{ij}$ have $O(k^6\ell_0)$ bits.
Finally $K=\prod E_{ij}$ has $O(k^8\ell_0)$ bits. The combined
CRT modulus divides $KN$, so a positive representative $M\le KN$
exists. Every final coefficient has $O(k^8\ell_0)$ bits.

Products, gcds, generalized CRT and the polynomial-size exact linear
systems of Section 2 consequently take polynomial bit work in
$k,n$. Coupled with the constant batch-success lower bound, this
is polynomial expected complete acquisition cost. No large integer
factorization, modular square-root extraction, or unbounded search
for suitable coefficient lifts is assumed.

## 6. What remains for field admission

The source acquires the dense direction $\mathbf1_A$, the common
direction, and polynomial-size integral representatives, while
retaining all $2k$ independent private roots. This improves on the
[rectangle's](dense-block-exponent-source.md) one consumed sign
direction and its fixed block size. The number of independent roots
here grows with the number of atoms.

It can feed the existing integral monic-completion interface. For
example, acquire the representative of
$b\mathbf1+\kappa\mathbf1_A$, correct its value at zero to one by
adding a multiple of $H_AH_B$, and form
$(Y+t)YH_AH_B+P$. Its root congruence at $Y=1$ is acquired because
all coefficient images are units. The numerical exponent expansion
and actual completion work remain charged. No assertion that these
completions have a usable signature, an eligible root component, or
a sufficiently frequent factor exit follows from this note.

In particular the existing exact interval/component tests can process
the output, but a useful lower bound on their admission probability
is still missing. Polynomial acquisition of the growing dense source
is not a polynomial factoring algorithm or a proved improvement of
the complete factoring exponent.

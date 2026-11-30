# The complete square-parity kernel in a quadratic field

For finitely many supplied nonzero elements of one quadratic number
field, the entire space of binary products that are global squares can
be acquired deterministically in polynomial bit work. The output is a
basis of that space together with an actual square root for every basis
product. The construction uses two rational squareclass computations,
gcd refinement, exact square tests and linear algebra over
$\mathbb F_2$. It does not enumerate the first kernel, factor integers,
compute a class group, or acquire a system of fundamental units.

This is an acquisition theorem for the supplied elements. It does not
give a probability that a source supplies a nonzero kernel. A separate
last section gives a legal modular readout when the supplied elements
already have a common public specialization with unit denominators.

## 1. Input, output and exact quadratic arithmetic

Supply integers $\tau,\nu$ for which

$$
 f(X)=X^2-\tau X+\nu,
 \qquad \Delta=\tau^2-4\nu
$$

has nonsquare discriminant over $\mathbb Q$. In particular
$\Delta\ne0$ and $f$ is irreducible. Integer square testing verifies
this condition, including the case $\Delta<0$. Put

$$
 K=\mathbb Q[\lambda],\qquad f(\lambda)=0,
 \qquad d=2\lambda-\tau,
 \qquad d^2=\Delta.
$$

Supply $k\ge1$ nonzero elements $r_i=x_i+y_i\lambda$ with rational
coordinates. All arithmetic below is in this written degree-two
basis; conjugation replaces $\lambda$ by $\tau-\lambda$. Thus

$$
 \mathrm{Tr}(x+y\lambda)=2x+\tau y,
 \qquad
 \mathrm{Nm}(x+y\lambda)=x^2+\tau xy+\nu y^2.
$$

The required space is

$$
 V=\left\{b\in\mathbb F_2^k:
       \prod_{i=1}^k r_i^{b_i}\in K^{\times2}\right\}.
$$

It is a vector space: multiplying two binary products and reducing
their exponents modulo two changes the product by an explicit square.
The output consists of a basis $b^{(1)},\ldots,b^{(r)}$ of $V$ and
nonzero $\beta_\ell\in K$ satisfying the exact equations

$$
                  \beta_\ell^2=\prod_i r_i^{b_i^{(\ell)}}.
$$

Every displayed output equation can be verified by quadratic rational
arithmetic. A zero-dimensional answer certifies that none of the
nonzero supplied binary parities is a square in this field.

## 2. Rational squareclasses without integer factorization

Here is the elementary subroutine used twice. Given nonzero rational
numbers $a_1,\ldots,a_s$, acquire a binary matrix whose kernel is
exactly

$$
 \left\{e\in\mathbb F_2^s:
                   \prod_j a_j^{e_j}\in\mathbb Q^{\times2}\right\}.
$$

Separate every sign, numerator and denominator. Keep the positive
integers greater than one as a list, with signed integer exponent
rows recording their occurrence in every $a_j$. A numerator starts
with exponent $+1$ and a denominator with exponent $-1$. Repeatedly
choose two list occurrences $A,B$ with $g=\gcd(A,B)>1$, and replace
them by

$$
                         g,\quad A/g,\quad B/g,
$$

omitting ones. If their exponent rows were $u,v$, the new rows are
$u+v,u,v$. This preserves the exact factorization of every original
rational number. Equal entries are handled by the same operation.

The potential $\sum\log_2 A$, counting list occurrences, decreases
by $\log_2g\ge1$ at every split. Therefore there are at most $W$
splits and at most $W$ current list entries, where $W$ is the total
initial numerator and denominator bit length. At termination the
bases $A_1,\ldots,A_t>1$ are pairwise coprime.

Test each $A_j$ for being an exact integer square. Drop a square
base's row and reduce every other row modulo two. Append one sign
row. This is the required matrix. Indeed, each retained nonsquare
base has a prime of odd valuation, and that prime divides no other
base. Hence its squareclass is independent of the other retained
classes; the negative sign is independently detected over
$\mathbb Q$. These primes are proof witnesses, never acquired
factors. A base such as a nonsquare composite is kept intact.

For a returned relation one can also acquire the rational square
root directly: multiply the selected rational inputs and test the
reduced positive numerator and denominator for being exact squares.
No squarefree factorization is required. The decreasing-potential
argument is the integer specialization of the more general
[gcd-free ideal refinement](gcd-free-ideal-refinement.md), but no
ideal operations are needed here.

## 3. First pass: the norm kernel and rational descent

Apply Section 2 to $n_i=\mathrm{Nm}(r_i)\ne0$. Let

$$
 W=\left\{b\in\mathbb F_2^k:
                         \prod_i n_i^{b_i}\in\mathbb Q^{\times2}\right\}.
$$

Every square in $K$ has a square rational norm, so $V\subseteq W$.
Gaussian elimination acquires a basis
$b^{(1)},\ldots,b^{(w)}$ of $W$. For each basis vector form

$$
 \gamma_j=\prod_i r_i^{b_i^{(j)}},
 \qquad \mathrm{Nm}(\gamma_j)=s_j^2,
 \qquad s_j\in\mathbb Q_{>0}.
$$

The exact rational square test acquires $s_j$. There are only $w$
such products, rather than all $2^w$ products in $W$.

For each $j$, acquire nonzero $\kappa_j\in\mathbb Q$ and
$\rho_j\in K$ with

$$
                            \gamma_j\kappa_j=\rho_j^2.
$$

If $\gamma_j$ is rational, set
$\kappa_j=\rho_j=\gamma_j$. Otherwise set

$$
 \kappa_j=\mathrm{Tr}(\gamma_j)+2s_j,
 \qquad \rho_j=\gamma_j+s_j.
$$

The quadratic equation of $\gamma_j$ gives the asserted identity.
Neither quantity is zero: $\rho_j=0$ would make $\gamma_j$ rational,
and the identity then excludes $\kappa_j=0$. Equivalently,
$\mathrm{Tr}(\gamma_j)=-2s_j$ and
$\mathrm{Nm}(\gamma_j)=s_j^2$ would force
$(\gamma_j+s_j)^2=0$ in the field. Handling the rational branch
explicitly avoids any inference from a zero trace expression.

Thus every remaining squareclass is represented by a supplied
rational number $\kappa_j$. The norm test has not by itself declared
any $\gamma_j$ to be a square.

## 4. Second pass: the entire kernel and binary certificates

For a nonzero rational $a$,

$$
 a\in K^{\times2}
 \quad\Longleftrightarrow\quad
 a\in\mathbb Q^{\times2}
 \ \text{or}\ a\Delta\in\mathbb Q^{\times2}.
$$

To prove this, write a proposed root as $x+yd$ with rational $x,y$.
The irrational coefficient of its square is $2xy$, so $xy=0$.
The alternatives are $a=x^2$ or $a=\Delta y^2$; in the second
case $a\Delta=(\Delta y)^2$. Both converses are immediate.
The nonsquareness of $\Delta$ is essential.

Run Section 2 on the $w+1$ rational numbers

$$
                         \kappa_1,\ldots,\kappa_w,\Delta.
$$

Acquire a basis of its kernel $Z\subseteq\mathbb F_2^{w+1}$.
For each basis vector $(e_1,\ldots,e_w,f)$, form

$$
 K_e=\prod_j\kappa_j^{e_j},\qquad
 q_e^2=K_e\Delta^f,\qquad q_e\in\mathbb Q_{>0}.
$$

The square test acquires $q_e$. Define

$$
 \widetilde\beta_e=
          \frac{\left(\prod_j\rho_j^{e_j}\right)d^f}{q_e}.
$$

Then $\widetilde\beta_e^2=\prod_j\gamma_j^{e_j}$. This product
has integer exponents

$$
 a_i=\sum_j e_j b_i^{(j)},\qquad
 b_i=a_i\bmod2,\qquad
 z_i=\lfloor a_i/2\rfloor.
$$

Acquire the correction $c_e=\prod_i r_i^{z_i}$ and output

$$
                 \beta_e=\widetilde\beta_e/c_e,
                 \qquad \beta_e^2=\prod_i r_i^{b_i}.
$$

This correction matters: ordinary multiplication of selected norm
basis products is not literally the product indexed by their XOR.
The largest numerical exponent used here is at most $w$.

The map from $Z$ to the resulting binary vector $b$ is injective.
If $b=0$, independence of the first basis gives $e=0$; then
$\Delta^f$ being rational-square forces $f=0$. Its image is
exactly $V$. To see surjectivity, express any $b\in V\subseteq W$
uniquely in the first basis. Its corresponding product of the
$\gamma_j$ differs from $\prod_i r_i^{b_i}$ by a square. The
identities $\gamma_j\kappa_j=\rho_j^2$ show that this product
is a square precisely when $K_e$ is a square in $K$. The rational
criterion above supplies the required $f$, which is unique.

Consequently the projected basis of $Z$ is already a basis of
$V$, with the exact binary certificates just constructed. This is
a complete decision and certificate algorithm even when $w$ grows
with the input. It has no exponential subset-search step.

## 5. Polynomial bit cost, including all certificates

Let $B$ be the total binary input length of $\tau,\nu$ and all
rational coordinates, together with the list length. Work with
reduced rational numbers after every operation. Quadratic products
use $\lambda^2=\tau\lambda-\nu$; inverses use conjugation divided
by the nonzero rational norm.

A product of at most $k$ input elements has coordinate bit lengths
$O(kB)$. This follows by clearing their rational denominators and
iterating the degree-two multiplication rule: each step adds the
input coefficient lengths, an $O(B)$ field-parameter contribution,
and a constant addition overhead. Thus all $\gamma_j,s_j,\kappa_j$
and $\rho_j$ have $O(kB)$ bits. The total written rational input
to the second pass is $O(k^2B)$ bits. The first pass is no larger
than this bound.

For a rational refinement with total input length $W$, there are
at most $W$ splits and $W$ list entries. A naive rescan of all
pairs after each split makes $O(W^3)$ gcd tests. Every list entry
has at most $W$ bits. At most $W$ exponent-row additions give
the crude entry bound $2^{O(W)}$, hence still $O(W)$ bits per
entry. Schoolbook integer arithmetic, exact square testing, matrix
construction and binary Gaussian elimination therefore all take
polynomial bit work. Even allowing $O(W^3)$ work for each gcd
test gives the conservative refinement bound $O((1+W)^6)$.

For every output basis vector, the products defining $q_e$,
$\widetilde\beta_e$ and $c_e$ have coordinate lengths
$O(k^2B)$: at most $k$ factors of $O(kB)$ bits occur, and the
XOR correction uses exponents at most $k$. There are at most $k$
output vectors. Binary powering, exact rational square roots and
their final verification are again polynomial, with these expanded
heights charged. The conservative bound

$$
                         O\bigl((1+k^2B)^6\bigr)
$$

already bounds the complete two-pass computation using elementary
arithmetic. The exponent is only an implementation bound; no
optimization of it is needed for the acquisition conclusion.
The output and every intermediate integer have polynomial binary
length. Neither a list of prime factors nor an enumeration of
$2^w$ elements is hidden in this accounting.

## 6. A legal modular square-root readout

The kernel theorem itself has no modulus or source-law hypothesis.
For its factoring application additionally supply an odd modulus
$N$, a residue $L$ with $f(L)=0\pmod N$, and actual expressions

$$
 r_i=\frac{P_i(\lambda)}{S_i(\lambda)},
 \qquad P_i,S_i\in\mathbb Z[X],
 \qquad \gcd(S_i(L),N)=1.
$$

Require the evaluated images $R_i=P_i(L)/S_i(L)$ to be units,
and acquire the further inverse

$$
                         \gcd(2L-\tau,N)=1.
$$

These are explicit gcd tests. A proper gcd is a factor exit. A
full gcd does not authorize an inverse; it lies outside this
readout branch. No norm-unit condition on $S_i(\lambda)$ is
needed, only the displayed evaluated unit condition.

Take one exact output $\beta^2=\gamma=\prod_i r_i^{b_i}$.
The supplied expressions give

$$
 \gamma=P(\lambda)/S(\lambda),
 \quad P=\prod_iP_i^{b_i},
 \quad S=\prod_iS_i^{b_i},
 \quad S(L)\text{ a unit}.
$$

The algorithm's original formula for $\beta$ might have rational
denominators that are nonunits modulo $N$. Do not invert those
denominators. Instead put $\alpha=S(\lambda)\beta$. Then
$\alpha^2=P(\lambda)S(\lambda)$ is an algebraic integer, so
$\alpha$ is integral by transitivity of integrality. In particular

$$
                 u=\mathrm{Tr}(\alpha),\qquad
                 v=\mathrm{Tr}(\lambda\alpha)
$$

are integers. They are computed by the explicit quadratic trace
formula from the acquired rational coordinates; their integrality
is proved, not assumed from numerical approximations.

For every $\alpha\in K$, direct expansion in the basis
$1,\lambda$ gives

$$
              (2\lambda-\tau)\alpha
                     =u\lambda+v-\tau u.
$$

Hence $\beta$ actually belongs to the localization of
$\mathbb Z[\lambda]$ in which $(2\lambda-\tau)S(\lambda)$
is inverted. The common evaluation map is legal there and gives
the public root

$$
 d_\beta=
 \frac{uL+v-\tau u}{(2L-\tau)S(L)}\pmod N,
 \qquad d_\beta^2=\prod_iR_i^{b_i}.
$$

Verify the final square equation. All the integer polynomial
products, reductions, traces, gcds and inverses have polynomial
bit cost in the expanded supplied expressions and the output
coordinates. No maximal order, local root extraction, or
unverified modular division is used.

If $N=pq$ is a distinct odd semiprime and the saved roots of the
$R_i$ are independent uniform choices on their complete fibers
conditional on the entire public transcript, each nonzero output
parity gives a proper factor with probability $1/2$. Acquiring
all $r$ independent parity roots before private comparisons gives
batch success $1-2^{-r}$: the relative local sign map has rank
$r$ over $\mathbb F_2$. This is conditional readout, not a lower
bound on how often $r>0$. Public source gates and certificate
selection must preserve the stated saved-root law.

The cycle source's common quadratic lift is one possible supplier
of this input, but its construction, gates and square-kernel
frequency are separate from the complete algebraic algorithm
proved here.

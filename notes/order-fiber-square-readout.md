# Square-root readout through finite order fibers

Several acquired global square roots can be read modulo an odd
semiprime without requiring a unit derivative at the public root.
The algorithm constructs their generated integral order, forms exact
quotient ideals, and detects unequal dimensions at the two unknown
prime factors. It never chooses a homomorphism extending the public
root map in advance.

After acquiring a common initial fiber dimension $a_0\le d$, the
probability of failure after $k$ independent private-root coordinates
is at most $a_0/2^k$. In particular, $\lceil\log_2(2a_0)\rceil$
coordinates suffice for factor probability at least one half. Acquiring
those global roots is a genuine input cost and source condition.
The [finite Lean companion](order-fiber-potential-formalization.md)
checks the literal branch potential, its four-sign sum bound and the
rational normalization by four. Order acquisition, residue-ring
decomposition, probability, iteration and complexity are ordinary
mathematics; no numerical experiment is used.

## 1. Actual input and the private-root law

Let $N=pq$ be a product of distinct odd primes. Supply a monic
irreducible $F\in\mathbb Z[Y]$ of degree $d\ge1$ with
$F(1)\equiv0\pmod N$, and put $K=\mathbb Q(\alpha)$ with
$F(\alpha)=0$. Supply rational power-basis coordinates of
$\beta_1,\ldots,\beta_k\in K$ and integer polynomials $A_i$,
with verified identities

$$
                         \beta_i^2=A_i(\alpha).
$$

Each $\beta_i$ is an algebraic integer: $\alpha$ is integral,
$A_i(\alpha)$ is integral, and $\beta_i$ satisfies a monic quadratic
over the integral ring. No global-unit assumption is needed.

The private inputs are units $X_i\bmod N$ with

$$
                 X_i^2\equiv A_i(1)=R_i\pmod N,
                 \qquad R_i\in(\mathbb Z/N\mathbb Z)^\times.
$$

Conditional on all public preparation, their $p$-signs and $q$-signs
must form two independent uniform vectors in $\{\pm1\}^k$.
One valid acquisition is to take $k$ original independent unit seeds.
More generally, from independent original seeds $x_1,\ldots,x_m$
and their exposed squares, use

$$
                         X_i=\prod_{j=1}^m x_j^{e_{ij}}
$$

for publicly acquired integer rows whose reductions modulo two are
linearly independent. Require $A_i(1)$ to equal the corresponding
public monomial image. Full row rank over $\mathbb F_2$ maps each
prime's original uniform sign vector onto a uniform vector of length
$k$; CRT gives independence between the two prime vectors. This is
the same actual private-parity law used by the existing
[square-correction readout](catalogue-square-correction.md).

The polynomials, roots, exponent rows, and their ordering are fixed
using only public data before private comparisons begin. They may
depend on all exposed square images. They may not be selected from
the unspent private signs or from previous private readouts on the
same batch. The algorithm below uses each selected coordinate once.

No assumption on $F'(1)$, on the discriminant modulo $N$, or on
reducedness of the residue algebra is imposed.

## 2. Acquire the actual generated order

Construct

$$
                 \mathcal O=\mathbb Z[\alpha,\beta_1,\ldots,\beta_k]
                     \subset K.
$$

This is a rank-$d$ order with a polynomial-size integer basis and
multiplication table, acquired without computing a maximal order or
factoring the discriminant. Here and below, polynomial size includes
the expanded defining polynomial and the supplied root coordinates.

For completeness, let $\mathcal A=\mathbb Z[\alpha]$ and let
$D=|\mathrm{disc}(F)|\ge1$. For any algebraic integer $\gamma\in K$,
write its coordinates in the basis $1,\alpha,\ldots,\alpha^{d-1}$.
The equations

$$
 \sum_{j=0}^{d-1}\mathrm{Tr}(\alpha^{i+j})\gamma_j
                      =\mathrm{Tr}(\alpha^i\gamma),
                      \qquad 0\le i<d,
$$

have integer right-hand sides. The trace matrix has determinant
$\mathrm{disc}(F)\ne0$. Its integer adjugate therefore proves

$$
                           D\gamma\in\mathcal A.
$$

The discriminant and its bit length are acquired by the polynomial
resultant determinant; its size is polynomial in the expanded input.
This is an ambient denominator bound, not a request to factor $D$.

Start with the lattice $\Lambda_0=\mathcal A$ and repeatedly replace
the current lattice by the integer span of

$$
               \Lambda,\quad \alpha\Lambda,\quad
               \beta_1\Lambda,\ldots,\beta_k\Lambda.
$$

Use Hermite normal form to acquire a basis after each replacement.
All generated elements are integral, so every intermediate lattice
lies between $\mathcal A$ and $D^{-1}\mathcal A$. A strict enlargement
increases the index over $\mathcal A$ by a factor at least two, while
that index is at most $D^d$. Thus at most
$\lfloor d\log_2D\rfloor$ strict enlargements occur. One further
pass verifies stability. Stability under the generators, together
with $1\in\Lambda$, proves that the resulting lattice is exactly
$\mathcal O$.

Scale all coordinates by $D$. The resulting full lattices are integer
sublattices of $\mathbb Z^d$ containing $D\mathbb Z^d$; their Hermite
bases have polynomial bit length. Products are computed with the
supplied rational multiplication matrices and are integral in these
scaled coordinates by the preceding containment. The
[Kannan--Bachem algorithms](https://epubs.siam.org/doi/10.1137/0208040)
bound both the number of operations and all intermediate bit lengths
polynomially. Finally multiply pairs of acquired order-basis elements
and solve for their coordinates in that basis. Closure makes those
coordinates integers and gives the actual multiplication table.

This avoids enumeration of the $2^k$ subset products of the roots.
It does not make their prior acquisition free. The ordinary
[integral-exponent kernel](integral-exponent-period-kernel.md) uses
related order-coordinate normal-form operations; its conductor and
unit-period hypotheses are not hypotheses of this construction.

## 3. Exact quotient indices reveal unequal prime dimensions

Every ideal below contains $N\mathcal O$. Given its generators,
form the integer column matrix of their products with an order
basis and compute a full lattice basis by Hermite normal form.
For example, the initial ideal is

$$
                      I_0=N\mathcal O+(\alpha-1)\mathcal O.
$$

Its column presentation consists of $N$ times the identity and the
actual multiplication matrix of $\alpha-1$. Its quotient has finite
cardinality

$$
                 J(I)=|\mathcal O/I|=p^{a_p}q^{a_q},
                 \qquad 0\le a_p,a_q\le d.
$$

Indeed CRT decomposes it into its $p$- and $q$-algebras, whose additive
groups have the displayed dimensions. The absolute determinant of
the acquired Hermite basis gives $J(I)$ exactly; its binary length
is at most $d\log_2N+1$.

There is an elementary dimension-or-factor operation. Divide $J(I)$
by $N$ repeatedly while the division is exact. If the remaining
integer is larger than one, its gcd with $N$ is a proper factor:
it is a positive power of exactly one of $p,q$. If the remainder
is one, the number $a$ of divisions proves

$$
                              a_p=a_q=a.
$$

This takes at most $d$ divisions. It uses no prime factorization or
discrete logarithm. It detects unequal dimensions even when both
prime fibers are nonzero.

For $I_0$, both prime fibers are nonzero. Multiplication by
$\alpha-1$ on any order basis has determinant

$$
                   \mathrm{Norm}_{K/\mathbb Q}(\alpha-1)
                                =(-1)^dF(1).
$$

It is singular modulo both $p$ and $q$, so each cokernel
$\mathcal O/(p,\alpha-1)$ and $\mathcal O/(q,\alpha-1)$ has positive
dimension. Consequently the initial index operation either factors
$N$ or acquires a common integer $1\le a_0\le d$.

If $a_0=1$, there is also a direct public readout. The quotient
$\mathcal O/I_0$ has cardinality $N$ and has nonzero fibers at both
primes, so its characteristic is $N$. The natural unital map
$\mathbb Z/N\mathbb Z\to\mathcal O/I_0$ is therefore injective and,
by equal cardinalities, an isomorphism. For each acquired $\beta_i$,
solve the integer lattice equation

$$
                         \beta_i-u_i\cdot1\in I_0.
$$

Hermite normal form with multiplier matrices acquires $u_i$, which
is unique modulo $N$: append the coordinate column of $1$ to an
ideal basis and express the coordinate vector of $\beta_i$ in that
integer span. Thus $u_i^2\equiv R_i\pmod N$ is an actual public
root, even if $F'(1)$ is not a unit. Comparing it with one saved
private root has the usual factor probability one half. The
algorithm does not search through the $N$ possible scalars.

## 4. Adaptive constraints without resampling

Maintain an ideal $I\supset I_0$ whose two residue fibers have the
same positive dimension $a$. For the next unused private root $X_i$,
compute the candidate ideal

$$
                              I'=I+(\beta_i-X_i)\mathcal O.
$$

Its presentation uses the current ideal basis and the multiplication
matrix of $\beta_i-X_i$. Apply the index operation from the preceding
section.

- Unequal dimensions give a proper factor; stop.
- Equal positive dimension $a'$ gives the new state $I=I'$.
- Equal zero dimensions give $I'=\mathcal O$; keep the old ideal $I$
  and its dimension $a$ instead.

The last branch is an exact opposite-sign operation, not a fresh draw.
In the current quotient ring $\mathcal O/I$,

$$
                    (\beta_i-X_i)(\beta_i+X_i)=0,
$$

because $\alpha=1$ and $N=0$ there. Also $2X_i$ is a unit.
Thus the two principal ideals are comaximal, and the quotient splits
as the product of the two sign quotients. If the first quotient is
zero, the second is the entire previous ring. Equivalently,
$\beta_i-X_i$ is a unit and its product with $\beta_i+X_i$ is zero,
so $\beta_i+X_i=0$ already. Adding the opposite constraint would
not change $I$. Keeping $I$ therefore implements it without a second
Hermite computation or any resampling.

The same decomposition holds in each prime fiber. Nilpotents inside
a sign component do not affect the decomposition or the additive
dimension. No factorization of the residue algebra is performed.

## 5. Four outcomes halve the failure potential

Condition on all public data and the complete past readout history,
with no factor yet returned. The current two fibers have common
dimension $a\ge1$. Fix reference square roots of $R_i$ in
$\mathbb F_p,\mathbb F_q$ for this proof only. Let the two sign-child
dimensions at $p$ be $b,a-b$, and at $q$ be $c,a-c$.
The comaximal decompositions prove these sums, with
$0\le b,c\le a$.

The next unused private signs are independent fair bits even after
conditioning on the past. The four dimension pairs therefore have
probability one quarter each:

$$
                 (b,c),\quad(b,a-c),\quad(a-b,c),\quad(a-b,a-c).
$$

Give a factor-producing outcome potential zero. For equal positive
dimensions use that common dimension. For equal zero dimensions use
$a$, since the algorithm keeps the old ideal. There are four cases.

- If the unordered profiles $\{b,a-b\}$ and $\{c,a-c\}$ differ,
  no dimensions match, and every outcome factors.
- If both profiles are balanced, all four outcomes retain dimension
  $a/2$.
- If the equal profile is unbalanced with two positive entries,
  two outcomes factor; the two matching outcomes contribute total
  $(b+(a-b))/4=a/4$ to expected potential.
- For the equal profile $\{0,a\}$, the mixed outcomes factor;
  the two matching outcomes each retain dimension $a$, the zero
  case by the opposite-sign rule. Expected potential is $a/2$.

Thus, in every reached history,

$$
       \mathbb E[\text{next potential}\mid\text{history}]
                                   \le\frac a2.
$$

Let $Z_j$ be the retained common dimension after $j$ coordinates,
and set $Z_j=0$ once a factor is found. Conditional expectation gives
$\mathbb E Z_k\le a_0/2^k$. On every failure branch $Z_k$ is a
positive integer. Consequently

$$
 \Pr(\text{no factor after }k\text{ coordinates}\mid\text{public data})
       \le\min\left(1,\frac{a_0}{2^k}\right).
$$

The initial unequal-dimension exit is already a success. If it does
not occur, the displayed bound applies to the acquired $a_0$.
There is no constant ceiling on the success bound: additional
independent coordinates reduce failure by further powers of two.
In particular, $k\ge\lceil\log_2a_0\rceil+c$ gives failure at most
$2^{-c}$ for every integer $c\ge0$.

All dependence created by earlier quotient decisions is included in
the conditioning. Independence is used only for the next unspent
private coordinate, whose public identity and ordering were already
fixed. An arbitrary sequence of newly chosen, parity-dependent roots
would not satisfy that premise.

## 6. Complete cost and the remaining source condition

Order construction has the polynomial bound proved above. Every
readout step uses an integer lattice matrix with $d$ rows and at most
$2d$ columns: the current ideal basis and one multiplication matrix.
The initial presentation has the same size. Preserve the current
ideal's integer basis, or the initial $N$ times identity columns.
Since that preserved ideal contains $N\mathcal O$, only the newly
appended multiplication columns may be reduced modulo $N$ without
changing their combined integer span. Quotient indices have at most
$d\log_2N+1$ bits, and
their dimension tests require at most $d$ divisions and one gcd.
There are at most $k$ private steps.

Public exponent-row evaluation uses modular binary powering, including
unit inverses for negative exponents; its cost is polynomial in the
given exponent bit lengths. Testing the parity-row rank is ordinary
binary linear algebra. Together these operations have polynomial bit
cost in the entire expanded input: $d,k,m$, the defining and square-value
polynomials, the acquired rational root coordinates, the exponent rows,
and $\log N$. No discriminant factorization, maximal order, finite-field
factorization or $2^k$ enumeration is hidden in the bound.

This is a readout theorem for already acquired global roots. The existing
[exact global square reader](canonical-global-square-readout.md) can
acquire roots of successful tests with its charged algebraic cost, but
does not guarantee enough independent successes. If a complete public
proposal reaches

$$
                         k\ge\lceil\log_2(2a_0)\rceil
$$

with probability at least $\rho>0$, and its complete mean work is at
most $\mu$, then fresh-batch repetition costs at most $2\mu/\rho$ in
expectation. All failed square tests, order construction, quotient work,
and initial factor exits are included. Uniform versions of these bounds
conditional on reached histories suffice; independence between cost and
success is unnecessary. Earlier factor exits only improve the bound.

Unlike the previous derivative gate, this reader remains applicable
when $F'(1)$ vanishes modulo both primes. It resolves the finite ambiguity
of extending the public map by enough independent private-root choices,
instead of dividing by an unavailable derivative. The missing arithmetic
condition is the acquisition rate of enough global roots in a common
polynomial-size field or order. The theorem does not infer that rate from
the number of available public directions or from local square tests.

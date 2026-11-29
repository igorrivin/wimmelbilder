# Generic independence of the paired squareclasses

The paired candidates of the
[two-reference source](reference-power-gate.md) are independent
squareclasses over its one-parameter generic root field, even after
extending the constant field to an algebraic closure. Consequently no
rational-function identity in the completion parameter supplies a
nonempty global square product.

This is a structural statement about a generic family. It does not
determine the global square kernel at the actual integer parameter,
or its probability under the original public square-image law.

The [finite companion](generic-square-obstruction-formalization.md)
checks prime division, strict polynomial-degree descent, and the
resulting obstruction for actual polynomial fractions. Generic-field
identification, geometric independence, all specialized norm tests and
their costs remain ordinary arguments below.

The later [ratio representation](ratio-square-specializations.md)
preserves these square events and lowers the parameter-degree bound
from $4|J|$ to $2|J|$. For a single pair it also removes the
proper-subfield repeated-power case at every acquired specialization.

## 1. The generic root field is a rational function field

Fix the actual source integers $N,C_1,\ldots,C_s$, with distinct
nonzero $C_i$, $s=2k+1$, and $r\in\{1,2\}$. Put

$$
 \begin{gathered}
 L(Y)=Y+N,\qquad q_i(Y)=Y^2+C_iY-1,\qquad
 H(Y)=\prod_{i=1}^s q_i(Y),\\
 P(Y)=L(Y)^{2r}H(Y),\qquad
 F_T(Y)=2+P(Y)(Y+T),\qquad d=2s+2r+1.
 \end{gathered}
$$

Here $T$ is transcendental; the fixed source parameter $t$ is not
being treated as independent random data.

View $F_T$ as a polynomial in $T$ over $\mathbb Q[Y]$. Its two
coefficients are $P$ and $2+YP$, whose gcd is one. Over
$\mathbb Q(Y)$ it has degree one in $T$, so Gauss's lemma proves
irreducibility in $\mathbb Q[Y,T]$. It is monic in $Y$ and therefore
primitive over $\mathbb Q[T]$. A second application of Gauss's lemma
proves irreducibility in $\mathbb Q(T)[Y]$.

In the generic root field, the equation gives

$$
                T=-Y-\frac{2}{P(Y)}.
$$

This identifies that field with $\mathbb Q(Y)$, with the specified
embedding of $\mathbb Q(T)$. More explicitly, the displayed rational
function is nonconstant: at infinity it has a simple pole with
leading term $-Y$. It is therefore transcendental over $\mathbb Q$.
Substitution defines an embedding of $\mathbb Q(T)$ into
$\mathbb Q(Y)$, sends $F_T(Y)$ to zero, and induces an injective map
from the irreducible degree-$d$ quotient. Its image contains $Y$
and the constants, so it is all of $\mathbb Q(Y)$.

Every step also holds over $\overline{\mathbb Q}$: the gcd is still
one, the polynomial is still linear and primitive in $T$, and the
same nonconstant rational function defines the base-field embedding.

## 2. The pair classes are geometrically independent

In the generic root field the candidates are

$$
                    A_j=\frac{q_{2j}(Y)q_{2j+1}(Y)}{L(Y)^4},
                       \qquad 1\le j\le k.
$$

For a nonempty subset $J\subseteq\{1,\ldots,k\}$ write

$$
              Q_J(Y)=\prod_{j\in J}q_{2j}(Y)q_{2j+1}(Y),
                       \qquad m=|J|.
$$

Each $q_i$ is irreducible over $\mathbb Q$. A rational root of a
monic integer polynomial with constant term $-1$ would be $1$ or
$-1$; either would force $C_i=0$. Also, distinct $q_i,q_l$ are
coprime: a common root would satisfy $(C_i-C_l)Y=0$, while their
constant terms exclude $Y=0$.

For $j\in J$, the valuation at the prime polynomial $q_{2j}$ of
$Q_J$ is exactly one. A square in $\mathbb Q(Y)$ has even valuation
at every prime polynomial. Thus $Q_J$ is not a square. The
denominator $L^{4m}$ of $\prod_{j\in J}A_j$ is itself a square,
so that product is not a square either. Hence

$$
      \dim_{\mathbb F_2}
      \langle[A_1],\ldots,[A_k]\rangle_{\mathbb Q(Y)^\times/
                    \mathbb Q(Y)^{\times2}}=k.
$$

For the geometric statement, each $q_i$ has two distinct roots,
since $C_i^2+4\ne0$. These roots are disjoint between distinct
quadratics by the same subtraction argument. At a root of
$q_{2j}$, $Q_J$ has a simple zero. It is therefore still nonsquare
in $\overline{\mathbb Q}(Y)$. This proves independence after extending
the constants as well.

In particular, adjoining all paired square roots to the generic
root field gives degree $2^k$. No nonempty parity product has a
generic square-root formula in that field. This does not exclude
square roots appearing after specialization.

## 3. An exact certificate and degree obstruction at a specialization

Fix an integer $t$ such that $F_t$ is irreducible, and put
$K_t=\mathbb Q(\alpha)$ with $F_t(\alpha)=0$. The actual source
supplies this irreducibility by its shifted Eisenstein certificate.
Since $F_t(-N)=2$, the element $L(\alpha)$ is nonzero.

For a nonempty $J$ the following are equivalent:

$$
 \begin{split}
 &\prod_{j\in J}A_j(\alpha)\text{ is a square in }K_t;\\
 &\text{there is }B\in\mathbb Q[Y],\quad\deg B<d,\quad
                  F_t\mid B^2-Q_J\text{ in }\mathbb Q[Y].
 \end{split}
$$

Indeed, multiply a proposed square root of the first product by
$L(\alpha)^{2m}$ to obtain a square root of $Q_J(\alpha)$, and
write that element in the rational power basis of degree less than
$d$. The converse divides the resulting root by
$L(\alpha)^{2m}$. Minimal-polynomial division gives the displayed
divisibility in either direction.

The polynomial $Q_J$ is squarefree and nonconstant, so
$B^2-Q_J$ cannot be the zero polynomial. Moreover,

$$
                       \deg Q_J=4m\le4k<d.
$$

Divisibility by $F_t$ therefore forces

$$
                       2\deg B\ge d,\qquad
                       \deg B\ge\lceil d/2\rceil.
$$

For reference power two this lower bound is $2k+3$, and for power
four it is $2k+4$. It concerns the representative of the root of
$Q_J$, after clearing the even power of $L$; it is not a lower
bound on every possible coordinate representation of the original
normalized root.

This certificate is acquired or rejected by the existing exact
number-field square test. Each $Q_J$ has degree at most $4k$ and
polynomial coefficient height in the expanded source, so its
construction and the query have polynomial bit cost. The necessary
degree is still linear in $k$: the obstruction supplies no
superpolynomial cost bound and no upper bound on square-hit
probability.

## 4. A low-parameter-degree norm certificate

For the actual source, $N$ is odd and every $C_i$ is even. Its
literal unit compiler works over the finite free ring
$\mathbb Z[T,Y]/(F_T)$: the polynomial
$(q_i-L^2)/2$ is integral, and the same inverse identity represents
$q_i/L^2$ by an integral polynomial in this quotient. Consequently
$A_J=Q_J/L^{4m}$ is also represented by an integral polynomial there.

Define the two-variable polynomial

$$
 \mathcal R_J(T,Z)=
   16^{-m}\,\mathrm{Res}_Y
       \bigl(F_T(Y),\,L(Y)^{4m}Z^2-Q_J(Y)\bigr).
$$

The monic defining polynomial has $\mathrm{Norm}(L)=-2$, because
$d$ is odd and $F_T(-N)=2$. Multiplicativity of the norm therefore
identifies this normalized resultant with

$$
                         \mathrm{Norm}(Z^2-A_J).
$$

The integral multiplication matrix of $A_J$ proves
$\mathcal R_J\in\mathbb Z[T,Z]$, monic of degree $2d$ in $Z$.
The usual resultant degree bound gives
$\deg_T\mathcal R_J\le4m$: the first input is linear in $T$ and
the second has $Y$-degree $4m$ and is independent of $T$.
The normalization by $16^m$ is thus exact coefficientwise; it is
not an unchecked denominator.

This polynomial gives a complete square test at every supplied
irreducible specialization of odd degree. Put
$A=A_J(\alpha)\ne0$, $E=\mathbb Q(A)$,
$f=[E:\mathbb Q]$, and $e=[K_t:E]$. Both $e$ and $f$ are odd.

If $A$ is nonsquare in $E$, it remains nonsquare in $K_t$:
otherwise the quadratic extension $E(\sqrt A)$ would be contained
in an extension of odd degree $e$. Moreover
$\mathbb Q(\sqrt A)=E(\sqrt A)$, of degree $2f$, because
$A=(\sqrt A)^2$. Hence $\mathcal R_J(t,Z)$ is the $e$th power
of one monic irreducible polynomial of even degree $2f$.

If $A=\beta^2$ in $K_t$, the same odd-degree argument puts
$\beta$ in $E$. Then $\mathbb Q(\beta)=E$, since
$\mathbb Q(A)\subseteq\mathbb Q(\beta)\subseteq E$.
Let $P(Z)$ be the monic minimal polynomial of $\beta$, of odd
degree $f$. In this case

$$
              \mathcal R_J(t,Z)
                 =\bigl(P(Z)(-1)^fP(-Z)\bigr)^e.
$$

The two monic irreducible factors are distinct: a nonzero
odd-cardinality set of conjugates cannot be invariant under negation.
Thus the exact specialization criterion is

$$
 \begin{split}
 A\in K_t^{\times2}
 &\ \Longleftrightarrow\
 \mathcal R_J(t,Z)\text{ has two distinct irreducible factors
 over }\mathbb Q\\
 &\ \Longleftrightarrow\
 \mathcal R_J(t,Z)\text{ has an irreducible factor of odd degree}.
 \end{split}
$$

Counting distinct factors matters. In the nonsquare case the
polynomial can already be a nontrivial power of its single factor;
ordinary reducibility alone is not the correct general test.

The rational factorization also acquires the global root. Choose one
monic odd-degree factor and write

$$
                   P(Z)=P_0(Z^2)+ZP_1(Z^2).
$$

Its odd leading degree makes $P_1$ nonzero, with
$\deg P_1=(f-1)/2<f$. Since the minimal polynomial of $A$ has
degree $f$, $P_1(A)\ne0$. The two-factor identity gives
$P_0(A)^2=A P_1(A)^2$, so the actual field element

$$
                         \beta=-\frac{P_0(A)}{P_1(A)}
$$

is a square root of $A$. It is acquired by one field inversion.
The existing derivative-multiplier readout applies to this root;
a second number-field polynomial factorization is unnecessary.

All operations are polynomial in the supplied expanded source and
one selected parity vector: form the products and a Sylvester
determinant, perform exact rational-polynomial factorization, and
reduce and invert in the acquired field. The determinant matrix and
both resulting degrees are polynomial in $d,k$; intermediate
coefficient heights have polynomial bounds. The denominator
$16^m$ has $O(m)$ bits and is divided exactly. No integer
factorization, maximal-order computation or exponential parity
enumeration is part of this one-query certificate.

This test is for a supplied $t$. The degree bound in $T$ does not
acquire every exceptional integer parameter, nor prove that the
rational factorization pattern has a favorable frequency on the
actual source.


## 5. What does and does not specialize

The generic proof rules out a universal rational expression in
$T,Y$ whose image is a square root for a fixed nonempty parity
product. It also gives a precise finite consequence for any one
fixed proposed expression. Suppose $U,V\in\mathbb Q[T,Y]$, the
image of $V$ is nonzero in the generic root field, and $U/V$ is
proposed as a root of $Q_J$. Monic division in $Y$ gives

$$
               R(T,Y)=\mathrm{rem}_{F_T}(U^2-Q_JV^2).
$$

Generic independence proves $R\ne0$. At any specialization where
$F_t$ is irreducible, $V(t,\alpha)\ne0$, and the proposed expression
is a root, every coefficient of $R(t,Y)$ must vanish. A nonzero
coefficient of $R$ is a nonzero polynomial in $T$, so only finitely
many rational $t$ can work for this fixed expression. The obstruction
polynomial is acquired by exact monic division; its degree and
height are charged in the supplied expanded $U,V,F_T$.
This statement does not bound roots produced by arbitrary different
expressions at different specializations.

In the actual source, $C_i$ depend on the exposed squares, and the
canonical odd $0<t<2N$ is determined by the same public images.
For fixed $N,C_i$ this gives one prescribed short value of $t$,
rather than a generic value or an independent sample. Allowing
$t$ to vary through its compatible progression changes the source
policy and its real-sign guards. No such change is inferred here.

Thus generic independence does not imply $c_*=k$ for the acquired
field, does not prove that the source usually has zero kernel, and
does not prove a useful exceptional-square rate. No quantitative
Hilbert irreducibility estimate or density assertion is invoked.
The [finite local-character filter](local-square-character-filter.md)
still supplies valid per-field lower bounds on the actual rank,
and the [global square reader](canonical-global-square-readout.md)
still supplies exact per-query decisions. The missing estimate is
about the actual specialization law.

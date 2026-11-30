# Three complete seeds remove the cubic signature gate

Three acquired norm-one global units in one cubic field admit an
exact odd-coefficient relation in deterministic polynomial bit work,
regardless of the field's signature. An elementary logarithmic
separation and exact collision search acquire the relation; neither
a fundamental unit nor a general multiplicative-relation oracle is
needed. With three complete saved-root fibers and one common modular
map, the relation gives a factor with conditional probability $1/2$.

The [full-size prime source](full-size-prime-seed-source.md) pays for
three such seeds and their shared prime denominator. Four supplied
point anchors can carry them into a common cubic. The construction
below decides and acquires that common cubic in polynomial bit work,
using a single maximal target and no signature test. It does not
prove a useful frequency for its integral interpolation event.

## 1. Explicit field inputs and a uniform height bound

Supply an irreducible cubic defining $K$, exact coordinates for
$\eta_1,\eta_2,\eta_3\in K$, and their norm-one global-unit claims.
The claims have direct polynomial-time certificates: compute the
three characteristic polynomials of multiplication on $K$ and
verify that each is monic integral with constant coefficient $-1$.
This proves integrality, norm one, and an explicit polynomial
inverse by its constant-term equation. It also admits $\eta_i=1$.

Let $C\ge1$ be the largest absolute coefficient in these actual
characteristic polynomials, and acquire the integers

$$
                 B=\mathrm{bitlength}(1+C),\qquad
                 E=8192B^2.
$$

The inverse characteristic polynomials have the same coefficient
bound. The elementary Cauchy root bound, applied in both directions,
therefore gives for every embedding $\sigma:K\longrightarrow\mathbb C$

$$
 (1+C)^{-1}\le|\sigma(\eta_i)|\le1+C,\qquad
                         |\log|\sigma(\eta_i)||\le B.
$$

All certificates, inverses and bounds use exact rational arithmetic
in the supplied cubic basis. Their cost is polynomial in the written
input length. Numerical embeddings and logarithms occur only in the
proof below, not in the algorithm.

## 2. Uniform separation in a two-dimensional logarithmic plane

Let $u\ne1$ be a norm-one global unit of any cubic number field,
and list all three complex embeddings, including both members of
a complex-conjugate pair when one exists. Then

$$
                     \max_{1\le j\le3}
                      |\log|\sigma_j(u)||\ge\frac16.
$$

Suppose otherwise. The elementary inequalities
$e^{1/6}<6/5$ and $e^{-1/6}>5/6$ imply
$5/6<|\sigma_j(u)|<6/5$ for every $j$. At least one real
conjugate is positive. In the one-real case this follows from
norm one and the positive squared modulus of the complex pair;
in the totally real case three negative conjugates would have
negative product. At that positive conjugate,
$|1-\sigma_j(u)|<1/5$. The other two factors have absolute
value less than $11/5$. Consequently

$$
 0<|\mathrm{Norm}_{K/\mathbb Q}(1-u)|
             <\frac15\left(\frac{11}{5}\right)^2
              =\frac{121}{125}<1.
$$

This contradicts the fact that $1-u$ is a nonzero algebraic
integer in a field. The exponential inequality used above follows
directly by comparing its series with the geometric series
$\sum_{j\ge0}(1/6)^j=6/5$.

The same argument proves that the norm-one unit group has no
nontrivial torsion: a finite-order element has all conjugate
absolute values one, contradicting the separation unless it is one.

Define the logarithmic vector
$\ell(u)=(\log|\sigma_1(u)|,\log|\sigma_2(u)|,
\log|\sigma_3(u)|)$. Its coordinates sum to zero. For two
distinct norm-one units, apply separation to their quotient.
At least one of the first two coordinate differences then has
absolute value at least $1/12$; otherwise the third, being minus
their sum, would also have absolute value less than $1/6$.
This remains valid for either cubic signature.

## 3. An actual polynomial collision search

Form the exact field products

$$
                \eta_1^{a_1}\eta_2^{a_2}\eta_3^{a_3},
                 \qquad 0\le a_1,a_2,a_3\le E.
$$

Their first two logarithmic coordinates lie in
$[-3EB,3EB]^2$. Partition each coordinate interval into half-open
cells of width $1/12$, retaining an endpoint cell if needed.
Separation allows at most one distinct unit per two-dimensional
cell, so there are at most

$$
                         (72EB+1)^2
$$

distinct products. But $72EB+1\le73EB$ and
$E=8192B^2>73^2B^2$, whence

$$
                     (72EB+1)^2<E^3<(E+1)^3.
$$

There is an exact collision at two different exponent triples.
Precompute the powers, construct all $(E+1)^3=O(B^6)$ products,
and compare their canonical rational coordinate vectors. This
acquires a nonzero integer relation vector $a$ with
$|a_i|\le E$ and $\prod_i\eta_i^{a_i}=1$.

Let $g=\gcd(|a_1|,|a_2|,|a_3|)>0$ and put $e=a/g$.
Then $(\prod_i\eta_i^{e_i})^g=1$. Norm-one torsion freeness
from Section 2 proves

$$
                    \prod_i\eta_i^{e_i}=1,\qquad
                    \gcd(|e_1|,|e_2|,|e_3|)=1.
$$

At least one $e_i$ is odd. This is an actual primitive relation,
not just a nonzero rational kernel or an existence assertion from
unit rank. Verify the relation by exact arithmetic and the acquired
inverses before using it.

Every exponent has numerical size polynomial in the input bit
length, because $B$ is a bit length. At fixed field degree the
coordinate numerators and denominators of these products consequently
have polynomial bit length as well. Power generation, all $O(B^6)$
products, exact comparisons and gcd division have polynomial total
bit cost. No relation-lattice algorithm with an unspecified input
representation is used. The
[earlier two-unit reader](elementary-cubic-unit-readout.md) instead
uses a one-dimensional argument and requires one real embedding;
the extra supplied seed here removes that signature requirement.

## 4. Four anchors and one complete target test

Supply four primitive integer points $P_i=(a_i,b_i)$,
$0\le i\le3$, with pairwise distinct projective slopes. Set

$$
 D_i=\det(P_0,P_i)\ne0\quad(1\le i\le3),\qquad
 q=\text{the positive odd part of }\gcd(|D_1|,|D_2|,|D_3|).
$$

Taking the odd part uses only repeated division by two. The
positive odd targets $t$ with $t\mid D_i^2$ for every $i$
are exactly the positive divisors of $q^2$.

The evaluation matrix from the four integer cubic coefficients to
the four point values is invertible over $\mathbb Q$. For example,
$\prod_{j\ne i}(b_jX-a_jY)$ vanishes at the other three points
and is nonzero at $P_i$, proving independence of the evaluations.
Therefore there is exactly one rational cubic $F$ with

$$
                            F(P_i)=q^2\quad(0\le i\le3).
$$

Solve this fixed-dimensional rational system and test that its
coefficients are integers. Equivalently, solve first for common
value one and take the least common multiple $t_{\min}$ of the
four reduced coefficient denominators. Integral common values
are exactly $t_{\min}\mathbb Z$, so the integer test is
$t_{\min}\mid q^2$. All intermediate and output bit lengths
are polynomial in the point encoding lengths.

Test that $F\bmod2$ is an irreducible homogeneous cubic. This
is automatic if the four points cover all three nonzero projective
classes modulo two and the common odd value is integrally feasible:
the reduction then has value one at all three classes and hence no
linear factor over $\mathbb F_2$. For other supplied points it is
an explicit constant-size test. No prescribed choice between the two
irreducible binary cubics is needed.

For the modular application supply odd $N$, public $(r,Q)$ and
verified unit values $G_i=Qa_i-rb_i\pmod N$, as below. Finally
test the exact congruence

$$
                                qF(r,Q)=0\pmod N.
$$

These tests decide this four-anchor construction completely. There
is no remaining integer pencil parameter and no discriminant-sign
test. To see why a single target suffices, any integer common-value
cubic $F_t$ with a positive odd value $t\mid q^2$ can be multiplied
by the positive odd integer $q^2/t$. This preserves its primitive
irreducible field and its parity reduction. More precisely, let
$H_t$ be its unimodular transform used in Section 5, and let
$F_{\max},H_{\max}$ be the scaled forms. Their actual normalized
monic polynomial is identical:

$$
 J(X,Y)=\frac{H_t(X,qY)}t
       =\frac{H_{\max}(X,qY)}{q^2}.
$$

Section 5 proves its integral coefficients. At the supplied source
vector its exact identity is

$$
 J(qR,S)=\frac{q^3}{t}F_t(r,Q)=qF_{\max}(r,Q).
$$

The scalar $q^3/t$ is an integer. Thus the actual common-map
criterion for the lower target, $(q^3/t)F_t(r,Q)=0\pmod N$,
is exactly the displayed maximal-target test. Conversely the
maximal target is itself permitted. Rejection at that target
therefore excludes every such target with these unit and map
conditions. The multiplier need not be a unit modulo $N$.
No divisor enumeration is required.

## 5. Three units and one monic modular map

Acquire $Q_0\in\mathbb Z^2$ with $\det(P_0,Q_0)=1$ and write

$$
                   P_i=c_iP_0+qd_iQ_0\quad(1\le i\le3).
$$

The integers $d_i=D_i/q$ have a common gcd which is a power of
two, so $\gcd(d_1,d_2,d_3,q)=1$. Primitivity gives
$\gcd(c_i,qd_i)=1$. For the acquired integer cubic put

$$
 H(X,Y)=F(XP_0+YQ_0)
       =q^2X^3+h_1X^2Y+C_0XY^2+E_0Y^3.
$$

The equations $H(c_i,qd_i)=q^2$ imply
$q^2\mid qd_i h_1c_i^2$, because the other three terms are
multiples of $q^2$. Integer cancellation and the inverse of $c_i$
modulo $q$ give $q\mid d_i h_1$. A Bezout combination of
$d_1,d_2,d_3,q$ proves $q\mid h_1$. Set $B_0=h_1/q$ and
acquire the monic form

$$
                      J(X,Y)=X^3+B_0X^2Y+C_0XY^2+qE_0Y^3.
$$

The literal identities are

$$
                  H(X,qY)=q^2J(X,Y),\qquad
                  J(c_i,d_i)=1\quad(1\le i\le3).
$$

The integer change of coordinates and nonzero rational scaling
preserve irreducibility, so $J(T,1)$ is an irreducible monic cubic.
For a root $\beta$, the three elements
$\eta_i=c_i-d_i\beta$ lie in the common order $\mathbb Z[\beta]$
and have norm $J(c_i,d_i)=1$. Their integer multiplication
matrices have determinant one; adjugates acquire all three inverses
in the same order. The necessary local congruences
$d_i\mid c_i^3-1$ follow too, but are not used as a sufficient
interpolation test.

Write $(r,Q)=R P_0+S Q_0$. Then

$$
 S=G_0,\qquad G_i=c_iS-qd_iR,\qquad
                         J(qR,S)=qH(R,S)=qF(r,Q).
$$

Since $S$ is a verified unit modulo $N$, the tested congruence
acquires a monic root $\beta_0=qRS^{-1}\pmod N$. Evaluation
defines one common map on the entire order, satisfying

$$
                     \psi(\eta_i)=G_i/G_0.
$$

No inverse of $q$, the content, a discriminant, or an original
leading coefficient is used. The congruence is equivalently
$F(r,Q)=0\pmod{N/\gcd(q,N)}$. When $N\mid q$, the monic
root is zero and this condition is automatic. A proper gcd may
instead return a factor; a full gcd does not invalidate the map.
This is the [three-anchor monic normalization](three-anchor-determinant-normalization.md)
with a three-term Bezout combination. Every matrix, coordinate
change, coefficient division and modular evaluation is explicitly
acquired in polynomial bit work.
The indexed divisibility and simultaneous value-one equations are
[Lean-checked](many-anchor-cubic-formalization.md). The field,
logarithmic, probability and cost arguments remain ordinary.

## 6. Actual prime incidence and the private comparison

The new prime batch can supply distinct unit prime labels
$A_0=v,A_i=u_i$ and saved roots
$h_i^2=A_i/A_0\pmod N$ for $1\le i\le3$. To use the
four-anchor construction, its supplied points must have the actual
public incidence

$$
                  G_i=-A_i z_i^2\pmod N\quad(0\le i\le3)
$$

with every $z_i$ a verified unit and all acquisition work charged.
An integer equality of this form, as in the square-cofactor point
sources, is sufficient. Define the corrected saved roots
$w_i=h_i z_i/z_0$. They satisfy
$w_i^2=\psi(\eta_i)$ in the one common map above. These public
unit corrections are independent bijections of the original root
fibers. All point selection, interpolation and relation acquisition
must use only public data and fresh public randomness.

Conditional on the complete successful public transcript, the
three $w_i$ therefore retain their independent four-element fibers.
Apply the exact relation algorithm of Sections 1--3 and form

$$
                          z=\prod_{i=1}^3w_i^{e_i}\pmod N.
$$

The relation gives $z^2=1$. At least one coefficient is odd,
so varying that private root makes $z$ uniform on the four roots
of one. Consequently $\gcd(z-1,N)$ is a proper factor with
conditional probability exactly $1/2$. Negative exponents are
legal because every saved root is a unit.

This closes a concrete reader and a complete finite admission
procedure: three complete seeds, four compatible anchors, one
cubic of either signature, three norm-one units, one common map,
and an actual odd relation. The supplied point population and its
joint interpolation success probability are not conclusions of this
procedure. Independently sampling further points or fields cannot
be treated as an already acquired shared-field law.

In particular a growing number of separately supplied cubic fields
does not automatically create a relation surplus. Three rows in
one cubic suffice; one independent row in each fresh cubic does
not satisfy this interface. The prime-batch acquisition is now paid,
so the remaining construction is an actual correlated four-anchor
source passing the displayed integral and modular tests. No new
complete factoring bound or formal complexity theorem is asserted.

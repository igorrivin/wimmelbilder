# A monic common order for three equal-value anchors

Three primitive anchors with an odd determinant gcd admit an exact
normalization of their common-value construction. The maximal target
is the square of that gcd, including its factors shared with $N$.
The normalization produces a monic cubic, two integral norm-one units,
and one modular map on their common order. It requires no inverse of
the determinant gcd, the original leading coefficient, or the content.

This strengthens the algebraic interface in
[three-anchor cubic acquisition](three-anchor-cubic-acquisition.md).
It does not prove that the acquired random anchors pass its integral
interpolation or one-real-signature tests.

## 1. The maximal target needs no unit restriction

Supply primitive integer points $P_0,P_1,P_2$ with distinct projective
slopes. Write

$$
 D_i=\det(P_0,P_i),\qquad
 q=\gcd(|D_1|,|D_2|)>0,
$$

and suppose $q$ is odd. The actual three-class point source makes both
$D_i$ odd, so this guard is automatic there. The common-value theorem
applies to every positive odd target $v$ satisfying
$v\mid D_1^2$ and $v\mid D_2^2$, equivalently $v\mid q^2$.

If an integer cubic $F$ has all three values equal to $v$, multiply it
by the positive odd integer $q^2/v$. This gives common target $q^2$,
with the same rational primitive polynomial, field, signature and
unit ratios. It preserves an assigned irreducible reduction modulo
two and the condition $F(r,Q)\equiv0\pmod N$. The multiplier need
not be a unit modulo $N$; the common map below does not divide by it.
Conversely the target $q^2$ is itself allowed. Thus existence at any
such target is equivalent to existence at this single maximal target.

The gcd and multiplier have polynomial bit length and are acquired
without factoring the determinants. A proper $\gcd(q,N)$ is an
optional factor exit. The outcome $\gcd(q,N)=N$ is not a reason to
reject or strip the target. Scaling can change a coefficient-window
law; this is an algebraic acquisition equivalence, not a claim that
the old sampling distribution is unchanged.

## 2. The normalized cubic and its exact local constraints

Acquire an integer vector $Q_0$ with $\det(P_0,Q_0)=1$ by the extended
gcd algorithm. In these unimodular coordinates write

$$
 P_i=u_iP_0+q d_iQ_0,\qquad i=1,2.
$$

Then $d_i=D_i/q\ne0$, $\gcd(d_1,d_2)=1$, and primitivity gives
$\gcd(u_i,qd_i)=1$. Let an integer homogeneous cubic have the
three common values $q^2$, and put

$$
 H(X,Y)=F(XP_0+YQ_0)
       =q^2X^3+h_1X^2Y+h_2XY^2+h_3Y^3.
$$

The [common-value divisibility argument](common-value-global-unit-source.md)
gives $q^2\mid qd_i h_1$: its hypotheses hold because
$q^2\mid(qd_i)^2$ and $u_i$ is a unit modulo $q^2$.
Cancel the nonzero integer $q$ to get $q\mid d_i h_1$.
A Bezout combination of $d_1,d_2$ therefore gives $q\mid h_1$.
Write $h_1=qB$, $h_2=C$, $h_3=E$, and acquire

$$
 J(X,Y)=X^3+BX^2Y+CXY^2+qEY^3.
$$

The literal identities are

$$
 H(X,qY)=q^2J(X,Y),\qquad
                         J(u_i,d_i)=1\quad(i=1,2).
$$

The second identity follows by cancellation of $q^2$ over the
integers, not modulo $N$. In particular every successful triple
must satisfy the easily tested necessary congruences

$$
                              d_i\mid u_i^3-1.
$$

Conversely, any integer $B,C,E$ satisfying these two actual
$J$-value equations yields the integer form
$H=q^2X^3+qBX^2Y+CXY^2+EY^3$ with all three required values.
The divisibility congruences alone are not asserted sufficient.
Thus the integral interpolation problem has become two value-one
equations for a monic cubic whose constant coefficient is divisible
by $q$.

## 3. Two units in one acquired order

Assume the primitive part of $F$ is irreducible of degree three;
the prescribed irreducible cubic reduction modulo two guarantees
this in the source construction. Unimodular substitution and the
nonzero rational rescaling above preserve irreducibility. Hence
$J(T,1)$ is an irreducible monic cubic.

Let $\theta$ be a root of $H(T,1)$ and set $\beta=q\theta$.
Then $J(\beta,1)=0$ and the fields $\mathbb Q(\theta)$ and
$\mathbb Q(\beta)$ agree. The two acquired elements

$$
                             \eta_i=u_i-d_i\beta
$$

belong to the same explicit rank-three order $\mathbb Z[\beta]$.
Their field norms are exactly $J(u_i,d_i)=1$. The multiplication
matrix of each $\eta_i$ in the power basis therefore has determinant
one; its integer adjugate acquires an inverse in this same order.
This proves literal global units and explicit inverses, without
maximal-order or ideal factorization work.

If $\alpha$ is the corresponding root of the original cubic,
unimodular substitution gives

$$
             \eta_i=\frac{a_i-b_i\alpha}{a_0-b_0\alpha}.
$$

The denominator is nonzero because $F(P_0)=q^2\ne0$.
The discriminants satisfy
$\mathrm{Disc}(H)=q^2\mathrm{Disc}(J)$; equivalently
the fields are related by an invertible rational change of variable.
Their signatures therefore agree. No one-real signature is inferred
merely from normalization.

## 4. One direct modular map, even when $q$ is a nonunit

Let $N$ be odd. Supply the actual public congruence
$qF(r,Q)\equiv0\pmod N$, with $Q$ and
$G_i=Qa_i-rb_i$ verified units modulo $N$. Write the integer
unimodular coordinates of its vector as

$$
                     (r,Q)=R P_0+S Q_0.
$$

They satisfy $S=\det(P_0,(r,Q))=G_0$, so $S$ is a verified
unit. Direct substitution gives the integer identity

$$
                         J(qR,S)=qH(R,S)=qF(r,Q).
$$

Thus $b=qR S^{-1}\bmod N$ is an acquired root of the monic
polynomial $J(T,1)$: homogeneity and the inverse of $S$ give
$J(b,1)=0$. Indeed this root equation is equivalent to the
displayed congruence because $S$ is a unit. Since $J$ is monic
and irreducible, evaluation induces
one map

$$
                \mathbb Z[\beta]\longrightarrow\mathbb Z/N\mathbb Z,
                         \qquad\beta\longmapsto b.
$$

Both units and their already acquired inverses lie in this order.
Finally the determinant identities give

$$
 G_i=u_iS-qd_iR,\qquad
                         \psi(\eta_i)=G_i/G_0.
$$

This uses no division by $q$, by the content of $F$, or by a
leading coefficient or discriminant. It is a common map, not two
separately chosen quotient maps.

The weaker source congruence has an exact executable form. Put

$$
                         m=N/\gcd(q,N).
$$

Then $qF(r,Q)\equiv0\pmod N$ is equivalent to
$F(r,Q)\equiv0\pmod m$. In the complete equal-value pencil
$F_t=F_*+tK$, $K=\prod_{i=0}^2(b_iX-a_iY)$, the value
$K(r,Q)=-G_0G_1G_2$ is a unit modulo $N$, hence modulo $m$.
Thus this congruence selects one residue of $t$ modulo $m$.
Combining it with the acquired parity condition gives a progression
of step $2m$, rather than always $2N$. When $N\mid q$, $m=1$:
the monic root is zero and there is no source-root restriction
on the parity progression. The existing root condition
$F(r,Q)\equiv0\pmod N$ remains sufficient in every case.
This is a relaxation of the algebraic admission test; no frequency
for the event $N\mid q$ is supplied here.

All coordinate changes, coefficient divisions, order multiplication
matrices, adjugates and modular inverses have polynomial bit cost
in the written points and cubic. The common-image identity preserves
the actual saved-seed corrections in the three-anchor source, even
when the maximal-target scaling was not invertible modulo $N$.
All choices remain public, so the conditional independent private
root fibers are unchanged.

## 5. An explicit compatible subfamily and its limitation

The necessary local congruences become automatic if
$u_1=u_2=1$. For distinct nonzero $d_1,d_2$, the two value-one
equations then force, writing $e=qE$,

$$
 B=e d_1d_2,\qquad C=-e(d_1+d_2),\qquad
 J(X,Y)=X^3+eY(Y-d_1X)(Y-d_2X).
$$

Conversely every such form has the two values one. Its discriminant
is exactly

$$
 e^2\left[e^2d_1^2d_2^2(d_1-d_2)^2
       +2e(d_1+d_2)(2d_1-d_2)(d_1-2d_2)-27\right].
$$

For example $q=e=d_1=1$, $d_2=2$ gives
$J(T,1)=T^3+2T^2-3T+1$, with discriminant $-23$ and irreducible
reduction modulo two. This is an exact compatible one-real cubic.
These normalized points do not have the three different projective
classes modulo two of the currently sampled point source. Nor does
this example assign arbitrary two fresh seed images to its unit
ratios. It proves an algebraic family exists, not a source-admission
probability or a new factoring bound.

The useful remaining construction problem is to acquire compatible
monic value-one equations and a one-real signature together with
the already paid two-seed incidence. Fixing a field and searching
blindly for a third point is subject to the separate
[fixed-cubic support count](fixed-cubic-point-support.md).

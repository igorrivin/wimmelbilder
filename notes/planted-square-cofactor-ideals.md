# Square-cofactor targets and acquired ideal squares

The square-target variant of the
[simple parent-root source](planted-parent-root-gate.md) supplies more
than a square integer norm. In the retained nonmonic field order, it
gives an ideal-square certificate outside the finite bad support.
The certificate is acquired by integer linear algebra, without
factoring the square cofactor or a discriminant. A simple selected
parent root suffices at the incoming prime; other roots may repeat
modulo that prime.

This removes the small-prime base from the resulting square-class
support bound. It does not acquire square-class coordinates, many
rows in one field, or a useful dependence involving a saved private
seed. Those distinctions matter for the complete cost.

## 1. An acquired primitive raw form

Keep the supplied two points, a preliminary-accepted target pair and
the finite coefficient windows of the
[two-point sampler](planted-two-smooth-values.md). For each allowed
multiplier $w$, its full integral coefficient fiber is

$$
 F=F^{(0)}+2G L_1L_2 S,
 \qquad L_i(X,Y)=b_iX-a_iY,\qquad \deg S=d-3.
$$

There are $r=d-2$ free quotient coefficients. The factors $G,L_1,L_2$
are primitive integer forms. Thus for every odd prime $p$ their
product remains a nonzero polynomial over $\mathbb F_p$.
Multiplication by $2G L_1L_2$ is injective there. The condition that
all coefficients of $F$ vanish modulo $p$ therefore specifies at most
one vector of quotient coefficients modulo $p$, or has no solution.

The padded algorithm chooses each quotient coefficient in the form
$u_j=u_{\min}(u_0,\ldots,u_{j-1})+t_j$, with
$t_j$ uniform on $\{0,\ldots,K-1\}$. Conditional on every preceding
choice, the probability of any prescribed residue is at most
$1/p+1/K$. One may draw all indices in advance, even if an early
window rejection would otherwise stop the algorithm. Consequently

$$
 \Pr(p\mid\mathrm{content}(F)\mid\text{targets},w)
       \le(1/p+1/K)^{d-2}.
$$

Every such prime divides the fixed nonzero first target $v_1=F(P_1)$.
The raw source is nonzero and irreducible modulo two, so its content
is odd. Without factoring $v_1$, the union bound gives the explicit
uniform estimate

$$
 \varepsilon_{\rm cont}
   =\mathrm{bitlength}(|v_1|)(1/3+1/K)^{d-2}.
$$

There is also a direct leading-coefficient gate. Increasing the first
free padded index by one increases the leading coefficient of $F$ by
$2Qb_1b_2$, using the retained convention $G=QX-rY$.
This is a unit modulo the parent $\ell$. Thus, conditional on
fixed targets and $w$,

$$
             \Pr(\ell\mid\mathrm{lc}(F))\le1/\ell+1/K.
$$

For a bound uniform over the target family, replace the target bit
length by that of its acquired maximum. Impose both finite guards

$$
 \varepsilon_{\rm cont}\le p_2/4,\qquad
 1/\ell+1/K\le p_2/4,
 \qquad p_2=\tfrac14\,67584^{-128}.
$$

Compute the actual coefficient gcd and reject a nonprimitive form
or a leading coefficient divisible by $\ell$. The remaining
coefficient acceptance is at least $p_2/2$; including the two-choice
parent-root gate, a complete trial succeeds with probability at least
$p_2/4$. This subtraction does not assume independence between the
rejections. At the retained asymptotic source
parameters, the target bit length is polynomial in $n$,
$d/\log n\longrightarrow\infty$, and $K\longrightarrow\infty$, so
the content guard eventually holds. Also $\ell>B\longrightarrow\infty$,
so the leading-coefficient guard eventually holds. They remain actual
executable tests.

All indices and targets are redrawn after rejection, while the supplied
points remain fixed. Equal proposal masses therefore give precisely
the original coefficient law conditioned also on primitivity and the
leading-coefficient gate. Both tests are polynomial work; neither
requires a factorization of the content or target. Every failed trial
is charged. If one complete trial has expected work at most $\mu$,
the repeated source has expected work at most $4\mu/p_2$.
No old distribution estimate is automatically transferred to this
further conditioned field law.

## 2. The nonmonic normalization and incoming ideal

Let the accepted primitive raw form be irreducible of odd degree $d$.
Write $f(X)=F(X,1)$, $A=\mathrm{lc}(f)\ne0$, and use the source's
actual normalization

$$
 K=\mathbb Q(\alpha),\qquad
 \beta=A\alpha,\qquad
 g(T)=A^{d-1}f(T/A),\qquad
 \mathcal O=\mathbb Z[\beta].
$$

Here $g$ is monic integral. At a primitive point $P=(a,b)$ suppose

$$
 F(a,b)=\ell h^2,\qquad h>0,\qquad
 \ell\nmid Abh,
 \qquad f(s)=0,\quad f'(s)\ne0\pmod\ell,
 \quad s=ab^{-1}\pmod\ell.
$$

The square-target source has $h=\delta z$ and enforces
$\ell\nmid\delta z b$ and simplicity. Section 1 acquires primitivity
and the remaining leading-coefficient guard with the stated constant
overhead. Put

$$
 \zeta=Aa-b\beta=A(a-b\alpha),\qquad I=\zeta\mathcal O.
$$

The exact source norm identity gives

$$
 [\mathcal O:I]=|A|^{d-1}\ell h^2.
$$

In particular the index has exactly one factor of $\ell$.
The selected root of $g$ modulo $\ell$ is $t=As$. Its derivative is
$g'(t)=A^{d-2}f'(s)\ne0$. Divide $\bar g$ by $T-t$ over
$\mathbb F_\ell$ and lift the quotient $\bar q$ to an integer
polynomial. Define actual integral ideals

$$
 \mathfrak p=(\ell,\beta-t),\qquad
 \mathfrak q=(\ell,\bar q(\beta)).
$$

Since $\bar q(t)\ne0$, the two factors of $\bar g$ are coprime.
The elementary polynomial Chinese remainder theorem gives

$$
 \mathfrak p+\mathfrak q=\mathcal O,
 \qquad \mathfrak p\cap\mathfrak q=\ell\mathcal O,
 \qquad \mathfrak p\mathfrak q=\ell\mathcal O.
$$

Thus $\mathfrak p$ has index $\ell$ and the explicit fractional
inverse $\mathfrak q/\ell$. This proves its invertibility without
requiring $\ell\nmid\mathrm{disc}(f)$. The containment
$I\subseteq\mathfrak p$ and the index identity show that
$I\mathfrak p^{-1}$ is integral with index coprime to $\ell$.
There is exactly this one incoming ideal factor. The argument permits
repeated factors in the other component of $\bar g$.

## 3. A polynomial ideal-square certificate without factoring $h$

Set $T=|A\mathrm{disc}(f)|$ and remove its entire $\ell$-power by
repeated exact division to obtain the positive integer $T_0$.
Neither integer is factored. The identity
$\mathrm{disc}(g)=A^{(d-1)(d-2)}\mathrm{disc}(f)$ shows that every
nonmaximal or ramified prime away from $\ell$ divides $T_0$.
For a nonzero integral ideal $J$, write
$\mathrm{sat}_{T_0}(J)$ for

$$
 \{x\in\mathcal O:T_0^M x\in J\},
 \qquad M=\mathrm{bitlength}([\mathcal O:J]).
$$

This integral colon is the exact saturation: the kernels of
multiplication by $T_0$ on $\mathcal O/J$ stabilize within $M$ steps.
Its quotient index is coprime to $T_0$. The constructive proof and
integer-kernel implementation are given in
[gcd-free ideal refinement](gcd-free-ideal-refinement.md).

Acquire the two ideals

$$
 I^{\circ}=\mathrm{sat}_{T_0}(I),\qquad
 J^{\circ}=\mathrm{sat}_{T_0}(I+h\mathcal O).
$$

Then the following is an exact equality of integral
$\mathcal O$-ideals:

$$
                    I^{\circ}=\mathfrak p(J^{\circ})^2.
$$

Here is the proof at every rational prime. At primes dividing $T_0$
both saturated ideals and $\mathfrak p$ are the unit ideal. At
$\ell$, $h$ is a unit, so $J^{\circ}$ is the unit ideal and the
preceding section identifies $I^{\circ}$ with $\mathfrak p$.
Every other prime avoids $A\mathrm{disc}(f)$. At such a prime $p$,
the order is maximal and unramified locally. If $p\mid h$, then
$p\nmid b$: otherwise primitiveness and $p\nmid A$ would give
$F(a,b)\equiv Aa^d\ne0\pmod p$. Source Lemma E.1 now says
that only the degree-one prime selected by $a/b$
divides $\zeta$, with valuation $2v_p(h)$. The ideal sum
$I+h\mathcal O$ has valuation $v_p(h)$ there and zero at every
other prime above $p$. If $p\nmid h$, both valuations are zero.
These local identities prove the displayed equality.

In particular $J^{\circ}$ is invertible: it is trivial at every
possibly nonmaximal component except the incoming prime, where it is
also trivial. No guard $\gcd(h,\mathrm{disc}(f))=1$ is needed.
The bad factors of $h$ are simply removed by the acquired saturation.

All ideal generators, sums, products, intersections and colons here
are computed by Hermite normal form or integer-kernel arithmetic in
the supplied rank-$d$ order. For example $I+h\mathcal O$ is generated
by the $d$ columns for multiplication by $\zeta$ and the $d$ columns
of $h$ times the identity. The discriminant and ideal indices are
determinants of polynomial-bit matrices. The exponent $M$ is bounded
by those index bit lengths; $T_0^M$ therefore has polynomial bit
length. This gives deterministic polynomial work in the full field,
point and $h$ descriptions. An implementation can verify the final
ideal equality by comparing their HNF bases. Neither a maximal order
nor the prime factors of $h$, $A$, or the discriminant are acquired.

## 4. What two targets supply, and the resulting rank bound

Apply the construction to two points at the same simple parent in
the same acquired field. Their ideal $\mathfrak p$ is identical.
For

$$
 \eta=\frac{a_1-b_1\alpha}{a_2-b_2\alpha},
 \qquad F(P_i)=\ell h_i^2,
$$

the acquired fractional ideal $J_1^{\circ}/J_2^{\circ}$ is a square
root of the ideal of $\eta$ outside primes above $T_0$. The incoming
factor cancels exactly, and

$$
                         \mathrm{Norm}_{K/\mathbb Q}(\eta)
                                   =(h_1/h_2)^2.
$$

Let $S$ be the primes of the maximal order above divisors of $T_0$.
The ratio belongs to the finite square-class group

$$
 H_S=\{x\in K^\times:v_{\mathfrak l}(x)\in2\mathbb Z
                   \text{ for all }\mathfrak l\notin S\}/K^{\times2}.
$$

The square-ideal map has kernel the $S$-units modulo squares and
image in the two-torsion of the $S$-ideal class group. Hence

$$
 \dim_{\mathbb F_2}H_S
 \le r_1+r_2+|S|+\dim_{\mathbb F_2}\mathrm{Cl}(\mathcal O_K)[2].
$$

Here $|S|\le d\,\mathrm{bitlength}(T_0)$. The source's Appendix E.2
also gives the explicit cardinality upper bound

$$
 |H_S|\le
  2^d T_0^d X_0(1+\log X_0)^{d-1},\qquad
 X_0=\left\lceil\sqrt{|\mathrm{disc}(g)|}\right\rceil.
$$

Its logarithm is polynomial in the full field description. It has
no $\pi(B)$ term. This is an ordinary class-group bound, not an
algorithm to acquire the group's basis or square-class coordinates.
Moreover $\eta$ lies in its norm kernel. Since $d$ is odd, the norm
of a rational square class is that same class. A rational class in
this kernel is therefore trivial; there is no residual rational
square-class ambiguity for these ratios.

This is a smaller support interface than the retained base of all
primes up to $B$. It does not yet yield enough useful dependencies.
The present sampler plants two values and supplies one such ratio
per newly drawn field. At fixed $w$, the degree-$d$ source has $d$
rational coefficient dimensions; allowing $w$ to vary gives at most
$d+1$. Independently prescribed values use those dimensions. The polynomial
upper bound above can greatly exceed $d$, and no relation surplus
follows. Taking one new field for each ratio adds a new square-class
space as well as a new atom. More than $d$ evaluations might be
controlled through additional identities or dependence, but the
present two-value theorem does not acquire that operation.

For a sufficiently large supplied list in one field, the
[complete supplied-field reader](number-field-square-kernel.md)
now acquires the entire square kernel at its stated degree and
height cost. The [tensor composition theorem](odd-field-norm-pooling.md)
also shows that separate square-norm lists have only the direct sum
of their local kernels in the full tensor algebra. It does not
replace the missing same-field point acquisition. The exact
[S-unit relation reader](s-unit-relation-readout.md) cannot substitute
for this step: even ideal valuations do not imply that the atoms
are $S$-units, or that their ideal square roots are principal.
Finally, an internal atom's modular image is the known rational
quantity $G(P)/Q$; a ratio of two internal atoms does not by itself
create an independently saved private seed. The checked row identity
and the original full root-fiber law still have to connect any new
square relation to the factoring readout.

Thus the completed operation removes factorization of $h$ from the
ideal-square certificate and removes $B$ from its parity support.
The next required arithmetic acquisition is many compatible atoms in
one controlled field, or another source with useful seed incidence,
together with the paid detection of their global square relations.
No smaller complete factoring bound is asserted.

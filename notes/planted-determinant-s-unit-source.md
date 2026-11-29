# Small square targets give literal S-unit ratios

The paired square-target construction has an additional consequence:
every prime in the non-parent part of its determinant is forced into
the leading-coefficient or discriminant support of the resulting
field. Choosing the remaining target factors from $\{1,3\}$ therefore
produces an actual S-unit ratio, not merely an atom with even ideal
valuations. Both directions of its localization certificate are
acquired by integer linear algebra, without factoring the determinant.

The construction below uses the
[acquired internal point pairs](square-target-point-pair-source.md),
the [finite two-value sampler](planted-two-smooth-values.md), and the
[simple-parent gate](planted-parent-root-gate.md). It does not acquire
many ratios in one field or force a relation involving a saved private
seed.

## 1. A two-element target family

Retain one supplied primitive pair $P_i=(a_i,b_i)$ at the same
admissible odd parent $(\ell,s)$, with $\ell>5$. Its determinant is

$$
 D=a_1b_2-a_2b_1=\ell\delta,\qquad
 \delta>0,\quad\delta\text{ odd},\quad\gcd(\delta,\ell)=1.
$$

The preceding pair source gives positive orientation and the slope
separation required by the coefficient sampler. It does not factor
$\delta$, and none is needed here. Choose

$$
 z_1=1,\qquad z_2\in\{1,3\},\qquad
                 F(P_i)=\ell\delta^2z_i^2.
$$

The second choice is a fair bit. Both targets are odd multiples of
$D$, so they satisfy the complete affine evaluation compatibility.
The parent derivative formula is

$$
 F_X(s,1)\equiv
 \delta b_1b_2
 \bigl(b_1^{-d}-z_2^2b_2^{-d}\bigr)\pmod\ell.
$$

The two possible normalized squares differ by
$8b_2^{-d}\ne0$. At least one bit gives a simple selected root.
Reject a failed bit before coefficient sampling. A complete
coefficient rejection redraws the bit and every coefficient index;
the supplied point pair remains fixed.

This is a uniform finite target family followed by the same
equal-path sampler. The resulting public field law is exactly the
original coefficient law conditioned on this target family and the
simple-parent event. Its accepted target probabilities are
coefficient-fiber weighted. No uniformity over the successfully
selected environments is asserted.

The tiny targets meet the central bounds directly in the actual
source windows. There $V=Y^6$, $b_i>V/2$,
$|G(P_i)|\ge MV/16$, $V<M/4$, and $d\ge3$. Since
$a_i\le2V/3$ and $b_i\le3V/4$, one has $D\le V^2/2$ and

$$
 \max_i F(P_i)\le9\ell\delta^2
                 =9D^2/\ell\le9V^4/(4\ell).
$$

On the other hand, the executed window satisfies
$H\ge2^{d+20}$, whence

$$
 \frac{H|G(P_i)|b_i^{d-1}}{2048}
 \ge\frac{HM V^d}{2^{d+14}}
 \ge64MV^d>256V^{d+1}\ge256V^4.
$$

The original offset and padding guards are unchanged. Thus no
smooth-shell draw is needed: the two target integers are computed
by multiplication, with polynomial binary cost.

Retain the executable primitivity and leading-coefficient tests
from [the ideal-square construction](planted-square-cofactor-ideals.md).
Its uniform content bound uses only the target bit length, which is
now $O(\log V)$. Subject to its same finite guards, the complete
trial, including the bit, has acceptance at least
$p_2/4$, where $p_2=67584^{-128}/4$. Every failed trial is charged.
The field is primitive and irreducible as required there, and its
leading coefficient is a unit modulo $\ell$. The point-acquisition
cost remains the retained rational cost, with its proposal caps and
good-environment qualifications. No new whole-field pool comparison
is inferred.

## 2. The determinant forces its other primes into bad support

Write $f(X)=F(X,1)$ and $A=\mathrm{lc}(f)\ne0$.
For every prime $p\mid\delta$,

$$
                         p\mid A\,\mathrm{disc}(f).
$$

To prove this, first suppose $p\mid b_1$. Since $p\mid D$ and
$P_1$ is primitive, $p\nmid a_1$, so $p\mid b_2$. Primitivity
also gives $p\nmid a_2$. The target is divisible by $p$, while
$F(a_i,b_i)\equiv Aa_i^d\pmod p$; therefore $p\mid A$.

Otherwise both denominators are $p$-units: if $p\mid b_2$, the
determinant congruence would force $p\mid a_2$. Put
$e=v_p(\delta)=v_p(D)\ge1$, using $p\ne\ell$. Work modulo
$p^{2e}$ and set $x_i=a_i/b_i$. Then

$$
 v_p(x_1-x_2)=e,\qquad
 f(x_i)=\ell\delta^2z_i^2b_i^{-d}\equiv0\pmod{p^{2e}}.
$$

The actual polynomial Taylor identity gives

$$
 f(x_1)-f(x_2)
  =(x_1-x_2)f'(x_2)+(x_1-x_2)^2R
$$

in this ring. Hence $p^e\mid f'(x_2)$. Modulo $p$ there is a
common root of $f$ and $f'$. If $p\nmid A$, the resultant identity
$\mathrm{Res}(f,f')=\pm A\,\mathrm{disc}(f)$ forces
$p\mid\mathrm{disc}(f)$. If $p\mid A$, the conclusion already
holds. No distribution or factorization statement is used.

This is stronger than merely discarding bad cofactor primes after
they are discovered. Their containment in this computed support is
forced by the two target equations themselves.

## 3. Identical saturated principal ideals

Use the actual nonmonic normalization

$$
 K=\mathbb Q(\alpha),\quad
 \beta=A\alpha,\quad
 g(T)=A^{d-1}f(T/A),\quad
 \mathcal O=\mathbb Z[\beta],\quad
 \zeta_i=Aa_i-b_i\beta.
$$

The order has rank $d$, and

$$
 [\mathcal O:\zeta_i\mathcal O]
               =|A|^{d-1}\ell\delta^2z_i^2.
$$

Let $T_0$ be the positive integer $3|A\,\mathrm{disc}(f)|$
with its entire $\ell$-power removed by exact division.
It is computed without factoring its other part. Since
$\ell\nmid A\delta z_i$ and $\ell>5$, every non-parent prime
in either displayed ideal index divides $T_0$. The index has
$\ell$-adic valuation exactly one.

At the common simple root $s$, the incoming ideal is

$$
                   \mathfrak p=(\ell,\beta-As).
$$

It has index $\ell$ and is invertible by the selected-factor CRT
proof in the ideal-square note, even when other factors modulo
$\ell$ repeat. Both $\zeta_i$ belong to $\mathfrak p$.

For $I_i=\zeta_i\mathcal O$, set

$$
 M_i=\mathrm{bitlength}([\mathcal O:I_i]),\qquad
 I_i^\circ=(I_i:T_0^{M_i}).
$$

The finite abelian quotient $\mathcal O/I_i$ shows that this is
the complete saturation. Its index is the part of
$[\mathcal O:I_i]$ coprime to $T_0$, namely $\ell$.
Moreover $I_i^\circ\subseteq\mathfrak p$, because $T_0$ is
invertible modulo $\mathfrak p$. Equal indices therefore give
the actual equality

$$
                         I_1^\circ=I_2^\circ=\mathfrak p.
$$

This proof needs no maximal order or prime-ideal factorization.
The HNF bases of all three ideals can be computed and compared.
The determinant-support conclusion can also be checked without
factoring $\delta$, by verifying
$\delta\mid T_0^{\mathrm{bitlength}(\delta)}$.

## 4. Explicit localization certificates and exact relations

Put

$$
       \eta=\frac{\zeta_1}{\zeta_2}
            =\frac{a_1-b_1\alpha}{a_2-b_2\alpha}.
$$

The ideal equality acquires both directions of an actual
localization certificate. Since $\zeta_1\in I_2^\circ$ and
$\zeta_2\in I_1^\circ$, integer linear algebra finds
$U,V\in\mathcal O$ satisfying

$$
 T_0^{M_2}\zeta_1=\zeta_2U,\qquad
 T_0^{M_1}\zeta_2=\zeta_1V.
$$

Thus

$$
 \eta=U/T_0^{M_2},\qquad
 \eta^{-1}=V/T_0^{M_1},\qquad
                    UV=T_0^{M_1+M_2}.
$$

These are exact field and order equalities. In particular
$\eta\in\mathcal O[1/T_0]^\times$ is a literal S-unit.
The exponents $M_i$, integral multiplication matrices, HNF
solutions and powers of $T_0$ all have polynomial binary length
in the expanded field and point descriptions. The certificates
are acquired in deterministic polynomial work, without factoring
$\delta$, $A$ or the discriminant.

If $S$ denotes the maximal-order primes above divisors of $T_0$,
these ratios lie in a group of free rank at most
$r_1+r_2-1+|S|$, with
$|S|\le d\,\mathrm{bitlength}(T_0)$.
There is no class-group two-torsion term in this S-unit rank bound.
Their norms are the explicit rational squares

$$
                \mathrm{Norm}_{K/\mathbb Q}(\eta)=z_2^{-2}
                                                    \in\{1,1/9\}.
$$

For a supplied list in this one field, the existing
[exact S-unit relation acquisition](s-unit-relation-readout.md)
can consequently be used with this actual support and rank
interpretation. This is an alternative exact multiplicative-relation
route. It does not compute the entire kernel of the list in
$K^\times/K^{\times2}$ merely from the displayed certificates.
In particular two such atoms need not be multiplicatively dependent.

## 5. What the construction does not supply

The source currently acquires two points and one ratio per new field.
The polynomial S-unit rank bound can still exceed the number of
independently prescribed evaluations available in a degree-$d$
coefficient window. A new field contributes a new unit group as
well as a new atom. Neither repeating the source nor an
approximately uniform sampler for a fixed coefficient fiber proves
that many compatible atoms occur in one field.

The internal modular image of $\eta$ is the known rational ratio
$G(P_1)/G(P_2)$. It is not an independently saved private square root.
The rational numerator factor lists are retained by point acquisition,
but their connection to a useful private seed incidence must still
be acquired. Even a nonzero multiplicative relation on these ratios
alone is not asserted to factor $N$.

The localization identities also do not license division by $T_0$
modulo $N$ when it is not a unit there. Any modular readout keeps
its actual specialization and gcd guards and may use the original
linear-atom representations. The construction remains public and
preserves the original conditional private-root fibers.

The positive conclusion is the acquired small target family and
literal S-unit certificates, with the old rational pair cost and
polynomial extra field work. No shared-row surplus, private-incidence
rate or smaller complete factoring bound is claimed.

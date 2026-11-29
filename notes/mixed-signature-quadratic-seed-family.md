# A public mixed-signature family of quadratic seed atoms

There is an expected polynomial-cost acquisition of a degree-$2m+1$ field with
exactly one real embedding and $m+1$ independently seeded, positive-norm
atoms. Their fractional ideals lie in one cyclic direction. This
acquires mixed signature and prescribed norms together, but supplies
exactly the available unit-plus-valuation rank, rather than exceeding
it. Construction after seed acquisition is deterministic polynomial
work. No improved complete factoring bound follows.

The construction also gives a precise next arithmetic problem. A new
monic quadratic atom is governed by one explicitly evaluable integer
equation and linear congruences. Negative-discriminant and reducible
quadratics cannot supply a new row in this family. The remaining
positive-nonsquare-discriminant equation, with the required common-ideal
condition, is now searchable within any supplied coefficient-bit bound,
in fixed degree with a supplied full-rank unit family: the subsequent
[unit enumeration](cubic-unit-saturation.md#8-enumerating-all-bounded-height-quadratic-atoms)
replaces a scan of the numerical coefficient box. The complex cubic
and the degree-seven modulo-four family meet these unit-rank conditions.
A sufficient probability of acquiring a new prescribed image remains
to be proved.

All proofs and cost statements here are ordinary mathematics. The
private-root convention is that of the
[shared-root readout](shared-root-quotient-readout.md). No numerical
experiment is used.

## 1. Construction from public squares

Let $N>3$ be odd. A gcd with $3$ either gives an immediate factor or
allows the construction below. Fix a numerical integer $m\ge1$, and
put $d=2m+1$. Acquire independent uniform unit seeds
$h_0,\ldots,h_m$ and expose only

$$
                         \sigma_i=h_i^2\pmod N.
$$

Seed acquisition has expected polynomial bit cost, with nontrivial
gcds treated as factor exits. All subsequent choices use only the
exposed squares and public integers. Let $u\in[0,N)$ represent
$\sigma_0$. For each $1\le i\le m$, choose the canonical CRT
representative $r_i\in[0,3N)$ satisfying

$$
          r_i\equiv\sigma_i-u^2\pmod N,
                         \qquad r_i\equiv0\pmod3,
$$

and set $c_i=r_i+3Ni$. Thus the $c_i$ are distinct positive multiples
of $3$, with $c_i<3N(m+1)$. Put $s=u\prod_{i=1}^m\sigma_i$ in
$(\mathbb Z/N\mathbb Z)^\times$. Choose $A_0\in[0,3N)$ by

$$
                A_0\equiv3s^{-1}\pmod N,
                         \qquad A_0\equiv1\pmod3,
$$

and set $A=A_0+3N$. In particular $3N<A<6N$,
$\gcd(A,3N)=1$, and

$$
                        a=3/A\quad\text{satisfies}\quad0<a<1/2.
$$

Define the actual integer polynomials

$$
 P(Y)=Y\prod_{i=1}^m(Y^2+c_i),
 \qquad F(T)=A P(T+u)-3.
$$

The polynomial $A P(Y)-3$ is primitive and Eisenstein at $3$:
its leading coefficient is coprime to $3$, every other coefficient
is divisible by $3$, and its constant coefficient is $-3$.
Translation preserves irreducibility, so $F$ is irreducible of
degree $d$. Also

$$
                F(0)=A u\prod_i(u^2+c_i)-3\equiv0\pmod N.
$$

Let $\alpha$ be a root of $F$, put $\gamma=\alpha+u$, and let
$K=\mathbb Q(\gamma)$. The chosen atoms are

$$
                   \zeta_0=\gamma,
                \qquad \zeta_i=\gamma^2+c_i\quad(1\le i\le m).
$$

Their supplied descriptions, the polynomial, and the CRT arithmetic
have polynomial bit cost in $n=\mathrm{bitlength}(N)$ and numerical
$m$. Coefficient heights are $O(d(n+\log(d+1)))$ bits. Numerical
$N,A,c_i$ are not enumerated.

## 2. The modular map, norms, and common ideal direction

For an actual integral model put $\beta=A\gamma$. It satisfies

$$
       g(T)=T\prod_i(T^2+A^2c_i)-3A^{d-1}=0.
$$

The polynomial $g$ is monic and integral, and $g(Au)\equiv0\pmod N$.
Thus $\beta\mapsto Au$ defines a map
$\mathbb Z[\beta]\to\mathbb Z/N\mathbb Z$. Localize at $A$
and at the supplied atoms, whose images are units. This gives

$$
           \gamma\longmapsto u=\sigma_0,
               \qquad \gamma^2+c_i\longmapsto\sigma_i.
$$

No discriminant inversion or evaluation of arbitrary rational
pivots is assumed. This is the explicit localized atom ring.

The monic rational minimal polynomial of $\gamma$ is $P(Y)-a$.
Its constant coefficient and its remainders modulo $Y^2+c_i$ give

$$
 \mathrm N_{K/\mathbb Q}(\gamma)=a,
 \qquad \mathrm N_{K/\mathbb Q}(\gamma^2+c_i)=a^2,
 \qquad \gamma\prod_i(\gamma^2+c_i)=a.
$$

In particular every atom has positive norm.

Let $J=(\gamma)$ be its principal fractional ideal in the maximal
order of $K$. Then

$$
                          (\gamma^2+c_i)=J^2
                          \qquad(1\le i\le m).
$$

This equality needs no computation of that maximal order or
factorization of $A$. At a prime ideal over $p\nmid3A$, the monic
equation makes $\gamma$ integral; all atoms are integral and the
valuation of their product $a$ is zero, so each valuation is zero.
At $p\mid A$, some atom has negative valuation. Consequently
$v(\gamma)<0$, and integrality of $c_i$ gives
$v(\gamma^2+c_i)=2v(\gamma)$.
At $p=3$, the product equation first forces $v(\gamma)>0$.
If $2v(\gamma)\ge v(3)$, its left side has valuation at least
$v(\gamma)+m v(3)>v(3)$, a contradiction. Hence
$2v(\gamma)<v(3)\le v(c_i)$, so again every quadratic atom has
valuation $2v(\gamma)$; in fact $d v(\gamma)=v(3)$.
These cases cover all prime ideals.

## 3. Exactly one real embedding, but no forced rank excess

For every real $x$,

$$
 P'(x)=\prod_i(x^2+c_i)
       +2x^2\sum_i\prod_{j\ne i}(x^2+c_j)>0.
$$

Since $P$ has odd degree, $P(x)=a$ therefore has exactly one real
solution. The signature of $K$ is $(1,m)$, and its unit rank is $m$.

The subgroup generated by the $m+1$ atoms has valuation rank at
most one, by the ideal law above. It therefore has rank at most
$m+1$. It has no torsion: an odd-degree number field has only
$\pm1$ as roots of unity, and $-1$ has negative norm, whereas all
elements of this subgroup have positive norm.

Thus the construction supplies $m+1$ rows against a rank ceiling of
$m+1$. This proves neither independence nor a nonzero relation.
In particular it does not meet the earlier sufficient condition of
having more independently seeded rows than the available rank.

Adding the known scalar $a=\prod_{i=0}^m\zeta_i$ gives the displayed
product relation, but its available private root is
$\prod_{i=0}^m h_i$. Its actual seed-incidence column is the sum
of the existing columns. That relation cancels the seed incidence
over the integers and provides no fresh root choice.

This degree cost is intrinsic to the literal product construction,
not to all possible field constructions. Pairwise coprime monic
factors of degrees $t_i$ in $A\prod_i h_i-c$ consume degree
$\sum_i t_i$. Using $m$ quadratics and one linear factor therefore
produces exactly degree $2m+1$. General norm-prescription equations
need not impose constant polynomial remainders and are not covered
by this degree accounting.

## 4. The constant-row extension closes exactly

Put $\delta=\gamma^2$. Since $[K:\mathbb Q(\delta)]\le2$ divides
the odd integer $d$, $\delta$ generates $K$. Its monic minimal
polynomial is therefore

$$
                    G(X)=X\prod_i(X+c_i)^2-a^2.
$$

For every rational $c$ this gives the exact identity

$$
       \mathrm N_{K/\mathbb Q}(\gamma^2+c)
                  =a^2+c\prod_i(c-c_i)^2.
$$

Equal norm $a^2$ occurs only at $c=0$ or an existing $c_i$.
The former is the derived atom $\gamma^2$, with seed column twice
that of $\gamma$; the latter repeat acquired rows. Thus this
one-coordinate extension supplies no new independently seeded atom.

## 5. All negative-discriminant quadratic extensions close as well

Let $q(T)=T^2+bT+c\in\mathbb Z[T]$ have negative discriminant,
and let $\theta,\bar\theta$ be its complex roots. Suppose

$$
                       \mathrm N_{K/\mathbb Q}(q(\gamma))=a^2.
$$

By the resultant identity this says
$|P(\theta)-a|^2=a^2$, and hence $|P(\theta)|\le2a<1$.
But

$$
               |P(\theta)|^2=\mathrm{Res}(q,P)
                         \in\mathbb Z_{\ge0}.
$$

It must be zero. The monic quadratic $q$ is irreducible over
$\mathbb Q$, so it divides $P$. Its only possibilities are the
original $T^2+c_i$.

There is also an exact reducible-case filter. A reducible monic
integer quadratic has integer roots $r,s$. The same norm equation
becomes

$$
                   P(r)P(s)=a\bigl(P(r)+P(s)\bigr).
$$

If both integer values are nonzero, division would give
$1/P(r)+1/P(s)=1/a>2$, impossible because each reciprocal has
absolute value at most one. Thus both values are zero. The only
real root of $P$ is zero, so $r=s=0$ and $q=T^2$.
Consequently a genuinely new monic integer quadratic of norm
$a^2$ must have positive nonsquare discriminant.

These are restrictions of this explicit family and norm target.
They are not lower bounds for arbitrary quadratic-atom acquisition.

## 6. An explicit noncollinear equation and a direct ideal certificate

For arbitrary integers $b,c$, let $r,s$ be the roots of
$q(T)=T^2+bT+c$, and define the integer trace
$S(b,c)=P(r)+P(s)$. There is no need to acquire the roots to
compute it. If $P(T)=\sum_k p_kT^k$, use

$$
 T_0=2,\qquad T_1=-b,\qquad
 T_k=-bT_{k-1}-cT_{k-2},\qquad
 S(b,c)=\sum_k p_kT_k.
$$

An explicit two-coordinate contraction avoids expanding $P$. Start
with $(v_0,u_0)=(0,1)$ and, for $1\le i\le m$, update

$$
 v_i=(c_i-c)v_{i-1}+bc\,u_{i-1},\qquad
 u_i=-b v_{i-1}+(c_i-c+b^2)u_{i-1}.
$$

The pair represents the actual linear remainder $v_i+u_iT$ of
$T\prod_{j\le i}(T^2+c_j)$ modulo $T^2+bT+c$. Consequently
$S(b,c)=2v_m-bu_m$. There are $m$ arithmetic updates. If the
integer inputs to this contraction have at most $L$ bits, the
intermediate coordinates have $O(m(L+1))$ bits, so the complete
contraction has polynomial bit cost, including all intermediate
arithmetic.

The seven finite identities in
[MixedQuadraticNorm](mixed-quadratic-norm-formalization.md) check
the literal remainder multiplication and evaluation, its factored
norm and trace, and the shifted product at the two roots. They do
not assume a successful candidate. The number-field resultant
identification, construction, ideal laws, signature, probabilities,
bit-cost estimates and candidate search remain ordinary arguments.

The resultant gives the exact formula

$$
 \mathrm N_{K/\mathbb Q}(q(\gamma))
   =a^2+c\prod_i\bigl((c-c_i)^2+b^2c_i\bigr)-aS(b,c).
$$

Indeed $rs=c$ and
$(r^2+c_i)(s^2+c_i)=(c-c_i)^2+b^2c_i$.
Thus the prescribed norm is equivalent to the single integer equation

$$
       A c\prod_i\bigl((c-c_i)^2+b^2c_i\bigr)=3S(b,c).
$$

All terms can be evaluated in polynomial bit work in the supplied
description, numerical $m$, and the bit lengths of $b,c$. The
recurrence has $d$ stages, and its intermediate heights are
polynomial in these quantities. This is an acquired verification
operation, not an acquired search over numerical coefficient ranges.

For the useful subfamily $b,c\in3\mathbb Z$, the norm equation
itself also certifies the desired common ideal:

$$
                              (q(\gamma))=J^2.
$$

At primes over $A$, the leading term $\gamma^2$ has strictly
smaller valuation than the other two terms. At $3$, its valuation
$2v(\gamma)<v(3)$ is again strictly smaller, since $3\mid b,c$.
Away from $3A$, $q(\gamma)$ is integral and its exact norm $a^2$
has zero valuation, so each local valuation is zero. This proves
the ideal equality without a maximal-order or ideal-factorization
oracle.

Given a further exposed unit square $\sigma$, the actual modular
evaluation condition is just

$$
             b,c\equiv0\pmod3,\qquad
                  c\equiv\sigma-u^2-bu\pmod N.
$$

A new solution of these congruences and the integer norm equation,
chosen using only public data, would add a positive-norm atom with
the correct ideal and modular image. One extra independently seeded
row would exceed the $m+1$ rank ceiling; the exact shared relation
algorithm could then obtain a seed-visible relation using the
ordinary torsion-free and private-root arguments.

The subsequent [bounded-height unit algorithm](cubic-unit-saturation.md)
closes the search within a supplied coefficient-bit bound $L$, for fixed
$m$ when a full-rank family of short units is available. It finds every
such solution in polynomial work in the field description and numerical
$L$, by enumerating units and filtering their quadratic coordinates.
This applies directly to the complex cubic and the degree-seven
modulo-four construction. It does not enumerate numerical coefficient
boxes of size $2^L$.

What remains is a sufficient fixed-input probability that a public
field construction admits a new prescribed image within a polynomial
coefficient-bit bound. The short shared-power descriptions in the
[coverage theorem](mixed-unit-image-coverage.md) can have exponentially
large expanded height and do not imply this stronger property.
The public-data-only seed rule remains necessary for the factor readout.

## 7. Why a one-parameter replacement is insufficient

The shared-linear-coefficient quadratic family is part of a more
general exact restriction. Suppose an odd-degree field $K$ of degree
$d$ contains $d$ atoms

$$
                   U(\alpha)+t_iV(\alpha),
$$

where $V(\alpha)\ne0$, the $t_i$ are distinct integers, and their
norms are the same positive number. Put $\eta=U(\alpha)/V(\alpha)$,
$e=[\mathbb Q(\eta):\mathbb Q]$, and $r=d/e$. The integer $r$
is odd. Equality of the norms implies that the degree-$e$ polynomial
$\mathrm N_{\mathbb Q(\eta)/\mathbb Q}(\eta+T)$ takes the same
value at all $d$ distinct $t_i$: raising to the odd power $r$ is
injective on the reals. Hence $e=d$.

If the original atoms also have one common principal fractional
ideal, dividing by $V(\alpha)$ transfers that equality to
$\eta+t_i$. Their norm polynomial is a constant plus
$\prod_i(T-t_i)$. The
[equal-norm linear-family theorem](prescribed-norm-seed-family.md#6-a-signature-restriction-for-the-whole-equal-norm-linear-family)
therefore forces total reality when $d\ge5$.
Rational affine pencils reduce to this case by clearing their finite
parameter denominators. Thus varying both quadratic coefficients along
one affine line does not avoid the restriction for a pencil containing
$d$ distinct equal-norm atoms. This theorem does not exclude every
shorter-pencil strategy: the present rank target asks for only $m+2$
atoms, which is less than $d$ when $m\ge2$. For the present family,
the exclusion of a new $b=0$ row follows independently from the exact
norm formula in §4, rather than from this $d$-row pencil theorem.

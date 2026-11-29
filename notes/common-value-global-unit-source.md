# Common value divisors give global units and fixed-support ratios

The paired square-target sources admit a smaller group than their
bad-discriminant S-unit bounds suggest. An integral change of the two
point coordinates gives the certificate directly. Equal top targets
produce global units; the internal two-choice targets produce units
supported only above 3. The algorithm acquires both the element and
its inverse without factoring a determinant or discriminant.

This strengthens the representations in the
[distinct-top source](planted-top-square-unit-source.md) and the
[internal determinant source](planted-determinant-s-unit-source.md).
Their point acquisition, conditioned coefficient laws and admission
costs are unchanged. Enough atoms in shared fields and control of the
rational corrections remain necessary.

## 1. An integral binary-form quotient

Let $F\in\mathbb Z[X,Y]$ be homogeneous of degree $d\ge1$. Let
$P_i=(x_i,y_i)$ be primitive integer points, and suppose

$$
 D=x_1y_2-x_2y_1\ne0,\qquad
 v,a,b\in\mathbb Z\setminus\{0\},\qquad v\mid D^2,
 \qquad F(P_1)=av,\quad F(P_2)=bv.
$$

Then the explicitly computed polynomial

$$
             \Phi(Z)=\frac{F(x_1-Zx_2,y_1-Zy_2)}{v}
$$

has integer coefficients, degree $d$, constant coefficient $a$ and
leading coefficient $(-1)^d b$.

Here is the divisibility proof, including the primitive-point
condition. Extended gcd acquires an integer point $Q_0$ with
$\det(P_1,Q_0)=1$. Write

$$
 P_2=uP_1+DQ_0,\qquad \gcd(u,D)=1,
 \qquad
 H(X,Y)=F(XP_1+YQ_0)=\sum_{j=0}^d h_jX^{d-j}Y^j.
$$

The gcd equality follows because the change of coordinates is
unimodular and $P_2$ is primitive. Since $h_0=av$ and
$H(u,D)=bv$, reducing the latter identity modulo $v$ gives

$$
                         v\mid h_1u^{d-1}D.
$$

Terms with $j\ge2$ vanish modulo $v$ because $v\mid D^2$.
Also $\gcd(u,v)=1$, so $v\mid h_1D$. In

$$
 F(P_1-ZP_2)=H(1-uZ,-DZ)
$$

the $j=0$ term is divisible by $v$, the $j=1$ term is divisible
by $h_1D$, and every higher term is divisible by $D^2$.
This proves coefficientwise divisibility. Evaluating at $Z=0$
and taking the coefficient of $Z^d$ proves the two endpoint claims.

All quantities are acquired by integer arithmetic. Expanding the
degree-$d$ substitution and dividing its coefficients by the supplied
$v$ have polynomial bit cost in the expanded form and point inputs.
The proof does not require the prime factorization of any integer.

For $d\ge2$, the finite coefficient argument and equal-value inverse are
[Lean-checked](common-value-binary-form-formalization.md).
The module derives the linear divisibility and actual transformed
quotient from the two values and an acquired inverse certificate.
Unimodular-coordinate acquisition, the field interpretation below,
rank and expected-work statements remain ordinary proofs.

## 2. A primitive field generator and its unit certificate

Assume further that $f(X)=F(X,1)$ has degree $d$ and is irreducible
over $\mathbb Q$. Put $K=\mathbb Q(\alpha)$ with $f(\alpha)=0$,
and define

$$
       \xi_i=x_i-y_i\alpha,\qquad
       \eta=\xi_1/\xi_2.
$$

Both $\xi_i$ are nonzero because their homogeneous values are
nonzero. The determinant also gives

$$
 y_1-y_2\eta=-D/\xi_2\ne0,\qquad
 \alpha=\frac{x_1-x_2\eta}{y_1-y_2\eta}.
$$

Consequently $\mathbb Q(\eta)=K$. Homogeneity shows
$\Phi(\eta)=0$, so the degree-$d$ polynomial $\Phi$ is a
scalar multiple of the minimal polynomial of $\eta$. In particular

$$
                   \mathrm{Norm}_{K/\mathbb Q}(\eta)=a/b.
$$

The monic polynomial $(-1)^d\Phi(Z)/b$ has coefficients in
$\mathbb Z[1/b]$. Thus $\eta$ is integral away from primes
dividing $b$. Writing $\Phi(Z)=\sum_{j=0}^d q_jZ^j$ gives
the explicit inverse identity

$$
             a\eta^{-1}=-\sum_{j=1}^d q_j\eta^{j-1}.
$$

Equivalently the reversed polynomial divided by $a$ is monic for
$\eta^{-1}$ over $\mathbb Z[1/a]$. Hence $\eta$ is an
S-unit for the maximal-order primes above rational divisors of
$|ab|$. This conclusion does not require computing that order.

There is also a finite integral-order description: $\vartheta=b\eta$
satisfies the monic integer polynomial

$$
                 (-1)^d b^{d-1}\Phi(T/b).
$$

Its constant coefficient is $(-1)^d ab^{d-1}$, so the same
inverse identity puts both $\eta$ and $\eta^{-1}$ in
$\mathbb Z[\vartheta,1/(ab)]$. Their coordinates in the supplied
field are acquired by polynomial reduction and extended gcd, or
rational linear algebra for multiplication by the nonzero $\xi_2$.
All coordinate and inverse bit lengths are polynomial in the
expanded field, point and target descriptions. No global square-root
oracle, maximal order, or ideal factorization is used.

If $a=b=1$, the polynomial $(-1)^d\Phi$ is monic with unit
constant coefficient. Thus $\eta$ and its inverse are global
algebraic integers: $\eta\in\mathcal O_K^\times$, with norm one.
More generally $a,b\in\{1,-1\}$ also give a global unit.

For modular use retain an actually acquired evaluation map in which
$\xi_2$ is a unit, as supplied by the source's leading-coefficient
and derivative guards and the atom evaluation tests. Then

$$
           \psi(\eta)=\psi(\xi_1)/\psi(\xi_2).
$$

The construction of the integer polynomial divides by $v$ over
$\mathbb Z$, before any modular evaluation. It does not authorize
inverting $v$ or $D$ modulo $N$. The ratio is evaluated through
the original legally invertible atom. In the two applications below
the numerator is also a unit, and the only additional displayed
localization prime is 3, already a unit on the preprocessed input.

## 3. The two acquired source applications

For the distinct-top source, $F(P_1)=F(P_2)=D^2$. Take
$v=D^2$ and $a=b=1$. Every acquired pair therefore supplies a
primitive global unit $\eta$, with its monic defining polynomial
and inverse. The earlier containment of determinant primes in the
bad discriminant remains true, but none of that support is needed
for this ratio's rank bound.

There is a direct modular map on the actual order $\mathbb Z[\eta]$.
The acquired top branch has $D$ a unit modulo $N$ and
$z=G_1/G_2$ a verified unit. Substituting the source root
$m_N=rQ^{-1}$ into the homogeneous identity gives
$F(P_1-zP_2)=0\pmod N$; division by the unit $D^2$ gives
$\Phi(z)=0$. Thus the monic minimal polynomial presents the
map $\eta\mapsto z$ on $\mathbb Z[\eta]$, without inverting
a discriminant or computing a maximal order. The earlier leading
and derivative gates remain conservative acquired-source guards;
this observation does not remove or reprice their sampling work.

For the selected internal source,

$$
 D=\ell\delta,\qquad v=\ell\delta^2,\qquad
 F(P_1)=v,\qquad F(P_2)=z_2^2v,\quad z_2\in\{1,3\}.
$$

Since $D^2=\ell v$, the theorem applies with $a=1$ and
$b=z_2^2\in\{1,9\}$. Thus $\eta$ is supported only above
3, with norm $z_2^{-2}$. In fact $\eta^{-1}$ is integral;
its defining polynomial has leading coefficient one and constant
coefficient $(-1)^d z_2^2$. Both directions of the S-unit
certificate are acquired without factoring $\delta$.

The existing simple-parent test, whole-target restart policy,
coefficient acceptance and primitive/leading gates still apply.
This algebraic postprocessing introduces no rejection and does not
alter the exact conditioned public-field law. It improves the group
containing the already acquired ratio; it does not turn that internal
ratio into a new independent private seed.

## 4. Actual top incidence and saved-root correction

Use the source convention $G=QX-rY$ and $G_i=G(P_i)=-p_i n_i$,
where the distinct top primes $p_i>B$ and the factored positive
$n_i$ are $B$-smooth. The legal source map satisfies

$$
             \psi(\xi_i)=G_i/Q,\qquad
             \psi(\eta)=G_1/G_2.
$$

For either occurrence sign $c_1,c_2\in\{1,-1\}$, put
$e=(c_1+c_2)/2\in\{-1,0,1\}$. The exact modular identity is

$$
 p_1^{c_1}p_2^{c_2}
       =(-G_2)^{2e}\,
          \frac{\psi(\eta)^{c_1}}{n_1^{c_1}n_2^{c_2}}.
$$

It follows by substituting
$\xi_1^{c_1}\xi_2^{c_2}=\eta^{c_1}\xi_2^{2e}$ into the
two top identities. Every denominator is a verified unit. The
square root $(-G_2)^e$ of the displayed correction is public and
computed directly from the point; neither a field square root nor
the earlier norm normalization is needed.

For an actual paired row, multiply these public roots to obtain
$t_i$ and replace its released square and saved root by

$$
                         R_i/t_i^2,\qquad h_i/t_i.
$$

This is a bijection on the complete private square-root fiber,
conditional on all public data. Independent original fibers remain
independent when the actual row construction supplies them; reusing
a root does not create a new one. The corrected row has only the
global unit ratios in its field coordinates and signed $B$-smooth
rational corrections. All occurrences, corrections and inverses
are charged in the written row input.

## 5. The improved rank and the remaining construction

For supplied top ratios in $J$ actual fields, the available total
free-rank bound is now

$$
                 r_*\le\pi(B)+\sum_{j=1}^J(r_{1,j}+r_{2,j}-1)
                       \le\pi(B)+\sum_{j=1}^J(d_j-1).
$$

This removes the bad-support term
$d_j\,\mathrm{bitlength}(A_j\mathrm{disc}(f_j))$ from the
paired-top representation. The rational $\pi(B)$ term remains.
Listing only encountered rational primes is allowed, with actual
rank recomputed, but does not itself bound that rank by a polynomial.

If a field also supplies the selected internal ratios, let $g_{3,j}$
be its number of maximal-order primes above 3. That field's combined
subgroup has free rank at most

$$
                 r_{1,j}+r_{2,j}-1+g_{3,j}\le2d_j-1.
$$

Use these larger field terms in $r_*$ when internal ratios are
included. The upper bound needs no factorization of 3 in the field.
All these ratios have positive rational norms. At the retained odd degrees,
the only roots of unity are $\pm1$, and $-1$ has negative norm.
Thus the field subgroups generated by these particular ratios are
torsion free. Let $H$ be the subgroup generated by the actual
supplied rows in their direct product with the rational corrections.
Its only possible torsion is the rational sign. Consequently
$\dim_{\mathbb F_2}(H/H^2)\le r_*+1$ for this supplied system.
More than $r_*+1$ rows carrying independent saved-root fibers
therefore guarantee an exact relation with an odd coefficient. The
[existing relation acquisition and readout](s-unit-relation-readout.md)
then apply to the actual atom and incidence matrices, with all
expanded input and failed-source work charged. This statement does
not assume those many rows have already been acquired at low cost.

In particular one fresh field per pair gives no guaranteed relation
surplus. Shared-field value acquisition still has its actual degree,
coefficient-mesh and mixture-weight costs. The $B$-smooth cofactors
still need rational parity relations or acquired public square
corrections. Internal ratios have known rational images $G_1/G_2$;
their existence alone does not supply the missing private incidence.

The completed improvement is an explicit smaller representation of
both existing sources, with polynomial postprocessing and unchanged
private-root law. It supplies no new common-pool theorem, field-sharing
rate or smaller complete factoring exponent.

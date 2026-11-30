# Integral units from a principal anchor and square targets

A monic field presentation with constant coefficient $P$ can turn each
suitable point of value $P^2$ into a global norm-one unit. The construction
uses an integer quotient and two coefficient lists. It requires no
factorization of $P$, determinant, or discriminant, and works for composite
$P$.

This is a deterministic compiler for supplied points. The remaining source
task is to acquire enough points in one field, with a useful original
private-root incidence and a charged probability law.

## The supplied presentation and point

Let $d\ge2$ and let

$$
 f(X)=P+h_1X+\cdots+h_{d-1}X^{d-1}+X^d
       \in\mathbb Z[X]
$$

be irreducible, with $P\ne0$. Put $K=\mathbb Q(\alpha)$, where
$f(\alpha)=0$, and use the written order $\mathbb Z[\alpha]$.
Let $F(X,Y)=Y^d f(X/Y)$ denote the integer homogenization.
Supply integers $c,b$ and a Bezout certificate for $\gcd(b,P)=1$, with

$$
                         F(Pc,b)=P^2.
$$

These are exact, polynomial-time checks on the written input. Define

$$
 Q(X)=\frac{f(X)-P}{X},\qquad
 R(X)=\frac{Q(X)-h_1}{X}.
$$

Both divisions are exact in $\mathbb Z[X]$.

## Acquiring the integer quotient

Expand the supplied target and cancel the nonzero integer $P$:

$$
 P=b^{d-1}(b+c h_1)+P c^2 T
$$

for the explicitly evaluated integer tail $T$. Hence
$P\mid b^{d-1}(b+c h_1)$. The acquired inverse of $b$ modulo $P$
gives

$$
               t=\frac{b+c h_1}{P}\in\mathbb Z.
$$

Compute this quotient by integer division and verify its defining equation.
No prime factorization is used in the cancellation.

## An integral formula and a complete unit certificate

The output is the element

$$
                         \eta=tQ(\alpha)-cR(\alpha).
$$

Its coordinates are integers. The identities
$\alpha Q(\alpha)=-P$, $Q(\alpha)=h_1+\alpha R(\alpha)$,
and $b+c h_1=Pt$ give the literal certificate

$$
                 \alpha^2\eta=Pc-b\alpha.
$$

Monicity gives
$\mathrm{Nm}(\alpha)=(-1)^dP$ and
$\mathrm{Nm}(Pc-b\alpha)=F(Pc,b)=P^2$. Taking norms and
canceling the nonzero integer $P^2$ therefore proves

$$
                          \mathrm{Nm}(\eta)=1.
$$

In the power basis of $\mathbb Z[\alpha]$, multiplication by
$\eta$ is an integer matrix of determinant one. Its adjugate applied
to the coordinate vector of $1$ computes an inverse in the same written
order. Thus the output is a genuine global unit, with a verified inverse.
Computing a maximal order is unnecessary.

All of this has polynomial bit cost in the expanded degree, form, point,
and Bezout inputs. The coefficient vector of $\eta$ is obtained from
two scalar multiples of the supplied lists. Polynomial reduction,
the multiplication matrix and its adjugate have polynomial written size
and can be checked by exact integer arithmetic.

## Evaluation and the retained square correction

For an acquired residue $L$ with $f(L)=0\pmod N$, the monic
presentation gives a map $\mathbb Z[\alpha]\to\mathbb Z/N$.
Evaluate the integral formula directly:

$$
                         E_\eta=tQ(L)-cR(L)\pmod N.
$$

This evaluation divides by neither $P$ nor $L$. It maps the integral
inverse too, so $E_\eta$ is a unit.

If a source additionally supplies a unit $L$ and the actual image

$$
                         Pc-bL=R_0 z^2\pmod N
$$

with $z$ a public unit, then

$$
                       E_\eta=R_0(z/L)^2\pmod N.
$$

A saved root $h^2=R_0$ is transported to $hz/L$. This is a bijection
on its complete fiber for every fixed public transcript. The compiler
creates no additional independent private direction by itself.

## Formal scope and source coupling

`Wimmelbilder.PrincipalAnchorUnit` derives the coefficient divisibility
and integer quotient from the actual homogeneous value and a Bezout
certificate. It proves the literal ring identity, composes the quotient
and identity through a coefficient homomorphism, and derives a norm-one
unit in a finite free integer algebra from the two explicit norm values.
The identification of those norms with the monic field polynomial,
the bit-cost accounting, and the source interpretation above are ordinary
mathematical arguments.

For several supplied points this produces one unit per point against
the same anchor. Original seed incidence, signature and the probability
of acquiring the points must be assessed jointly. In particular,
norm-$P$ and norm-$P^2$ points whose pair determinants are all divisible
by $P$ still obey the weighted real-center bound when their maximum
value is $P^2$. This compiler does not remove that geometric constraint;
known varying square cofactors require their own point and field law.

## An actual universal cubic source for one saved square

There is also a direct source that needs no supplied point or anchor.
For every unit $R_0$ modulo an odd integer $N\ge3$, it constructs a
one-real cubic field and a norm-one global unit whose image is exactly
$R_0$. Its complete bit work is polynomial in $n=\mathrm{bitlength}(N)$.
The construction below is separate from the supplied-point compiler
above: its unit is the monic generator itself.

Write $[z]_N$ for the least nonnegative representative. Compute
$R_0^{-1}$ by extended gcd. Let $r=[-R_0^2-R_0^{-1}]_N$, and choose

$$
 B=\begin{cases}
 r,&r\text{ is odd},\\
 r+N,&r\text{ is even}.
 \end{cases}
$$

Thus $B$ is the unique positive odd representative of that residue
below $2N$, including $B=N$ when $r=0$. Set

$$
 s=[R_0-B^2]_N,\qquad A=2B^2+2s,
 \qquad f_0(X)=X^3-AX^2-BX-1.
$$

These are actual integer choices, with

$$
 \begin{gathered}
 1\le B\lt2N,\qquad B\equiv-R_0^2-R_0^{-1}\pmod N,\\
 2B^2\le A\lt2B^2+2N,\qquad A\equiv2R_0\pmod N,
 \qquad 2\mid A.
 \end{gathered}
$$

No primality search, coefficient rejection, integer factorization or
global square-root acquisition occurs in this compiler.

### The field, unit and legal public map

Modulo two the polynomial is $X^3+X+1$. Neither element of
$\mathbb F_2$ is a root, so this cubic is irreducible modulo two
and hence over $\mathbb Q$. Let $K_0=\mathbb Q(\theta)$ with
$f_0(\theta)=0$. Its discriminant is

$$
 \Delta_0=A^2B^2+4B^3-4A^3-18AB-27.
$$

The inequality $A\ge2B^2$ gives
$A^2B^2\le A^3$ and $4B^3\le2AB$, so

$$
                   \Delta_0\le-3A^3-16AB-27\lt0.
$$

Consequently $K_0$ has exactly one real embedding and one conjugate
pair of complex embeddings. The literal identity

$$
                  \theta(\theta^2-A\theta-B)=1
$$

provides the inverse in $\mathbb Z[\theta]$, and the monic constant
coefficient gives $\mathrm{Nm}_{K_0/\mathbb Q}(\theta)=1$.
Thus $\theta$ is a genuine global norm-one unit.

The selected congruences also give both identities

$$
                    f_0(R_0)=0,\qquad
                    f_0'(R_0)=R_0^{-1}\pmod N.
$$

Indeed the first expression reduces to
$R_0^3-2R_0^3+(R_0^2+R_0^{-1})R_0-1=0$;
the derivative reduces to
$3R_0^2-4R_0^2+R_0^2+R_0^{-1}$.
There is therefore an acquired map

$$
       \psi_0:\mathbb Z[\theta]\longrightarrow\mathbb Z/N\mathbb Z,
       \qquad \psi_0(\theta)=R_0,
$$

and its derivative is a unit for every input unit $R_0$. The displayed
integral inverse maps to $R_0^{-1}$. No anchor, discriminant or
nonunit residue is inverted.

All heights are charged. In particular
$A\lt8N^2+2N$, so the polynomial, the unit, its inverse and the
public map have $O(n)$ written bits in this fixed degree. Computing
$r,s,A,B$ uses only modular arithmetic and one extended gcd. Exact
integer arithmetic therefore gives a deterministic polynomial bit
bound for every supplied unit, including its full output description.

### An actual private-root sampler and its complete fiber

For the saved-root statement let $N=pq$, where $p,q$ are distinct odd
primes. Draw $h$ uniformly from $\mathbb Z/N\mathbb Z$ and compute
$g=\gcd(h,N)$. Return a proper factor when $1\lt g\lt N$;
repeat on $g=N$. On $g=1$, publish $R_0=h^2\bmod N$ and the
deterministic compiler output, retaining $h$ privately.

The reference process that rejects every nonunit has raw field
probability

$$
 \frac{\varphi(N)}N=(1-1/p)(1-1/q)\ge\frac8{15}.
$$

It consequently needs at most $15/8$ proposals in expectation.
Returning a proper factor can only shorten that process. Uniform
residue acquisition, gcd, squaring and every compiler operation have
polynomial expected bit work, so the complete source-or-factor
procedure does too. It has no uncharged prime, point, environment or
coefficient acquisition step.

Conditional on a field return and its entire public record, $h$ is
exactly uniform on all four roots of $R_0$. The unit gate depends only
on whether $R_0$ is a unit, and every coefficient, map and later public
choice in the compiler is a deterministic function of $R_0,N$.
Thus all four preimages have the same proposal mass. Previous failed
proposals use fresh independent randomness. The public record consists
of $N,R_0$, the coefficients and map, together with any independent
public reader coins. This source creates one saved direction.

### Exact square-root readout and the remaining rank

The unit derivative makes the readout legal if the acquired unit happens
to be a global square. Suppose $\beta^2=\theta$ in $K_0$.
Then $\beta$ is an algebraic integer. The trace-dual identity for the
monic power basis gives an acquired polynomial $H\in\mathbb Z[X]$
of degree at most two with

$$
                        H(\theta)=f_0'(\theta)\beta.
$$

For completeness, an algebraic integer lies in the trace dual of
$\mathbb Z[\theta]$, since its product with every element of that
order has integer trace. This dual is
$f_0'(\theta)^{-1}\mathbb Z[\theta]$, which proves the asserted
integral coefficients. They can be computed from the exact coordinates
of $\beta$. The existing
[complete field-square reader](number-field-square-kernel.md) finds
such a $\beta$ or certifies that none exists in polynomial expected
bit work in this fixed degree; the coordinate and height bounds are
polynomial in the written source input.

Define the public residue

$$
        d=H(R_0)\,f_0'(R_0)^{-1}=R_0H(R_0)\pmod N.
$$

The integer polynomial identity modulo the monic $f_0$ gives
$d^2=R_0$. For each fixed public reader transcript, the saved $h$
remains uniform on its four roots. Exactly two roots give a proper
factor through $\gcd(h-d,N)$, so the conditional factor probability
is exactly one half. This conclusion is conditional on the actual
global-square event; it does not supply a lower bound for that event.

The norm-one unit group of a one-real cubic has free rank one and
trivial torsion. The acquired $\theta$ is nontrivial because its
minimal polynomial has degree three, so its cyclic subgroup really
has rank one. A single such unit need not be a square in $K_0$.
Equivalently, the binary square kernel on this one supplied atom may
be zero or one-dimensional; the exact reader determines which occurs.
There is no rank surplus from this universal one-unit source and no
second independent private direction. An overall factoring bound
requires an additional acquired relation or a proved positive rate
for the global-square event, neither of which is asserted here.

The [actual canonical-source count](universal-cubic-square-admission.md)
now proves that this square-event probability is at most
$7560/\sqrt N$. Including the initial gcd exits, its specified fresh
repetition procedure needs $\Omega(\sqrt N)$ trials on balanced inputs.
This leaves the polynomial unit compiler intact and directs the next
construction toward useful relations in a common field or a different
arithmetic source law.

The companion
[`Wimmelbilder.UniversalCubicUnitSource`](../formalization/Wimmelbilder/UniversalCubicUnitSource.lean)
has six public claims: `universal_cubic_monic_constant`,
`universal_cubic_explicit_unit`, `universal_cubic_modular_calibration`,
`universal_cubic_mod_two`, `universal_cubic_mod_two_no_root`, and
`universal_cubic_discriminant_negative`. They prove the actual monic
polynomial and constant coefficient, the explicit inverse at a root,
the modular root and unit derivative, the literal reduction modulo two,
absence of roots of that cubic in $\mathbb F_2$, and negativity of the
displayed integer expression. Its identification with the cubic
discriminant, the irreducibility, signature, field norm, finite sampler
law, height and bit-cost estimates, trace-dual interpretation and
conditional factor probability above remain ordinary mathematical proofs.

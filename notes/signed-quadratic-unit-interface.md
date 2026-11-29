# Signed quadratic units and an acquired compatible pair

Allowing both constants $1$ and $-1$ changes the literal quadratic
interpolation problem. It supplies an explicit compatible pair that
the all-positive-sign formulation does not contain. The pair, its
public square-image source, and a modular-root completion are acquired
below. They do not yet supply enough unit rows in an admissible field
to improve the complete factoring bound.

## 1. The signed global reduction

Suppose an acquired monic irreducible $F\in\mathbb Z[T]$ has degree
$d=2s-1$, exactly one real root, and a public root $u$ modulo the
fixed odd semiprime $N=pq$. Let $\alpha$ denote its field generator.
For integer endpoints and signs, put

$$
 h_i(T)=(T+v_i)(T+w_i)+\epsilon_i,
 \qquad \epsilon_i\in\{1,-1\},
 \qquad F\equiv T+v_i\pmod{h_i}.
$$

The literal resultant identity gives

$$
 \mathrm N(h_i(\alpha))
   =\mathrm{Res}(F,h_i)
   =\mathrm{Res}(h_i,T+v_i)=\epsilon_i.
$$

Thus all $h_i(\alpha)$ are global units. More concretely, multiplication
by $h_i(\alpha)$ on $\mathbb Z[\alpha]$ has integer matrix and
determinant $\epsilon_i$; its adjugate supplies an inverse in that
same order. Evaluation $\alpha\mapsto u$ is therefore a valid unital
ring evaluation on the atoms and their inverses, without a derivative
or denominator assumption.

The unit free rank is $s-1$. Consequently $s$ such units have a
nonzero exact integer relation, acquired in polynomial work in their
full explicit description by the
[shared relation engine](s-unit-relation-readout.md). If their images

$$
                         R_i=h_i(u)=z_i^2\pmod N
$$

come with the fresh joint private-root law of
[torsion-image pooling](torsion-image-pooling.md), the odd-degree
readout uses at most three admitted models in expectation. Negative
norms do not invalidate that readout: dividing an exact relation by
its coefficient gcd may give algebraic product $-1$, and pooling
handles its ordinary residue.

This statement charges the actual field, units, exact relation work
and model admission as in the pooling theorem. It does not construct
$F$ or prove an admission probability. In particular, arbitrary
public squares cannot simply be assigned to field units. All data
selection must use their public images and independent public coins,
with the valid evaluation and surviving private-root law proved.

## 2. Exact two-quadratic interpolation

Work in the shifted coordinate $X=T+v_i$ and write

$$
 h=X^2+cX+\epsilon,\qquad
 h'=(X+a)(X+c+b)+\eta,
 \qquad \epsilon,\eta\in\{1,-1\}.
$$

Set

$$
 u_1=a+b,\qquad v_1=a(c+b)+\eta-\epsilon,
 \qquad R=v_1^2-cu_1v_1+\epsilon u_1^2.
$$

Then $h'-h=u_1X+v_1$, and the actual resultant is $R$.
Assume $R\ne0$. In the quotient by $h'$, one has

$$
 h=-(u_1X+v_1),\qquad
 h^{-1}=\frac{u_1X+u_1(c+u_1)-v_1}{R}.
$$

It follows that the unique rational interpolant of degree less than
four satisfying $F\equiv X\pmod h$ and
$F\equiv X+a\pmod{h'}$ is

$$
 F_0=X+h\,
       \frac{a\bigl(u_1X+u_1(c+u_1)-v_1\bigr)}R.
$$

An integer interpolant exists if and only if

$$
           R\mid au_1,
           \qquad R\mid a\bigl(u_1(c+u_1)-v_1\bigr).
$$

Indeed, these are exactly the coefficient integrality conditions on
the displayed quotient. Conversely, any integer interpolant reduces
to $F_0$ by division by the monic integer product $hh'$; dividing
$F_0-X$ by monic $h$ then gives the same integral quotient.
Taking its norm in the rank-two quotient by $h'$ also gives the
necessary condition $R\mid a^2$.

For opposite signs, $\eta-\epsilon=\pm2$. The old cancellation
that reduced the all-positive pair to a primitive norm $\pm1$ does
not apply unchanged: this fixed nonzero term enters $v_1$. The two
displayed divisibilities remain the exact test. The zero-resultant
case must be treated separately; none of the inverse formulas claim
to handle it. These computations have polynomial integer bit cost
in the supplied endpoints.

## 3. A compatible mixed-sign block and its actual source

For any even integer $c$, let

$$
 h_+(Y)=Y^2+cY+1,
 \qquad h_-(Y)=Y^2+cY-1.
$$

Assign remainder $Y$ to $h_+$ and remainder $Y+c$ to $h_-$.
This is the preceding formula with
$a=c,b=-c,\epsilon=1,\eta=-1$, giving $R=4$ and

$$
                         F_0(Y)=Y+(c/2)h_+(Y).
$$

It is integral exactly when $c$ is even. In particular, this is an
actual acquired pair, with no norm-equation or modular-root oracle.

Its two public images can also be supplied with a proved private law.
For a uniform unit $t$ modulo $N$, define

$$
 z_+=(t+2t^{-1})/2,\qquad
 z_-=(2t^{-1}-t)/2,
 \qquad R_\pm=z_\pm^2.
$$

Then $R_+-R_-=2$. Conversely, every pair of roots with this squared
difference satisfies

$$
                   t=z_+-z_-,\qquad t(z_++z_-)=2,
$$

so $t$ is a unit and the correspondence is bijective. Conditional
on a public pair of unit squares $(R_+,R_-)$, its sixteen CRT root
pairs occur with equal probability. These are independent uniform
four-element fibers conditional on that pair; the public squares
themselves are correlated and are not asserted uniform.

All costs and elementary unit gates can be paid. First trial-divide
the fixed small primes $3,5,7$. For each remaining prime divisor
$p\ge11$, the equations $z_+=0$ or $z_-=0$ exclude at most four
values of the unit $t$. The probability that both images are units
is therefore at least $(1-4/10)^2=9/25$. Proper gcds found in
generating or checking the units are factor exits; full gcds reject
the proposal. Uniform unit generation and the retained source have
polynomial expected bit cost. The acceptance condition depends only
on the public squared images, so it preserves their conditional root
fibers. A failed root-dependent test requires fresh randomness.

Choose a public unit evaluation point $u$. The congruence

$$
                  c\equiv(R_+-u^2-1)u^{-1}\pmod N
$$

and an even CRT lift acquire an integer $c$ with
$h_\pm(u)=R_\pm$. This selection uses only public data and preserves
the sixteen-root law. It does not make $u$ a root of $F_0$.
That extra equation is

$$
              cR_+=-2u\pmod N,
              \qquad
              u^2=\frac{R_+(R_+-1)}{R_+-2}\pmod N.
$$

The second equality follows by eliminating $c$; its denominator is
the already verified unit $R_-$. Solving or deliberately satisfying
this additional modular equation is not part of the acquired source.

## 4. A paid root completion and its degree cost

Let $H=h_+h_-$. Every integer polynomial with these two remainders is
$F_0+HA$ for an integer polynomial $A$: subtract $F_0$, use rational
coprimality of $h_+,h_-$, then monic division. In particular, there
is no degree-three interpolant, since $\deg F_0\le2$ and
$\deg H=4$.

A monic degree-five completion is

$$
                  F(Y)=F_0(Y)+H(Y)(Y+a).
$$

For supplied $u$ with both $R_\pm$ units, its public modular-root
condition is acquired by one linear congruence:

$$
           a\equiv-u-F_0(u)(R_+R_-)^{-1}\pmod N.
$$

Choosing an integer lift of $a$ is polynomial work. The field
irreducibility and signature are not supplied by this congruence;
they can be tested on the resulting polynomial, but a useful success
rate is not proved.

Even if $F$ is irreducible with one real root, its unit rank is two,
and only the two units $h_\pm(\alpha)$ have been supplied. The
completion has consumed the rank surplus. A monic degree-four
completion does not avoid this: its atom of norm $-1$ prevents a
totally imaginary field, since norms there are positive. An
irreducible degree-four field with a real place has at least two
real places and unit rank at least two.

There is an explicit possible third-unit condition, but it is new
arithmetic. Since $F(0)=c/2-a$ and the degree is five,

$$
                            \mathrm N(\alpha)=a-c/2.
$$

Thus $a=c/2+1$ or $a=c/2-1$ would make $\alpha$ a global unit.
These equalities must also satisfy the displayed modular-root
congruence; choosing an arbitrary lift of $a$ does not enforce them.
If this third atom is used in the private-root readout, its image
$u$ must have the required fresh private-root direction as well.
A fixed public $u$ with a manufactured known root does not by itself
supply that condition.

The remaining equation can be written without the completion parameter.
Put $R=R_+$ and $a=c/2+\sigma$ with $\sigma\in\{1,-1\}$.
Using $cu=R-u^2-1$ and multiplying $F(u)$ by the unit $2u$
shows that the modular-root condition is exactly

$$
 (R-1)(R-2)u^2+2\sigma R(R-2)u+R(R-1)^2=0\pmod N.
$$

Here $R$, $R-2$ and $u$ must all be unit squares with the required
joint private-root law. This identity specifies the additional
acquisition target; it does not provide a sampler for its solutions.

The acquired progress is the signed pair, its exact source law and
its modular-root completion, with the added degree fully counted.
A growing family with a unit-rank surplus, valid evaluation and
useful admission remains unconstructed. The identities here are
ordinary arithmetic; the existing quadratic norm and interpolation
cores provide supporting ring identities, not a formalization of
this signed construction or its probability and complexity claims.

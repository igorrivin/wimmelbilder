# Component degrees and an affine reducibility selector for the two-supported source

The [two-supported source](two-supported-exponent-source.md) has a stronger
restriction than the perfect-power exclusion. For $s\ge4$, every
nonconstant irreducible component of an actual completion has degree
at least $s$. Consequently,
when $s\ge6$, all those completions are squarefree: the generic
[critical-parameter search](critical-component-completion.md) has no
accepted parameter in this particular family.

There is a different acquired operation. A necessary affine condition
leaves at most one rational reducibility parameter except for a fixed
list of exponent patterns. For even $s$, its only two exceptional
patterns are irreducible at every integer parameter. Thus choosing even
$s$ gives a complete polynomial-cost acquisition of all reducible
completion parameters for every supplied exponent triple. The possible
parameter, its integrality and source congruence, and its actual field
factors are checked rather than assumed. No useful admission probability
is proved.

The [later sparse-pattern theorem](sparse-exponent-irreducibility.md)
settles a large part of this source: with
$d=\max(0,-b,b-s-1)$, every completion is irreducible when
$s\ge25+4d$ and $s$ is even. In particular the natural-window
selector returns no reducible candidate for even $s\ge26$.
The complete selector below remains valid outside that excluded band.

## 1. The actual source has all pair gaps greater than two

Use the literal source coefficients

$$
 C_1=aBT,\qquad C_2=C_1+a,\qquad
 C_j=C_1+aw_j+1\quad(3\le j\le s),
$$

where $a,T$ are positive integers,
$w_j=r_j+2jN$ with $0\le r_j<N$, and $a$ is a positive multiple
of

$$
               L=\mathrm{lcm}_{3\le i,j\le s}|w_i-w_j+1|.
$$

For $s\ge4$ the ordered pair $(i,j)=(4,3)$ is in this literal
lcm. Since $w_4-w_3\ge N+1$,

$$
                   a\ge L\ge w_4-w_3+1\ge N+2>2.
$$

Thus $C_2-C_1=a>2$. Each later coefficient has distance
$a(w_j-1)+1>2$ from $C_2$, and any two later coefficients have
distance at least $a(N+1)>2$. Hence

$$
                         |C_i-C_j|>2\quad(i\ne j).
$$

This uses the simultaneous CRT construction itself, including its
ordered cross-pair lcm. It is not a new probability assumption.

Let $F=F_{e,t}$ be an actual monic completion of degree $2s+2$,
with constant term one and the acquired quadratic remainders

$$
 k_i(Y)=Y^2+C_iY-1,\qquad
 F(y_i)=y_i^{2e_i}.
$$

All exponents may be signed. Since the quadratic norm of $y_i$ is
$-1$, the literal resultant satisfies

$$
                              \mathrm{Res}(F,k_i)=1.
$$

For the squarefreeness conclusion below, the exponent vector is the
source's acquired family $e=b\mathbf1+\kappa_1e_1+\kappa_2e_2$.
The degree bound itself requires only the displayed unit resultants.

## 2. Every irreducible factor has degree at least the seed count

Factor $F$ into monic irreducible integer factors, retaining
multiplicity. If $f$ is one factor, $F(0)=1$ gives $f(0)=\pm1$.
Multiplicativity of the integer resultants and
$\mathrm{Res}(F,k_i)=1$ give

$$
                             \mathrm{Res}(f,k_i)\in\{1,-1\}.
$$

Introduce the actual integer norm polynomial

$$
          R_f(Z)=\mathrm{Res}_Y(f(Y),Y^2+ZY-1)\in\mathbb Z[Z].
$$

If $d=\deg f$, the product over its roots shows that $R_f$ has
degree exactly $d$, with leading coefficient
$(-1)^d f(0)\in\{1,-1\}$. In particular it is nonconstant.
At every source coefficient it has value $R_f(C_i)=\pm1$.

For any integer polynomial, the difference of two input integers
divides the difference of its values. If two displayed values had
opposite signs, $C_i-C_j$ would divide two. Section 1 excludes this.
There is therefore one sign $\epsilon_f$ such that

$$
                            R_f(C_i)=\epsilon_f\quad(1\le i\le s).
$$

The nonzero degree-$d$ polynomial $R_f-\epsilon_f$ has $s$
distinct roots. Consequently

$$
                                      d\ge s.
$$

This is a degree statement about actual factors. It makes no assumption
about their real embeddings, the sign of $F$, or the completion residue.

## 3. Squarefreeness and the exact remaining factor degrees

Assume $s\ge6$. Three irreducible factors counted with multiplicity
would have total degree at least $3s>2s+2$. Thus a reducible
completion has exactly two factors counted with multiplicity.
If it were not squarefree, it would be a square $f^2$ of one
irreducible factor. The
[all-shift square obstruction](two-supported-square-obstruction.md)
excludes that possibility for the acquired common-plus-two-exceptions
family. Therefore every actual completion in this family is squarefree.

Equivalently, if $R_e(T)$ is the nonzero critical polynomial from the
[critical search](critical-component-completion.md), there is no integer
$t$ with $R_e(t)=0$ for this source. This holds even without imposing
the completion congruence. It concerns integer parameters; the critical
polynomial can of course have noninteger algebraic roots. The generic
critical search theorem remains correct, but its actual-source branch
is empty here.

A reducible completion therefore has two distinct irreducible factors.
Their degrees, in either order, are exactly

$$
                            (s,s+2)\quad\text{or}\quad(s+1,s+1).
$$

The coordinate helper has rank one in each component by the source's
unit-circle norm argument. Every component of degree at most $s+1$
automatically meets $d+r\le2s+2$, since its real-root count $r$
is at most $d$. A component of degree $s+2$ meets that condition
unless it is totally real: one complex pair gives $r\le s$, while
total reality gives $d+r=2s+4>2s+2$.

At any supplied reducible parameter, factor the actual polynomial and
test $\gcd(f(1),N)$ for both factors. A proper gcd is a factor of
$N$. Otherwise some factor has gcd $N$ and supplies the actual
evaluation map at one. Accept an eligible full-root component, or
reject if only the exceptional totally real degree-$s+2$ component
has the full root. This is exactly the existing sufficient field-rank
criterion; failing it does not assert that every possible relation
readout in that field must fail.

## 4. A necessary affine condition for reducibility

Fix an acquired tuple and its expanded interpolant $P$, and write

$$
 H(Y)=\prod_i k_i(Y),\qquad J(Y)=YH(Y),\qquad
 F_T(Y)=(Y+T)J(Y)+P(Y),\qquad
 M(Z)=\prod_{i=1}^s(Z-C_i).
$$

Acquire the actual bivariate norm polynomial

$$
                 R_F(Z,T)=\mathrm{Res}_Y(F_T(Y),Y^2+ZY-1).
$$

It is quadratic in $T$. The quadratic-root product formula, or the
literal [quadratic norm compiler](quadratic-norm-compiler-formalization.md),
computes it with polynomial degree, coefficient bits and bit work in
the expanded input. At a root $y$ of $Y^2+Z Y-1$,

$$
                 H(y)=(-1)^s M(Z)y^s,
                 \qquad J(y)=(-1)^s M(Z)y^{s+1}.
$$

Taking the quadratic norm gives the exact leading parameter coefficient

$$
                       [T^2]R_F(Z,T)=(-1)^{s+1}M(Z)^2.
$$

For every $i$, $R_F(C_i,T)=1$ as a polynomial identity in $T$,
because the prescribed quadratic remainders are independent of $T$.
Consequently monic integer division acquires

$$
               Q_T(Z)=\frac{R_F(Z,T)-1}{M(Z)}\in\mathbb Z[T,Z].
$$

Its coefficient of $T^2$ is $(-1)^{s+1}M$. Hence the actual
remainder

$$
                 A_T(Z)=\mathrm{rem}_{M}Q_T(Z)
                         =A^{(0)}(Z)+T A^{(1)}(Z)
$$

is affine in $T$, with integer coefficient polynomials of degree
below $s$.

If an integer specialization is reducible, write $F_t=fg$ as in
Section 3. Both factor norm polynomials have a constant sign on
the source coefficients; the signs agree because their product is
one there. For one $\epsilon\in\{1,-1\}$ write

$$
                   R_f=\epsilon+M U,\qquad
                   R_g=\epsilon+M V.
$$

Here $U,V$ are nonzero integer polynomials,
$\deg U,\deg V\le2$, and $\deg U+\deg V=2$.
Multiplication yields

$$
                        Q_t=\epsilon(U+V)+MUV.
$$

Since $s\ge6$, reduction modulo $M$ gives

$$
                             \deg A_t\le2.
$$

Thus every reducible integer parameter must solve the explicit affine
system

$$
 [Z^j]A^{(1)}\,t+[Z^j]A^{(0)}=0,
                              \qquad 3\le j<s.
$$

## 5. The acquired selector and its exact exceptional case

The system in Section 4 gives the following complete necessary filter.

* If some slope coefficient is nonzero, it fixes one rational value
  $t_*$. Check every remaining equation. If they are inconsistent,
  or $t_*$ is not an integer, there is no reducible integer parameter.
  Otherwise check its prescribed residue modulo $N$, expand and
  factor the actual $F_{t_*}$, and use the component tests of Section 3.
  This exhausts every reducible completion in the required progression.
* If all slope coefficients vanish but some constant coefficient is
  nonzero, no integer specialization can be reducible.
* If all high coefficients vanish identically, report a degenerate
  affine filter. The necessary condition then holds for every $t$.
  Neither reducibility nor an acquisition procedure for those parameters
  follows from this calculation.

All system coefficients have polynomial bit length. A possible $t_*$
is a ratio of two of them, so it too has polynomial bit length.
Every consistency, divisibility, congruence, expansion, factorization
and real-root test is polynomial in the expanded input. Across the
bounded source triples the cost is polynomial in $n,s,E_*$, with
the original source's expected cost included. Selection uses public
data only and preserves the original independent private-root fibers.

This is already a paid selector for every nondegenerate tuple, including
an exact proof of absence when its necessary system has no admissible
solution. It does not force the one candidate to be integral, to meet
the source progression, or to factor as required. The next two sections
classify the possible degeneracies and eliminate them for even $s$.

## 6. The zero-slope patterns are a fixed explicit list

Let $y,\bar y=-1/y$ be the roots of $Y^2+ZY-1$, and define
their integer-power traces

$$
                         T_r(Z)=y^r+\bar y^r\qquad(r\in\mathbb Z).
$$

They are integer polynomials. For $r\ge0$,
$T_0=2$, $T_1=-Z$, and
$T_{r+2}=-Z T_{r+1}+T_r$. Also
$T_{-r}=(-1)^rT_r$. Consequently
$L_r=(-1)^rT_r$ for $r\ge0$ has nonnegative coefficients,
leading coefficient one when $r\ge1$, and recurrence
$L_{r+2}=ZL_{r+1}+L_r$.

The coefficient of $T$ in the quadratic norm is

$$
 [T]R_F=-Z\,\mathrm{Norm}(J)+J\overline P+\overline J P.
$$

After division by $M$ and reduction modulo $M$, the first term
vanishes. At $Z=C_i$, the actual remainder $P(y_i)=y_i^{2e_i}$
therefore gives

$$
                A^{(1)}(C_i)=(-1)^sT_{r_i}(C_i),
                            \qquad r_i=s+1-2e_i.
$$

This is an evaluation formula for the acquired slope polynomial,
not a new trace oracle.

In the common slots $i\ge3$, put $r=s+1-2b$. Suppose all
coefficients of $A^{(1)}$ above degree two vanish. There are at
least four common slots when $s\ge6$. If $|r|\ge3$, the third
derivative of $T_r$ has a fixed nonzero sign on $Z>0$: for
positive $r$ this follows from the nonnegative coefficients of
$L_r$, and negative $r$ differs by a constant sign. A quadratic
cannot agree with $(-1)^sT_r$ at four distinct positive points,
by three applications of Rolle's theorem. Thus $|r|\le2$.
Agreement at the common points now fixes the entire quadratic:

$$
                            A^{(1)}=(-1)^sT_r.
$$

For a fixed positive $C_i$, write $\lambda=y_i^{-1}>1$.
For even indices the trace is
$\lambda^{|r|}+\lambda^{-|r|}$, strictly increasing in the
nonnegative even index magnitude. For odd indices its sign
distinguishes positive from negative indices, and its absolute value
$\lambda^{|r|}-\lambda^{-|r|}$ is strictly increasing in magnitude.
All $r_i$ have the same parity as $s+1$. The exceptional equalities
$T_{r_i}(C_i)=T_r(C_i)$ hence have exactly the following solutions.

* If $s$ is odd, $r\in\{-2,0,2\}$ and each exceptional exponent
  is either $b$ or $s+1-b$. Equivalently
  $\kappa_i\in\{0,r\}$. At $r=0$ the two choices coincide.
  This gives exactly $4+1+4=9$ exponent labels before applying
  the supplied caps.
* If $s$ is even, $r\in\{-1,1\}$ and both exceptional increments
  are zero. These are exactly the two diagonal labels
  $b=s/2$ and $b=(s+2)/2$.

Conversely every listed pattern has the indicated trace values at
all $s$ coefficients. Since $\deg A^{(1)}<s$, these evaluations
force $A^{(1)}=(-1)^sT_r$, so all high slope coefficients vanish.
The list is therefore exact for the zero-slope condition, for every
integer common shift and signed exceptional increments. Full affine
degeneracy still also requires the high constant coefficients to
vanish; the list alone makes no such assertion. Polynomial caps
simply intersect this fixed list.

## 7. The two even-source exceptional patterns are irreducible

Choose even $s\ge6$. Consider first $2b=s$ and
$\kappa_1=\kappa_2=0$. Its actual completion is

$$
                      F_t(Y)=Y^s+H(Y)(Y^2+tY+1).
$$

The same quadratic norm calculation gives the full identity

$$
 R_F(Z,t)=1+(Z^2-Zt+4)M(Z)+(Z^2+4-t^2)M(Z)^2.
$$

Indeed $H(y)=M y^s$ for even $s$, and
$y^2+ty+1=(t-Z)y+2$ has trace $Z^2-Zt+4$ and norm
$Z^2+4-t^2$.

If an integer specialization were reducible, Section 4 would give

$$
             \epsilon(U+V)=Z^2-Zt+4,\qquad
             UV=Z^2+4-t^2.
$$

To justify comparing these coefficients of $M$, first reduce the
norm identity modulo $M$ after subtracting one and dividing by
$M$; all terms displayed outside the multiple of $M$ have degree
at most two, below $s$. The remaining equality then gives the
product equation.

The quadratic degree of $U+V$ rules out $\deg U=\deg V=1$.
Hence one is constant, say $U=\delta$. Its value is the leading
coefficient of a factor norm polynomial, so $\delta\in\{1,-1\}$.
The product equation gives $V=\delta(Z^2+4-t^2)$ and therefore

$$
                \epsilon(U+V)=\epsilon\delta(Z^2+5-t^2).
$$

The leading coefficient forces $\epsilon\delta=1$, the linear
coefficient forces $t=0$, and the constants would then require
$5=4$. This contradiction proves irreducibility for every integer $t$.

The other label, $2b=s+2$, has completion
$Y^{s+2}+H(Y)(Y^2+tY+1)$. Its reciprocal
$Y^{2s+2}F_t(-1/Y)$ is the first family with parameter $-t$.
The nonzero constant term makes this reciprocal operation preserve
reducibility over $\mathbb Q$. It is consequently irreducible too.
This is an impossibility argument, not a claim that reciprocity
preserves the chosen modular residue.

For even $s$, the apparent degenerate pencil is thus completely
resolved: its two labels produce no reducible integer parameter.
Every other label has a nonzero high slope coefficient and at most
one rational candidate, acquired by Section 5. This gives a complete
polynomial-cost selector for every reducible integer completion in
the progression, for every signed supplied triple.

## 8. The resulting concrete admission target

Choose even $s\ge12$ and a numerical cap $E_*$. For every
bounded exponent triple, discard the two proved-irreducible diagonal
labels. For every other triple compute its unique possible rational
parameter, if its affine system is consistent; retain only an
integer in the prescribed progression. Factor that actual polynomial
and apply the exact gcd and component test in Section 3. This entire
reducible-parameter search has polynomial expected work in $n,s,E_*$,
including the original root source and all rejected candidates.

In the natural range $0\le b\le s+1$, the
[nonnegative obstruction](two-supported-nonnegative-obstruction.md)
already excludes an irreducible completion with no real embeddings.
An irreducible completion with real embeddings fails the specific
sufficient condition $d+r\le2s+2$. Thus the selector exhausts
every completion meeting that component criterion in this range.
It does not rely on the now-empty nonnegative or critical branches.
For common shifts outside the range, adding the exact nonnegative
interval procedure also acquires eligible irreducible completions.
Other generated-rank criteria remain separate.

The unresolved arithmetic event is now explicit: a complete source
call gives a proper factor, or at least one computed parameter is
integral, has the required residue, and yields an accepted actual
component. For polynomial $s,E_*$, a uniform history-conditional
lower bound $n^{-O(\log^* n)}$ for this event would give expected
$n^{O(\log^* n)}$ whole work through the existing polynomial
one-helper readout. Every failed source draw and candidate test is
already charged; the missing assertion is this rate, not another
completion-parameter search or factorization routine. No such rate
and no logarithmically smaller recursive instance is proved here.

All new degree, resultant, affine-selector and cost arguments here are
ordinary mathematics. Existing finite norm identities do not constitute
a Lean proof of these source consequences. No numerical experiment or
new complete factoring bound is asserted.

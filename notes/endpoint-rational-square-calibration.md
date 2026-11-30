# Rational calibration of an actual square-unit family

The square-coefficient construction has an explicit family in which its
single unit is a global square. Its modular calibration has a rational
parametrization, and its image contains a constant fraction of the
possible input squares. The operation still to acquire is an inverse
for a **supplied** square residue. The forward parametrization already
knows the root it produces.

## 1. An actual global square

Choose positive integers $`x,c`$, and set

$$
 \delta=4x+4x^4c^2,\qquad w=1+\delta,\qquad
 f(X)=1+c^2(X-1)(X-w)^2.
$$

The [positive-endpoint proof](endpoint-square-coefficient-source.md)
makes $`f`$ irreducible with one real root. In
$`K=\mathbb Q(\alpha)`$, put

$$
 b=\frac1{c(w-\alpha)},\qquad
 \eta=\frac{w-\alpha}{1-\alpha}.
$$

The defining equation gives

$$
 b^2=1-\alpha,\qquad c b(b^2+\delta)=1.
$$

Here $`b`$ is positive at the real embedding. Define

$$
 r=\frac{1-2xcb}{b+2x^2c}.
$$

The denominator is positive. The polynomial identity

$$
 (1-2xcb)^2-cb(b+2x^2c)^2
       =1-cb(b^2+4x+4x^4c^2)
$$

proves $`r^2=cb`$. Consequently

$$
                    \eta=\left(\frac1{br}\right)^2.
$$

This is an actual square of the supplied unit, rather than an additional
relation among auxiliary quantities. Its square root is a global unit:
the root and its inverse are integral because their squares are global
units.

Odd $`x,c`$ give $`w\equiv1\pmod8`$. Integer representatives
of modular parameters can be made positive and odd by adding multiples
of odd $`N`$, so this congruence costs only a constant number of
extra bits. Neither $`x`$ nor $`c`$ has to be a rational square.

## 2. The acquired calibration is rational

The prescribed root $`\alpha\mapsto0\pmod N`$ with
$`b\mapsto1`$ is acquired when $`cw=1\pmod N`$.
The equation is exactly

$$
                 g(x,c)=4x^4c^3+(4x+1)c-1=0\pmod N.
$$

Let $`x`$ and $`D=1+2x^2c`$ be units, and put

$$
 t=\frac{x(1-2xc)}{1+2x^2c},\qquad
 B(t)=2t^2+2t+1.
$$

The calibration equation implies

$$
                     x=tB(t),\qquad cB(t)^2=1.
$$

Conversely, these two equations imply $`g(x,c)=0`$.
In particular, choosing $`t`$ freely and setting

$$
                    x=tB(t),\qquad c=B(t)^{-2}
$$

acquires a calibration whenever the displayed denominators and source
gates are units.

The source's simple-root gate is $`1+2c`$. It is equivalent
to $`B(t)^2+2`$ being a unit. The exact factorization

$$
 B(t)^2+2=(1+2t^2)(3+4t+2t^2)
$$

also makes $`D=1+2t^2`$ a unit on this branch. These are legal
identities over the composite residue ring, not just over a field.

The unit $`\eta`$ maps to $`R=c^{-1}=B(t)^2`$.
Its global root $`1/(br)`$ maps exactly to $`B(t)`$:
at the modular point $`b=1`$, the displayed $`r`$ is
$`B(t)^{-1}`$. Thus the family supplies an explicit global
square and its modular root.

For positive odd representatives $`x,c\lt2N`$, the weight
$`w`$ and the expanded cubic have $`O(n)`$ bits.
All construction work is polynomial in $`n`$. This written
size bound includes the actual integer lifts; the family does not
require the canonical weight representatives of the earlier source.

## 3. A constant fraction of input squares admit calibration

For an odd prime $`\ell\ge13`$, retain the parameters satisfying

$$
                  tB(t)\bigl(B(t)^2+2\bigr)\ne0.
$$

The excluded factors have degrees one, two and four. They exclude at
most seven values of $`t`$, so there are at least
$`\ell-7`$ good parameters. For a fixed $`R`$, the
polynomial $`B(t)^2-R`$ has degree four and nonzero leading
coefficient four. The map $`t\mapsto B(t)^2`$ therefore has
fibers of size at most four. Its good image has cardinality at least

$$
        \frac{\ell-7}{4}\ge\frac{\ell-1}{8}
                  =\frac14\,|\mathbb F_\ell^{\times2}|.
$$

Now let $`N=pq`$ for distinct primes. Trial division through
eleven either returns a factor or leaves $`p,q\ge13`$.
The local square groups and the good-parameter conditions combine by
CRT. At least a $`1/16`$ fraction of the uniform nonzero squares
modulo $`N`$ therefore admit a good parameter with the prescribed
image.

This existence bound is elementary. Imposing the additional condition
$`x=v^2`$ would introduce the elliptic equation
$`v^2=tB(t)`$, but that condition is unnecessary for the global
square proved in Section 1.

## 4. The inverse operation that still has to be paid

Sample a uniform unit $`h`$, retain it, and supply only
$`R=h^2`$ to the public procedure. The required inverse problem is:

$$
 \text{given }(N,R),\quad
 \text{find }t\text{ with }B(t)^2=R,\quad
          tB(t)(B(t)^2+2)\text{ a unit}.
$$

A procedure using only $`N,R`$ and fresh public randomness preserves
the four possible original roots conditional on its output. On success,
$`\gcd(h-B(t),N)`$ is a proper factor with probability exactly
one half.

For a finite attempt with complete mean work $`\mu_N`$ and
actual prescribed-image acquisition probability $`\rho_N`$, the
restarted factoring procedure has expected work at most

$$
                         \frac{2\mu_N}{\rho_N},
$$

apart from the one-time preliminary division. Here $`\mu_N`$
includes the fresh unit-root proposal, finite inversion attempt,
construction, root recovery and final saved-root comparison.
If an inverter succeeds
on every admitted image and terminates with the charged mean work on
all inputs, Section 3 gives $`\rho_N\ge1/16`$ and the bound
$`32\mu_N`$. Existence of admitted parameters is not a running-time
bound for that inverter.

A forward generator has a different law. It can choose a good
$`t`$, set $`R=B(t)^2`$, and save $`h=B(t)`$.
All displayed identities hold, but the comparison always returns
$`N`$. Choosing $`h=-B(t)`$ does not help. Even a uniform
distribution on good parameters does not establish the required
original-root law.

Finally, the quartic $`(2t^2+2t+1)^2-R`$ still contains the
original $`n`$-bit residue $`R`$. A degree-four equation
does not by itself reduce the size of an arithmetic operand. A
bootstrap through this family needs an actual inversion procedure
using smaller inputs, with its failure probability and every recursive
call charged.

The [formal scope](endpoint-rational-calibration-formalization.md)
records the eight checked finite statements and the separate ordinary
counting, number-field and expected-work arguments.

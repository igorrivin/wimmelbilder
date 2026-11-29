# A small component quotient supports few integer quadratic-unit targets

The prescribed helper values force most roots of a component to lie
very close to separated integer helper nodes. After the exact
quadratic-norm change of variable, a unit norm at an integer target
must then be accounted for by one of the few remaining roots. This
gives an actual target count, including signed targets and signed
helper centers.

For the current even-seed completion degree, the consequence is
stronger than a rare-event estimate: every family with at least
$s+1$ appended helpers is irreducible, irrespective of its supplied
seed interpolant. The conditional selector and helper-rank statements
remain valid, but their reducible input cannot occur in this degree
and spacing range.

## 1. The component count

Let $a_1,\ldots,a_h$ be distinct nonzero integers such that

$$
           |a_j|\ge9,\qquad |a_i-a_j|\ge9\quad(i\ne j),
           \qquad B(Y)=Y\prod_{j=1}^h(Y+a_j).
$$

Let $U\in\mathbb Z[Y]$ be monic of degree $u\ge0$, and let

$$
                  f(Y)=\epsilon+B(Y)U(Y),
                  \qquad\epsilon\in\{1,-1\}.
$$

Assume $h\ge2u+2$. Then the set

$$
 \left\{C\in\mathbb Z\setminus\{a_1,\ldots,a_h\}:
       \left|\mathrm{Res}(f,Y^2+CY-1)\right|=1\right\}
$$

has at most $2u+1$ elements. Neither irreducibility of $f$ nor
positivity of $C$ or the helper centers is required.

The exclusion of the centers from the target set is essential to
the argument. In the source application all $a_j$ are multiples
of $N$ and all seed targets are units modulo $N$, so this
exclusion is automatic.

## 2. Most component roots are close to helper nodes

Consider the closed disks of radius two centered at $-a_j$, for
$1\le j\le h$. They are pairwise disjoint. Call a center good
if its disk contains no complex root of $U$. At most $u$ centers
are bad, so the number $m$ of good centers satisfies

$$
                                 m\ge h-u.
$$

At a good center, every real point of the interval
$[-a_j-1/2,-a_j+1/2]$ has $|U(x)|>(3/2)^u$ if $u>0$;
for $u=0$, $U=1$. The sign of $U$ is constant there.
At its two endpoints,

$$
                     |B(x)|\ge\frac12(17/2)^h>1.
$$

Only the factor $Y+a_j$ changes sign on this interval.
Consequently $BU$ has opposite signs of magnitude greater than
one at the endpoints, and the intermediate value theorem supplies
a real root $\alpha_j$ of $f$ in the interval's interior.
Different good centers give distinct roots. This is the elementary
root construction used in the
[helper-rank proof](prime-helper-relation-acquisition.md); no
complex root-counting theorem is needed.

At this actual root, $|B(\alpha_j)U(\alpha_j)|=1$.
Every factor of $B$ other than $Y+a_j$ has magnitude greater
than $17/2$, and $|U(\alpha_j)|\ge1$. It follows that

$$
           |\alpha_j+a_j|<(2/17)^h
                \le4/289<1/32,
$$

because $h\ge2$. Also $|\alpha_j|>8$. Thus the transformed
root

$$
                         \beta_j=\alpha_j^{-1}-\alpha_j
$$

satisfies

$$
                 |\beta_j-a_j|<1/32+1/8=5/32<1/4.
$$

These $m$ real transformed roots are therefore distinct and
separated from one another by more than $17/2$.

## 3. The literal norm polynomial forces an exceptional nearby root

The degree of $f$ is $D=h+1+u$, and $f(0)=\epsilon$.
List all its complex roots $\alpha_1,\ldots,\alpha_D$ with
multiplicity, including the $m$ roots just selected. None is zero.
Put $\beta_i=\alpha_i^{-1}-\alpha_i$. The exact resultant identity is

$$
 \begin{aligned}
 R_f(C)&=\mathrm{Res}(f,Y^2+CY-1)\\
       &=\prod_{i=1}^D(\alpha_i^2+C\alpha_i-1)\\
       &=(-1)^D\epsilon\prod_{i=1}^D(C-\beta_i).
 \end{aligned}
$$

In particular its leading coefficient has absolute value one.
Write $d=D-m$ for the number of remaining, exceptional roots,
counted with multiplicity. Then

$$
                         d\le2u+1,\qquad
                         2m-d\ge2h-4u-1\ge3.
$$

Fix an integer $C$ outside the helper-center set. Every good
factor has $|C-\beta_j|>3/4$. At most one of these distances
is less than four: two such roots would be less than eight apart,
contrary to their separation. Therefore

$$
                  \prod_{j\text{ good}}|C-\beta_j|
                          >\frac34\,4^{m-1}.
$$

If all $d$ exceptional distances were at least $1/2$, the norm
would satisfy

$$
 |R_f(C)|>\frac34\,4^{m-1}2^{-d}
         =\frac34\,2^{2m-2-d}\ge\frac32>1.
$$

Consequently every target with $|R_f(C)|=1$ is at strict
distance less than $1/2$ from at least one exceptional complex
root. One complex root cannot be at such a distance from two
distinct integers, since their distance would be less than one.
There are at most $d\le2u+1$ exceptional roots. This proves
the stated count. If $d=0$, the good-factor product alone
excludes every target, consistently with this argument.

## 4. The finite target set is also acquired

For explicit $f$, the
[shared quadratic-norm compiler](shared-quadratic-norm-search.md)
acquires the integer polynomial $R_f(C)$ by specializing the
quadratic constant term to $-1$. Its degree is the actual degree
$D$ of $f$, with the leading coefficient proved above.

Acquire the integer roots of $R_f(C)-1$ and $R_f(C)+1$, and
remove the finite helper-center set. This produces the complete
target set, not just a bounded-height subset. The two polynomials
are nonconstant. The existing exact univariate integer-root
procedure has polynomial bit cost in their degrees and coefficient
lengths, and the compiler has polynomial cost in the expanded
input $f$. Thus this is a complete polynomial-time catalogue
with at most $2u+1$ outputs under the theorem's spacing and
quotient-degree guards. No factorization of an input integer or
sampling of unknown algebraic roots is used.

This acquisition result says nothing about the private roots of
those public targets. A fresh-root source cannot be inferred merely
from producing their values.

## 5. The current many-helper completion has no reducible models

Let $s\ge2$ be even, let $h\ge s+1$, and let $N=pq$ with
distinct odd primes. In particular $N\ge15$. Choose distinct
nonzero integer labels $\ell_j$, possibly signed, and set
$a_j=N\ell_j$. Supply $s$ distinct integer targets $C_i$ that
are units modulo $N$. Their signs are unrestricted.

Consider any nonconstant monic integer polynomial $F$ of degree
at most $2s+h+2$ with the actual certificates

$$
 F(0)=F(-a_j)=1,\qquad
       |\mathrm{Res}(F,Y^2+C_iY-1)|=1\quad(1\le i\le s).
$$

Then **$F$ is irreducible over $\mathbb Q$**.

Indeed, each monic irreducible factor takes one common integer
sign $\epsilon$ at all helper nodes, because the node differences
exceed two. Hence it has the form $\epsilon+BU$ and degree
at least $h+1$. If $h>2s$, two such factors already exceed
the full degree, proving the claim directly.

For $s+1\le h\le2s$, reducibility would give exactly two
irreducible factors, counted with multiplicity. Their quotient
degrees sum to at most $2s-h$. Choose the smaller quotient degree $u$;
then

$$
             2u\le2s-h\le s-1,\qquad h\ge2u+2.
$$

Since $s$ is even and $2u$ is even, the first bound gives
$2u+1<s$. Each of the $s$ full seed resultants is an integer
unit, so its resultant with this selected factor is also an
integer unit. The distinct targets avoid all helper centers,
since they are units modulo $N$. Section 1 therefore requires
$s\le2u+1$, a contradiction.

This covers the [supplied-interpolant continuation](boundary-helper-source-design.md)
at $h=3s/2+1$, as well as the preceding $h=3s/2$ boundary.
Its conclusion is independent of the interpolant, signed
completion parameter, modular-root congruence and coefficient
heights. Positive and negative helper labels satisfy the same
spacing conditions; signing the centers does not evade the
argument.

The theorem excludes this reducible-model interface. It does not
exclude relations acquired directly in an irreducible model,
fewer helpers, larger completion degrees, nonunit resultants,
or a different arithmetic construction. Early proper-factor exits
are separate. The checked
[finite companion](component-unit-seed-count-formalization.md)
derives the scaled product obstruction and integer-target injection
from literal squared-distance products. The helper-root geometry,
resultant identification, exceptional-root count, source corollary
and algorithmic costs remain ordinary mathematics. No formalized
probability or number-field claim is asserted.

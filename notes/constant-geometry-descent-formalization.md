# Exact safe-child counts and odd-median descent

[`ConstantGeometryDescent.lean`](../formalization/Wimmelbilder/ConstantGeometryDescent.lean)
checks twelve statements about actual natural-number modular rectangles and
odd integer interval masses. It supports the arithmetic step in
[constant-geometry template descent](constant-geometry-template-descent.md).
Template search, the probability of a useful template and the expected-cost
construction remain ordinary.

## 1. The imported arithmetic is explicit

The source reuses the already checked
[`FixedWidthPrefix`](fixed-width-prefix-formalization.md) results
`ratio_two_product_lt`, `positive_nonwrap_unique` and
`ratio_two_box_mod_implies_factor`. For $0<N<K$, $0<\ell$, and
$r<2\ell$, define the actual predicate

$$
 \ell\le x\le r,\qquad
 \lceil N/r\rceil\le y\le\lfloor N/\ell\rfloor,\qquad
 xy\bmod K=N\bmod K.
$$

The lower reciprocal bound forces $y>0$; this is derived using the actual
natural ceiling from `SafeBatchEndpointCuts`. The imported upper-product
and modular-uniqueness results then give exact multiplication. The new
`safe_modular_box_iff_factor` states the full equivalence with
$\ell\le x\le r$ and $xy=N$, without a separately assumed positive
cofactor or rectangle-equivalence premise.

The result does not require a power-of-two modulus or prime factors. Those
are additional hypotheses of the intended inverse-kernel application.

## 2. Children use their own reciprocal windows

For an integer cut $\ell<c\le r$, use the two closed source intervals
$[\ell,c-1]$ and $[c,r]$, each with its own ceiling/floor cofactor window.
The source proves that their actual modular-box predicates are disjoint
and their union is exactly the parent predicate. Child ratio bounds follow
from the parent ratio and the cut inequalities.

It also proves that any parent solution whose source lies in a positive
child interval must lie in that child's reciprocal window. Hence neither
omitted cofactor strip can contain a parent modular solution. This is a
statement about the actual arithmetic predicate, not an assumed zero row.

On any common finite set of natural-number pairs, the resulting cardinality
identity is

$$
 \#\mathrm{parent}=\#\mathrm{left}+\#\mathrm{right}.
$$

Casting the counts into $\mathbb F_2$ derives the child count-one promise
from a supplied parent parity of one. The intended common domain is the
finite odd unit-pair domain; no enumeration algorithm or cost is granted by
the identity. The coefficient-tensor interpretation of the omitted-strip
zero rows, their acquisition and stored provenance remain ordinary.

## 3. Actual physical median cuts

The odd integers in $[\ell,r]$ are exactly $2u+1$ with

$$
 \ell/2\le u<(r+1)/2,
$$

where divisions are natural floors. The source proves this equivalence and
the finite interval-cardinality formula

$$
 M=(r+1)/2-\ell/2.
$$

For $M\ge2$, it defines the physical cut

$$
 c=2\bigl(\ell/2+\lfloor M/2\rfloor\bigr).
$$

This is immediately after the $\lfloor M/2\rfloor$-th odd point. The source
derives $\ell<c\le r$, exact child odd masses $\lfloor M/2\rfloor$ and
$\lceil M/2\rceil$, and positivity of both child masses. Even physical
endpoints are handled directly; no evenly spaced-point or median premise
is supplied in place of this calculation.

For any sequence of selected child masses obeying that actual contraction,
the checked shifted-mass bound is

$$
 2^t(M_t-1)\le M_0-1.
$$

Consequently $M_0\le2^n$ and $M_n>0$ imply $M_n=1$ after at most $n$
accepted median steps. A terminated sequence may be extended constantly
at one. Failed trials are not accepted median steps and are not counted
or bounded by this theorem.

## 4. Scope and validation

The source does not prove that an arbitrary parity-one rectangle contains
a unique factor. In the ordinary distinct-semiprime application, the safe
source lies in $[2,\lfloor\sqrt N\rfloor]$, and the true-class premise
identifies the unique smaller divisor. Those arithmetic hypotheses justify
selecting the child from its acquired parity and retaining true containment.

The constant number of geometric cuts, bounded-size overlay templates,
endpoint generating-function compilation, bounded-scale search, actual
right-hand-side acquisition, probability assumptions, class selection,
restart schedule, certificate storage and runtime bounds remain separate
ordinary arguments. No numerical call, frozen experiment change or new
algorithm implementation is part of this module.

The final target and unchanged registered umbrella passed in session
`7222`, exit code 0. All twelve declarations report only standard axioms
from `propext`, `Classical.choice`, and `Quot.sound`. There were no warnings,
fresh dependency builds or numerical observations. Root owns registration.

Root registered the module and checked the resulting 188-module umbrella
in session `78204`, exit code 0. This integration imported the checked target
artifacts; it did not recompile every registered module or run observations.

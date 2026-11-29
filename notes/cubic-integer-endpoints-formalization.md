# Integer-centered cubic endpoint bounds: checked scope

[`CubicIntegerEndpoints.lean`](../formalization/Wimmelbilder/CubicIntegerEndpoints.lean)
checks the concrete cubic arithmetic used in the final section of
[the prescribed-norm family note](prescribed-norm-seed-family.md).
The integer parameters satisfy

$$
                         1\le u<v,\qquad v\ge5.
$$

The source defines the actual polynomial expression

$$
                         H(z)=z(z-2u)(z-2v).
$$

Its four reported statements are:

1. `cubic_positive_pair_product`: if integers $x,y\ge1$ satisfy
   $x+y\ge10$, then $xy\ge9$. This follows from the actual product
   $(x-1)(y-1)\ge0$.
2. `cubic_integer_endpoint_bounds`: the six actual values satisfy

   $$
   H(-1)\le-9,\qquad H(1)\ge9,
   $$

   $$
   H(2u-1)\ge9,\qquad H(2u+1)\le-9,
   $$

   $$
   H(2v-1)\le-9,\qquad H(2v+1)\ge9.
   $$

   The proof substitutes each endpoint and derives the positive-factor
   bounds from the integer guards. In particular the two central pairs
   have factor sum $2v$; endpoint magnitude is not an extra hypothesis.
3. `cubic_shifted_rescaling`: in any linearly ordered field, define

   $$
                        P_t(x)=x(x-u)(x-v)+t.
   $$

   Then for every integer $z$ and field element $t$,

   $$
                        8P_t(z/2)=H(z)+8t,
   $$

   with the integer values cast into the field.
4. `cubic_shifted_endpoint_bounds`: if $|t|\le1$, the six endpoint
   bounds retain a strict margin:

   $$
   P_t(-1/2)\le-1/8,\qquad P_t(1/2)\ge1/8,
   $$

   $$
   P_t(u-1/2)\ge1/8,\qquad P_t(u+1/2)\le-1/8,
   $$

   $$
   P_t(v-1/2)\le-1/8,\qquad P_t(v+1/2)\ge1/8.
   $$

   These follow from the integer bounds, exact rescaling and both
   inequalities $-1\le t\le1$. The extreme shifts $t=\pm1$ and
   adjacent integer centers are included.

The ordered-field theorem applies in particular to the real numbers,
without importing analytic root machinery or assuming any roots.
Continuity and the intermediate value theorem then give the three
real roots in the ordinary argument. That existence conclusion, its
application to a number-field signature, the common fractional-ideal
law producing $|t|\le1$, the reduction to finitely many smaller cubic
patterns, and the seed-pattern probability are not checked by this
source. Neither coefficient construction nor any acquisition or
complexity claim is asserted here. The higher-degree endpoint argument
also remains ordinary.

Validation: final cached target plus the unchanged registered
250-module umbrella, session `51393`, exited zero. All four axiom
reports contain only `propext`, `Classical.choice`, and `Quot.sound`,
and there were no warnings. The durable log is
`/private/tmp/wimmelbilder-cubic-integer-endpoints-check.log`.
The check used pinned Lean 4.35.0 with existing package and
derivative-overlay artifacts, setting `check_cached.MODULES` only to
`('CubicIntegerEndpoints',)`. No numerical observation or fresh
dependency build was performed. The source SHA-256 is
`07e1af566bc0f4a294bf230c83cc1708598f3c8374a43a276b9a9fca685d47cb`.

After registration as the 251st theorem-bearing module, the updated
umbrella passed separately in session `82294`, with exit zero and
unchanged source. Its cached integration log is
`/private/tmp/wimmelbilder-cubic-integer-endpoints-umbrella-check.log`.
No numerical observation or fresh dependency build was performed.

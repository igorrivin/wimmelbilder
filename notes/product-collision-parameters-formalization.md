# Checked gcd parameters for positive product collisions

[`ProductCollisionParameters.lean`](../formalization/Wimmelbilder/ProductCollisionParameters.lean)
checks the finite arithmetic injection used in the
[dyadic product-band control](dyadic-product-band-control.md).

For an actual ordered tuple $x=(P,Q,R,S)$ of positive natural numbers
with $PQ=RS$, the source constructs

$$
 a=\gcd(P,R),\qquad b=P/a,\qquad c=R/a,\qquad d=Q/c.
$$

These are natural divisions in the definition, not supplied witnesses.
The four checked statements are:

1. `collision_parameters_spec` derives positivity of all four
   parameters, $\gcd(b,c)=1$, and the exact reconstruction

   $$
   (P,Q,R,S)=(ab,cd,ac,bd).
   $$

   The proof obtains $bQ=cS$ by cancelling the positive gcd, derives
   $c\mid Q$ from coprimality, and proves both equations involving $d$.
2. `collision_parameters_product` proves $abcd=PQ$ for this actual
   constructed tuple.
3. `collision_parameters_injective` uses the decoder to prove that
   two positive product collisions with equal parameter tuples are
   the same ordered collision.
4. `product_collision_card_le_quadruples` proves that every finite
   set of positive collisions with $PQ\le L$ has cardinality at most
   the explicit finite set

   $$
   \{(a,b,c,d)\in\{0,\ldots,L\}^4:
       a,b,c,d>0,\ abcd\le L\}.
   $$

   Membership in the bounded target is derived from positivity and
   the product identity. The empty-set and $L=0$ cases require no
   separate exception.

The source retains distinct ordered factor pairs even when their
products coincide. Its input is a finite set of physical ordered
collisions, not an arbitrary multiset with duplicate copies of the
same tuple. The ordinary disjoint rectangle construction supplies
exactly such physical pairs. No coprimality or box restriction is
imposed on the counting target; dropping these restrictions is what
makes the upper bound apply.

The finite target is a counting object, not a claimed efficient
enumerator. The algorithm does not materialize its $(L+1)^4$ ambient box.
The source does not prove the harmonic upper bound
$L(1+\ln L)^3$, the rectangle cover, Fourier orthogonality, variance,
sample precision, or the expected factoring cost. Those analytic and
algorithmic steps remain in the ordinary note. No factorization
oracle or assumed collision parameterization is used in this core.

Validation: pinned cached target plus unchanged registered umbrella
session `89873` completed with exit 0 and no warnings. The first three
axiom reports contain exactly `propext` and `Quot.sound`; the finite
cardinality report additionally uses `Classical.choice`. No numerical
observation or fresh dependency build was performed.

# Checked geometry of nested endpoint-tangent collars

[`EndpointTangentCollars.lean`](../formalization/Wimmelbilder/EndpointTangentCollars.lean)
checks actual rational boundaries for the nested endpoint-tangent variant
of the [collar construction](tangent-secant-fourier-collars.md).
It does not reuse the original bin's single midpoint tangent as its
lower boundary.

For rational inputs define

$$
 L_c(x)=\frac{N(2c-x)}{c^2},\qquad
 U_{a,b}(x)=\frac{N(a+b-x)}{ab},
$$

and define the actual closed collar by

$$
 a\le x\le b,\qquad
 \max\{L_a(x),L_b(x)\}\le y\le U_{a,b}(x).
$$

Ten checked statements establish the following arithmetic.

1. `endpoint_tangent_product_defect` proves

   $$
   xL_c(x)-N=-N\left(\frac{x-c}{c}\right)^2
   $$

   for $c\ne0$.
2. `endpoint_secant_product_defect` proves

   $$
   xU_{a,b}(x)-N=\frac{N(x-a)(b-x)}{ab}
   $$

   for $a,b\ne0$.
3. `endpoint_tangent_left`: if $N\ge0$, $0<c\le d$, and $x\le c$,
   then $L_d(x)\le L_c(x)$.
4. `endpoint_tangent_right`: under the same endpoint conditions, if
   $d\le x$, then $L_c(x)\le L_d(x)$.
5. `endpoint_secant_left_subdivision`: if $N\ge0$, $0<a<m<b$, and
   $a\le x$, then $U_{a,m}(x)\le U_{a,b}(x)$.
6. `endpoint_secant_right_subdivision`: if $N\ge0$, $0<a<m<b$, and
   $x\le b$, then $U_{m,b}(x)\le U_{a,b}(x)$.
7. `endpoint_collar_left_subset` uses those actual boundary comparisons
   to put every point of the child collar on $[a,m]$ in the parent
   collar on $[a,b]$.
8. `endpoint_collar_right_subset` proves the same inclusion for the
   child collar on $[m,b]$. Both inclusion theorems require $N\ge0$
   and $0<a<m<b$; all denominator positivity follows from these guards.
9. `endpoint_collar_contains_product`: if $N\ge0$, $a>0$,
   $a\le x\le b$, and $xy=N$, then the point belongs to the defined
   collar. Thus exact product points are retained, not merely a
   supplied set of presumed solutions.
10. `endpoint_collar_defect_bound`: every point of that collar obeys

    $$
    |xy-N|\le\frac{N(b-a)^2}{4ab}.
    $$

    The proof derives the stronger lower estimate
    $xy-N\ge-N(b-a)^2/(a+b)^2$ by splitting at the actual harmonic
    crossing $x(a+b)=2ab$. The upper estimate follows from
    $(x-a)(b-x)\le(b-a)^2/4$. The comparison
    $(a+b)^2\ge4ab$ yields the displayed common width.

The exact identities use nonzero guards; all order statements make
$N\ge0$ and positive relevant endpoints explicit. The factor-retention
and defect statements also cover $N=0$ and a degenerate source interval
$a=b$. The subdivision statements concern genuine interior cuts.

These are closed rational-coordinate masks. The ordinary
algorithm assigns integer sources to half-open intervals, intersects
with odd sources and a positive bounded cofactor box, and uses disjoint
children. Common source endpoints are not declared disjoint by these
closed-set theorems. Intersecting the proved inclusions with the
appropriate discrete restrictions supplies the intended nesting.

The source does not construct lattice counts, identify a semiprime's
unique factor pair, sample or enumerate candidates, or prove an adaptive
tree, probability, or cost bound. In particular, no assumed contraction
or mean-cost premise replaces the geometric calculations above.

Validation: pinned cached target plus unchanged registered umbrella
session `48910` completed with exit 0 and no warnings. All ten axiom
reports contain exactly `propext`, `Classical.choice`, and `Quot.sound`.
No numerical observation or fresh dependency build was performed.

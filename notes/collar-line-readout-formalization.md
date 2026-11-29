# Checked line readout and endpoint-triangle area

[`CollarLineReadout.lean`](../formalization/Wimmelbilder/CollarLineReadout.lean)
checks arithmetic used to resolve collinear collar candidates. It imports
the [checked endpoint-collar geometry](endpoint-tangent-collars-formalization.md)
without changing that source.

The first three statements concern actual line and product equations.
In any commutative ring, if

$$
 AP+BQ=C,\qquad PQ=N,
$$

then `collar_line_product_quadratic` and
`collar_line_product_discriminant` derive

$$
 AP^2-CP+BN=0,\qquad
 (2AP-C)^2=C^2-4ABN.
$$

These implications allow degenerate coefficients and make no division.
In a commutative ring without zero divisors, with $B\ne0$ and the line
equation retained, `collar_line_product_iff_quadratic` proves the converse
from the quadratic equation to $PQ=N$. No converse from the square
discriminant alone is asserted, and no quadratic-only converse is made
for $B=0$.

The remaining four statements define and calculate the actual rational
vertices

$$
 V_a=(a,N/a),\qquad
 W=\left(\frac{2ab}{a+b},\frac{2N}{a+b}\right),\qquad
 V_b=(b,N/b).
$$

For rational points $u,v,w$, the source defines their signed double
area as

$$
 \Delta(u,v,w)=(v_x-u_x)(w_y-u_y)-(v_y-u_y)(w_x-u_x).
$$

4. `collar_triangle_boundary_values` checks that $V_a,V_b$ have the
   prescribed tangent and secant values, and that $W$ lies on both
   endpoint tangents. Its guards are $a,b,a+b\ne0$.
5. `collar_triangle_signed_double_area` proves, with those same guards,

   $$
   \Delta(V_a,W,V_b)=\frac{N(b-a)^3}{ab(a+b)}.
   $$

6. `collar_triangle_vertex_geometry`, for $N\ge0$ and $0<a\le b$,
   locates $W_x$ in $[a,b]$ and proves that both contact vertices
   belong to the actual endpoint collar. It uses their exact product
   equations and the imported factor-retention theorem.
7. `collar_triangle_area`, with those positive endpoint guards, derives

   $$
   \frac{|\Delta(V_a,W,V_b)|}{2}
      =\frac{N(b-a)^3}{2ab(a+b)}.
   $$

   This includes $N=0$ or $a=b$ without pretending that the resulting
   triangle has positive area.

The source does not formalize that the full collar is the convex hull
of these vertices, monotonicity of triangle area under containment, or
the fact that three noncollinear integer points span area at least
$1/2$. Consequently, the deduction that an area-bounded node has only
collinear lattice candidates remains ordinary. The checked determinant
formula supplies its exact geometric quantity.

Acquiring two candidate points, counting all points on their line,
handling a vertical or horizontal line, extracting integer square roots,
testing divisibility and original region membership, and verifying any
returned factor are also ordinary algorithmic steps. The necessary
discriminant equation does not by itself certify an arbitrary proposed
root. Neither a candidate-enumeration algorithm nor an adaptive cost
bound is assumed or proved in this source.

Validation: pinned cached target plus unchanged registered umbrella
session `4975` completed with exit 0 and no warnings. The first three
axiom reports contain exactly `propext` and `Quot.sound`; the other four
add `Classical.choice`. No numerical observation or fresh dependency
build was performed.

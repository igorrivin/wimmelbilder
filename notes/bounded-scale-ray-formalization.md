# Checked primitive rays in bounded modular scaling graphs

[BoundedScaleRay](../formalization/Wimmelbilder/BoundedScaleRay.lean)
checks the exact algebra behind the single-ray acquisition in
[inverse-mask peeling](inverse-mask-peeling.md). The supplied rectangle
bounds are strict: $0\le a_i<A$, $0\le b_i<B$, and $AB\le M$.

If $b_i\equiv ua_i\pmod M$ for two points, then

$$
 a_1b_2\equiv a_2b_1\pmod M.
$$

Each crossproduct is below $M$, so they are equal as natural numbers.
This is checked by `scale_graph_cross_mod_eq` and
`bounded_scale_graph_cross_eq`. The scale need not be a unit for these
two assertions.

Supply a first point $(rt,st)$ with $r,t>0$ and $\gcd(r,s)=1$.
The exact equality $(rt)y=x(st)$ implies that a unique natural $k$
satisfies

$$
                          x=rk,\qquad y=sk.
$$

The proof cancels $t$, uses coprimality to obtain $r\mid x$, and then
cancels $r$. `primitive_ray_parameter` checks existence and uniqueness;
`primitive_ray_positive_parameter` additionally obtains $k>0$ when
$x>0$. The composite `bounded_scale_graph_primitive_ray` gives this
containment for every point in the same bounded graph.

The converse needs a separate hypothesis. If $\gcd(M,t)=1$, the first
point's congruence cancels $t$ to give $s\equiv ur\pmod M$. Every ray
multiple therefore satisfies the scaling congruence. The checked
`scale_graph_ray_converse` and `bounded_scale_graph_ray_iff` express
this exact converse. Without that unit hypothesis, the previous result
asserts containment only; an arbitrary ray multiple need not belong to
the modular graph.

For odd source and target representatives modulo $2^m$, dividing one
positive point by its gcd supplies positive coprime $r,s$ and an odd
$t$, so the unit hypothesis holds. This gcd construction and the
floor-sum acquisition of the first point are ordinary algorithmic steps
in the linked note; the Lean module takes their certificates as explicit
hypotheses. It does not formalize interval counting, unranking, a scale
selection rule, or a factor-discovery probability.

The module and registered umbrella passed the pinned Lean checker using
cached dependencies. Printed axioms are at most `propext`,
`Classical.choice`, and `Quot.sound`; there are no custom axioms, `sorry`,
or `native_decide`. No numerical observation or dependency build was
run for this formalization.

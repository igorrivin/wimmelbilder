# Finite cost bounds for shared transformed samples

[BoundedFiberCost.lean](../formalization/Wimmelbilder/BoundedFiberCost.lean)
checks finite rational cost bounds for supplied maps with bounded fibers.
It reuses the exact contraction theorem in
[SharedPushforward](../formalization/Wimmelbilder/SharedPushforward.lean),
rather than assuming that the image of a uniform point is uniform.

For a finite retained source set $S$, a finite target type $Y$, a map
$f:S\to Y$ (supplied on the ambient source type), and costs $C:Y\to\mathbb Q$,
the first theorem derives the exact identity
$$
 \sum_{x\in S}C(f(x))
   =\sum_{y\in Y}|\{x\in S:f(x)=y\}|\,C(y).
$$
Empty and unequal fibers are retained. If every fiber has size at most
$r$ and $C(y)\ge0$ for every target, including targets outside the image,
the checked bound is
$$
                 \sum_{x\in S}C(f(x))\le r\sum_{y\in Y}C(y).
$$
The target nonnegativity matters: negative costs outside the image could
otherwise lower the right-hand side without changing the left.

For a supplied finite family of maps $f_i$, costs $C_i$ and bounds $r_i$,
Lean proves the same-source sum
$$
 \sum_{x\in S}\sum_i C_i(f_i(x))
     \le\sum_i r_i\sum_{y\in Y}C_i(y).
$$
All maps use the same $x$; no independence between transformed points is
assumed. A separate theorem permits a supplied nonnegative majorant
$C\le B$, so a cost proof can bound actual processing work before using
the fiber estimate. The theorem does not identify work with a final
profile, descriptor count, or dimension.

On one finite type $X$, the module also proves the explicit ratio bound
$$
 \frac{\sum_x C(f(x))}{|X|}
       \le r\frac{\sum_y C(y)}{|X|}.
$$
This is finite rational algebra. It remains true for an empty type under
Lean's zero-denominator convention; a uniform probability interpretation
requires a nonempty space. There is no PMF, conditional expectation,
stopping-time or infinite-execution formalization in this module.

## Application to the scale-three descriptor family

The [repeated scale-three note](repeated-triple-carry.md) supplies the
ordinary arithmetic fact that, for binary field degree $D=2^s\ge2$,
$\nu_3(2^D-1)=1$. Consequently every map
$z\mapsto z^{\pm3^m}$ on the nonzero field elements has fibers of size
at most three; at $m=0$ it is a bijection. The three-adic calculation,
finite cyclic-group power-fiber calculation and this instantiation remain
ordinary proofs, not claims of the present Lean module.

Conditional on a fixed supplied descriptor family and those arithmetic
facts, the checked finite-family inequality bounds the total expected
evaluation cost when all descriptors reuse one uniform nonzero field
point. Shared points can be highly correlated. Exact scalar/jet costs
must be bounded separately, as must acquisition, coefficients and
provenance. If descriptors are selected adaptively from that same probe,
their selection needs the separate
[shared-probe coupling](shared-probe-prefix-coupling.md) or an appropriate
fiber law; the finite inequality does not supply it automatically.

The five checked statements are `finite_fiber_cost_identity`,
`bounded_fiber_cost`, `bounded_fiber_family_cost`,
`bounded_fiber_mean_cost`, and `bounded_fiber_cost_of_majorant`.
No producer, parser, native lattice instance or numerical reference is
run by this formalization. Registration and the registered umbrella
check include it as the library's 150th theorem-bearing module.

The target passed on its first check; the registered umbrella also
passed. All five reports use only `propext`, `Classical.choice` and
`Quot.sound`. The pinned compiled dependencies were reused without a
fresh dependency build.

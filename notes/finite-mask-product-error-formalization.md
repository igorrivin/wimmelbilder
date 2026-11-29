# Checked finite coordinate-box and facet error

The source is
[`FiniteMaskProductError.lean`](../formalization/Wimmelbilder/FiniteMaskProductError.lean).
It proves the finite algebraic composition used in
[the Gaussian lattice-mask construction](gaussian-mask-quadratic-acquisition.md).
The scalar type is any linearly ordered field, so the statements apply to
real masks without importing analytic Gaussian or theta machinery.

There are seven checked statements.

1. `finite_mask_product_error` derives the actual finite-product error
   from the individual hypotheses $|f_j|\le1$ and
   $|g_j-f_j|\le\delta$, with $\delta\ge0$:

   $$
   \left|\prod_{j<q}g_j-\prod_{j<q}f_j\right|
   \le\delta\sum_{j<q}(1+\delta)^j.
   $$

2. `finite_mask_product_error_uniform` derives the closed bound
   $q\delta(1+\delta)^{q-1}$. The exponent uses natural subtraction;
   at $q=0$ both the product difference and the bound are zero.

3. `finite_mask_mass` bounds the actual finite approximate mass by the
   true mass plus the actual marginal error:
   $\sum|g|\le\sum|f|+\sum|g-f|$.

4. `finite_box_mass` proves the exact finite coordinate factorization
   $\sum_{x,y}|g_x(x)g_y(y)|=(\sum_x|g_x|)(\sum_y|g_y|)$.

5. `finite_box_error` expands the actual difference of the two separable
   box products. Its bound retains the marginal masses and errors:

   $$
   \sum_{x,y}|g_xg_y-f_xf_y|
   \le\left(\sum_x|g_x-f_x|\right)\left(\sum_y|g_y|\right)
       +\left(\sum_x|f_x|\right)\left(\sum_y|g_y-f_y|\right).
   $$

6. `finite_weighted_box_facets` retains an arbitrary finite occurrence
   set and arbitrary nonnegative weights $w_i$. With actual box values
   $B_i,\widetilde B_i$ and the original facet products, it derives

   $$
   \sum_iw_i\left|\widetilde B_i\prod_{j<q}g_j(i)
                         -B_i\prod_{j<q}f_j(i)\right|
   \le\sum_iw_i|\widetilde B_i-B_i|
      +q\delta(1+\delta)^{q-1}\sum_iw_i|\widetilde B_i|.
   $$

   No injective coordinate or facet-label map is required. Thus repeated
   labels and finite fiber multiplicities are retained in the sum;
   there is no normalization of the weights or unproved bound on a fiber.

7. `finite_coordinate_box_facets` composes the preceding results on an
   actual finite product type $X\times Y$. If the true marginal masses
   are at most $R_x,R_y$, both marginal errors are at most $\delta$,
   and each facet has the pointwise hypotheses in statement 1, then

   $$
   \sum_{x,y}\left|g_xg_y\prod_{j<q}g_j(x,y)
                      -f_xf_y\prod_{j<q}f_j(x,y)\right|
   \le\delta(R_x+R_y+\delta)
     +q\delta(1+\delta)^{q-1}(R_x+\delta)(R_y+\delta).
   $$

   The theorem assumes marginal error and mass bounds, rather than
   assuming the desired box-product or full-mask error. The coordinate
   functions and their approximants may have either sign; the true
   facets only need absolute value at most one. Empty coordinate types
   and empty facet products are included.

The source does not formalize infinite lattice sums, Gaussian smoothing,
rational interpolation or quadrature, the production of the marginal
error bounds, positive definiteness, complex phases, normalized theta
transformations, or bit complexity. Applying these finite statements to
all lattice points uses the ordinary summability argument in the linked
note. In particular the source is not a formal implementation of the
Gaussian or theta acquisition algorithms.

Validation: the pinned cached target check and the unchanged registered
umbrella check completed successfully in session `74257`, exit 0. All
seven axiom reports contain exactly `propext`, `Classical.choice`, and
`Quot.sound`; there were no warnings. No numerical observation or fresh
dependency build was performed. The source SHA-256 is
`cc3214bb6f7277a36c6899dcc57653fc32a82808162c46e8beb9e5b6cb820c52`.

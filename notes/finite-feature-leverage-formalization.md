# Checked finite-feature leverage identities

[`FiniteFeatureLeverage.lean`](../formalization/Wimmelbilder/FiniteFeatureLeverage.lean)
checks the actual finite algebra supporting the leverage sampler in
[polynomial moment sampling](polynomial-moment-sampling.md). It uses
finite sums directly and imports no matrix library or analytic sampling
machinery.

Let $I$ be a finite set of point labels and $J$ a finite set of feature
labels. The supplied feature values are $V_{xa}$ in a field $K$. Define

$$
 g_c(x)=\sum_{a\in J}V_{xa}c_a,\qquad
 G_{ab}=\sum_{x\in I}V_{xa}V_{xb},\qquad
 H_{xy}=\sum_{a,b\in J}V_{xa}A_{ab}V_{yb}.
$$

These are the actual definitions `finiteFeatureValue`,
`finiteFeatureGram`, and `finiteFeatureKernel`. The inverse hypothesis
is the explicit finite equation

$$
                  \sum_{b\in J}A_{ab}G_{bc}=[a=c]
                  \quad\text{for every }a,c\in J.
$$

Thus the inverse is verified against the actual feature Gram. No
reproduction formula, squared norm, or leverage normalizer is assumed.
Symmetry of $A$ need not be supplied; the statements below follow from
this left-inverse equation and the actual Gram construction.

The first four public statements are algebraic over an arbitrary field:

1. `finite_feature_column_reproduction` derives
   $\sum_yH_{xy}V_{yc}=V_{xc}$.
2. `finite_feature_reproduction` derives
   $\sum_yH_{xy}g_c(y)=g_c(x)$ for every coefficient vector $c$.
3. `finite_feature_kernel_squared_norm` derives

   $$
                            \sum_yH_{xy}^2=H_{xx}.
   $$

   The proof explicitly expresses the row $H_{x\bullet}$ as a linear
   combination of the supplied feature columns and applies the derived
   reproduction statement to that combination.
4. `finite_feature_leverage_mass` derives the normalizer

   $$
                             \sum_xH_{xx}=|J|
   $$

   by reordering the actual finite sums and applying the inverse equation
   on its diagonal. This is not a premise about a supplied trace.

The remaining four statements work over an ordered field, including
$\mathbb Q$ and $\mathbb R$:

5. `finite_feature_leverage_nonneg` derives $H_{xx}\ge0$ from its
   squared-norm identity.
6. `finite_feature_norm_domination` applies finite Cauchy to the actual
   reproducing row and proves

   $$
                  g_c(x)^2\le H_{xx}\sum_y g_c(y)^2.
   $$

7. `finite_feature_probability_domination` divides by the actual squared
   norm only under the explicit guard $\sum_y g_c(y)^2>0$, obtaining

   $$
                   \frac{g_c(x)^2}{\sum_y g_c(y)^2}\le H_{xx}.
   $$

8. `finite_feature_leverage_le_one` derives $H_{xx}\le1$: its own
   diagonal square is one nonnegative term in the derived row norm.

The finite indices need not be nonempty or injectively mapped to
physical coordinates. Repeated point labels retain their multiplicity
in the actual Gram and sums. A zero feature count is allowed with the
literal inverse and reproduction hypotheses. Strict positivity of
every $H_{xx}$ is not asserted without an additional condition such as
the constant function belonging to the feature span. The comparison
theorem applies to the supplied feature span; it does not assume that
this span already contains all desired polynomial restrictions.

Selecting independent monomial columns, acquiring their Gram entries,
computing and verifying the inverse, determinant and adjugate, and
proving the polynomial coefficient-height bounds remain ordinary.
Likewise, passing to the integer weight obtained from the adjugate,
acquiring prefix masses, exact weighted unranking, and the factor-$|J|$
sampler comparison are not an implemented or formalized algorithm here.
The separate defect-polynomial minimizer, its arithmetic cap bound,
target leverage, and expected factor-discovery cost are outside the
checked source. No inverse-polynomial success law is supplied.

Validation: pinned cached target plus unchanged registered umbrella
session `75903` completed with exit 0 and no warnings. All eight axiom
reports contain exactly `propext`, `Classical.choice`, and `Quot.sound`.
No numerical observation or fresh dependency build was performed.
Registered umbrella-only session `61833` subsequently completed with
exit 0, importing all 234 theorem-bearing modules. The target source
was unchanged.

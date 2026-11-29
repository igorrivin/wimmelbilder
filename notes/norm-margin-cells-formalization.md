# Checked norm gaps and rational offset cells

[NormMarginCells.lean](../formalization/Wimmelbilder/NormMarginCells.lean)
checks the arithmetic separation and margin preservation used by the
[bounded quadratic unit catalogue](bounded-quadratic-unit-catalogue.md).
It derives the factor gap from an actual nonzero integral product, then
proves that the specified approximation error preserves every eligible
point and excludes every zero product. The concavity and integer-hull
algorithm remain ordinary mathematics.

## Eleven checked claims

The statements use an ordered field $K$, a finite index set $S$, actual
factor values $f_i\in K$, and a positive bound $M$. They apply to real
values and rational approximants in the same field; no analytic
root-isolation API is imported.

1. `normMargin_integral_product_gap` assumes the literal equality
   $\prod_{i\in S}f_i=z$ with $z\in\mathbb Z$, $z\ne0$, and derives
   $1\le|\prod f_i|$ by casting the integer absolute-value bound.
2. `normMargin_factor_gap` uses $|f_i|\le M$ for every actual factor
   and derives, for each $i\in S$,

   $$
                    M^{-(|S|-1)}\le |f_i|.
   $$

   The proof removes this factor from the finite product, bounds the
   remaining product by $M^{|S|-1}$, and combines it with the first
   claim. The desired gap is not supplied as a premise.
3. `normMargin_quadratic_bound` defines the actual factor
   $q(x;B,C)=x^2+Bx+C$ and proves

   $$
   |q(x;B,C)|\le R^2+MR+M
   $$

   from $|x|\le R$, $|B|,|C|\le M$.
4. `normMargin_quadratic_difference` proves the literal identity

   $$
            q(a;B,C)-q(x;B,C)=(a-x)(a+x+B).
   $$

5. `normMargin_quadratic_approximation` derives

   $$
   |q(a;B,C)-q(x;B,C)|\le\varepsilon(2R+\varepsilon+M)
   $$

   from $|x|\le R$, $|B|\le M$, and $|a-x|\le\varepsilon$.
   This is uniform in the constant term $C$.
6. `normMargin_retains_gap` proves that $\delta\le|x|$ and
   $|y-x|\le\delta/4$, with $\delta>0$, imply $\delta/2<|y|$.
7. `normMargin_positive_cell` proves that the positive approximate
   halfspace $y\ge\delta/2$ lies in the true positive region:
   $x\ge\delta/4>0$ under the same error bound.
8. `normMargin_negative_cell` proves the corresponding negative
   halfspace statement: $y\le-\delta/2$ implies
   $x\le-\delta/4<0$.
9. `normMargin_excludes_zero` proves that an approximation to a true
   zero with error at most $\delta/4$ has magnitude strictly less
   than $\delta/2$.
10. `normMargin_integral_product_retained` combines the product and
    margin lemmas for the actual finite predicate

    $$
    \forall i\in S,\qquad
          \widetilde f_i\ge\delta/2
          \quad\text{or}\quad
          \widetilde f_i\le-\delta/2,
          \qquad \delta=M^{-(|S|-1)}.
    $$

    Thus every nonzero integral product satisfying the supplied
    uniform bounds belongs to the retained union of offset regions.
11. `normMargin_retained_product_ne_zero` derives
    $\prod f_i\ne0$ from that retained predicate and the approximation
    bounds. It does not require integrality: every retained factor is
    proved strictly positive or strictly negative.

The scalar lemmas also apply to a smaller positive dyadic margin
$\tau\le M^{-(|S|-1)}$, as chosen by the ordinary algorithm. The final
combined theorem uses the exact reciprocal-power margin. Singleton
products are covered; the retained predicate for an empty set is
vacuous and its product is one.

## Scope boundary

The anchor's monicity, simple real roots, the resultant/product identity,
and integer coefficient encoding are ordinary inputs establishing the
finite product premises. The source does not assume or prove a
field-norm oracle. It proves the separation consequences of the literal
integral product equality.

Acquiring rational root approximations at the required precision,
constructing rational arrangements, counting their cells, strict log
concavity, the unit-point vertex theorem, integer-hull enumeration, and
all polynomial bit-cost claims remain ordinary. No source distribution,
fixed-anchor admission probability, joint field construction, bootstrap
recurrence, or factoring bound is attributed to this finite core.

## Validation

Source SHA-256:
`b490d7f56f69861c79ad7d66114cff1565926d064cf802b45645ed3e1f69e601`.
Cached check session **7187** exited **0**, checking this target and
then the unchanged registered **263-module umbrella**. All eleven
`#print axioms` reports use only subsets of `propext`,
`Classical.choice`, and `Quot.sound`; the difference identity uses only
`propext` and `Quot.sound`. The final check has no warnings or admissions.
No dependency was built or fetched and no numerical observation was
executed.

Earlier draft checks exposed the cached triangle-inequality spelling,
an addition-order elaboration issue, and placement of a section-variable
omission. Their repairs did not change the mathematical statements.

The durable log is
`/private/tmp/wimmelbilder-norm-margin-cells-check.log`, SHA-256
`afd5867be884c4507c28b8a1882619172d9dce4c4437f429e78d80edb06959a0`.
This check precedes registration in the shared umbrella.

After registration, the updated **265-module umbrella** was checked
against the already compiled sources. Session **76178** exited **0**.
The registration log is
/private/tmp/wimmelbilder-quadratic-catalogue-registered-umbrella-check.log,
SHA-256
cfea398a381db09c666cab8be1b771582ccaa943814862311826413c285d84ef.
The margin source was unchanged; this check elaborated only the
updated umbrella and did not repeat the completed target check.

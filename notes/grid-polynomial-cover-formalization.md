# Checked degree budget for actual polynomial grid covers

[`GridPolynomialCover.lean`](../formalization/Wimmelbilder/GridPolynomialCover.lean)
checks the finite polynomial argument behind the
[fixed-root cover budget](fixed-root-algebraic-cover-budget.md).
It uses cached univariate polynomial definitions and proves the necessary
root-count argument by division by actual linear factors. No supplied
rank, interpolation-injectivity, or covering-degree conclusion is a
hypothesis.

Over any field $F$, a bivariate polynomial is represented by a nested
polynomial $f\in F[X][Y]$. Its actual evaluation is

$$
 f(x,y)=\left(f\text{ with each coefficient evaluated at }x\right)(y).
$$

The source implements this with `Polynomial.map` and `Polynomial.eval`.
The definition is marked noncomputable because of the underlying
mathlib definition; no polynomial evaluation algorithm or cost is
asserted by that declaration.

There are two explicit degree predicates. The separate bound $d$ means
that the outer polynomial has natural degree at most $d$ and every
coefficient polynomial has natural degree at most $d$. The total-degree
bound is the actual coefficient-support condition

$$
              [X^jY^i]f\ne0\quad\Longrightarrow\quad i+j\le d.
$$

The nine public statements are:

1. `grid_total_degree_implies_separate` derives both separate bounds
   from that total-degree condition.
2. `grid_separate_degree_mul` derives the sum of two separate degree
   bounds under multiplication. The inner bound uses the actual
   coefficient convolution, not a supplied product-degree estimate.
3. `grid_separate_degree_prod` derives the bound $Bd$ for a finite
   product of $B$ polynomials, each with bound $d$.
4. `grid_separate_degree_prod_sum` allows individual bounds $d_i$ and
   derives the product bound $\sum_i d_i$.
5. `grid_polynomial_eq_zero` takes finite coordinate sets $A,B\subset F$,
   a separate bound $d<\min(|A|,|B|)$, and actual vanishing at every
   point of $A\times B$. It proves $f=0$. First, for each $x\in A$,
   the polynomial in $y$ has too many roots and is zero. Each actual
   coefficient polynomial then has too many roots in $x$ and is zero.
6. `grid_polynomial_cover_bound` takes a finite family of nonzero
   polynomials with separate bound $d$, and assumes that each actual
   grid point is a zero of at least one family member. It proves

   $$
                         \min(|A|,|B|)\le Bd.
   $$

7. `grid_total_degree_cover_bound` gives the same conclusion from
   the actual total-degree conditions.
8. `grid_polynomial_cover_degree_sum` uses separate individual bounds
   and proves

   $$
                         \min(|A|,|B|)\le\sum_i d_i.
   $$

9. `grid_total_degree_cover_sum` gives this stronger budget from the
   individual total-degree conditions.

The cover proofs form the actual finite product, derive that it is
nonzero because every factor is nonzero over a field, and derive its
grid vanishing by evaluating that product. The grid-zero theorem then
contradicts a smaller degree budget. For an $m\times m$ grid these
conclusions are $m\le Bd$ and $m\le\sum_i d_i$.

Coordinate sets are `Finset`s, so their elements are distinct. Repeated
entries in a proposed coordinate list cannot be counted toward the
grid size without a separate distinctness proof. Family labels may
carry repeated polynomials, and different zero sets may overlap; no
unique assignment of grid points to family members is needed. Empty
coordinate sets, empty families, and degree zero are allowed with their
literal hypotheses and conclusions. There is no characteristic-zero
assumption; rational specialization is one instance of the field result.

The source does not place a grid inside an actual collar, prove its
nontarget status, construct covering polynomials, acquire their moments,
or verify polynomial coefficient-height or bit-cost estimates. Integer
coordinates embedded in the rational field, affine changes of basis,
the fixed-root geometric constants, and consequences for random cover
sizes remain ordinary. In particular this is a degree-certificate bound,
not a lower bound for all representations or factoring algorithms.
Later target-preserving geometric pruning may remove grid points and
change the hypothesis that the original grid is completely covered.

Validation: pinned cached target plus unchanged registered umbrella
session `1120` completed with exit 0 and no warnings. All nine axiom
reports contain exactly `propext`, `Classical.choice`, and `Quot.sound`.
No numerical observation or fresh dependency build was performed.
Registered umbrella-only session `61833` subsequently completed with
exit 0, importing all 234 theorem-bearing modules. The target source
was unchanged.

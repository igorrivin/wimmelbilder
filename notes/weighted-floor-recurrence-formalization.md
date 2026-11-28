# Checked finite core of the weighted floor recurrence

[`WeightedFloorRecurrence.lean`](../formalization/Wimmelbilder/WeightedFloorRecurrence.lean)
checks the finite polynomial identity used in
[modular-mask-generating-functions.md](modular-mask-generating-functions.md).
Its coefficient type is any commutative ring, including fields of
characteristic two and rings with zero divisors. No coefficient-ring
division or nonvanishing denominator is assumed.

The checked statements are:

* `weighted_geometric_identity`: multiplying a finite geometric sum by
  $1-X$ gives $1-X^n$.
* `weighted_suffix_identity`: for $\ell\le n$, multiplying the suffix
  sum by $1-X$ gives $X^\ell-X^n$.
* `weighted_height_expansion` and `weighted_threshold_expansion`: expand
  each supplied bounded height into its level indicators, then exchange
  the two finite sums using supplied suffix thresholds.
* `weighted_threshold_recurrence`: if $h_i\le H$, $\ell_j\le n$ and
  $j<h_i\iff\ell_j\le i$ on the finite ranges, then

$$
 (1-X)\sum_{i<n}X^iY^{h_i}
 =1-X^nY^H+(Y-1)\sum_{j<H}Y^jX^{\ell_j}.
$$

* `floor_height_threshold`: for positive $m,a$ and $b<m$, the actual
  threshold equivalence is

$$
 j<\left\lfloor\frac{ai+b}{m}\right\rfloor
 \quad\Longleftrightarrow\quad
 \left\lfloor\frac{mj+m-b+a-1}{a}\right\rfloor\le i.
$$

* `weighted_floor_reciprocity`: substitutes those actual heights and
  thresholds into the recurrence, with
  $H=\lfloor(a(n-1)+b)/m\rfloor$, and proves the full resulting finite
  weighted-sum identity. The case $n=0$ is checked separately. The
  bound $a<m$ is not needed for the identity itself; it is used in the
  ordinary algorithm to make the Euclidean modulus decrease.

Thus the arithmetic threshold substitution is checked, rather than left
as a supplied correspondence. Quotient extraction, the rational-expression
representation, primitive denominator exponent rows, truncated-series
evaluation, field acquisition, randomized identity testing and bit costs
remain ordinary proofs. No Python evaluator or numerical claim is
formalized by this module.

The target and registered umbrella are checked with the repository's
pinned Lean and dependency cache. All printed theorem axioms are subsets
of the standard `propext`, `Classical.choice` and `Quot.sound`; no custom
axiom or proof hole is introduced. No numerical observation is executed.

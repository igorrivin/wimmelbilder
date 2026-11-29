# Checked finite product and integer-target count

[`ComponentUnitSeedCount.lean`](../formalization/Wimmelbilder/ComponentUnitSeedCount.lean)
checks four finite statements used in the
[component unit-seed count](component-unit-seed-count.md).
It works over an arbitrary linearly ordered field and uses literal
finite products and two-coordinate squared distances. It imports
the cached `NormMarginCells`, finite-set cardinality library and
core natural-number arithmetic tactic.

The source does not import a complex-number, algebraic-number,
resultant, root-isolation or probability API. Its application to
complex roots uses the ordinary identification of a squared complex
distance with the sum of the squares of its real coordinates.

## Four checked claims

1. `component_good_product_gap` takes a finite set $G$, an actual
   function $f:G\to K$, and a distinguished member $i\in G$.
   From $f(i)>1$ and $f(j)\ge64$ for every other member, it
   proves

   $$
                         \prod_{j\in G}f(j)>64^{|G|-1}.
   $$

   It separates the distinguished factor from the actual erased
   finite product and derives the lower bound for all other
   factors. No aggregate product estimate is supplied. The
   singleton case is included; natural subtraction is used in
   the displayed exponent.

2. `component_unit_product_small_factor` takes two actual finite
   products with

   $$
          \left(\prod_{i\in G}g_i\right)
          \left(\prod_{j\in E}b_j\right)=1,
          \qquad |E|+3\le2|G|.
   $$

   Suppose one distinguished good factor satisfies $4g_i>1$
   and every other good factor satisfies $4g_j\ge64$.
   The theorem derives

   $$
                            \exists j\in E:\quad4b_j<1.
   $$

   If that conclusion failed, the exceptional scaled product
   would be at least one. Claim 1 makes the good scaled product
   greater than $64^{|G|-1}$. The actual unit identity gives
   the full scaled product exactly $4^{|G|+|E|}$, while the
   count guard derives
   $|G|+|E|\le3(|G|-1)$. These are contradictory.
   Nonnegativity need not be assumed separately: the good
   guards and the negation of the conclusion already force the
   necessary positivity. In the application all factors are
   nonnegative squared distances.

3. The definition `componentSquaredDistance` is the literal
   expression

   $$
                     D(a,(x,y))=(a-x)^2+y^2
                     \qquad(a\in\mathbb Z).
   $$

   `component_integer_disk_unique` proves that
   $4D(a,z)<1$ and $4D(b,z)<1$ imply $a=b$.
   The proof derives $(a-b)^2<1$ from the two actual
   squared-distance inequalities and contradicts the integer
   gap for a nonzero difference. No injectivity or integer
   packing conclusion is assumed.

4. `component_unit_target_card` uses actual point arrays
   $z_i,w_j\in K^2$ and a finite set $T\subset\mathbb Z$.
   For every target it takes the literal product identity

   $$
       \left(\prod_{i\in G}D(a,z_i)\right)
       \left(\prod_{j\in E}D(a,w_j)\right)=1,
   $$

   the individual good-factor conditions of claim 2, and the
   same count guard. It derives $|T|\le|E|$.
   Claim 2 first constructs an exceptional label with squared
   distance less than $1/4$ for each target. Claim 3 makes
   the selected-label map injective, and finite cardinality
   then proves the bound. The desired exceptional proximity
   and target cardinality are not input premises.

The good and exceptional sets are actual finite sets of labels;
the point arrays may contain repeated values. Empty target sets
are allowed. If the exceptional set is empty, the assumptions
force the target set to be empty as well. The count guard
excludes an empty good set in claims 2 and 4. There are no new
local instance declarations, admitted proofs or numerical decisions.

## Exact interface to the ordinary argument

For an actual unit resultant the squared root-distance product
is one. The ordinary good-root geometry gives one good distance
greater than $3/4$ and all other distances at least four.
Their squared factors therefore satisfy the checked, weaker
conditions $4g_i>1$ and $4g_j\ge64$.
The ordinary root count supplies $|E|+3\le2|G|$.
Thus the finite theorem applies directly without a square-root
operation inside Lean.

The file does not prove the helper-center IVT construction,
the refined root-location estimates, the norm polynomial's
root factorization or leading coefficient, the existence of a
suitable good-factor label, or the number-field factorization.
The bound $|E|\le2u+1$, the complete integer-target acquisition
algorithm, and the irreducibility corollary for even $s$ and
$h\ge s+1$ at the stated degree bound remain ordinary results.
No unit source, seed independence, admission frequency or
expected-work theorem is attributed to this finite module.

## Validation record

The final source SHA-256 is
`ad72272624431660778b860dfdae71eea0e35581c709f58f5e1d540749052f23`.
The first cached check, session **71440**, exited zero after
checking this target and the unchanged registered **283-module
umbrella**. Its local `MODULES` override contained only
`ComponentUnitSeedCount`; no shared registry was edited.

The durable log is
`/private/tmp/wimmelbilder-component-unit-seed-count-check.log`,
SHA-256
`953e46dddd3d3b1f5086625fa99640e171fa7f2ef56b605695672ab03c78ad23`.
All four printed reports contain exactly `propext`,
`Classical.choice`, and `Quot.sound`. There are no warnings
or errors and no failed target attempts in this sequence.

The check used the pinned existing Lean 4.35.0 executable,
existing package artifacts and the existing derivative overlay.
No dependency fetch, fresh dependency build, numerical
observation, experiment or unchanged-target rerun was performed.

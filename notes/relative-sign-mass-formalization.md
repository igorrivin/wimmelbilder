# Checked affine-fiber mass bounds

[RelativeSignMass.lean](../formalization/Wimmelbilder/RelativeSignMass.lean)
proves four finite statements used in the
[relative-sign argument](relative-sign-mass.md).

* **relative_sign_fiber_card** starts with an actual surjective
  linear map from $\mathbb F_2^k$ to $\mathbb F_2^u$. An explicit
  equivalence with target times kernel and an affine translation
  derive $u\le k$ and fiber cardinality $2^{k-u}$.
* **relative_sign_failure_mass_bound** bounds the literal filtered
  sum of nonnegative rational weights by $2^{k-u}$ times their
  pointwise cap. The weights need not sum to one.
* **relative_sign_success_half** uses total mass one, cap at most
  $2^{-(k-c)}$, and $c+1\le u$ to prove that the complementary
  filtered mass is at least one half.
* **relative_sign_disclosed_failure_bound** sums the joint failure
  masses over a finite label set. Different labels may use different
  surjective maps and offsets. No conditional normalization or
  uniformity is assumed for individual labels.

The formal weights are rational. The probabilistic interpretation,
the CRT identification of failure with the affine fiber, the actual
source's sign or disclosure law, and the expected-runtime accounting
are ordinary arguments in the companion note. In particular, the
formal theorem does not acquire a source with a favorable cap,
label count or admission probability.

The module was checked with the pinned Lean 4.35.0 dependencies.
All four results report only standard axioms. The sources contain
no unfinished proofs, additional axioms or native proof evaluation.
The registered umbrella is checked separately after the target.

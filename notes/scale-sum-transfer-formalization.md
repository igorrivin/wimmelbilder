# Checked finite scale-sum transfer

[ScaleSumTransfer.lean](../formalization/Wimmelbilder/ScaleSumTransfer.lean)
contains four theorems over a finite commutative group and a semiring of
coefficients. The coefficient semiring need not be commutative.

* `finite_inverse_one_leg_transport` derives
  $K_N(T_a f,g)=K_N(f,T_a g)$ from the actual reciprocal reindexing already
  proved in `KnownRowTransport`.
* `finite_inverse_scale_sum_transfer` sums this identity over an arbitrary
  supplied finite set of scales. The set need not be a subgroup.
* `finite_inverse_scale_sum_zero` obtains a zero contraction when the
  transferred second-operand sum is separately proved pointwise zero.
* `finite_inverse_linear_scale_sum_transfer` retains arbitrary finite
  row combinations with coefficients on the left.

These are actual finite sums, with no assumed inverse-kernel invariance.
The principal-subgroup orbit description, single-predicate norm compiler,
characteristic-two double-norm cancellation, lower-modulus fiber-parity
identity and all bit-cost bounds in
[the ordinary norm note](principal-subgroup-mask-norms.md) remain ordinary
proofs. In particular, the third checked theorem does not itself prove
that a particular dyadic norm composition is zero.

The pinned Lean 4.35.0 target and registered umbrella passed together in
session 59516. The library has 135 registered theorem-bearing modules.
The initial invocation stopped before elaboration because the new file
had been placed at the repository root; moving it to its registered
`formalization/Wimmelbilder` path repaired that packaging error without
changing a theorem statement or proof. The subsequent elaboration passed
without further changes. All four axiom reports contain only `propext`,
`Classical.choice` and `Quot.sound`.

No numerical experiment, observation executable or fresh dependency build
was run. No complete subgroup-action compiler or expected-time statement
is attributed to this module.

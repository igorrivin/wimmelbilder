# Lean scope for the arbitrary-order class source

Two modules check finite arithmetic used in the
[all-input source proof](all-order-class-source.md). They have four
public conclusions in namespace `SemiprimeDiscussion`.

| Theorem | Checked conclusion |
| --- | --- |
| `conductor_finite_product_bound` | For an actual finite set of distinct integers at least two, the product of its entries is at most its cardinality plus one times the product of their predecessors. |
| `conductor_euler_product_lower_bound` | Actual rational Euler factors with character values at most one are positive and their product is at least the reciprocal of the cardinality plus one. The product bound is derived. |
| `positive_product_cutoff_card` | An actual finite set of positive integers with product below $`2^b`$ has at most $`2^k+\lfloor b/k\rfloor`$ members, for $`k>0`$. |
| `prime_divisor_cutoff_card` | The actual distinct prime divisors of a positive integer below $`2^b`$ obey that cutoff. The proof uses their product dividing the integer, not an assumed cardinality bound. |

The source files are
[ConductorEulerBound.lean](../formalization/Wimmelbilder/ConductorEulerBound.lean)
and [PrimeDivisorCutoff.lean](../formalization/Wimmelbilder/PrimeDivisorCutoff.lean).
The latter theorem is uniform for nonsquarefree integers; it does not
execute a factorization algorithm.

The existing
[ClassSquareCancellation.lean](../formalization/Wimmelbilder/ClassSquareCancellation.lean)
proves the actual finite-group square-fiber equivalence and cardinalities.
The identification with order class groups and the conditional
ratio-two probability law remain ordinary arguments.

The class-number formula, Tatuzawa input, local quadratic root counts,
cusp estimate, raw ideal law, ambiguous-form readout and complete
expected-work proof are ordinary mathematics. These four finite
theorems do not formalize those results or acquire a class half.

With the pinned toolchain, the targets can be rebuilt by:

```sh
lake build Wimmelbilder.ConductorEulerBound Wimmelbilder.PrimeDivisorCutoff
```

Both targets passed isolated Lean 4.35.0 checks without warnings.
All nine dependency revisions were verified, existing dependencies
were reused, and the four axiom reports contain only `propext`,
`Classical.choice` and `Quot.sound`. No dependency build was needed.

| Artifact | SHA-256 |
| --- | --- |
| `ConductorEulerBound.lean` | `0ef305ebbc1a87eae58a51004058d209e69c8ca7c0d5f5bf96e564c641db749f` |
| Conductor target log | `50fe1441a4e366d7979700036cdc71e35309ad4ef3a0429ad611f54fac9bc441` |
| `PrimeDivisorCutoff.lean` | `59e120d8798c8f9c84fefe6f3067e3c53497ea3d7a2d6053f56a5c843a4f6c08` |
| Cutoff target log | `6415b9452169d82cae3eec7b9f9c6df793401b58a43b09e1a318f7eab60934e0` |

The local target logs are
`/private/tmp/wimmelbilder-conductor-euler-bound-final-check.log` and
`/private/tmp/wimmelbilder-prime-divisor-cutoff-final-check.log`.

The final 378-module registry and umbrella imports agree. The
umbrella-only check passed with all nine pins verified and every
previously checked artifact present; those targets were reused rather
than rebuilt. Its log is
`/private/tmp/wimmelbilder-all-order-source-378-umbrella.log`,
SHA-256 `2bd888f7b9aaea12ffde508a4ac5b6a451158eb57ff5729d8200d856d14586f4`.

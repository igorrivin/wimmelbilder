# Lean scope for the clustered cubic and its admission bound

The [cubic source](clustered-cubic-unramified-source.md) acquires two
everywhere-unramified classes with their two original saved-seed
incidences. The [admission audit](clustered-cubic-admission-bound.md)
then bounds the probability that their useful square kernel is nonzero
under the actual calibrated coefficient law. The finite algebra and
integer arithmetic below support both ordinary proofs.

## The source: six checked statements

[ClusteredCubicSource.lean](../formalization/Wimmelbilder/ClusteredCubicSource.lean)
defines the actual cubic polynomials and uses their formal derivatives.
Its ring statements use explicit inverse certificates and apply in
the composite residue ring.

| Theorem | Checked conclusion |
| --- | --- |
| `clustered_cubic_collision_identity` | The difference of two cubic values factors by the literal collision conic. |
| `clustered_cubic_fiber_count` | The two finite fiber-count balances give the missing-value count and its lower bound from ordered collisions. |
| `clustered_cubic_reciprocal_root` | The reciprocal monic polynomial vanishes, using the source root equation and the supplied actual inverse. |
| `clustered_cubic_reciprocal_derivative` | The derivative identity holds for the actual written polynomial derivatives before imposing a root equation. |
| `clustered_cubic_derivative_inverse` | At the reciprocal root, the original gates give its derivative formula and an explicit derivative inverse. |
| `clustered_cubic_atom_clear_denominator` | The actual reciprocal atom has its asserted numerator after clearing the calibration square. |

The finite-field conic cardinality and irreducible-shift count, prime
sampling, exact private-root law, real signature, valuations, local
splitting, integral trace-dual readout and bit work are ordinary proofs.
The fiber-count lemma assumes the two displayed counting identities;
it does not itself identify them with finite-field fibers.

## The admission audit: four checked statements

[CubicHalvingCore.lean](../formalization/Wimmelbilder/CubicHalvingCore.lean)
uses integers and their actual gcd.

| Theorem | Checked conclusion |
| --- | --- |
| `cubic_halving_normalized_identity` | Dividing the literal halving quartic by the square of a common divisor gives the normalized identity. |
| `cubic_halving_normalized_coprime` | Oddness and the actual coprimality data imply that the normalized factor is coprime to the quotient. That coprimality is derived. |
| `cubic_halving_gcd_cube_core` | The actual gcd supplies positive integers with $`a=ur^3`$, $`ur=\gcd(a,s)`$, $`ur\mid s`$ and $`a/\gcd(a,s)=r^2`$. The quotient being square is a conclusion, not an assumption. |
| `cubic_halving_cube_core_size` | The supplied slope bound implies $`u^2\le16b`$ by positive cancellation. |

The ordinary audit proves the equivalence between the global-square
event and an integral halving quartic, derives the slope bound, counts
the resulting cube shapes and coefficient pairs, and applies the actual
joint proposal mass. Neither Lean module asserts the analytic prime
estimate, those probabilities or a complete runtime theorem. In
particular, the size lemma assumes its slope bound; it does not prove
that inequality from the quartic.

## Verification record

Both targets passed pinned Lean 4.35.0 with all nine dependency revisions
checked. The existing norm overlay was searched before other Mathlib
overlays. No dependency build or numerical experiment was performed;
there were no warnings, placeholders or custom axioms. All ten axiom
reports use only standard Lean axioms.

| Artifact | SHA-256 |
| --- | --- |
| `ClusteredCubicSource.lean` | `695926678197582e08099aa0e639fe09df03ad9e81901bcbbd5352d7fdbc4f84` |
| Cubic source target log | `eae92cf9d649d18c1af99bf46fb74da38248788023e36f3e1247956b78d7bc81` |
| `CubicHalvingCore.lean` | `6e1401ede423db876f63d1218dabd4d2c81b58ec29169453bf638f5edbb3fa37` |
| Halving core target log | `7e9a6db1c8fe4995414d939e720551b950856ad13433fad5f329ac72c599b26f` |

The integrated 355-module umbrella passed with all nine pins checked.
The registry and import order matched all 355 existing target artifacts;
the target proofs were reused. The umbrella log SHA-256 is
`3c5c92495d5c007b1c29f00ea4944879123e273801f33c3c3ee852075619266f`.

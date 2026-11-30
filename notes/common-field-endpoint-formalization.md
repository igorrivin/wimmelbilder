# Lean scope for the common-field endpoint construction

[CommonFieldEndpointSource.lean](../formalization/Wimmelbilder/CommonFieldEndpointSource.lean)
defines the actual product polynomial used by the
[common-field construction](common-field-endpoint-source.md).
Its five public statements belong to `SemiprimeDiscussion`.

The subsequent [field-algebra proofs](endpoint-field-algebra-formalization.md)
derive actual irreducibility over the integers and rationals, and actual
global units in the integral closure, in two additional modules. The
table below states the scope of the original coefficient module.

| Theorem | Checked conclusion |
| --- | --- |
| `endpoint_source_values` | The defined polynomial equals one at every supplied node, and its value at zero is the actual endpoint-product expression. |
| `endpoint_source_calibrated_derivative` | Acquired inverse and calibration identities imply a root at zero and the inverse-sum formula for its actual derivative. |
| `endpoint_source_derivative_separation` | The two actual derivatives satisfy the node-difference identity; distinct node images exclude simultaneous zero derivatives. |
| `endpoint_source_degree` | The actual polynomial has degree twice the number of nodes minus one and leading coefficient equal to its nonzero scalar parameter. |
| `endpoint_source_reciprocal_certificate` | For the actual `Polynomial.reverse`, the constant coefficient is the scalar, is not divisible by four, all coefficients below the top are even, and the top coefficient is odd. |

The derivative and value identities work over arbitrary commutative
rings. The degree and reciprocal statements use integer polynomials.
Neither a nonzero derivative nor an Eisenstein polynomial is supplied
as the conclusion's premise: the actual formulas and coefficient
conditions are derived.

The derivative separation theorem excludes two full-modulus zero
derivatives. The ordinary gcd algorithm additionally handles proper
factors and selects a unit derivative. The Chinese-remainder acquisition
of the scalar, the one-real signature, the norm-one identification,
trace-dual specialization and polynomial bit work remain ordinary proofs.
The separate field-algebra modules now formalize actual irreducibility
and global-unit integrality, as linked above.
Ordinary proofs also give the conditional private-root law, the ambient
rank count and the two-node square criterion. No global square-event
probability or complete factoring bound is claimed by this module.

All five statements passed the pinned Lean 4.35.0 target check without
warnings. Each reports only `propext`, `Classical.choice` and `Quot.sound`.
Earlier checks found proof-plumbing issues in multiplier signs and
polynomial-degree simplification; the statements were unchanged.
The final check passed the complete module using the existing dependency
overlays, with no fresh dependency build.

| Artifact | SHA-256 |
| --- | --- |
| `CommonFieldEndpointSource.lean` | `51ee097a5158ea48512b477f8bd0843397742154f3f86ad32c854975c5813dab` |
| Final target log | `b73f85dd27785f98d5faba4e9921b20443f49ec5b2d5cbd949c0295340c9ffdb` |

The 366-module registry and umbrella imports agree. The umbrella passed
using the individually checked compiled artifacts, and the cached checker
verified all nine dependency revisions. Its log has SHA-256
`cfea398a381db09c666cab8be1b771582ccaa943814862311826413c285d84ef`.
The reported fresh-module count is zero because this final pass checked
the umbrella; it did not rebuild all 366 modules. No numerical observation
or fresh dependency build was performed.

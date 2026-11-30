# Lean scope for the square-coefficient endpoint source

Three modules check twelve public statements used in the
[complete source construction](endpoint-square-coefficient-source.md).
All belong to namespace `SemiprimeDiscussion`.

## Irreducibility from actual signs and unit values

[EndpointPositiveIrreducibility.lean](../formalization/Wimmelbilder/EndpointPositiveIrreducibility.lean)
exports:

| Theorem | Checked conclusion |
| --- | --- |
| `endpoint_positive_product` | The actual endpoint product is at least one on the selected side. |
| `integer_polynomial_irreducible_of_positive_unit_values` | Positive values between the nodes, value one at every node, and positive degree below twice the node count imply actual integer irreducibility. |
| `endpoint_positive_irreducible_int` | The literal endpoint polynomial is irreducible over the integers for any coefficient of the correct endpoint sign. |
| `endpoint_positive_irreducible_rat` | Primitive Gauss transfer gives actual rational irreducibility. |

The general criterion proves continuity of polynomial evaluation and
uses IVT to exclude opposite signs of a factor at two nodes. It then
uses the actual node count to make the smaller factor a constant unit.
The endpoint theorem derives the required positivity and degree. It
assumes neither irreducibility nor a congruence on the coefficient.

## The acquired square coordinate and its incidence

[EndpointSquareCoefficient.lean](../formalization/Wimmelbilder/EndpointSquareCoefficient.lean)
defines the actual finite products and the inverse $`b=(cH)^{-1}`$.
Its four public statements are:

| Theorem | Checked conclusion |
| --- | --- |
| `endpoint_square_coefficient_root` | The defining equation supplies a nonzero denominator and gives $`b^2=1-\alpha`$. |
| `endpoint_square_coefficient_products` | The actual unit product satisfies $`cb^{2k+1}U=1`$ and $`(cb)U=b^{-2k}`$. |
| `endpoint_square_coefficient_integral_equation` | The acquired $`v=cb`$ satisfies the displayed monic-model equation. |
| `endpoint_square_coefficient_calibration` | The actual inverse-product calibration gives the square-coefficient calibration in a commutative ring. |

The third statement proves the field identity, not the separate
integrality or norm interpretation. The product statement records why
the new coordinate does not automatically supply a new squareclass.

## The actual finite retry count

[EndpointSquareTransport.lean](../formalization/Wimmelbilder/EndpointSquareTransport.lean)
exports:

| Theorem | Checked conclusion |
| --- | --- |
| `endpoint_square_transport_calibration` | Acquired inverses turn the failed inverse sum into a root of the actual polynomial $`BrX^2+2`$. |
| `endpoint_square_transport_polynomial_bounds` | Its constant term two makes the polynomial nonzero in odd characteristic, and its degree is at most two. |
| `endpoint_square_transport_roots_card` | The actual bad-root set in a finite field has at most two elements. |
| `endpoint_square_transport_root_pairs_card` | The Cartesian product of the two actual local bad-root sets has at most four elements. |

No root-count bound is assumed in these theorems. CRT, exact uniform
unit sampling and the probability interpretation give the ordinary
bound $`4/\varphi(N)\le1/2`$ and the mean of at most two epochs.
The procedure returns a factor, a modular certificate or the acquired
field; this is not a mean bound for completed factoring.

The ordinary proof also supplies signature, norms, modular
specialization, bit costs, the retained private-root law and dyadic
splitting at every place above two. The global-square rate on returned
fields remains an arithmetic question.

## Checks

All twelve statements passed their final isolated pinned Lean 4.35.0
target checks without warnings. The reports contain only `propext`,
`Classical.choice` and `Quot.sound`; calibration in the square-coordinate
module uses only `propext` and `Quot.sound`.

The positivity proof needed real-cast and IVT elaboration repairs.
The square-coordinate proof needed a finite-product rewrite direction
and removal of unused section premises. No theorem statement changed.
The finite retry module passed its first target check.

| Artifact | SHA-256 |
| --- | --- |
| `EndpointPositiveIrreducibility.lean` | `d29663dbfaf43d8dcdaa55c5c57dc8721decca9d419c13611b0e04c7d5508d78` |
| Positivity target log | `a1fca0ee530cef604f2ed18a311a141302fcf63081f32d8b5d98565e975c4c3a` |
| `EndpointSquareCoefficient.lean` | `aa9d9f7b02c31bf71e97e34165baea4b2249317f3f1b71206119f3ae156a6940` |
| Square-coordinate target log | `7653137c31e1c167d37ef8dae6f536de6320817032d35423f9f47377f0652021` |
| `EndpointSquareTransport.lean` | `458461720a3dc4550a7f00e29b5118fe8fab07d4751af99a5bd6b855e4ac36f1` |
| Retry-count target log | `2fbfdd649f8dd2ea83078ea2982dc0af8a0fd93e8f2d324afbc355219728a66d` |

These checks used existing pinned dependencies, with
`endpoint-irred-overlay` before the other Mathlib overlays.
No new dependency build or numerical observation was performed for
these three modules.

The 372-module registry and umbrella imports agree. The umbrella passed
with all nine dependency revisions verified, reusing the individually
checked artifacts. Its log has SHA-256
`cfea398a381db09c666cab8be1b771582ccaa943814862311826413c285d84ef`.
The fresh-module count is zero because this final pass checked only the
umbrella; it did not recompile the 372 modules.

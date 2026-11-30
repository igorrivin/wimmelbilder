# Lean scope for square kernels in odd-field tensors

The [complete pooling algorithm](odd-field-norm-pooling.md) computes
the square kernel of supplied pure-tensor rows using separate field
computations and a final norm calculation in their base field.
Its algebraic foundation is checked in
[OddTensorSquareKernel.lean](../formalization/Wimmelbilder/OddTensorSquareKernel.lean).

| Theorem | Checked conclusion |
| --- | --- |
| `odd_tensor_partial_norm` | The actual determinant norm of a pure tensor down to its left field is the stated power times the scalar norm of the right factor. The proof computes the base-changed multiplication matrix. |
| `odd_tensor_square_root_reconstruction` | Two local normalized roots and a nonzero base-field norm-product root reconstruct an actual root in the full tensor algebra. |
| `odd_tensor_square_kernel_iff` | For two nonzero atoms in odd-degree extensions, a pure tensor is square exactly when both normalized atoms are square locally and the product of their norms is square in the base. |
| `odd_tensor_square_norm_kernel_iff` | If both atom norms are already squares in the base, the pure tensor is square exactly when both atoms are square in their original fields. |

The base field is arbitrary. No linear-disjointness assumption or
choice of a compositum component is made. The tensor algebra may
have zero divisors. In particular, the proof does not obtain its
partial norm formula or the desired square criterion as hypotheses.
Nonzero atoms and the two odd degree equations are explicit.

The many-field statement, binary kernel intersections, rational or
base-field pooling, integer exponent correction, complete expected
work and coefficient heights are ordinary arguments. Modular
evaluation uses separately legal specializations. The stated
compact evaluation requires unit images of the norms. For rational
norms this includes their reduced numerators and denominators;
unit atom images alone do not imply that condition. The supplied factored smooth values
give the required gcd tests for the planted source.

The existing [parity-lift proof](../formalization/Wimmelbilder/KernelParityLift.lean)
checks the integer-exponent correction used when binary kernel
bases are combined. The new module does not formalize the entire
algorithm or its running time. Nor does it supply a common field,
new private seed directions, or a useful source probability.

The target passed pinned Lean 4.35.0 with the existing dependency
cache, without warnings or a fresh dependency build. All four
reports use only `propext`, `Classical.choice` and `Quot.sound`.

| Artifact | SHA-256 |
| --- | --- |
| `OddTensorSquareKernel.lean` | `7a8689a575607d23fdac5f48e8b7a409c56f887f6da0a6f3646093bed5fbe897` |
| Target log | `c3458a4633e633a54494af5c4a8baf70f07ded77de22ea2f0521907a8cfc8f62` |

The integrated 356-module umbrella passed with all nine dependency
revisions checked. The wrapper asserted the 356-entry registry and
the identical umbrella import order before reusing the compiled targets.
No target proof was rebuilt during this umbrella check. Its log hash is
`cfea398a381db09c666cab8be1b771582ccaa943814862311826413c285d84ef`.

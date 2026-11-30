# Lean scope for the public shear

[RandomShearForm.lean](../formalization/Wimmelbilder/RandomShearForm.lean)
checks six actual algebraic and integer statements used in the
[public coefficient source](random-shear-coefficient-source.md).
It defines the three literal transformed coefficients.

| Theorem | Checked conclusion |
| --- | --- |
| `random_shear_substitution` | Substitution by the displayed determinant-one matrix gives the three written coefficients of the binary form. |
| `random_shear_discriminant` | The actual discriminant is unchanged. |
| `random_shear_inverse_coefficients` | The three displayed inverse expressions recover the original coefficients. |
| `random_shear_zero_iff` | The transformed triple vanishes simultaneously exactly when the original triple does, over every commutative ring. |
| `random_shear_positive_coefficients` | The reduced-parent inequalities and positive shear parameters imply that all three transformed integer coefficients are positive. |
| `random_shear_height_bound` | The actual absolute coefficient bounds and parameter bounds imply the common height bound $`16HT^4`$. |

The positivity theorem requires $`0<a\le c`$ and $`|b|\le a`$.
It does not infer positivity of each transformed coefficient from
positive definiteness alone. The height theorem works for arbitrary
integer parent coefficients satisfying the supplied absolute bounds;
its conclusion is not a height assumption.

The finite-field zero counts, integer-box residue errors, prime-divisor
expectation, sampling cap and written bit-length conversion are ordinary
proofs in the source note. So are proper-class preservation and the
conditional private-root law. The finite module asserts no expected
runtime or class-halving algorithm.

The complete-factorization calculation in the source note is conditional
on an additional public root procedure that has not been acquired. The
procedure must consume the supplied nonreduced representation and its
factor records, with all work charged as specified. The six checked statements
do not discharge that hypothesis or improve the complete unconditional
factoring bound.

All six statements passed their final isolated pinned Lean 4.35.0
target check without warnings. Independent literal mathematical review
also passed. All nine dependency revisions were verified, with existing
compiled dependencies reused and no new dependency build. The axiom
reports contain only `propext`, `Classical.choice` and `Quot.sound`.

| Artifact | SHA-256 |
| --- | --- |
| `RandomShearForm.lean` | `7d6a733cc0d6b9c40812fb41ef05922a09a7747a132043b86551d8be06fb779b` |
| Pinned target log | `1a42d5808de794cb17ae95c4a0949b59e77a43d0b1d75dbe0b4d0a39c4ee769f` |

The local log is
`/private/tmp/wimmelbilder-random-shear-form-pinned-check.log`.
With the repository's pinned toolchain and dependencies, rebuild by:

```sh
lake build Wimmelbilder.RandomShearForm
```

The 380-module registry and umbrella imports agree. A final umbrella-only
check passed with all nine dependency revisions verified and the prior
checked artifacts present. It reused those artifacts, with no fresh
dependency build or recompilation of 380 modules. The local log is
`/private/tmp/wimmelbilder-random-shear-380-umbrella.log`, with SHA-256
`751c299dfffaffdaf012c5931cd42b5806a0e1ccdadf75e1cfc46c7b0f3dc3ac`.

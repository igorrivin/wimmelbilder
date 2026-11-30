# Lean scope for rational square-unit calibration

Two modules check eight public statements supporting the
[rationally calibrated square-unit family](endpoint-rational-square-calibration.md).
All declarations belong to namespace `SemiprimeDiscussion`.

## Actual calibration and global square

[EndpointSquareCalibration.lean](../formalization/Wimmelbilder/EndpointSquareCalibration.lean)
uses the actual polynomials

$$
 g(x,c)=4x^4c^3+(4x+1)c-1,\qquad
 D=1+2x^2c,\qquad B(t)=2t^2+2t+1.
$$

| Theorem | Checked conclusion |
| --- | --- |
| `endpoint_square_calibration_identity` | The difference of the two written squares is exactly $`-g(x,c)`$. |
| `endpoint_square_calibration_forward` | From actual calibration and explicit inverse witnesses for $`x,D`$, the displayed rational parameter satisfies $`x=tB(t)`$ and $`cB(t)^2=1`$. |
| `endpoint_square_calibration_converse` | Those two normalized equations imply the original calibration. |
| `endpoint_square_calibration_root_and_gate` | The same $`B(t)`$ squares to a supplied inverse of $`c`$; the normalization denominator is $`1+2t^2`$, and the simple-map gate has the actual product factorization. |
| `endpoint_square_calibration_favorable_square` | The literal endpoint equation and nonzero denominator give $`r^2=cb`$ and the displayed square root of the supplied unit. |

The first four conclusions are identities in a commutative ring, with
acquired inverse certificates where needed. They apply to the composite
residue ring. The last conclusion is over a field and states its
denominator condition explicitly. Positivity in the ordinary source
proves that condition. No theorem assumes the desired squareclass
criterion. No condition that $`x`$ itself be square is imposed.

## Actual finite fibers

[EndpointCalibrationFibers.lean](../formalization/Wimmelbilder/EndpointCalibrationFibers.lean)
defines the quartic $`B(T)^2-R`$, its actual root set, the
actual good parameters and their square-image set.

| Theorem | Checked conclusion |
| --- | --- |
| `endpoint_calibration_polynomial_bounds` | The literal quartic is nonzero, has degree four and leading coefficient four in odd characteristic. |
| `endpoint_calibration_roots_card` | Its actual parameter fiber has at most four elements. |
| `endpoint_calibration_image_card` | The cardinality of the actual good-parameter set is at most four times the cardinality of its image. |

These statements do not assume a fiber capacity. The ordinary proof
counts the at most seven deleted parameters and obtains the quarter
of local square residues, then the $`1/16`$ CRT image density.
The original-root conditional law, one-half extraction probability,
complete expected work, integer lifts, signature and unit interpretation
are also ordinary proofs. Neither module supplies an algorithm to
invert the quartic on the given residue.

## Checks

All eight claims passed their isolated pinned Lean 4.35.0
target checks without warnings. Their proof reports contain only subsets
of `propext`, `Classical.choice` and `Quot.sound`.
One redundant tactic after an already closed field-arithmetic goal was
removed during elaboration; no statement changed.
The three fiber statements needed explicit maximum-degree bounds and
evaluation rewrites during elaboration. Their statements also remained
unchanged. Earlier unsuccessful check logs were retained separately.

| Artifact | SHA-256 |
| --- | --- |
| `EndpointSquareCalibration.lean` | `83f9ffa0350d78311ffea26df1111536ad415944b5b1a09fb4dda105fa489364` |
| Calibration target log | `fc8c1070f3dd0d0ca982df0008f93567923dfb1b276623924abb308112ebb4a2` |
| `EndpointCalibrationFibers.lean` | `6af295c27265f97751512902ecd25db2ee0d6a4a97c6feaa0f76152fe205c5b0` |
| Fiber target log | `b74e05afd8770a5bc973a19a86d0506849191a0e4d5294d1d895fee16c4c7ca1` |

The target checks use existing pinned dependencies, with
`endpoint-irred-overlay` before the other Mathlib overlays.
No new dependency build or numerical observation is needed for these
finite statements.

The 374-module registry matches the umbrella imports. The final
umbrella-only check passed with all nine dependency revisions verified,
reusing the individually checked artifacts. Its log has SHA-256
`cfea398a381db09c666cab8be1b771582ccaa943814862311826413c285d84ef`.
The zero fresh-module count in this final pass means that it checked
the umbrella, rather than recompiling the 374 modules.

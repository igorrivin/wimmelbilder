# Lean scope for deterministic parent points and calibrated geometry

The [point compiler](deterministic-parent-point-source.md) acquires
primitive points for each supplied prime label, with rational cofactor
one and polynomial work. The
[calibrated bound](calibrated-prime-target-bound.md) determines when
these small rational values cannot support the proposed common-target
field. Both results concern actual arithmetic data.

| Module and theorem | Checked conclusion |
| --- | --- |
| `DeterministicParentPoints.deterministic_parent_residue` | An inverse certificate gives the actual least residue, its strict bounds and the required divisibility. |
| `DeterministicParentPoints.deterministic_parent_parity_shift` | The two specified shifts preserve parity and one avoids divisibility by the prime parent. |
| `DeterministicParentPoints.deterministic_parent_quotient` | Exact division gives the actual point, its size bounds and a primitive Bezout certificate. |
| `DeterministicParentPoints.deterministic_parent_pair` | The actual value equations give the nonzero determinant identity, size bound and coprimality with both parents. |
| `DeterministicParentPoints.deterministic_parent_determinant_parity` | Odd setup and parent values give the exact parity of the determinant. |
| `CalibratedCenterBound.determinant_sample_avoids_centers` | Determinant separation and bounded positive denominators give weighted center avoidance by a finite injection argument. |
| `CalibratedCenterBound.determinant_homogeneous_value_bound` | The actual homogeneous factor product satisfies the resulting value lower bound. |
| `CalibratedCenterBound.calibrated_integer_value_bound` | A nonzero integer leading coefficient divisible by $`N`$, together with the value and determinant bounds, gives $`Nq^{d-2}\le(2P)^d`$ and $`N\le(2P)^d`$. |
| `CalibratedCenterBound.calibrated_power_target_bound` | The same actual integer-multiple and geometric data with a degree-power target cap give $`N\le(2P)^d`$. |

Prefixes in the table name files; all declarations belong to
`SemiprimeDiscussion`. The calibrated claims work in an arbitrary
linearly ordered field with the displayed factor product. They
derive the weighted inequalities and the integer-multiple bound;
neither the desired avoiding point nor the final inequalities are
assumed.

Prime and environment acquisition, rational slope identities,
preservation of the original private product-root law and polynomial
bit work remain ordinary proofs. So do the rational change of
coordinates, the interpretation of one real embedding, the guarded
short-parent contradiction, the Smith-normal-form algorithm and the
separate root correction modulo $`N`$. The module does not assert
that compatible coefficients are irreducible or have a useful
signature. The source supplies no root for an individual prime
merely by constructing its point.

For primitive forms and actual global-unit ratios, the ordinary
minimal-polynomial and integer-adjugate argument proves $`v\mid q^d`$.
That supplies the fourth theorem's target cap. This number-field
argument is not asserted to be formalized; the new theorem checks
the subsequent geometric consequence. Removing nonunit content
cannot silently preserve the required root modulo $`N`$.

Both targets passed pinned Lean 4.35.0 without warnings, using the
existing dependencies and no fresh dependency build. All nine
reports use only `propext`, `Classical.choice` and `Quot.sound`.

| Artifact | SHA-256 |
| --- | --- |
| `DeterministicParentPoints.lean` | `3cf9391c7845ac51afc4cf8b11da8c8d945b47704c5fb0de17c047067cf3acea` |
| Parent-point target log | `89e2cdd1d5dadea223bf632630ef87644a23de1cdf53467ac36e14ff23750cc6` |
| `CalibratedCenterBound.lean` | `0ef313c985faf54ec230277e3578a46ec390f885ccfd67e137a9978fa4f7bf34` |
| Calibrated-bound target log | `778ae5dd8a910e767c690842a85e54ffe26274bf6cf7ae2080dd71e31a992acc` |

The 361-module registry and umbrella imports agree. After the two target
checks, the umbrella was checked with those compiled artifacts and the
pinned dependencies, with no fresh dependency build or numerical run.
The cached checker verified all nine dependency pins. The umbrella log
has SHA-256
`cfea398a381db09c666cab8be1b771582ccaa943814862311826413c285d84ef`.
Its reported fresh-module count is zero because this final pass checked
the umbrella after the individual target checks; it is not a claim to
have rebuilt all 361 modules.

The new necessary bound applies to the stated common-target,
one-real-embedding completion with enough points and actual
$`G(P_i)=-p_i`$. It does not bound factoring in general, earlier
factor exits, a different signature or other acquired atom laws.

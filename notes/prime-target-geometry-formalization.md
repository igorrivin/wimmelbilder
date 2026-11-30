# Lean scope for prime targets and point geometry

Two complementary results constrain the next common-field source.
The [real-center bound](real-center-point-bound.md) quantifies the
cost of separated slopes. The [cubic compiler](prime-target-cubic-compiler.md)
actually acquires three equal prime values and one real embedding,
with one retained input square. Its two unit rows come from that
same square.

| Module and theorem | Checked conclusion |
| --- | --- |
| `RealCenterValueBound.separated_sample_avoids_centers` | Fewer centers than separated samples leave a sample outside all open half-separation neighborhoods; the injection is derived. |
| `RealCenterValueBound.separated_factored_value_bound` | The explicit degree-`2g+1` factor product has a value at least its leading magnitude times the half-separation power. |
| `RealCenterValueBound.separated_homogeneous_integer_bound` | For equal absolute homogeneous values, the actual denominator bound and a nonzero integer leading coefficient give the stated value lower bound. |
| `PrimeTargetCubic.prime_target_cubic_transform` | The acquired coefficient equations imply the literal binary change of variables. |
| `PrimeTargetCubic.prime_target_cubic_three_values` | The three displayed point values equal the prime parameter. Their values are conclusions, not premises. |
| `PrimeTargetCubic.prime_target_cubic_calibration` | The cleared specialization identity and root equivalence follow from the coefficients and explicit inverse witnesses. |
| `PrimeTargetCubic.prime_target_cubic_unit_relation` | The cubic equation gives an explicit unit inverse and identifies the second atom as the first atom's cube. |
| `PrimeTargetCubic.prime_target_cubic_trace_four` | The two integer trace equations force four to divide the parameter. |

The table prefixes identify files; all eight declarations are in the
namespace `SemiprimeDiscussion`. The first module works over a
linearly ordered field with an explicit factored expression. Its
connection to the real signature and the ordinary version with
unequal values bounded by $`M`$ are proved in the note.

The second module proves ring identities over arbitrary commutative
rings and the final divisibility statement over the integers. CRT
acquisition, irreducibility, the one-real-embedding assertion,
integrality of a hypothetical field square root, the exact binary
kernel, preservation of the four original modular roots and the
complete expected-work bound remain ordinary proofs. In particular,
the checked trace equations are not presented as a formalization
of all number-field prerequisites.

Each target passed pinned Lean 4.35.0 against the existing cache,
without a dependency build. Reports use only `propext`,
`Classical.choice` and `Quot.sound`; some use fewer.

| Artifact | SHA-256 |
| --- | --- |
| `RealCenterValueBound.lean` | `06b7ec124b9171d804ede4d7345d25c3d46ff6dd85e6f7513148cb59a0b0bf22` |
| Real-center target log | `b0a07ac8cc5ba23557aaf3fbc7ae0822e18df39ce96e289f0bbca1ca6b2623cb` |
| `PrimeTargetCubic.lean` | `c1eb6b5dd13faf03ee6abe2082acaac54414757f38f8e8468646d11d606ad632` |
| Cubic target log | `cdcb1b607846a1be628e3430ecfad701b3b8e220fa3cf0dcb6e9649463ee8caf` |

The geometric bound applies to the written coordinate chart. It
does not exclude tightly clustered slopes or unequal denominators.
The cubic compiler proves that compatibility and signature can be
acquired together in polynomial work. Its exact kernel on
$`(\eta,\eta^3)`$ projects to zero on the original seed, so this
stage supplies no smaller complete factoring exponent.

The 358-module umbrella passed with all nine dependency revisions
checked. Before reusing the compiled targets, the wrapper asserted
the 358-entry registry and identical umbrella import order. No
target or dependency was rebuilt during this integration check.
Its log hash is
`cfea398a381db09c666cab8be1b771582ccaa943814862311826413c285d84ef`.

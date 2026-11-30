# Finite identities for full two-Sylow capture and order-eight torsion

[FullTwoSylowAnnihilator.lean](../formalization/Wimmelbilder/FullTwoSylowAnnihilator.lean)
formalizes the thirteen commutative-ring and finite-indicator identities
underlying [the full two-Sylow capture proof](full-two-sylow-annihilator-capture.md).

## Exported theorems

1. `two_sylow_circle_identity`: Over any commutative ring `R`, from
   `(1 + t^2) * z = 1`, derives `1 - (2*t*z)^2 = ((1 - t^2)*z)^2`.
2. `two_sylow_prescribed_curve_point`: Verifies that the constructed
   public affine point `(R, Y0)` with `R = h1^2` and
   `Y0 = h1^3 * ((1 - t1^2)*z1) * ((1 - t2^2)*z2)` lies on
   `oddCertificateCurve A B x = x^3 + A*x^2 + B*x` for
   `A = -R*(s^2 + r^2)` and `B = R^2*s^2*r^2`.
3. `two_sylow_constant_and_discriminant_squares`: Verifies both square
   identities `B = (R*s*r)^2` and `A^2 - 4*B = (R*(s^2 - r^2))^2`.
4. `two_sylow_discriminant_factored`: Derives the exact four-factor
   decomposition
   `s^2 - r^2 = 4*(t1 - t2)*(t1 + t2)*(1 - t1*t2)*(1 + t1*t2)*z1^2*z2^2`
   used to count the exact local unit-gate cardinality `|V_ℓ|`.
5. `two_sylow_explicit_prehalving`: Constructs `Q0 = (u0, v0)` over any
   commutative ring with `2 * v0 * z = 1` and proves both curve
   membership `v0^2 = oddCertificateCurve A B u0` and exact doubling
   `[2]Q0 = (w1^2, w1*w2*w3) = (R, Y0)`.
6. `two_sylow_torsion_prehalving`: Constructs
   `Q* = (e1 + z2*z3, z2*z3*(z2 + z3))` on
   `y^2 = (x - e1)(x - e2)(x - e3)` when `e1 - e2 = z2^2` and
   `e1 - e3 = z3^2`. It proves curve membership and the doubling
   coordinates `[2]Q* = (e1, 0)` under the explicit inverse premise
   `2*v*z = 1`. Exact order four uses the ordinary nonsingularity and
   odd-field group interpretation.
7. `two_sylow_involution_sigma1`, `two_sylow_involution_sigma2`, and
   `two_sylow_involution_sigma3`: Prove that the three local fiber
   involutions preserve the public tuple `(R, Y0, A, B)` while negating
   `h1`, `(hB, hB/h1)`, and `hΔ` respectively.
8. `two_sylow_nonzero_torsion_discriminant_root`: Derives
   `(2*x + A)^2 = A^2 - 4*B` from `x^2 + A*x + B = 0` (`g_x = 1` branch).
9. `two_sylow_zero_torsion_predecessor`: Derives `(u^2 - B)^2 = 0` when
   `C_{e-2} = (u, v)` doubles to `(0, 0)` with `2*v*z = 1` (`e ≥ 2`
   branch at `(0,0)`).
10. `two_sylow_shifted_zero_torsion_readout`: Derives
    `(((u'^2 - B)*zv)*R)^2 = B*R` when `Q' = (u', v')` doubles to
    `P + (0,0)` (`e = 1` branch at `(0,0)`).
11. `two_sylow_union_capture_count`: Proves the non-independent finite
    counting identity
    `2*|S_p Δ S_q| + |S_p ∩ S_q| = |S_p ∪ S_q| + |S_p Δ S_q|`.

## Scope and local validation status

Finite-field orbit injectivity/surjectivity (`|Φ_ℓ⁻¹| = 32`), the
three-vertex tournament and Deuring/Waterhouse Hasse-interval surjectivity,
squarefree CRT root extraction, and the Wald stopping-time / bit-complexity
bounds remain ordinary proofs in
[full-two-sylow-annihilator-capture.md](full-two-sylow-annihilator-capture.md).

The companion target is checked separately from the registered umbrella
using Lean `4.35.0` and the repository's exact dependency pins. Its
thirteen `#print axioms` reports must each contain only `propext`,
`Classical.choice`, and `Quot.sound`; a failed elaboration or `sorryAx`
is rejected. The independent review receipt below records the result.

The Python checker independently verifies eight symbolic families and
all local fibers at ten primes from 13 through 47 (8,306 fibers).
Its CRT capture controls use selected public representatives and exhaust
the 32-element local orbit at one prime. They cover all eight branch tags,
not every CRT fiber. Seeded benchmark rates are finite controls and do
not prove a smooth-order frequency or a general runtime bound.

## Independent review receipt

The revised target passed a fresh check with Lean `4.35.0`, compiler
commit `eb6cafb7290e8bd5f2937522d8d804f58f02bafc`, and all nine exact
repository dependency revisions. All thirteen axiom reports were checked
against the three-name allowlist above; none contains `sorryAx` or a
custom axiom. There were no warnings. One missing final ring-normalization
step in `two_sylow_prescribed_curve_point` was completed during review;
none of the thirteen statements changed.

Source SHA-256:

```text
ccd6452950a665a98432d029fc27660c4fc2459dff6bf52f53ba5a7bc6344926
```

The independent target log is `/private/tmp/wimmelbilder-pr2-lean-check.log`,
SHA-256
`79ddbc0494273c7030273ae942d4f0f09a17488088c23af3317e5db0627e15b3`.
The command for a normal pinned Lake checkout is:

```sh
lake env lean formalization/Wimmelbilder/FullTwoSylowAnnihilator.lean
```

The target is included in the registered umbrella and cached checker.
This receipt concerns the actual thirteen statements, not a whole
elliptic-curve probability formalization.

The subsequent umbrella-only check passed all 388 registered modules
using the prechecked target artifacts and all nine exact pins, without
rebuilding dependencies. Its log is
`/private/tmp/wimmelbilder-pr2-388-umbrella.log`, SHA-256
`447f6a45cf8997be5be22ced5ea4ca8f7037b749c46bcdf9c82eff5668ace27b`.

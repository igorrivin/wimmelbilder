# Conic private-root source: checked finite algebra

Source: [ConicRootSource.lean](../formalization/Wimmelbilder/ConicRootSource.lean).
The ordinary acquisition argument is in
[conic-root-source.md](conic-root-source.md).

The source works over an arbitrary commutative ring $R$, including rings
with zero divisors. It takes an actual unit `two` whose underlying ring
element equals $2$. This explicitly guards the inverse of two; no field,
odd-prime factorization, root-selection oracle, or finite probability
premise is assumed.

For the actual unit parameter $t$, the definitions are

$$
 h=(t+t^{-1})\,\mathrm{two}^{-1},\qquad
 v=(t-t^{-1})\,\mathrm{two}^{-1}.
$$

Seven reported statements establish the following.

1. `conic_coordinate_recovery` derives $h+v=t$ and $h-v=t^{-1}$
   from the actual definitions and unit inverse.
2. `conic_source_equation` derives $h^2-v^2=1$ by multiplying those
   recovered coordinates.
3. `conic_point_reconstruction` recovers every literal conic point
   from the unit with value $h+v$ and inverse $h-v$. The inverse
   certificate is proved from that point's conic equation.
4. `conicSourceEquiv` constructs the actual equivalence between
   $R^\times$ and the full conic, with both inverse laws checked.
5. `conicRootFiberEquiv` constructs, for every fixed $v$, an explicit
   equivalence

   $$
   \{t\in R^\times:\mathrm{conicPublic}(t)=v\}
       \simeq \{h\in R:h^2=v^2+1\}.
   $$

   The right side contains every root, including nonunits. No chosen
   root or assumed final fiber identity appears in the hypotheses.
6. `conic_root_fiber_card` derives equality of the actual `Nat.card`
   values from this equivalence. For finite rings these are the usual
   finite fiber counts. The source does not assert probabilistic
   uniformity for an infinite ring.
7. `conic_root_unit_iff` derives that a root $h$ is a unit exactly
   when $v^2+1$ is a unit. Thus the unit test cannot distinguish roots
   within a fixed public fiber.

The trivial ring is allowed by the algebraic statements. No positivity
or nonzero-cardinality assertion is attached to it. The ordinary source
specializes to $R=\mathbb Z/N\mathbb Z$ with odd distinct prime factors
after the stated small-prime checks.

Uniform sampling, the four-root CRT count, gcd-factor exits, the exact
raw-trial probabilities, independent conditional product fibers,
timing padding, and the polynomial expected bit cost are ordinary
arguments in the linked note. The formation of an integer positive
quadratic, a common ideal family, unit-rank arguments, and any complete
factoring runtime are also outside this Lean source.

## Validation

The final target and unchanged registered umbrella check completed
successfully in session `68193`, exit code zero, using the pinned
Lean 4.35.0 executable, existing mathlib artifacts, and the existing
dependency overlay. All seven axiom reports use only subsets of
`propext`, `Classical.choice`, and `Quot.sound`; there are no warnings
or admitted proofs. The durable log is
`/private/tmp/wimmelbilder-conic-root-source-check.log`.
No fresh dependencies or numerical experiments were used.

After registration with the quadratic norm core, the updated
253-module umbrella passed separately in session `38448`, with
exit zero and unchanged sources. Its cached integration log is
`/private/tmp/wimmelbilder-mixed-conic-umbrella-check.log`.
The source SHA-256 is
`5daa2552ed9678ca87cef64e99c04f3919c6266cc87b24297e94b2783942e29c`.

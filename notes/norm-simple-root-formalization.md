# Lean scope for the simple-root norm audit

The [working audit](balanced-norm-bootstrap-audit.md) identifies the
actual modular condition in a proposed norm-based bootstrap.
[NormSimpleRoot.lean](../formalization/Wimmelbilder/NormSimpleRoot.lean)
checks four finite algebraic statements.

| Theorem | Checked conclusion |
|---|---|
| `norm_bezout_square_identity` | The literal identity $`q(Aqa^2+2pab+qb^2)+(p^2-Aq^2)a^2=(pa+qb)^2`$ in any commutative ring. |
| `norm_unit_denominator_from_bezout` | From $`p^2=Aq^2`$ and $`pa+qb=1`$, constructs an inverse for $`q`$, proves it is a unit, and constructs a square root of $`A`$. The denominator-unit conclusion is derived. |
| `norm_simple_root_denominator` | The actual differentiated norm expression and its acquired inverse supply the Bezout combination used above. |
| `norm_planted_hom_same_sign` | Two roots of one element in a common integral domain differ by one global sign; any common ring homomorphism preserves that sign. |

The derivative theorem uses the literal expression

$$
             d=2pp'-A'q^2-2Aqq'.
$$

Given its inverse, it derives the coefficients
$`a=2p'd^{-1}`$ and $`b=(-A'q-2Aq')d^{-1}`$.
It does not take the desired denominator inverse or square root as a
premise. A polynomial derivative specialization supplies this finite
identity in the ordinary construction.

The last theorem is about an integral domain and a ring map on a common
ring of definition. It does not assert a map from a characteristic-zero
field into a finite ring. The working note acquires the appropriate
localized order from the simple root and the trace-dual identity.
Its application to private planting, including the original seed
corrections, is an ordinary distribution argument.

The exact canonical menu, the conic factorization criterion and its
coefficient bounds, the complete product certificate, and the conditional
bootstrap recurrence are ordinary proofs. They are not asserted to be
formalized by these four statements. In particular, neither the module
nor the working note proves a useful coverage rate or a complete
factoring recurrence.

The first pinned target-only check, session 7301, exited zero with four
axiom reports and no warnings. The first three statements use
`propext` and `Quot.sound`; the last additionally uses
`Classical.choice`. There are no custom axioms, placeholders or numerical
decisions. Source SHA-256:
`7ade7d742bb3c58eeb13277b169ec34e8e3d8a98fb16f294a52836ddfc9378f2`.
Saved-log SHA-256:
`b40c8331cfe0058aab4e8fcf013d077e43170e34fc4936749f7449eb170173d6`.
The source and saved log passed independent paired review; no repairs,
dependency rebuild or numerical experiment were needed.

The integrated 347-module umbrella then passed, with all nine dependency
pins checked. It imported the already compiled targets without a fresh
dependency build or numerical observation.

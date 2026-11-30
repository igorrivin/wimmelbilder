# Lean scope for the balanced two-block source

The [ordinary construction](balanced-two-block-unramified-source.md)
acquires two unramified quadratic classes in one degree-thirteen field.
The checked finite core is
[BalancedBlockSource.lean](../formalization/Wimmelbilder/BalancedBlockSource.lean).
It contains five exported theorems, with no custom axioms, placeholders
or numerical decisions.

For clarity, the literal form used throughout the module is

$$
                 F=a^2-A+AB^2H.
$$

| Lean theorem | Checked statement |
|---|---|
| `balanced_block_presentations` | From $`B=A+c`$ and $`b^2=a^2+c`$, the same form has both presentations $`a^2+A(-1+B^2H)`$ and $`b^2+B(-1+ABH)`$. |
| `balanced_block_root_prescription` | The actual equation $`F=0`$ gives both square equations. The acquired identity $`H=AT+MV`$ gives the first minus-one prescription by ring arithmetic. |
| `balanced_block_square_ideals` | These identities and the explicit certificate $`M^4=AW`$ imply the two literal equalities $`(A,a)^2=(A)`$ and $`(B,b)^2=(B)`$ in an arbitrary commutative ring. The second ideal needs no norm certificate. |
| `balanced_block_affine_correction` | Replacing $`H`$ by $`H+t+ux`$ changes the form by exactly $`AB^2(t+ux)`$; the variables may themselves be polynomials. |
| `balanced_block_real_positive` | In a linearly ordered ring, $`c\gt0`$, $`a\ne0`$, the negative-region condition on $`H`$, and $`F=0`$ imply $`A\gt0`$ and $`B\gt0`$. |

The ideal theorem derives square **ideals**. It does not claim that either
element, or their product, is a square. The fourth-power certificate is
an input to the finite theorem; the ordinary algorithm computes it from
the multiplication-matrix adjugate. Likewise, the sign theorem takes
the pointwise negative-region premise; the ordinary coefficient shift
establishes it simultaneously at every relevant real point.

The balanced prime source, its complete expected work, the auxiliary
irreducibility estimate, integer CRT lifting, norm computations,
Hensel arguments, class-field interpretation and full private-fiber
law are ordinary proofs. The primary finite-field character estimate
is cited in the construction, rather than installed as a Lean axiom.
No probability of a useful global square relation is assumed proved.

The final target-only check used the pinned Lean 4.35.0 and the nine
recorded dependency commits. Session 57296 exited zero, with five axiom
reports and no warnings. The source SHA-256 is
`6e7e80c6cd0e82f6e194606985c6ead7c9fc61cd4aa5f2a1e86cc04cf10fa0ef`;
the log SHA-256 is
`2efdccaea45b4246eaca0bffacc9460bef0283f29f06b699d546e4f22092a2b8`.
The first target check had two missing proof introducers and minor
warning cleanup; the theorem statements did not change. The final
source and saved log received an independent paired review. No
dependency rebuild or numerical experiment was needed.

The integrated 346-module umbrella also passed with all nine dependency
pins verified. That final check imported the already compiled targets;
it did not rebuild dependencies or execute numerical observations.

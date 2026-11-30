# Formal scope of the acquired square ideal

The [construction](shared-determinant-even-ideal-source.md) produces
an explicit ideal $I$ in the written monic order with $I^2=(\gamma)$.
It also makes $\gamma$ totally positive, using a correction compatible
with that ideal identity. These properties are acquired at polynomial
expected cost. They do not assert that $\gamma$ is an element square.

[DeterminantIdealCorrection.lean](../formalization/Wimmelbilder/DeterminantIdealCorrection.lean)
checks six statements used in the construction.

- `determinant_residue_correction` constructs the actual least-residue
  polynomial $U$ and its integer quotient $V$ from a Bezout inverse.
  It proves $E+aU=MV$, nonnegative coefficients below $M$, and
  preservation of the original coefficient support.
- `determinant_polynomial_ideal_correction` derives the corrected
  identity $F=S^2+L(1+LT+MV)$, including the final shift by a
  multiple of $aM$, and preservation of every actual zero of $L$.
  The two computed polynomial-division identities are explicit inputs.
- `determinant_order_bezout` constructs the four-term geometric
  sum giving $1=\gamma A+JB$ and then the explicit certificate
  $\gamma=\gamma^2A-S^2B$.
- `determinant_square_ideal` proves the actual equality

$$
\bigl(\mathrm{span}\{\gamma,S\}\bigr)^2
   =\mathrm{span}\{\gamma\}
$$

  in every commutative ring, from $S^2=-\gamma J$,
  $J=1+\gamma T+MV$ and $M^4=\gamma W$. Neither the ideal
  equality nor a valuation-parity conclusion is assumed.
- `determinant_polynomial_shift_bound` proves monotonicity of the
  actual finite polynomial with nonnegative coefficients and the
  strict bound from its floor-selected constant shift, in every degree.
- `determinant_general_centered_root_positive` uses this bound and
  the individual signed residues to prove positivity of $L$ at
  every actual root of the corrected higher-degree form.

As in the earlier real-sign module, sorted-gap geometry and positive
target products are explicit premises of the last theorem. The
repaired form's sign and the root's positive product are conclusions.

The ordinary construction acquires the division certificates, the
coefficient inverse, and $W$ from the multiplication-matrix adjugate.
It proves the norm identity and the sorted-node geometry, gives a
Hermite-normal-form basis for the ideal, and derives invertibility
from the ideal equality in the field. Prime supply, irreducibility,
coefficient heights, the public source law and complete expected work
are also ordinary proofs. No maximal-order, class-group or determinant
factorization is assumed by either the source or the formal statements.

The exact element-square test and the retained-root comparison remain
the previous operations. A lower bound for their positive-event
frequency under this new source is not part of these six theorems.

All six final statements passed with Lean 4.35.0 and the pinned cached
dependencies, without warnings. The Bezout identity reports only
`propext` and `Quot.sound`; the other five additionally use
`Classical.choice`. There are no placeholders, custom axioms or
native-decision proofs. The first compilation needed three cached
API adjustments: the coefficient wrapper, the integer division lemma,
and singleton-span inclusion. The six statements were unchanged.

Final source SHA-256:
`91905e091f8b06b10bb252a1e55c364368e70cc088e4cc9a5646a1f9048695cc`.
The saved log is
`/private/tmp/wimmelbilder-determinant-ideal-correction-final-check.log`,
SHA-256
`8da13e2621ae4cf4976f9bd078f7af5a0a572d71d3a812ba1e44bf0770af07ab`.

The 341-module umbrella and all dependency-pin checks also passed.
The wrapper asserted that registry count, reused completed target
artifacts, and performed no fresh dependency build or numerical
experiment. Its saved log is
`/private/tmp/wimmelbilder-determinant-ideal-umbrella-check.log`.

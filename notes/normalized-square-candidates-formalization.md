# Lean scope for the normalized square candidates

[NormalizedSquareCandidates.lean](../formalization/Wimmelbilder/NormalizedSquareCandidates.lean)
checks six finite statements used in the local square-class and public
derivative arguments.

1. `normalized_four_shift_square_error` proves the actual cleared
   difference between a quadratic with coefficient $C+4k$ and the
   proposed square multiplier $(\pi+2k)/\pi$ for coefficient $C$.
   The supplied normalization is $\pi^2u=\alpha^2+C\alpha-1$.
2. `normalized_four_shift_bracket` separates the inverse defect and
   the integer-even terms in the local error bracket, using
   $\pi=\alpha+N$.
3. `normalized_newton_square_residual` derives the exact new error
   $u-(x+t)^2=-t^2$ from $u-x^2=2xt$.
4. `normalized_derivative_filter_identity` clears an actual seed
   inverse $xz=1$ in the public derivative expression and produces
   its quadratic polynomial.
5. `normalized_derivative_filter_degree` derives degree exactly two
   for $aX^2-2bX-4$ when $a\ne0$.
6. `normalized_derivative_filter_root_card` proves that this actual
   polynomial vanishes at at most two points of a supplied finite
   field subset. Its nonzero condition and degree are proved internally.

The first four identities work over any commutative ring. The last two
work over any field. The root count reuses the checked grid-polynomial
theorem. No local-field structure, valuation estimate, convergence,
real embedding, global square acquisition, conditional source law or
expected complexity is claimed as a Lean conclusion here.
Those steps are ordinary proofs in the
[dyadic theorem](dyadic-quadratic-squareclasses.md),
[real-sign theorem](adjacent-seed-square-candidates.md), and
[global-square reader](canonical-global-square-readout.md).

The first check, session 22106, passed with exit zero for the new
target and unchanged 289-module umbrella. All six axiom reports use
only subsets of `propext`, `Classical.choice`, and `Quot.sound`.
Source SHA-256:
`9d55182a68ece29101820d436ab7ee43470115c138e8453cf6130acf8a0148eb`.
The successful local log is
`/private/tmp/wimmelbilder-normalized-square-candidates-check.log`,
SHA-256
`2f09cd51a7f352121c05f1b9098cc8d4fd953b3098fc0f9bec1d0be3fea2ac1b`.
The check used the pinned Lean 4.35.0 installation and existing cached
dependencies. No numerical experiment or dependency build was performed.

After registration, session 73406 checked the 290-module umbrella
alone with exit zero. The unchanged new target was not rerun.

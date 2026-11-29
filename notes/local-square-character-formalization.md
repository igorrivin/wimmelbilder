# Lean scope for the local square-character filter

[LocalSquareCharacter.lean](../formalization/Wimmelbilder/LocalSquareCharacter.lean)
proves four finite arithmetic statements used by the
[local character filter](local-square-character-filter.md).

1. `local_square_denominator_reduction` starts with actual polynomials
   $F,T,D,V$, a ring homomorphism $\psi$ out of their polynomial ring,
   divisibility $F\mid T^2-D^2V$, and the literal equations
   $\psi(F)=0$ and $\psi(D)v=1$. It derives the explicit square
   $\psi(V)=(\psi(T)v)^2$. Both coefficient and target rings may
   be arbitrary commutative rings.
2. `local_power_character_squares` uses the actual monoid homomorphism
   $\chi(x)=x^e$ on a finite commutative group with cardinality $2e$.
   The finite-group cardinality theorem gives both
   $\chi(x^2)=1$ and $\chi(x)^2=1$. No cyclicity or supplied
   character-kernel conclusion is assumed.
3. `local_square_character_selected_product` combines these two results
   for a literal finite product selected by Boolean coordinates. Its
   polynomial representative satisfies the supplied divisibility and
   inverse certificates. The proof derives a nonzero residue square
   root from the selected product's unit value, constructs that root
   as an actual unit, and proves that the product of the selected
   power-character values is one. An empty selection is allowed.
4. `local_square_character_pair_numerator` starts with the actual
   equations $l^2u=q$ and $l^2v=q'$ in the finite commutative group.
   It derives $\chi(uv)=\chi(qq')$, since the removed fourth power
   has character one. This is the algebra behind evaluating the
   degree-four numerator in the current source.

The polynomial divisibility and inverse in the first and third claims
are concrete certificate inputs. The module does not acquire them
from a number-field square root, prove the integral derivative-multiplier
lemma, or construct residue fields. Those steps remain ordinary in
the linked note. For an odd finite residue field $E$, the ordinary
specialization uses $G=E^\times$ and $2e=|E|-1$. The module does not
prove the finite-field cardinality formula, Euler's nonsquare criterion,
or the interpretation of the two character values as binary bits.

The finite filter's matrix, its exact sampling law, the complete-kernel
learner, prime acquisition and every work or stopping-time bound remain
ordinary. In particular, no theorem here asserts a positive rate of
new character rows, a small residual squareclass rank, or a polynomial
expected separator-acquisition bound.

The first cached check, session 56727, passed the new target and the
unchanged 291-module umbrella with exit zero. Its proof had one
`unnecessarySimpa` style warning. Replacing that line by an explicit
equality calculation changed no statement. The final cached check,
session 69857, again passed the changed target and the unchanged
291-module umbrella with exit zero and no warnings or admissions.
All four exported axiom reports contain exactly `propext`,
`Classical.choice`, and `Quot.sound`.

Final source SHA-256:
`c22d63fdfbb57aa7e7ecf608ec61c455037c9573b343684b70149533b733669b`.
The successful final log is
`/private/tmp/wimmelbilder-local-square-character-final-check.log`,
SHA-256
`d8a4b70a41e13810a54ca0d12f40eb0c447e1ec7f9d66f0596fc5657f94c25fe`.
The first log is retained at
`/private/tmp/wimmelbilder-local-square-character-check.log`,
SHA-256
`83461ba8d2b179ffe2d92a67a14d14296b9384ecf92de21a235532cd9eacc04c`.

The checks used the pinned Lean 4.35.0 installation, the existing
pinned package artifacts and the existing derivative overlay.
The finite-field and quadratic-character modules were not built or
imported: the proof uses the already cached finite-group cardinality
theorem. No numerical experiment, dependency download or fresh
dependency build was performed during these checks.

After registration, the 292-module umbrella passed the umbrella-only
cached check. The four new proofs were not rerun unchanged. The log is
`/private/tmp/wimmelbilder-stage340-registered-umbrella-check.log`,
SHA-256
`cfea398a381db09c666cab8be1b771582ccaa943814862311826413c285d84ef`.

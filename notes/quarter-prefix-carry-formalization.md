# Checked arithmetic for the base-five quarter refinement

`formalization/Wimmelbilder/QuarterPrefixCarry.lean` supplies the finite
arithmetic core used by [the ordinary base-five family](base-five-quarter-prefix.md).
It imports the existing `GuardedCarryMask` results and does not change
their statements or any implementation.

The eight declarations have the following exact scopes.

* `four_residue_carry_quotient` proves the actual natural quotient identity
  $c(4v+d)/(4H)=(cv+\lfloor cd/4\rfloor)/H$.
  `four_residue_carry_mask_bit` proves that its parity is precisely the
  upper-half modular predicate, with the required premise $H>0$.
* `quarter_prefix_residue_three` and `quarter_prefix_residue_one` prove
  the physical threshold on $x=4v+3$ and $x=4v+1$, respectively, under
  $Q>0$ and $x<4Q$. They use the actual scales $1+Q$ and $1+3Q$ and
  retain the endpoint $x<Q$.
* `physical_quarter_prefix_carry` combines them for an arbitrary natural
  odd canonical argument. Its right side is the residue-selected carry
  plus the modulo-eight guard $[x\bmod8<4]$, reduced modulo two. No
  supplied abstract carry equality replaces the integer quotient.
* `four_residue_index_power` is the exact monomial reindexing
  $z^{2v+\rho}=z^\rho(z^2)^v$ in any commutative monoid.
* `binary_square_bijective` derives bijectivity of squaring in a finite
  binary field. `square_power_shared_cost` proves the exact finite
  rational sum identity for any supplied finite family of costs at the
  shared transformed point. Positivity, normalization and independence
  are unnecessary for that equality. Probabilistic interpretations are
  ordinary consequences, not a formal random sampler.

The threshold statements hold more generally than the dyadic application:
they require a positive $Q$ and the explicit argument bounds, not a
formal theorem about powers of two or the order of five. The ordinary
note separately supplies the dyadic group/order calculation, coherent
base-five descriptor acquisition, root readout, coarse residue sums and
operation bounds. Its pair contraction reuses the already checked
`OrbitPrefixContraction` finite rectangle identity, and its cached powers
reuse the group statements of `CachedPrefixLift`. This module does not
formalize their number-theoretic instantiation or claim a readable
cross block between base-three and base-five features.

No new numerical observation, general prefix acquisition theorem, or
expected factorization bound is asserted by these declarations.

The final pinned target and then-current umbrella check completed in
session 35161 with exit status zero. All eight declarations reported
only standard axioms (`propext`, `Classical.choice`, `Quot.sound` as
needed); the monomial identity reported no axioms. There were no warnings
in the successful check. Two preliminary attempts had a local power
normalization mismatch in the square-bijection proof, corrected by an
explicit ring calculation; the arithmetic threshold statements were
unchanged. No numerical observation or fresh dependency build was run.
The module is registered; the 158-module umbrella passed in session
36771, exit zero.

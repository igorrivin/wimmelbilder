# Checked transport of an actual finite inverse-kernel row

[`KnownRowTransport.lean`](../formalization/Wimmelbilder/KnownRowTransport.lean)
checks the known-row transport used in
[the bounded-radius shared pool](bounded-radius-shared-root-pool.md).

For a finite commutative group, a supplied function $Q$, and a unit $a$,
the theorem proves the actual finite-sum identity

$$
 \sum_x Q(a^{-1}x,aNx^{-1})=\sum_x Q(x,Nx^{-1}).
$$

It constructs the bijection $x\mapsto a^{-1}x$, with inverse
$y\mapsto ay$, and proves the inverse-partner identity directly from
the group laws. Invariance is a conclusion, not an assumed hypothesis.
The function values need only form an additive commutative monoid.

The semiring specialization gives

$$
 \sum_x f(a^{-1}x)g(aNx^{-1})=\sum_x f(x)g(Nx^{-1}).
$$

A further theorem transports every term of a supplied finite weighted
row combination and proves its value by interchanging the finite sums
and distributing left coefficients. The coefficient semiring need not
be commutative. Pointwise coefficient rings can therefore retain output
coordinates. A final theorem preserves a supplied known value with an
external additive correction; that correction is not reinterpreted as
a constant-function kernel term.

The five checked declarations are `inverse_transport_partner`,
`finite_inverse_row_transport`, `finite_inverse_separable_transport`,
`finite_inverse_linear_row_transport` and
`finite_inverse_known_row_transport`. Their target and the registered
131-module umbrella passed on the first check with the pinned Lean and
existing dependency cache. The only diagnostic was an unused simplifier
argument; it did not change a statement or proof. The partner identity
uses `propext`; the four finite-sum declarations use only `propext`,
`Classical.choice` and `Quot.sound`. No numerical observation or fresh
dependency build was performed.

The finite group, row functions, coefficients and any known value are
supplied. Arithmetic realization by odd residues, descriptor acquisition,
useful source equations, bounded-radius counts, fingerprint probabilities,
cap policy and bit-work bounds remain ordinary constructions. This module
does not assert that an unknown factor-prefix row is already known.

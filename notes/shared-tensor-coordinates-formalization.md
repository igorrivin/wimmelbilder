# Checked faithfulness of shared tensor coordinates

[`SharedTensorCoordinates.lean`](../formalization/Wimmelbilder/SharedTensorCoordinates.lean)
formalizes the deterministic algebraic core of the
[shared-width construction](shared-width-mask-tensor-readout.md).

Let $E:R^I\to R^X$ be a linear feature-evaluation map over a semiring,
and suppose a supplied function $L:R^X\to R^I$ satisfies $L(Ev)=v$.
Applying $E$ to both indices of $Z:I\times I\to R$, then $L$ to
both indices, recovers $Z$. Consequently the two-index evaluation is
injective and represents zero exactly when $Z=0$.

For finite indices over a commutative coefficient field, choosing a linear
left inverse gives the matrix identity

$$
                 L(EZE^{\mathsf T})L^{\mathsf T}=Z.
$$

The checked functional formulation does not require constructing the
evaluation matrix on its potentially enormous domain. It even permits
a nonlinear left inverse; linearity of a supplied inverse is unnecessary
for the recovery proof. The feature-evaluation map itself is linear.

The module checks `shared_tensor_coordinate_recovery`,
`shared_tensor_coordinates_injective` and
`shared_tensor_coordinates_zero_iff`. Existence of a left inverse for an
independent finite feature family, the randomized acquisition of that
family, probability bounds, modular masks, roots and all complexity claims
remain ordinary arguments. No Python execution or general factorization
bound is formalized here.

The target and registered umbrella passed with the pinned Lean and
dependency cache. The initial matrix-import attempt could not load an
uncached dependency; the final proof uses function spaces. Subsequent
module-instance and rewriting errors were repaired before the successful
check. Printed axioms are subsets of `propext` and `Quot.sound`; no proof
hole or custom axiom remains. This was a targeted check with the umbrella,
not a fresh build of every dependency. No numerical call was made.

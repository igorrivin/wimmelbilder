# Checked root entries for an acquired orbit basis

[`OrbitBasisRootReadout.lean`](../formalization/Wimmelbilder/OrbitBasisRootReadout.lean)
checks the root formula used by the direct orbit-basis readout in
[the cyclic feature note](cyclic-feature-root-completeness.md).

For a supplied commutative group, finite set $S$, and units $a,b,N$,
pulling back the masks $aS,bS$ changes the inverse target to
$(ab)^{-1}N$. The finite-set map $x\mapsto ax$ is injective, so it
preserves the filtered cardinality. The existing inverse-involution
theorem then gives

$$
 \#\{x\in aS:Nx^{-1}\in bS\}
 \equiv \#\{x\in S:x^2=(ab)^{-1}N\}\pmod2.
$$

The checked statements are `inverse_two_scaled_membership` and
`inverse_two_scaled_intersection_square_parity`. Every binary feature can
be viewed as its finite support for this application. The support need
not be enumerated by the proposed algorithm; it appears in the theorem.

The group elements are supplied as units. Their arithmetic realization
modulo a power of two, root acquisition, the cyclic-generator criterion,
the orbit-basis queue, coordinate conversion, provenance, probability
bounds and bit costs remain ordinary constructions. In particular this
module does not formalize a polynomial bound for acquiring the feature
space itself.

The target and registered umbrella passed on the first attempt with the
pinned Lean and existing dependency cache. Both axiom reports contain
only `propext`, `Classical.choice` and `Quot.sound`. There is no proof hole,
custom axiom or numerical execution. The check is targeted and does not
claim a new build of every dependency.

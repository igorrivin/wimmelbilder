# Checked orbit functional for alignment separation

[OrbitAlignmentSeparation.lean](../formalization/Wimmelbilder/OrbitAlignmentSeparation.lean)
checks the finite algebra used by the scale-three separation proof in
[cell-union-new-information.md](cell-union-new-information.md).

For a supplied finite pool $H$ in a multiplicative type, its pairing is
$$
 L_y(Q)=\sum_{h\in H}\bigl(Q(h,hy)+Q(hy,h)\bigr)\in\mathbb F_2.
$$
Repeated physical points retain their multiplicities in this definition.
`orbitPairingLinear` constructs the actual linear map in $Q$.

In a commutative group, let $g^2=1$ and suppose $H$ is closed under
left multiplication by $g$. For any binary-valued mask $f$,
`orbit_pairing_involutive_alignment_zero` proves
$$
                L_y\bigl((a,b)\mapsto f(a)f(gb)\bigr)=0.
$$
The proof reindexes one of the two sums by $h\mapsto gh$. For an
indicator mask, its coefficient row is precisely the aligned rectangle
$U\times gU$. The theorem does not require enumerating the ambient group.

`orbit_pairing_separates_span` proves that if the pairing annihilates
every supplied row but is nonzero on a target row, that target lies outside
their binary linear span. `three_scale_quarter_separation_bounds` proves
the concrete integer inequalities at $M=8D$, $D\ge4$: $1$ and $D+1$
have their displayed other symmetry representatives beyond $2D+1$,
and $3(D+1)$ is beyond that endpoint without wrapping past $M$.

The dyadic realization of the four-element group, the distinct eight-point
orbit, target pairing one, aggregation into cell coordinates, three-band
endpoint formulas, and the full scalable separation theorem remain
ordinary proofs. The module does not claim separation from the earlier
compiler's additional product, row/column or lift equations. It proves
no general arithmetic success or expected-profile bound.

The first target check failed because a sum needed explicit parentheses
and two required imports were missing. These elaboration repairs did not
weaken the intended statements. The repaired target and registered umbrella
then passed with exit zero. All four printed declarations use only
`propext`, `Classical.choice`, and `Quot.sound`. No `sorry`, custom axiom,
native evaluation, numerical observation or dependency build is used.
This is the 125th registered proof module.

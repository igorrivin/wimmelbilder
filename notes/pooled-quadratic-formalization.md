# Checked rank and root formulas for pooled quadratic blocks

The [complete construction](pooled-quadratic-blocks.md) combines
independently acquired quadratic blocks through rational squareclasses.
It keeps the first norm calculation in each block and uses one shared
rational matrix for the resulting rows and discriminant helpers.

[TwoPassKernelRank.lean](../formalization/Wimmelbilder/TwoPassKernelRank.lean)
contains seven proved results. For a first map $A$ and an augmented
second map $C:\ker A\oplus F\to V$, the nonzero discriminant
squareclass column makes the original-coordinate projection injective.
Rank-nullity then gives the exact two-pass rank sum and nonzero
criterion, including a supplied projection onto the retained seeds.
Nonzeroness of the column is a squareclass condition.

The pooled statements use an actual map $C:W\oplus H\to S$, with
helper map $D(h)=C(0,h)$. An explicit linear equivalence identifies
the kernel of projection from $\ker C$ with $\ker D$. Consequently

$$
 \dim(\mathrm{pr}_W\ker C)+\dim\mathrm{im}(C)
   =\dim W+\dim\mathrm{im}(D).
$$

This does not require the helper columns to be independent. The
nonzero projected-kernel criterion is also proved.

[PooledQuadraticCertificates.lean](../formalization/Wimmelbilder/PooledQuadraticCertificates.lean)
contains four proved results. The exact trace and norm equation gives
both descent identities. In an odd residue field, the two scalar
candidates cannot both vanish when the integral element has nonzero
image. In a commutative group, the individual twisted-root identities
and a shared scalar relation give the literal pooled root. The final
theorem divides out the even-exponent contribution and returns the
root of the original binary product.

The integer normalization, gcd sign-selection procedure, rational
matrix implementation and polynomial bit-cost accounting are ordinary
proofs in the construction note. Identifying the finite linear maps
with their arithmetic squareclass maps is stated there. The probability
of acquiring a useful new helper or block remains a source question.

Both new modules were checked with pinned Lean 4.35.0 and the existing
pinned mathlib dependencies. Their principal results report only
the standard axioms; the sources contain no unfinished proofs or
additional axioms. The complete registered umbrella is checked after
the two target checks. No numerical observations are part of this stage.

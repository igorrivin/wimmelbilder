# Lean scope for catalogue square corrections

[CatalogueSquareCorrection.lean](../formalization/Wimmelbilder/CatalogueSquareCorrection.lean)
specializes the existing exact relation reader to auxiliary values
with no supplied private roots. Its three checked statements are:

1. `catalogue_even_auxiliary_correction`: an exact relation
   $R^eC^f=1$ with every $f_j$ even gives the actual public square
   root $R^{-\lfloor e/2\rfloor}C^{-f/2}$ of $R^{e\bmod2}$.
2. `catalogue_even_auxiliary_readout`: the private product of the
   original roots selected by odd seed exponents has that same square.
3. `catalogue_corrected_root_one`: dividing that private product by
   the public correction gives an element whose square is one.

These are identities over any commutative group, with arbitrary signed
integer exponents and finite seed and auxiliary index types. No private
root is assumed for an auxiliary value. The exact relation and even
auxiliary exponents are explicit hypotheses; a nonzero seed parity is
not inferred from those hypotheses.

The [ordinary proof](catalogue-square-correction.md) supplies the
relation-lattice acquisition, complete binary kernel and lifted witnesses,
conditional root-fiber law, probability $1-2^{-r}$ and expected-work
transfer. None of those acquisition or probability statements is claimed
as a Lean conclusion of this module.

The initial check, session 86296, failed on commutative factor order
after simplification and use of the field rather than group division
lemma. Both were corrected in the proof terms. Session 51490 then
checked the changed target and unchanged 287-module umbrella with
exit zero. All three axiom reports contain only `propext`,
`Classical.choice`, and `Quot.sound`.

Source SHA-256:
`fa7a73c085176212d483c4eb3f727f76c3eed5e38396edce375d9ea63507f02b`.
Successful local log:
`/private/tmp/wimmelbilder-catalogue-square-correction-final-check.log`,
SHA-256
`364be91cc3371d53ab0eef4bf251a6db650f192748dc374bb53f65a012f5e449`.
The check used pinned Lean 4.35.0 and existing cached dependencies;
it performed no numerical experiment or dependency build.

After registration, session 81645 checked the 289-module umbrella
alone with exit zero. The unchanged target was not rerun.

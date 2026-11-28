# Checked first-moment alignment decoding

[OddMomentScaleCatalogue.lean](../formalization/Wimmelbilder/OddMomentScaleCatalogue.lean)
checks the actual finite-sum and inverse construction behind
[the odd-mass catalogue](odd-mass-moment-scale-catalogue.md).
It does not assume a supplied first-moment unit or inverse-exponent
certificate.

The twelve reported statements establish the following concrete chain.

1. For a finite mask of units of a commutative ring, multiplication by a
   unit is injective and the sum of its actual image equals that unit
   times the original sum.
2. A finite sum of odd natural values has the parity of its number of
   terms.
3. An actual unit modulo $2^n$, $n>0$, has an odd canonical natural
   representative. Consequently an odd-cardinality mask's natural first
   moment is odd and coprime to $2^n$.
4. Casting that natural moment into the residue ring gives the actual
   finite sum of the unit values. `unitOfCoprime` constructs the moment
   unit from the proved coprimality.
5. For two odd-cardinality masks, any actual scale alignment equals the
   constructed ratio of their moment units. Two aligning scales therefore
   agree. Existence is equivalent to that one candidate's image being
   exactly the supplied target mask. A moment ratio is not treated as
   sufficient evidence of set equality.
6. For any supplied finite natural index set $A$, the actual finite
   witness set consists of $(u,v)$ with $u\in A$ and $0\le v\le2u$.
   Its cardinality is exactly $\sum_{u\in A}(2u+1)$.

The mask representation is a finite set of actual units, so transport
cannot deduplicate distinct source points. The positive exponent premise
is explicit; the result does not identify units modulo one with odd
physical points. The two masks' odd-cardinality hypotheses match the
candidate-generation interface. No equality of their moments alone is
used to assert that they align.

The last finite-count identity checks the multiplicity used by the extra
coordinate in the ordinary dimension-$k+2$ moment polytope. The existing
[fixed-overlay quotient core](fixed-overlay-quotient-count-formalization.md)
checks the unique quotient encoding. Combining these encodings with a
fixed-dimensional lattice-counting algorithm, enumerating atom unions,
the $4^{E-1}$ candidate bound, overlap-graph classification and complete
valued-menu acquisition remain ordinary arguments. Runtime, useful target
gain, the all-even exception and seed-dependent catalogue integration are
not formalized by this module. The bounded-valuation extension is separate.

The target and unchanged registered umbrella passed session 79274, exit
status zero, with twelve standard-axiom reports and no warnings. All
dependencies were already cached; no fresh dependency build or numerical
experiment ran. Draft 33501 exposed a missing finite-ring-sum import;
the cached import was added before the successful check. Registration
and its updated umbrella are owned and checked separately.

Registration is complete. The updated 196-module umbrella passed session
30437, exit zero, against the existing checked targets; this did not
re-elaborate all 196 modules.

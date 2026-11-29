# Lean scope for the original-image catalogue filter

[CatalogueTraceFilter.lean](../formalization/Wimmelbilder/CatalogueTraceFilter.lean)
checks four statements about the actual polynomial used in the
[original-image density proof](original-image-catalogue-density.md).

The definition starts with $L_0=2$, $L_1=-X$, and
$L_{j+2}=-XL_{j+1}+L_j$ over any field. The checked results are:

1. `catalogue_trace_bounds` proves degree at most $j$ for $L_j$
   and coefficient $(-1)^{j+1}$ at degree $j+1$ in $L_{j+1}$.
2. `catalogue_trace_eval` proves $L_j(x)=y^j+z^j$ when
   $y,z$ satisfy the two actual quadratic equations and $y+z=-x$.
3. `catalogue_image_filter_degree` proves that the literal polynomial
   $aX(L_{m+1}-L_m)-2L_m$ has degree exactly $m+2$ for $a\ne0$.
4. `catalogue_image_filter_root_card` derives that at most $m+2$
   elements of any supplied finite field subset are zeros of that
   polynomial. Its nonzero condition and degree are proved internally.

The root-count proof uses the existing checked grid-polynomial theorem.
No source density, modular resultant identity, CRT distribution,
union bound, relation independence or running-time estimate is a Lean
conclusion of this module. Those steps remain ordinary proofs in the
linked density note. The later general monomial-pool argument also
remains ordinary mathematics.

The first check, session 8446, failed: a tactic was not imported,
two polynomial degree inequalities needed explicit arguments, and
the finite-set statement needed a decidable-equality instance.
These elaboration errors were repaired without adding a dependency.
The changed target and unchanged 287-module umbrella then passed
in session 28977, exit zero. All four axiom reports contain only
`propext`, `Classical.choice`, and `Quot.sound`.

The source SHA-256 is
`d305b0605450312da26b37297a0cc07dd15253f8bcea48b4a27da09f66dc744f`.
The successful local log is
`/private/tmp/wimmelbilder-catalogue-trace-filter-final-check.log`,
SHA-256
`936a912078c5fc4c2ec9df4cd86a91a93469003729a2f9c080ebef262de61000`.
Only existing pinned Lean 4.35.0 and cached dependencies were used;
no numerical experiment or dependency build was performed.

After registration, session 81645 checked the 289-module umbrella
alone with exit zero. The unchanged target was not rerun.

# Paired overlaps and alignment polars: formalized span equality

[PairedOverlapPolarSpan.lean](../formalization/Wimmelbilder/PairedOverlapPolarSpan.lean)
formalizes the exact coefficient-space reduction in
[the sparse complete-alignment note](sparse-complete-alignment-acquisition.md).
Target check session **34730** passed the new module and the existing
registered umbrella with the pinned Lean 4.35.0 binary and cached
dependencies. All eight axiom reports use only the standard axioms
`propext`, `Classical.choice`, and `Quot.sound` (some use a subset); none
uses `sorryAx`. No fresh dependency build or numerical observation was
performed. The module is registered as the 168th theorem-bearing module;
the registered umbrella check passed in session **59423**, using the
target object from the preceding check.

Let $R$ be a commutative ring of characteristic two, let $V,X$ be
$R$-modules, let $B:V\times V\to X$ be an actual bilinear map, and let
$T:V\to V$ be linear. Neither $B$ nor $T$ is assumed symmetric or
involutive. For a supplied submodule $D\subseteq V$, put

$$
 R_T(f,h)=B(f,Th)+B(Tf,h),\qquad
 A_T(f,h)=B(f,Th)+B(h,Tf).
$$

Let $S_B$ be the span of all ordinary symmetric polars
$B(x,y)+B(y,x)$. The module derives both directions of the row identity

$$
 R_T(f,h)=A_T(f,h)+B(Tf,h)+B(h,Tf)
$$

by actual characteristic-two cancellation. It then proves the equality
of generated submodules

$$
 S_B+\mathrm{span}\{R_T(f,h):f,h\in D\}
   =S_B+\mathrm{span}\{A_T(f,h):f,h\in D\}.
$$

This is a span theorem, not merely an assumed equality between supplied
rows. It also proves membership equivalence in any row space containing
all the ordinary polars, and equality after adjoining the same arbitrary
additional row space to each side. A separate theorem instantiates the
bilinear map with the actual tensor map $B(f,h)=f\otimes h$.

For an actual linear equivalence $T$, the source also defines the original
two-domain paired rows

$$
 B(f,g)+B(Tf,T^{-1}g),\qquad f\in D,\quad g\in T(D).
$$

It proves that this generator set is exactly the first one by obtaining
an actual preimage $g=Th$, $h\in D$, from submodule image membership.
The resulting span equality thus covers the original paired-overlap
formulation without a supplied inverse-domain identity. In the arithmetic
application, the ordinary statement
$T_\beta(D_\beta)=D_{\beta^{-1}}$ identifies this actual image with the
named opposite partial domain.

There are eight theorems: the two row exchanges, row-membership
equivalence, span equality, adjoining arbitrary rows, exact inverse-domain
reparameterization, its span consequence, and the actual tensor instance.

The checked statement adjoins ordinary symmetric **polars**. It does not
require diagonal values, and it does not infer scaled-alignment diagonal
rows from the zero-valued paired rows. Additional readable diagonal rows
may be adjoined to both menus using the arbitrary-row-space theorem.
Arithmetic facts that these polars have inverse-kernel value zero and
that alignment diagonals are read by modular roots are separate existing
identities. Point removal is a linear projection of the whole identity;
its scalar corrections remain those of
[PublicPointKernelProjection](public-point-kernel-projection-formalization.md).

Endpoint-catalogue coverage, acquisition of the partial domains and their
bases, sparse graph correctness, primitive arithmetic inputs, the expected
cost of exact randomized elimination, and useful target gain are not
proved by this module. The equality concerns the two named row menus; it
does not show that a smaller source/target-only pilot already contains all
base-pair rows, or that complete joint-copy dependencies give no further
relations. No numerical producer or reference calls accompany this proof.

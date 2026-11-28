# Exact finite counting for modular overlays

[`FixedOverlayQuotientCount.lean`](../formalization/Wimmelbilder/FixedOverlayQuotientCount.lean)
checks the finite quotient graph underlying the ordinary
[fixed-overlay acquisition construction](fixed-overlay-alignment-acquisition.md).
The source has eight theorems and one constructed equivalence, with nine
axiom reports. It does not assume a counting oracle or a generating-function
identity.

## 1. The actual canonical quotient

For positive natural $P$ and $U\le P$, the source proves

$$
 Pq+L\le z<Pq+U
 \quad\Longleftrightarrow\quad
 q=\lfloor z/P\rfloor\ \land\ L\le z\bmod P<U.
$$

The proof derives the quotient by natural division inequalities and uses the
actual remainder/division identity. All inequalities use addition rather
than truncated natural subtraction. Empty or inconsistent bands are allowed.

For $x\in\{0,\ldots,P-1\}$, nonnegative multiplier $a$ and canonical offset
$0\le b<P$, it also proves

$$
       0\le\left\lfloor\frac{ax+b}{P}\right\rfloor<a+1.
$$

No bound $a<P$ is needed for this finite identity. Normalizing multipliers to
$O(n)$ bits and paying for long raw inputs are separate implementation steps.

A further integer bridge proves that **any** integer $q$ satisfying the
same canonical band is the natural quotient. It invokes the existing
[`SingleCarryLattice`](single-carry-lattice-formalization.md) uniqueness lemma
on the full canonical remainder band, with the actual division remainder as
the comparison witness. Thus there are no hidden negative or out-of-box
integer quotient solutions when the finite coordinates below are used.

## 2. Simultaneous finite equivalence and exact count

For an index set `Fin k`, define the actual atom predicate

$$
 s\le x<t,\qquad
 L_j\le(a_jx+b_j)\bmod P<U_j\quad\text{for every }j,
 \qquad x\in\mathrm{Fin}(P).
$$

The source constructs the bounded tuple

$$
 q_j=\left\lfloor\frac{a_jx+b_j}{P}\right\rfloor
       \in\mathrm{Fin}(a_j+1).
$$

`fixedOverlayQuotientEquiv` maps an admitted $x$ to this actual tuple and
maps a lifted solution back by projection. It proves both inverse laws
from the quotient identities, rather than assuming injectivity or an
existence/uniqueness premise. The lifted predicate is

$$
 s\le x<t,\qquad
 Pq_j+L_j\le a_jx+b_j<Pq_j+U_j\quad\text{for every }j.
$$

The accompanying uniqueness theorem shows directly that two admitted tuples
at the same $x$ agree. The cardinality theorem then proves equality of the
finite atom count and the finite lifted-solution count. Together with the
integer bridge, this identifies the finite coordinates used in the ordinary
integer-polytope reduction. The empty predicate family $k=0$ and empty atom
pieces are covered.

The source does not enumerate the tuple box or call its cardinality an
efficient algorithm. Its purpose is to prove that a separately acquired
integer-point count has exactly the intended meaning, with no multiplicity.

## 3. False predicates and realized atom labels

For positive $P$, a false modular-band predicate is exactly the union

$$
 [0,L)\quad\text{or}\quad[U,P)
$$

on the actual canonical remainder. A separate theorem proves these outside
bands disjoint when $L\le U$. These facts justify the one-predicate case
split; their iteration over a fixed predicate family and the sum of branch
counts are ordinary finite applications, not an additional counting oracle.

Finally, for an actual base-cell label map into `Fin e` and $k$ actual Boolean
predicate evaluations, the source bounds the cardinality of the **image**
of their joint label map by

$$
                         e\,2^k.
$$

This counts realized labels, not a list of all formally possible patterns.
It does not identify nonempty atoms or compute their margins. Compatibility
of the supplied base labels with the original safe interval queries remains
an application premise.

## 4. Scope boundary

The ordinary note handles closed integer-polytope endpoints, boundedness and
bit-length normalization, transformed-atom affine composition, up to $2k+1$
quotients for pair intersections, and the fixed-dimensional counting theorem.
Those algorithms, their costs, and their external primary theorem are not
formalized here. The current Lean source checks the exact quotient and count
interpretation which that reduction needs.

Complete graph acquisition for a supplied scale list, root constants,
point-star corrections, coefficient/provenance operations, and preservation
of original target values remain the separately described ordinary readout.
The interval endpoint catalogue is not asserted complete for Boolean atoms.
No useful scale-selection law, expected candidate loss, factoring complexity,
or implementation is inferred from the atom-count bound. Growing $k$ is not
covered by a uniform polynomial claim.

## 5. Validation

The final target and unchanged registered umbrella passed in session
`63670`, exit code 0. All nine reports contain only the standard axioms
`propext`, `Classical.choice`, and `Quot.sound` (some need fewer). There
were no warnings, fresh dependency builds, or numerical observations.
The earlier finite core passed in session `36163`; the final check also
includes the unrestricted integer-quotient bridge. Root owns registration.

Root registered module 185 and checked the integrated umbrella in session
`50765`, exit 0, with `MODULES=()`. Both independent proof/scope reviews
passed. This integration used the checked target artifact; it did not
recompile every source or execute any numerical observation.

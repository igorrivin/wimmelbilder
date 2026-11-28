# All scale-alignment relations on a supplied cell partition

There is a deterministic polynomial procedure to acquire the linear span
of **every exact scale-alignment parity identity between unions of the
cells of a supplied cyclic partition**. It does not enumerate the cell
unions or the unit group. A quadratic-size scale catalogue covers every
proper nonempty alignment. For each scale, a bipartite incidence graph
describes all its aligned mask pairs at once, and component diagonal and
cross relations generate their full linear span.

This is an ordinary proposed algorithm. It is a completeness statement
for the specified finite alignment menu, not for the arithmetic inverse
kernel or factor-prefix queries. No new implementation or numerical run
is reported here.

## 1. A common cyclic partition

Fix $M=2^k$, $P=2^{k-1}$, and odd $N$. Physical odd residues are written
$2j+1$ with $j\in\mathbb Z/P\mathbb Z$. Supply a partition into $E$
nonempty index intervals with distinct cyclic endpoints. Wrapped cells
can first be split at zero; include all gaps, so the cells partition the
entire odd domain. Such splitting only refines the supplied mask family.
Reduce the endpoints modulo $P$ and deduplicate them. The endpoint $P$
is the same cyclic endpoint as zero.

Let $\mathcal W$ be all unions of these cells. It has $2^E$ members,
but a mask's canonical integer boundary can use only the supplied
endpoints. The kernel variables are the $E^2$ cell counts

$$
 x_{ij}=K_M(N;A_i,A_j)\in\mathbb F_2.
$$

The same construction works with separate source and target partitions,
using their total endpoint count and product cell count; the common
partition makes the bounds below simpler. All coefficients of a requested
output family remain attached to these variables.

## 2. One catalogue covers every proper nonempty alignment

Write a unit scale as $c=2u+1$, $0\le u<P$. Its odd-index action is

$$
 f_u(j)=(2u+1)j+u\pmod P.
$$

For an exact alignment $B=cA$ with $A,B\in\mathcal W$ proper and
nonempty, choose any canonical positive target boundary $b$. The
[integer-boundary anchor proof](boundary-anchor-alignment.md) implies
that $u$ satisfies one of

$$
 2u=b-q-1\pmod P,
$$

for a positive target boundary $q$, or

$$
 (2p+1)u=b-p\pmod P,\qquad
 (2p+1)u=b-p-1\pmod P,
$$

for a source boundary $p$ of the appropriate sign. Enumerate these
equations for **every supplied endpoint** $b,q,p$, without knowing the
signs or the masks. The first equation has at most two solutions and
each of the latter equations has one, because $2p+1$ is odd. Thus at
most $4E^2$ raw parameters suffice before deduplication. Extra candidates
are harmless.

The coverage proof still relies on canonical boundaries of the
hypothetical aligned masks: distinct unshifted target boundaries cannot
cancel the chosen positive anchor. The procedure need not construct
those masks or boundaries; it merely uses the fact that their endpoints
belong to the supplied catalogue.

At $P=1$ there are no proper nonempty masks, and the sole unit is handled
directly. At larger widths the empty pair and full-domain pair align for
every scale. Their identities are respectively zero and the ordinary
whole-domain permutation count, independent of the scale. Include that
single known whole-domain row explicitly; there is no reason to enumerate
all its scales. This accounts for all constant masks.

## 3. A fixed scale gives all aligned unions by graph components

For each candidate $c$, build a bipartite graph with one source vertex
and one target vertex for each cell. Put an edge from source cell $A_i$
to target cell $A_j$ exactly when

$$
                         cA_i\cap A_j\ne\varnothing.
$$

An exact modular interval count acquires each edge. In odd indices this
is the affine interval test $f_u([l_i,r_i))\cap[l_j,r_j)\ne\varnothing$,
so the existing Euclidean floor-sum procedure applies with the supplied
unit multiplier. No cell points are enumerated. Each vertex has positive
degree because multiplication by $c$ is a permutation of the full domain.

Let the connected components be indexed by $C$. Denote their source
cell unions by $U_C$ and target cell unions by $V_C$. Then

$$
                              cU_C=V_C.
$$

Indeed every image of a source point lies in a target cell in the same
component, and the inverse argument covers every target point.

More generally, $B=cA$ for two cell unions if and only if their source
and target selection bits agree along every edge. Equality of these bits
is necessary at every point, and sufficient because every point lies on
one of the acquired cell incidences. Therefore the bits are constant on
each connected component, and all aligned mask pairs are exactly

$$
 A=\bigsqcup_{C\in J}U_C,\qquad
 B=\bigsqcup_{C\in J}V_C
$$

for subsets $J$ of the component set. This is a representation of every
aligned pair, with no subset enumeration.

## 4. Diagonal and cross rows generate every union identity

For each component acquire once

$$
 r_C=\#\{a\in U_C:a^2\equiv c^{-1}N\pmod M\}\pmod2.
$$

Lift the at-most-four roots of the single target $c^{-1}N$ once per
scale, then locate their source components. This produces all $r_C$
without repeating root acquisition per component.

The complete generating rows for this scale are

$$
 K_M(N;U_C,V_C)=r_C,
$$

and, for distinct components $C,D$,

$$
 K_M(N;U_C,V_D)+K_M(N;U_D,V_C)=0.
$$

The first row is the masked inverse-involution identity. For the second,
apply that identity to the disjoint union $U_C\sqcup U_D$, whose scaled
image is $V_C\sqcup V_D$, and add the two individual identities.
The root count is additive on the disjoint source unions, leaving exactly
the two cross terms. Equivalently, the inverse involution with target
$c^{-1}N$ exchanges the two ordered cross intersections.

For an arbitrary selected component subset $J$, expand its rectangle
bilinearly. Its diagonal contributions are the component root rows, and
its off-diagonal contributions group into the displayed cross rows.
Their sum is exactly the aligned-union root identity. Conversely each
generating row is a linear combination of one-component and two-component
aligned-union identities. Thus this is **exact equality of row spans**,
not merely a sound subfamily of the supplied-scale alignment relations.

Combining the candidate coverage with the constant-mask row proves the
same complete-span statement over all unit scales and all cell unions.
It adds information only through exact arithmetic identities; it does
not claim those identities determine every cell variable or every
requested output.

The supplied finite symmetric-matrix identity is checked as
`symmetric_binary_matrix_sum_diagonal` in
[`WeightedSymmetricReadout.lean`](../formalization/Wimmelbilder/WeightedSymmetricReadout.lean).
The endpoint catalogue, incidence graph, component characterization and
complete alignment-span theorem here are ordinary proofs; that Lean
lemma alone does not construct their certificates.

## 5. Acquisition and linear algebra costs

Use $E\ge1$ and count $O(k)$-bit arithmetic separately from binary
coefficient operations. Candidate acquisition uses $O(E^2)$ congruences
and deterministic deduplication. There are $O(E^2)$ candidate scales
and $E^2$ interval-incidence tests per scale. A conservative schoolbook
bound for each Euclidean modular interval count is $O((k+1)^3)$ bit
work, giving

$$
                       O(E^4(k+1)^3)
$$

for graph acquisition, plus ordinary endpoint/index bookkeeping. Root
acquisition is shared once per scale and fits this coarse bound. The
graph has $2E$ vertices and at most $E^2$ edges; it may be processed one
scale at a time.

There are at most $O(E^2)$ generating rows per scale. More strongly,
the total number of raw cell-variable incidences in those rows is only
$E^2$ per scale. A cell pair $(i,j)$ belongs to exactly one row: the
diagonal row when its source and target component labels agree, or the
cross row indexed by their unordered pair when they differ. Therefore
all scales together generate $O(E^4)$ rows and $O(E^4)$ raw incidences.
This accounting avoids multiplying every component row by an unnecessary
full $E^2$ rectangle expansion.

With $V=E^2$ variables, streaming these rows through dense binary
elimination gives the coarse bound $O(E^8)$ binary field operations and
$O(E^4)$ basis coefficient bits. The supplied output coefficient rows
and their span tests add their own polynomial work and storage; for $q$
dense outputs, $O(qE^4)$ field operations is a safe additional bound.
Integer wire/index costs and input endpoints remain separate. Full
expanded provenance for every generated row and every reduction can be
larger than basis storage, and must be charged if retained. Recomputing
the source rows or retaining an explicitly capped proof DAG are possible
certificate choices; no uncharged provenance or optimized sparse-solver
bound is assumed here.

## 6. What remains open

This closes the acquisition problem for all whole-mask alignments inside
one supplied cell algebra, even though that algebra has exponentially
many masks. It can be added to a structural inverse-grid system, with
every requested output tested against the resulting exact row span.
The weighted reflection readout is a complementary compact test that
may avoid the full grid when its symmetrized weight is invariant; see
[the shared-mask note](whole-mask-low-rank-readout.md).

Neither construction proves arithmetic completeness of the augmented
system, a useful decrease of the remaining expression under repeated
refinement, or polynomial total visited acquisition work for arbitrary
factor-prefix inputs. Those remain distinct obligations. All source
acquisition, candidate graphs, roots, equations, certificates and output
tests must be included in any such bound.

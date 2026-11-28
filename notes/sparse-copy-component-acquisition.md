# Sparse exact acquisition of translated-copy intersections

The pairwise overlap graph in the
[labelled Gram compiler](transport-dependency-gram-compiler.md) need not
materialize its $r^2$ incidence matrix. A sparse integer-boundary test
either certifies that a connected group of atoms is closed, or supplies
an actual point witnessing an edge out of it. Processing the smallest
active group gives at most $2r$ comparisons and
$O(r\log r)$ charged atom incidences.

This is a deterministic ordinary algorithm, not an experiment or a new
implementation. Its exact equality test uses the already checked
[integer mixed-difference kernel theorem](integer-mixed-difference-formalization.md).
It acquires the complete intersection of **two** translated atom spaces.
As before, pairwise dependencies need not span the joint dependency
space of three or more copies.

## 1. Actual atom inputs and an optional linear outside preflight

Let $K=2^n$, $P=K/2$, and identify a canonical odd residue with $2j+1$,
$0\le j<P$. Let $F_1,\ldots,F_r$ be the nonempty, disjoint odd-index
interval atoms forming the original source/target partition. Original
cofactor windows are unions of these atoms, not additional independent
vertices. In the actual distinct-semiprime prefix application their union
is the two physical intervals

$$
 D=[2,S]\ \cup\ [\lceil N/S\rceil,\lfloor N/2\rfloor]
                         \quad\text{on odd residues}.
$$

All target cuts, including cuts from empty cofactor windows, are retained
before removing empty odd atoms. Let $U_0$ be the span of their indicators.
For supplied unit scales $a,b$, the graph has left vertices $aF_i$ and
right vertices $bF_j$. An edge means nonempty set intersection. Each side
also has an outside set: the complement of its full translated atom
union. Touching either outside set forces the corresponding common
function value to zero.

The outside marks can be acquired without the pairwise matrix. With
$\beta=b^{-1}a\bmod K$, count the image of each left atom into the
two intervals of $D$, using the existing
[`count_modular_progression`](../code/carry_interval_counts.py#L100).
The difference from the atom cardinality is its intersection with the
right outside set. Reverse the scales for each right atom. This uses
at most $4r$ modular-interval counts, hence $O(r\,\mathrm{poly}(n))$
work, and retains the integer counts as certificates. For example a
coarse schoolbook bound is $O(r(n+1)^3)$.

If every ordinary vertex is marked, the intersection is zero immediately:
every graph component is forced, without acquiring any interior edge.
Otherwise merge the marked vertices into a distinguished **forced sink**
called OUT. These vertices need not lie in one actual graph component.
OUT represents a common forced value zero, not a claim of graph
connectivity. The sparse algorithm also works without this optional
preflight; its witnesses can find outside edges directly.

## 2. Exact union comparison with a point witness

Consider one unforced group of vertices. Let $A$ be the union of its
original left atoms and $B$ the union of its original right atoms. Its
two actual supports are $aA$ and $bB$. After pulling back by $b^{-1}$,
the comparison is between the odd-index affine image of $A$ and $B$:

$$
 \varphi(j)=\beta j+c\pmod P,\qquad
 \beta=b^{-1}a\bmod K,\qquad c=(\beta-1)/2.
$$

Retain this affine offset. Work with **integer** coefficient polynomials
modulo $X^P-1$, and put

$$
 H(X)=B(X)-X^c A(X^\beta),\qquad
 D_A=(1-X)A,\qquad D_B=(1-X)B,
$$

$$
 F(X)=(1-X^\beta)D_B-X^c(1-X)D_A(X^\beta)
                         =(1-X)(1-X^\beta)H.
$$

These large indicator polynomials are not expanded. Every atom interval
$[l,u)$ contributes $X^l-X^u$ to its boundary, so a group containing
$k$ ordinary vertices contributes at most $4k$ raw signed terms to $F$.
Endpoints, including $P$, are reduced modulo $P$. Adjacent-atom boundary
cancellations can be left for the same grouping step; there is no need
to enumerate or first normalize their union elements.

Compute each sparse exponent, sort by exponent, and add the **signed
integer** weights in every group. If a coefficient at $v$ is nonzero,
then

$$
 F(v)=H(v)-H(v-1)-H(v-\beta)+H(v-1-\beta)\ne0.
$$

At least one of these four actual membership differences is nonzero.
Testing them therefore produces a point witness. Membership is

$$
                    H(v)=\mathbf1_B(v)
                       -\mathbf1_A\bigl(\beta^{-1}(v-c)\bmod P\bigr).
$$

Use a binary search in the original ordered atom list and the current
component labels to perform each test. An equivalent implementation can
apply the actual physical inverse scale and then convert back to odd
index. No interval-point enumeration is required.

If every coefficient of $F$ is zero, the integer mixed-difference theorem
says that $H$ is constant: both cyclic shifts, by one and by the unit
$\beta$, have one orbit. Test $H(0)$. A zero value certifies exact set
equality; a nonzero value is already a point witness. Thus unequal
cardinalities, empty unions and the possible constant-difference case
are all handled. Equal cardinality need not be assumed for this version
of the test. A singleton index domain can be handled directly by this
same constant test.

Reducing the signed weights modulo two would be invalid: the integer
mixed-difference kernel argument uses torsion-free cancellation. The
test is exact set equality, not parity equality.

For a nonzero $H(v)$, the physical point
$z=b(2v+1)\bmod K$ belongs to exactly one of the two group unions.
Find its left and right original atom labels by applying $a^{-1}$ and
$b^{-1}$. One endpoint belongs to the selected group; the other belongs
to another group or to an outside set. This is an actual crossing edge,
not merely a failed equality assertion.

## 3. Close or merge the smallest active component

Maintain a disjoint-set structure on the $2r$ ordinary vertices and OUT.
Each unforced group is connected by retained, witnessed graph edges.
Initially single vertices satisfy this condition. Forced vertices may
be joined to OUT using the outside-count certificates above. Keep a
priority queue of unforced, unsealed groups by their number of ordinary
vertices, with a deterministic tie rule.

At each step choose a smallest active group and apply the comparison in
Section 2.

* If its two unions are equal, seal the group and record its common
  function as one intersection-basis element.
* If they differ, retain the point witness and merge the selected group
  with the group containing its other endpoint.
* If that endpoint is outside or already in OUT, merge into the forced
  sink and remove the selected group from active processing.

An equality certificate makes a group closed in the **full** incidence
graph, not just the retained witness graph. Every point of a left atom
then lies in a right atom of the same group, and conversely. Since
same-side atoms are disjoint, no other graph edge can leave it. A later
crossing witness therefore cannot hit a sealed group. Each unforced
group is connected by its retained edges, so a sealed group is exactly
one unforced connected component of the full graph.

At termination every vertex is either forced or belongs to one sealed
component. The latter common unions form the complete disjoint-support
basis of $T_aU_0\cap T_bU_0$. Their left and right atom descriptions give
the corresponding exact labelled dependency rows. The sink may combine
many disconnected forced components; none contributes a free common
function, so that identification changes no intersection basis.

## 4. Exact comparison and work bounds

Each comparison decreases the number of active groups by at least one:
a merge replaces two by one, sealing removes one, and a sink merge
removes one. Thus there are at most $2r$ comparisons.

Suppose a selected group of size $k$ merges with another active unforced
group. The other group has size at least $k$, because a smallest active
group was selected. Every atom charged to this comparison therefore
joins a group at least twice as large. An atom can be charged this way
at most $\lfloor\log_2(2r)\rfloor$ times. A seal or sink removal gives
only a final charge. For $r\ge1$, a safe bound on the sum of selected
group sizes is

$$
        \sum_{\rm comparisons} k
               \le2r\bigl(\lfloor\log_2(2r)\rfloor+2\bigr).
$$

The empty input returns the zero intersection separately. Charge
membership-list merging or traversal, priority-queue maintenance, stale
entries, and component lookup. Union by size or equivalent charged
bookkeeping preserves the usual logarithmic lookup bound.

One size-$k$ comparison has at most $4k$ terms. Their exponent arithmetic
costs $O(k(n+1)^2)$ with schoolbook arithmetic, and comparison sorting
costs $O(k\log(k+1)(n+1))$, plus index and signed-weight work. At most
four membership tests and one point-to-edge conversion are needed for a
failed comparison. Their modular products and inverses, binary searches,
and component lookups are also charged; the relative inverse is shared
across the whole pair test.

Consequently the main acquisition has the conservative bound

$$
                   O\bigl(r\log^2(r+2)\,\mathrm{poly}(n+1)\bigr).
$$

Adding the optional $O(r\,\mathrm{poly}(n))$ outside preflight preserves
that bound. The result does not hide an $r^2$ incidence-table scan.
Membership can use the immutable original interval list plus component
identifiers; a dense mask or a dense pair matrix is unnecessary.

## 5. Certificates, reuse, and scope

A certificate retains the original intervals and scales, outside counts
if used, and the ordered merge/seal history. A failed comparison stores
its actual witness point and endpoint labels. A sealed comparison stores
the current component identifier and the exact boundary-equality claim.
A verifier reconstructs its member atoms from the history, recomputes
the sparse integer coefficients and checks $H(0)=0$. It can maintain
the same smallest-active queue, so checking the selection rule need not
scan every component at every step.

There are $O(r)$ history records and $O(r)$ final atom incidences in the
intersection basis. Storing all raw sparse comparison lists is optional;
even that uses only $O(r\log(r+2))$ term incidences by the charging bound.
Either choice must charge its actual integer widths, metadata, retention
and replay work. A resource limit is inconclusive and retains its paid
prefix; it is not an equality or zero-intersection result.

The incidence pattern depends only on $\beta=b^{-1}a$. For a supplied
scale set $\mathcal A$, cache templates by the distinct ratios in
$\mathcal A^{-1}\mathcal A$. The graph-acquisition work is then

$$
 O\bigl(|\mathcal A^{-1}\mathcal A|\,r\log^2(r+2)
                   \,\mathrm{poly}(n+1)\bigr),
$$

in addition to the paid pairwise ratio computation and template lookup.
For $\mathcal A=\{g^j:0\le j<m\}$, there are at most $2m-1$ distinct
ratio labels before modular coincidences. Lifting a template's common
components into each pair's own feature labels, reducing the dependency
rows, forming Gram constraints and eliminating them remain separate
costs. This does not make the whole tensor readout linear in $m$.
The template key also includes the fixed original atom partition.
Refining that partition at a later prefix changes the problem and is
charged again unless a separate incremental-reuse proof is supplied.

The procedure computes complete **pairwise** copy intersections. It does
not certify the full joint dependency space, target readability, or a
favorable acquisition probability. Its concrete contribution is to
acquire the pairwise shared functions and their certificates in sparse
polynomial work, before any field fingerprint or dense pairwise matrix.

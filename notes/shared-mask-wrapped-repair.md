# Shared common-preimage masks admit joint wrapped repairs

The [nine/seven repair](nine-seven-baseline-dual-separation.md) extends from
one diagonal to every diagonal and same-scale polar of a supplied shared
mask family. The essential condition is an actual private wrapped copy of
each common atom, with unknown edges to the other copies and an outside
hub. These copies reproduce the **joint** packet pairing vector while
changing none of the original queries.

The result is about the named baseline plus the supplied packet families,
not the full component-alignment menu on their refined partition. It is an
ordinary arithmetic and finite-algebra proof, with no numerical execution.

## 1. Shared masks and a sufficient private-copy geometry

Let $K=2^n$, and use physical odd residues in $(0,K)$. All original source
and window masks lie in $[1,D_0]$. Their original tensor obligations are
$D_1,\ldots,D_q$; later auxiliary refinements preserve their labels and
coefficients. Use the usual full-partition baseline: symmetry and root
diagonals, all margins, singleton point stars, product-range zeros, and
the original promise and certified local-query constraints.
Before this new refinement, its full partition uses the original query
endpoints and the forced point $\{1\}$; unrelated high auxiliary cuts are
not inserted. Such cuts would require a fresh check of the private cells
and hub below.

Supply masks $W_1,\ldots,W_s$ that are unions of odd points of finitely many
intervals inside a common low interval $I\subseteq[1,T]$. Refine $I$ at all
their endpoints, including the ends of $I$, into common interval atoms
$I_\lambda$. A half-open endpoint convention may be used throughout.
Every mask is constant on an atom; write

$$
 w_\lambda=(1_{W_1}(I_\lambda),\ldots,1_{W_s}(I_\lambda))\in\mathbb F_2^s.
$$

Assume each nonempty real atom interval has length strictly greater than
$4A$. This is a sufficient width hypothesis, not a consequence of shared
endpoints. Let $\mathcal D$ be a finite set of distinct odd denominators
$d\ge3$, and put $A=\max\mathcal D$. Impose

$$
 K>AT,\qquad K/A>D_0,\qquad K\ge8A,
 \qquad d\nmid e\quad(d,e\in\mathcal D,\ d\ne e).
$$

The last condition is a divisibility antichain; pairwise coprimality is
sufficient. For one pair of distinct coprime odd multipliers $a,b\ge3$,
take $\mathcal D=\{a,b\}$. The nine/seven setting satisfies the size
conditions at $L\ge256$ with $K=4L^2$, $T<18L$, $D_0<4L$. A shared
refinement must separately satisfy its common-atom width hypothesis.

Insert the preimages of **every common-atom endpoint**, including the ends
of zero-pattern atoms, into the original full partition. This refinement
is explicitly paid even when a boundary is unnecessary to describe the
particular $W_j$ list.
For a common atom $I_\lambda$, the last wrapped piece for denominator $d$ is

$$
 F_{d,\lambda}
   =\{x\text{ odd}:dx-(d-1)K\in I_\lambda\}.
$$

It has real interval length greater than $4A/d\ge4$, hence at least two
odd points. Its points exceed $(1-1/d)K\ge2K/3>D_0$, so it is outside
every original query mask.

These last pieces are **private**: they meet no preimage for a different
denominator. Indeed, a piece of $e^{-1}I$ has rational offset $jK/e$,
$0\le j<e$. Equality $(d-1)/d=j/e$ would imply $d\mid e$, which is
excluded. Otherwise the offsets differ by at least $K/(de)$. The remaining
positive offsets, arising from $I\subseteq[1,T]$, differ by at most
$T/\min(d,e)$; the inequality $K>AT$ gives

$$
 \frac K{de}>\frac{T}{\min(d,e)}.
$$

Thus the intervals are disjoint. Within the same denominator, different
wrap bands are separated because $T<K$, and common atoms are disjoint by
construction. No original endpoint lies inside these high pieces. Each
$F_{d,\lambda}$ is therefore exactly one nonsingleton cell of the refined
full partition, belonging to denominator $d$ alone. This is derived from
the endpoints; no private-copy oracle is assumed.

## 2. The private cells have actual unknown triangle edges

Let $H$ be the last full cell, containing $K-1$. It lies outside every
preimage because $d(K-1)\bmod K=K-d>T$ for $d\le A$, using the size
conditions above. If $h_0$ is its smallest odd point, the greatest preimage
endpoint is at most $K-(K-T)/A$. Hence

$$
 K-1-h_0\ge\frac{K-T}{A}-3>2.
$$

For the strict inequality, use $T<K/A$, $A\ge3$ and $K\ge8A$ to obtain
$(K-T)/A-3>(2/3)K/A-3\ge7/3$. Original endpoints are smaller than the
last wrapped bands, so they do not alter this bound. The hub is a
nonsingleton cell outside all original queries and all supplied masks.

For distinct denominators $d,e$, let $x,y$ be the minima of
$F_{d,\lambda}$ and $F_{e,\mu}$. Both exceed $2K/3$, and each cell has
odd-extrema width at least two. Their product range consequently has width

$$
 (x+2)(y+2)-xy=2x+2y+4>8K/3>K-1.
$$

Its public range test cannot mark the pair zero. Each private-cell/hub
product range also has width greater than $(2K/3)\cdot2>K-1$. The three
vertices are distinct nonsingletons, so none of their edges is point-known
or diagonal. Therefore the actual unknown-edge graph contains the triangle

$$
 \tau_{d,\lambda;e,\mu}
   =e_{\{F_{d,\lambda},F_{e,\mu}\}}
     +e_{\{F_{e,\mu},H\}}+e_{\{H,F_{d,\lambda}\}}.
$$

It has zero incidence, and its signature on every original $D_i$ is zero:
all three vertices lie outside every original source and window. Thus it
also annihilates the original promise and any supplied local-query relation.
This is an actual baseline homogeneous vector, not a symbolic triangle on
an edge discarded by a range or point test.

## 3. All shared-mask packet columns are matched simultaneously

For each declared unordered denominator pair $\{d,e\}$, fix an orientation.
Include any or all rows generated by the shared masks:

$$
 (d^{-1}W_j)\otimes(e^{-1}W_j),
$$

$$
 (d^{-1}W_j)\otimes(e^{-1}W_\ell)
 +(d^{-1}W_\ell)\otimes(e^{-1}W_j).
$$

These are a common-scale diagonal and polar family. Their original values
are respectively the root parity for $z^2=deN\bmod K$ in $W_j$, and zero.
Retain all full-row point/root corrections. Reversed denominator orientation
has the same homogeneous unordered-edge coefficients; no arbitrary
cross-scale polar is asserted known.

For a full cell $F$ and denominator $d$, let $\lambda_d(F)$ be the common
atom containing $dF\bmod K$, when it lies in $I$, and otherwise write
$\lambda_d(F)=\bot$. The refined partition makes this label constant.
Define $w_\bot=0$. On an unknown edge $\{F,G\}$ the diagonal coefficient is

$$
 w_{\lambda_d(F),j}w_{\lambda_e(G),j}
 +w_{\lambda_d(G),j}w_{\lambda_e(F),j},
$$

and the polar coefficient is the analogous sum with the two mask indices
interchanged in each orientation. This follows by expanding the actual
ordered tensors, not by assuming a supplied row-pairing identity.

The triangle $\tau_{d,\lambda;e,\mu}$ has diagonal/polar vector

$$
 \bigl(w_{\lambda,j}w_{\mu,j},\quad
       w_{\lambda,j}w_{\mu,\ell}+w_{\lambda,\ell}w_{\mu,j}\bigr)
$$

for this denominator pair: its two hub coefficients vanish. Its vector
for every other denominator pair is zero, because its private cells belong
to denominators $d,e$ only. Thus it matches an entire shared-mask column,
including all cross polars, rather than just one selected diagonal.

Construct a linear repair map $J$ on the unknown-edge space. For each basis
edge $\{F,G\}$, and each declared denominator pair $\{d,e\}$, add

$$
 \tau_{d,\lambda_d(F);e,\lambda_e(G)}
 +\tau_{d,\lambda_d(G);e,\lambda_e(F)},
$$

omitting a term if either label is $\bot$. Sum over the declared pairs and
extend linearly. This uses at most two actual triangle terms per pair per
edge. Zero columns may use the zero vector; no triangle is required to
exist for a missing label.

Let $R$ be simultaneous pairing with all supplied packet rows, and $Q$ the
original obligation-signature map. The column calculation and the actual
triangle properties prove

$$
 RJ=R,\qquad QJ=0,\qquad BJ=0,
$$

where $B$ is unknown-edge incidence. Moreover $J$ kills every baseline
constraint in the sense that its image lies in the baseline homogeneous
space $\mathcal Z$: substituted root/point/range coordinates are untouched,
and margins, promise and local-query rows vanish as proved above.

For a single pair whose two preimage families are globally disjoint, only
one orientation can contribute per edge. This is the simpler direct match
of an edge between common labels $\lambda,\mu$ to their last-wrapped
triangle. The construction also handles overlapping low pieces by retaining
both orientations; privacy is required only of the chosen wrapped copies.

## 4. Exact preservation of the original query family

For every $z\in\mathcal Z$, the repaired vector $z+Jz$ satisfies

$$
 z+Jz\in\mathcal Z\cap\ker R,\qquad Q(z+Jz)=Qz.
$$

Therefore

$$
 Q(\mathcal Z\cap\ker R)=Q(\mathcal Z),\qquad
 R(\mathcal Z)=R(\mathcal Z\cap\ker Q).
$$

Under a valid original count-one premise and verified packet values, the
actual inverse kernel is a common affine assignment. Translating the two
homogeneous spaces by that assignment shows equality of their **entire
original-valued local solution images**. The local relation/value family,
one-hot candidates and all original local query readouts are unchanged.
This is stronger than merely finding one surviving dual.

The conclusion concerns the baseline plus the declared common-preimage
packet rows and their span. Acquiring the complete component subspace at a
scale can supply additional masks and polars not generated by the $W_j$.
The map above has not been shown to annihilate those extra rows. Nor does
it cover arbitrary transported global rows or other arithmetic primitives.

## 5. A sharper one-sided pattern criterion

There is a useful stronger unknown-edge fact. If a nonsingleton odd cell
$C$ has $\min C>K/2$, then its product-range edge to every **distinct**
nonsingleton odd cell $F$ survives the range-zero test, because

$$
 \max C\max F-\min C\min F
   \ge\min C(\max F-\min F)\ge2\min C>K.
$$

The conclusion concerns the range test, not the existence of an actual
inverse pair. Together with nonsingleton/vertex distinctness, it supplies
an unknown edge. Thus the broad last-hub span estimate above is more than
needed once a nonsingleton hub and private cells in the upper half have
been acquired.

For a single shared-mask pair, write $u(F),v(F)\in\mathbb F_2^s$ for the
two feature vectors on a full cell. Suppose there is an upper-half
nonsingleton hub $H$ outside all original query masks with $u(H)=v(H)=0$.
For every nonzero realized $u$ pattern, suppose an acquired nonsingleton
upper-half cell $C(u)$ lies outside the original query masks and satisfies

$$
                  u(C(u))=u,\qquad v(C(u))=0.
$$

Copies for the $v$ patterns are unnecessary. For an unknown edge $\{F,G\}$,
use the triangle $(C(u(F)),G,H)$ when both $u(F)$ and $v(G)$ are nonzero,
and the triangle $(C(u(G)),F,H)$ when both $u(G)$ and $v(F)$ are nonzero.
Their joint diagonal/polar pairing equals the original edge column.
Each triangle has zero original-query signature because both its copied
vertex and its hub are outside all original query masks.

The vertices of each retained triangle really are distinct: the original
endpoint has nonzero $v$, whereas both copy and hub have zero $v$; the
copy has nonzero $u$, whereas the hub has zero $u$. Both original endpoints
of an unknown edge are nonsingletons. The upper-half fact therefore proves
all three required edges are unknown. Zero terms are omitted rather than
being represented by a self-edge or a nonexistent triangle.

The hub need not have zero packet features. Center them instead:

$$
 \widetilde u(F)=u(F)+u(H),\qquad
 \widetilde v(F)=v(F)+v(H).
$$

For each diagonal/polar, its centered unordered-edge coefficient differs
from the original by a vector of the form $t_F+t_G$. This is an incidence
row, so the two pairings agree on every baseline cycle. Equivalently, the
actual triangle pairing is the centered cross pairing of its other two
vertices. The one-sided construction then needs high outside copies with
features $(u(F),v(H))$ for each nonzero centered $u$ pattern. The same
distinctness argument uses centered patterns.

This centered construction proves $RJz=Rz$ on the baseline homogeneous
space; it need not match every uncentered edge column. That restriction is
sufficient for the repaired-query conclusion. Arithmetic acquisition of
these pattern representatives is a separate condition, not supplied by
centering. It provides a concrete test of when one side's high replicas
already absorb all packet information.

## 6. What this says about small and large multipliers

For a fixed small coprime pair, sufficiently broad common atoms have cheap
wrapped replicas of every joint packet interaction. Merely adding more
unions of those atoms, or all their same-scale polars, cannot remove that
freedom. The same is true for several pairs when their denominators have
the proved private last bands. The repair is joint across pairs; separate
ambient rank gains cannot evade it.

Small numerical size alone does not guarantee privacy. If $d\mid e$, the
last rational offset $(d-1)/d$ coincides with an interior $e$-wrap offset.
The displayed antichain proof then fails. Particular interval offsets might
still separate those pieces, but this requires an actual endpoint check.
Conversely, narrow common atoms can be singleton or empty after preimages,
and may invalidate the unknown-edge witnesses. No universal small-multiplier
obstruction follows without the stated hypotheses.

Large multipliers or a different shared predicate design may obstruct these
replicas. The [fixed-overlay acquisition](fixed-overlay-alignment-acquisition.md)
can pay for a fixed number of modular predicates using their bit lengths,
instead of enumerating all wrap pieces. It is therefore a concrete way to
study such a different regime. Violating a sufficient repair condition does
not itself prove useful progress; the full original-query image or a
target-directed certificate must still be acquired and checked.

All original and preimage endpoints, membership vectors, root constants,
triangle indices and proof combinations are paid when this is used as a
certificate. For explicitly small denominators there are polynomially many
pieces in their numerical sizes and the shared endpoint count. The proof
does not assert that enumerating all pieces is efficient for large binary
multipliers, or authorize new numerical calls on the current protocol.

## 7. Checked finite core

[`SharedPacketLinearRepair.lean`](../formalization/Wimmelbilder/SharedPacketLinearRepair.lean)
checks the actual finite column-sum construction, simultaneous packet/query
matching, homogeneous and affine query-image preservation, optional genuine
triangle edge tests and cut cancellation, and the endpoint-product inequality
used for upper-half cells. Its
[scope note](shared-packet-linear-repair-formalization.md) distinguishes the
single optional-triangle specialization from the generic columns, which may
be sums of several triangles as above.

The thirteen-statement target and unchanged registered umbrella passed in
session `77664`. The modular placement, private-band and pattern arguments,
centered feature expansion, acquisition costs and full application to the
named baseline remain ordinary proofs in this note. No broader alignment
menu or arithmetic progress law follows from the checked linear identities.

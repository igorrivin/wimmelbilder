# Coarse graphs and phase conditions for paired selectors

This ordinary refinement of the [half-turn boundary construction](half-turn-kernel-boundary-catalogue.md)
identifies the complete alignment domains from fixed coarse graphs and
phase-dependent edge parities. It sharpens the fixed candidate bound to
$8e^2$. It does not prove that a readable phase exists.

## 1. The exact two-sheet graph

Let $K=2^n$, $n\ge3$, and $P=K/2$. Write $\pi$ for reduction from odd
residues modulo $K$ to odd residues modulo $P$. The paired cells have the
form $C_i=\pi^{-1}J_i$, where $J_1,\ldots,J_e$ form a full interval
partition modulo $P$. Let $F$ be any complement selector for the
half-turn $\tau x=x+P$. The actual fine atoms are

$$
                         A_{i,b}=\{x\in C_i:F(x)=b\},\qquad b\in\mathbf F_2.
$$

Fix an odd scale $\gamma$ and let $\bar\gamma$ be its reduction modulo
$P$. The coarse bipartite overlap graph has left and right vertices
$i_L,j_R$ and an edge when

$$
                         \bar\gamma J_i\cap J_j\ne\varnothing.
$$

For a quotient point $y$, choose either lift $x$ and put

$$
                    \delta_\gamma(y)=F(\gamma x)+F(x)\in\mathbf F_2.
$$

This is independent of the lift, since both terms change by one under
$x\mapsto\tau x$. Each coarse edge has the one or two labels attained
by $\delta_\gamma(y)$ at its actual overlap points. A label $\delta$
creates exactly the two fine edges

$$
                         (i,b)_L\sim(j,b+\delta)_R,
                         \qquad b\in\mathbf F_2.
$$

Both edges are realized by the two lifts of a witnessing quotient point.
Conversely every fine edge arises in this way. Thus this labelled
two-sheet graph is the actual full fine overlap graph, not a subgraph
obtained from sampled witnesses.

On a connected coarse component, call the labels consistent when there
are vertex values $p_v\in\mathbf F_2$ with

$$
                              \delta=p_v+p_w
$$

for every labelled edge $vw$. Equivalently, no coarse edge has both
labels and every closed walk has label sum zero. A spanning-tree
propagation tests this criterion exactly.

If it is consistent, the fine graph has exactly two connected components
over that coarse component, distinguished by the invariant $b+p_v$.
Every path lifts, so each of these two sets is connected. If it is
inconsistent, a closed walk with odd label sum joins the two sheets at
one vertex; lifted coarse paths then join all sheets, giving one fine
component. This proves both directions of the classification.

For a consistent component with coarse source and target unions $C_L,C_R$,
the two aligned masks choose one point from each half-turn pair of
$C_L,C_R$, with orientations specified by the potentials. In the
inconsistent case the single aligned component has the full periodic
legs $C_L,C_R$. These periodic legs already belong to the known periodic
subspace, though mixed polars with other, split components must still be
retained.

In particular, if the entire coarse graph is connected, the complete
fine aligned domain contains either only constants or constants and one
global complement selector. Every diagonal and polar then lies in the
known binary-kernel-span square from the half-turn note. Such a scale
cannot add information beyond that valued enrichment, for any phase.

## 2. A smaller fixed complete catalogue

Apply the existing [full interval catalogue](cell-union-alignment-closure.md)
to the $e$ coarse intervals modulo $P$. It acquires at most $4e^2$ raw
unit scales covering every nonconstant coarse aligned domain. Outside
that catalogue the coarse overlap graph is connected.

Lift each candidate to its two odd representatives modulo $K$. There
are at most $8e^2$ candidates before deduplication. Every omitted scale
has only the already valued fine-kernel menu, by the preceding section.
Thus these candidates plus the same known kernel-span square acquire
exactly the full all-scale valued span with that enrichment. This is a
structural sharpening of the sparse-collision bound; both bounds remain
valid.

The candidate list and all coarse graphs depend only on $J_i$, not on
$F$, its phase or its multiplier. Phase choices can change only the edge
labels, the split/unsplit status of fixed coarse components, and the
consistent orientation potentials. Complete fine graphs, diagonal root
values, mixed polars and the original local relation space are still
acquired and paid. The coarse reduction does not infer a target value
from a component count.

## 3. An interval base has at most one free patch cell

In the protected-patch construction, an unprotected paired cell must
lie in $I\cap\tau I$ for one original interval atom $I$. A circular
interval can meet its half-turn only when its odd-index length exceeds
half the domain. At most one atom of a disjoint partition has this
length. For that atom the intersection consists of one pair of interval
pieces. No old cut lies in the interior of $I$, and no shifted cut lies
in the interior of $\tau I$; hence their intersection contains no further
cut of the common refinement. It is exactly one paired cell. The
full-domain one-atom case gives the same conclusion.

Thus there is at most one unprotected paired cell. For the actual common
geometry whose final outside atom is $[d,K)$, with $d<P$, it is

$$
                  [d,P)\cup[d+P,K),\qquad\text{restricted to odd residues}.
$$

Every other paired cell is protected and keeps the physical-half
selector. All original query cells remain intact. The new modular
overlay freedom is confined to this one portion of the original outside
atom; it is not a new selector on the factor or cofactor query intervals.

## 4. The remaining finite arithmetic target

For a fixed-size original interval template, fix the public slope and a
fixed number of phase parameters on the free cell. For every fixed
candidate and coarse edge, its label-occurrence
flags are exact feasibility statements for the two selector values at
$x$ and $\gamma x$. Their cell-dependent linear-band descriptions have
fixed-dimensional quotient witnesses. Hence the existing phase compiler
can acquire all these flags together, including the zero flags needed
for parity consistency.

The complete coefficient menu is determined by those finite parity
conditions and the fixed baseline. Testing the original target or a
robust-hull relation pool then uses the full coefficient span; values
are acquired for the selected valid rows. No requested query is inserted
as a known row. This supplies an exact, fixed-catalogue formulation of
the readable-phase event.

What remains is to prove that some allowed outside phase makes those
relations read the original query, or to construct a query dual surviving
all such phase choices. A disconnected coarse graph is necessary for
new information beyond the kernel enrichment, but is not sufficient:
the lifted rows can still be redundant on the local target family.
Neither a progress probability nor a stopping-time bound follows from
the finite parity characterization alone.

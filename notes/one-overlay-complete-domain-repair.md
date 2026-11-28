# A complete one-overlay menu can still give no local gain

This is a conditional rejection certificate for one compact modular overlay.
Full connectivity identifies the entire aligned domain; a weaker certificate
connecting just the nonsmall vertices identifies everything it can add
modulo bounded-atom stars. An actual query-zero dual then absorbs the one
remaining coefficient row. Large scale order and a forced low return do
not by themselves defeat this repair. No numerical test or uniform
connectivity claim is reported here.

The prospective certificate can be acquired using one-overlay counts and
explicit spanning-tree edges. It does not require computing every
two-overlay overlap. Failure to obtain the certificate within a declared
budget is inconclusive.

## 1. The partition and the two forced graph blocks

Let $K=2^n\ge32$ and let $\Omega$ be its physical odd residues. Supply a
full interval base partition with a point cell $\{1\}$ and last cell

$$
 H=\{x\in\Omega:x>D_0\},\qquad D_0<K/4\text{ odd}.
$$

Every original safe source and cofactor mask lies in the low domain
$L_0=\Omega\setminus H$. Let $W\subseteq L_0$ be a nonempty union of
base cells, choose an odd scale $\beta$, and put

$$
 F=\beta^{-1}W=\{x\in\Omega:\beta x\bmod K\in W\}.
$$

Refine each base cell by $F$ and its complement, deleting empty atoms.
Write $\mathcal P$ for this actual full partition and $U$ for the span of
its atom indicators. Both $F$ and $W$ belong to $U$. This construction
also applies when the base was first refined to make a supplied interval
$W$ a cell union; those additional endpoints must be paid.

Use $T_\beta f(y)=f(\beta^{-1}y)$ and
$D_\beta=\{f\in U:T_\beta f\in U\}$. The complete overlap graph has a
left and a right copy of every atom, with an edge from $A$ to $B$ exactly
when some $x\in A$ satisfies $\beta x\bmod K\in B$.
Every edge obeys

$$
       \mathbf1_F(A)=\mathbf1_W(B).
$$

Thus it lies in one of the two forced blocks

$$
 \mathcal G_\varepsilon:
 \{A\text{ on the left}:\mathbf1_F(A)=\varepsilon\}
 \cup
 \{B\text{ on the right}:\mathbf1_W(B)=\varepsilon\},
 \qquad \varepsilon\in\{0,1\}.
$$

Assume each block is connected. They are both nonempty because $W$ and
its complement are nonempty and multiplication is bijective. The standard
component characterization of aligned cell unions now gives the exact
domains and images

$$
 D_\beta=\langle\mathbf1,\mathbf1_F\rangle,
 \qquad T_\beta D_\beta=\langle\mathbf1,\mathbf1_W\rangle,
 \qquad D_{\beta^{-1}}=\langle\mathbf1,\mathbf1_W\rangle.
$$

This is a hypothesis about the complete graph, not merely about one
sampled edge or the existence of the particular aligned packet $F\mapsto W$.

## 2. Only one row remains after margins and symmetry

Suppose the valued baseline includes all whole-leg margins, ordinary
symmetry and identity-scale atom root diagonals. For
$f=a\mathbf1+b\mathbf1_F$ with $a,b\in\mathbb F_2$,

$$
 f\otimes T_\beta f
 =a\,\mathbf1\otimes\mathbf1
   +b\,\mathbf1_F\otimes\mathbf1_W
   +ab(\mathbf1\otimes\mathbf1_W+\mathbf1_F\otimes\mathbf1).
$$

The first and last terms are margins. All same-scale polars are multiples
of the last parenthesized row. The inverse-scale packet is the transpose,
which differs only by an ordinary symmetry row. Consequently the complete
diagonal/polar menus at $\beta$ and $\beta^{-1}$ add, modulo the baseline,
at most the single row

$$
                         R=\mathbf1_F\otimes\mathbf1_W.
$$

Its actual value can be acquired from the usual scale-$\beta$ root sum.
The statement concerns the full menu at these two scales; it is stronger
than a statement about testing just one selected packet. Other scales or
additional overlays are not included automatically.

## 3. An outside triangle repairs that row

Fix $c\ge1$. Include in the baseline all whole-atom stars of atoms of size
at most $c$, inherited base product-range zeros, and any previously valued
coefficient rows supported in $L_0\times L_0$. The original safe query
family has this same low support. If every actual atom contained in $W$
has size at most $c$, then $R$ is already a sum of known whole-atom star
rows. It supplies no new information, without any outside-size condition.

Otherwise assume the two actual outside atoms have

$$
                         |H\cap F|>c,\qquad |H\setminus F|>c.
$$

Call them $C_1$ and $C_0$, and choose an actual atom $G\subseteq W$ with
$|G|>c$. On the
actual atom coordinates, let $Z$ be the undirected triangle on
$C_1,G,C_0$: its six off-diagonal matrix entries are one and all other
entries are zero. These are three distinct atoms. Then

$$
                         \langle R,Z\rangle=1.
$$

Only the $C_1$-to-$G$ orientation contributes. The triangle has even
degree, zero diagonal and symmetric entries, so it annihilates every
margin, identity-scale atom diagonal and ordinary symmetry row. None of
its vertices is a small atom, so all bounded-atom stars vanish on it.
Every edge has an outside endpoint, so every original query and every
retained low-supported valued row has pairing zero.

No inherited base zero removes a triangle edge. The parent cell $H$ has
odd-extrema width $K-D_0-3$. The parent of $G$ has least odd point at least
three, because the only base cell containing one is $\{1\}$ and $G$ is
nonsmall. Each relevant parent product interval therefore has width at
least

$$
                         3(K-D_0-3)>K-1.
$$

It contains every residue modulo $K$, so its product-range test cannot
certify zero. The same applies to $H\times H$. This argument uses
**inherited base zeros**. Newly acquired product-range zeros on refined
atoms, or other global valued rows, require a new pairing check.

Let $V_0$ be the complete baseline coefficient span and let $Q$ be the
span of the original query family. We have $Z\perp V_0$, $Z\perp Q$ and
$\langle R,Z\rangle=1$. Therefore

$$
                    Q\cap(V_0+\langle R\rangle)=Q\cap V_0.
$$

Indeed, pairing $q=v+aR$ with $Z$ forces $a=0$. Together with Section 2,
this proves that the complete $\{\beta,\beta^{-1}\}$ alignment menu adds
no local relation. Under the true promise, the actual inverse kernel
supplies a common affine assignment, so relation values and one-hot
candidate fibers also remain unchanged. This is not a claim that the
ambient row is redundant: in the nonsmall-$G$ case it is independent of
the baseline but has no new local consequence.

This proof preserves any earlier low-supported local equations. It does
not discard them or substitute an unconditioned count-one baseline.

## 4. Connecting nonsmall vertices is sufficient modulo stars

The full-connectivity assumption can be weakened. Let $S\subseteq U$ be
the span of the actual atom indicators whose sizes are at most $c$, and
work modulo the known star coefficient space

$$
                         J=S\otimes U+U\otimes S.
$$

In each forced block, require only that **all nonsmall side-labelled
vertices lie in one actual connected component**. A witnessed connected
subgraph containing those vertices is sufficient; small vertices can be
used as intermediate vertices. A block with no nonsmall vertex imposes no
connectivity requirement.

For a true overlap component $C$, denote its left and right unions by
$L_C$ and $R_C$, so $T_\beta\mathbf1_{L_C}=\mathbf1_{R_C}$.
In a block containing nonsmall vertices, choose its distinguished component
$C_\varepsilon$. Every other component in that block has both legs in
$S$. Hence its diagonal and every same-scale polar involving it lie in
$J$. The distinguished component differs from the whole forced block only
on small atoms, in both legs. Therefore, modulo $J$,

$$
 \mathbf1_{L_{C_1}}\equiv\mathbf1_F,\quad
 \mathbf1_{R_{C_1}}\equiv\mathbf1_W,\qquad
 \mathbf1_{L_{C_0}}\equiv\mathbf1+\mathbf1_F,\quad
 \mathbf1_{R_{C_0}}\equiv\mathbf1+\mathbf1_W.
$$

Here congruences of individual legs mean equality modulo $S$; they imply
the displayed tensor reductions modulo $J$. When an entire block is
small, its whole left and right unions are in $S$, and all its contributions
vanish without choosing a distinguished component.

Expanding diagonals and polars in the complete component basis now leaves
only the two distinguished diagonals and their mutual polar. These reduce
to $R$, $R$ plus margins, and a margin, respectively. The inverse graph
swaps the two legs, so ordinary symmetry handles its rows as before.
Consequently the **complete** two-scale menu still adds at most $R$ modulo
stars, margins and symmetry. The outside-triangle argument in Section 3
therefore proves the same local no-gain conclusion under this weaker
connectivity condition. The exact domain $D_\beta$ may now have dimension
larger than two; no claim to the contrary is needed.

Only atom cardinalities and actual graph edges are needed to certify this
coefficient conclusion. In particular, proving an atom small does not
require enumerating its points. The homogeneous rejection witness avoids
all small atoms. Acquiring their numerical star values for a positive
readout remains a separate paid operation; this certificate does not report
those values or a target answer.

## 5. A bounded certificate route requiring only one-overlay counts

This suggests a prospective rejection filter, not a newly executed
protocol. In odd-index coordinates $x=2u+1$, put $P=K/2$ and

$$
              b_\beta=(\beta-1)/2,\qquad
              \beta x\bmod K=2((\beta u+b_\beta)\bmod P)+1.
$$

For each base interval $I$, the atom $I\cap F$ is a disjoint union of
conditions

$$
 u\in I,\qquad \ell\le\beta u+b_\beta-Pt<r,
$$

one for each interval $[\ell,r)$ of $W$; the complement uses the disjoint
intervals of $\Omega\setminus W$. These are two-dimensional bounded
counting problems, also accessible through exact modular floor sums.
Count all atoms and acquire their nonemptiness and sizes. The same count
with a clipped source interval permits exact rank selection inside any
atom. Every such operation, inverse and emitted certificate is paid.

An actual sampled or rank-selected point $x$ certifies one graph edge by
recording its two atom memberships and $y=\beta x\bmod K$. One may also
select $y$ on the right and use $x=\beta^{-1}y$. A cheaper prospective
search draws bounded-bit ranks directly in the supplied base intervals and
in $W$, maps them to physical points, and records their actual atom labels.
It need not rank-select inside each possibly complicated overlay atom.
The first point of a prescribed low return can be included explicitly.

Retain a forest of witnessed edges. If each forced block's nonsmall
vertices lie in one witnessed component, Section 4 certifies completeness
modulo stars. If all its vertices are connected, the stronger exact-domain
statement in Section 1 also applies. A forest on the two side-labelled
copies has at most $2E-2$ edges across the two blocks. Both checks avoid
counting all possible graph overlaps. Atom counts and size flags must still
cover the entire partition; missing an unobserved nonsmall vertex would
invalidate the certificate.

If the counts also certify the two outside sizes above, Section 3 either
finds a nonsmall $W$ atom and emits its triangle, or expresses $R$ through
small-atom stars. The rejection conclusion is exact once these finite
certificates have been acquired. No bound on how many sampled edges are
needed to connect all required vertices is asserted. A thin bridge,
disconnected nonsmall vertices, exhausted budget or missing size condition
is an inconclusive outcome, not evidence of gain. A disconnected component
containing only small vertices is permitted by Section 4.

The [targeted large-order proposal](targeted-large-order-scale-sampling.md)
can supply $\beta$ and an initial low edge. Its return and root-bearing
properties do not certify block connectivity or invalidate the triangle.
A future finite protocol must fix its inputs, scales or seed law, rank
draws, budgets and all-outcome retention before making calls. Genuine wide
fixtures can use this certificate route without enumerating their unit
domains; no such wide result is reported here.

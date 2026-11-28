# A known half-turn kernel and sparse overlay boundaries

This ordinary extension of the [common-boundary catalogue](overlay-boundaries-and-emergent-directions.md)
uses a kernel whose binary span has a known pairing of rank at most two.
It also gives a concrete compact-overlay family with sparse common
boundaries. It reports no numerical test and does not establish a general
prefix-progress law.

## 1. An integer kernel with known binary pairings

Let $K=2^n$, $n\ge3$, and work on the physical odd residues modulo $K$.
Write $\tau x=x+K/2$ and use the same letter for its action on functions.
All circular operators in this section have integer coefficients. Put

$$
 D(X)=(1-X^2)(1+X^{K/2}).
$$

For an integer-valued function $f$, let $q=f+\tau f$. Translation by two
is transitive on the odd residues, so

$$
                    Df=0\quad\Longleftrightarrow\quad q\text{ is constant}.
$$

An odd multiplicative scale commutes with $\tau$. Consequently this
kernel is scale-invariant. It is also the kernel of $D(X^\gamma)$ and of
$D(X^\gamma)D(X)$ for every odd $\gamma$. Indeed the latter product is

$$
             2(1-X^{2\gamma})(1-X^2)q.
$$

The two differences on the odd-index circle have unit directions. Their
integer product kernel consists exactly of constants, by the integer
difference argument in the linked note. Division by two here is valid
over the integers, not over $\mathbb F_2$.

Let $U$ be the binary function space of a full partition into nonempty
atoms. The binary masks in the rational kernel are precisely $0$, $1$,
and the complement selectors

$$
                           f(x)+f(\tau x)=1
$$

where this displayed sum is an integer sum. This collection of masks
need not be a binary linear space. Its actual binary span can nevertheless
be acquired exactly.

Make the graph on atoms with an edge whenever an atom meets the
half-turn of another atom. Its components give a basis of
$W=U\cap\mathrm{Fix}(\tau)$. A complement selector in $U$ exists exactly
when this graph is bipartite, including the prohibition of loops. A
two-coloring then gives one selector $f_0$, and all selectors are
$f_0+w$ with $w\in W$, using binary addition. Thus the binary kernel span
is $W+\langle f_0\rangle$ when a selector exists, and is just
$\langle1\rangle$ otherwise. Graph acquisition uses actual overlap
counts; it does not enumerate the half-turn orbits.

For odd $N$, the reciprocal map $x\mapsto Nx^{-1}$ commutes with
$\tau$. Pairing the two points in each half-turn orbit gives

$$
 \kappa_N(w,h)=0,\qquad
 \kappa_N(w,f_0)=\frac{|\mathrm{supp}(w)|}{2}\bmod2,
 \qquad w,h\in W.
$$

Ordinary symmetry gives the reversed mixed value. The remaining diagonal
is

$$
               \kappa_N(f_0,f_0)=\sum_{x^2=N\bmod K}f_0(x).
$$

In fact this diagonal is always zero here. For $n\ge3$ the odd dyadic
square-root set has either zero or four members. The half-turn pairs
those roots, and $f_0$ selects one member of each pair, so the displayed
sum is zero modulo two. No root query is needed for this kernel value.

Hence the whole kernel-span square has known values acquired from
component counts. In a basis of $W$ followed by $f_0$, its matrix is

$$
                       \begin{pmatrix}0&\ell\\\ell^T&0\end{pmatrix},
$$

whose rank is at most two. If no selector exists, the actual kernel
span is constant and its square has value zero. The larger zero family
$W\otimes W$ may also be added explicitly in that case.

## 2. Complete scale acquisition with the known kernel retained

Suppose the exact sparse integer boundaries $S_i=D1_{A_i}$ have been
acquired for all atoms, with support union $S$ of size $b$. The support
$T$ of $D$ has four even exponents, while $S$ has only odd exponents.
If an aligned atom union $A\mapsto B=\gamma A$ lies outside the rational
kernel, the shared-kernel property makes both sides of

$$
                    D(X)S_A(X^\gamma)=D(X^\gamma)S_B(X)
$$

nonzero. A surviving coefficient supplies a cross-collision, and hence

$$
                  \gamma=(s'-t)(s-t')^{-1}\pmod K,
                  \qquad s,s'\in S,\quad t,t'\in T.
$$

There are at most $16b^2$ such candidates. Any omitted scale has every
binary aligned mask in the rational kernel. Both legs of every omitted
diagonal or polar therefore lie in the acquired binary kernel span.
Add that span's square with the values from the preceding section.
Candidate menus plus this valued enrichment then equal the all-scale
menus plus the same enrichment, in both coefficient span and values.
Original query tensors are unchanged; the kernel has not been projected
away.

Boundary acquisition, component/coloring acquisition, counts, roots for
the selected nonkernel rows,
candidate inverses, overlap graphs, row constants and elimination are
all paid. Sparse boundaries alone are not an acquisition algorithm.

## 3. A concrete large-multiplier family

Let $C_1,\ldots,C_e$ be a full partition into nonempty half-turn-invariant
cells with acquired sparse ordinary boundaries $(1-X^2)1_{C_i}$. Let
$F$ be any complement selector, and refine to the $2e$ atoms

$$
                  A_{i,1}=C_i\cap F,\qquad A_{i,0}=C_i\cap F^c.
$$

Every atom is nonempty, since $F$ chooses one point from each half-turn
pair of $C_i$. Moreover

$$
 (1+\tau)1_{A_{i,1}}=(1+\tau)1_{A_{i,0}}=1_{C_i},
 \qquad
 D1_{A_{i,1}}=D1_{A_{i,0}}=(1-X^2)1_{C_i}.
$$

Thus the common boundary size is independent of the complexity or
numerical multiplier of $F$. For example,

$$
                   F=\{x:(a x+b)\bmod K<K/2\},\qquad a\text{ odd},
$$

is a complement selector for every offset $b$. If each $C_i$ is a union
of a fixed number of intervals, the boundary union has $b=O(e)$ points.
The actual overlap graphs for this one-overlay family are acquired by
the fixed-dimensional counting reduction, so all-scale acquisition is
polynomial in $n,e$, with every operation charged. No numerical bound
on $a$ is needed beyond its input bit length.

An arbitrary global selector need not preserve a specified low-prefix
mask. The following patch supplies exact preservation without adding a
second overlay predicate to each cell.

## 4. Patch the selector to preserve the full original interval partition

Start with the actual full circular interval partition $\Pi_0$ into $E$
nonempty odd-index intervals, including the cut at zero. Refine its cuts
by their half-turn translates. There are at most $2E$ resulting interval
cells. The cuts include the physical half boundary, so the cells can be
paired as $J_i,\tau J_i$, with $J_i$ in the lower physical half. Put
$C_i=J_i\cup\tau J_i$. These give at most $E$ half-turn-invariant paired
cells, each with at most four ordinary boundary points.

Each of the two pieces of $C_i$ lies in a definite original atom. If the
two original atoms differ, mark $C_i$ protected. On protected cells set
$F$ equal to the physical lower-half selector $H$. On each remaining
cell use a supplied affine modular half-selector, for example the same
$G_{a,b}$ from the preceding section. Because the patch cells are
half-turn-invariant and both choices are complement selectors, the
patched $F$ is a complement selector on the entire domain.

This new atom partition refines $\Pi_0$ itself. On a protected cell its
two atoms are exactly $J_i$ and $\tau J_i$, each inside an original atom.
On an unprotected cell both pieces already lie in the same original
atom, so every subset of $C_i$ lies in that atom. Thus all original
functions, safe queries and valued rows are retained. The complete old
alignment family also lifts by the diagonal/polar refinement identity;
there is no replacement of a requested prefix by a different mask.

The new atom count is at most $2E$, even if its atoms have many physical
runs. Every boundary is still

$$
                         D1_{A_{i,j}}=(1-X^2)1_{C_i}.
$$

Consequently the boundary union has at most $4E$ points, and the complete
nonkernel candidate catalogue has at most $256E^2$ entries before
deduplication. It depends only on the original interval cuts, not on the
overlay's multiplier or phase. The half-turn graph of these new atoms
is already the collection of pairs $A_{i,0},A_{i,1}$; its periodic basis
is $1_{C_i}$ and its complement selector is the patched $F$.

For acquisition, each atom is a union of at most two interval pieces,
each subject to at most one affine modular band. Different cells may
use different supplied slopes: this is a cell-dependent predicate, not
an intersection of $E$ predicates. Every transformed atom-pair overlap
therefore remains a sum of a fixed number of fixed-dimensional counts.
Counts, roots, the entire candidate graph family and valued elimination
have polynomial paid work in $n,E$ and the coefficient input lengths.
There need be no bound on the numerical multiplier.

This gives polynomial complete all-scale acquisition for a public family
of refinements that preserves the original interval readout. A large
original outside atom can contain both halves of some $C_i$, allowing
nonconstant overlay patches there. If there are no unprotected cells,
the construction simply makes the interval refinement and supplies no
new overlay freedom.

For a fixed-size original template, fix the slopes and allow one, or a
fixed number, of global phase parameters on unprotected cells. The
candidate scale list remains fixed. The existing endpoint-seed compiler
then applies to the cell-dependent linear-band description, with the
same bounded witness-dimension argument. This restores compatibility
between phase compilation and a complete scale list for this particular
family. Its structurally readable seed set can still be empty; neither
nonemptiness nor a useful progress rate follows from acquisition alone.

This is a single-stage refinement of an interval base. It does not assert
closure under retaining arbitrarily many earlier overlay predicates.
Likewise, inserting an unrestricted second selector can destroy the
cancellation identity. Retained old overlay rows require an explicit
embedding or a separately charged reconstruction argument.

The [paired-selector finite core](paired-selector-refinement-formalization.md)
checks the constructed patch, actual old-label reconstruction, integer
indicator/boundary identity and exact occupied-label count. The physical
cut construction, kernel values and catalogue costs above remain ordinary.
The separate [coarse-graph analysis](paired-selector-coarse-alignment.md)
sharpens the phase-independent catalogue to $8e^2$ candidates and gives
the exact parity condition for each coarse component to split.

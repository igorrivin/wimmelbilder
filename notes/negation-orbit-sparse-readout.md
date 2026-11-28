# Sparse elimination for the negation-augmented grid menu

The negation extension admits a complete sparse parameterization for its
stated finite equation menu. Dense elimination of the projected system in
[negation-orbit-extension.md](negation-orbit-extension.md) is unnecessary.
Each nontrivial reflection orbit of distinct half-turn-orbit pairs supplies
one free bit unless a product-span exclusion fixes a phase. Self-reflected
pairs are fixed by masked roots. The apparent lower-width feedback from
opposite exclusions is already implied by the fully negation-closed lower
menu.

This is an ordinary proof and proposed algorithm, with no numerical run
or change to the frozen baseline implementation. The menu is exactly the
baseline menu plus simultaneous negation and the reflected-cell root
constants described below. No singleton inverse evaluator, arbitrary scale
alignment, new endpoint cuts or source-specific equations are added.

## 1. Exact menu and reflection orbits

Fix odd $N$. At width $k\ge2$, put $M=2^k=2H$. Use full common grids
on both axes, closed under half-turn and negation, with lower grids
refining every upper projection. For lower-half cells write
$\tau A=H-A$. Reflection permutes these cells and has at most one fixed
cell: any invariant consecutive interval contains the middle of the
lower half, so two such cells cannot be disjoint.

The baseline menu contains transposition, half-turn/phase transport,
full rows and columns, diagonal roots, endpoint-span product zeros, and
complementary lifts. Add simultaneous negation for both phases and the
two reflected-mask root constants for each $B=\tau A$, including a
self-reflected cell if one occurs. These constants are acquired from
roots of $H-N$ and $-N$ in $A$; their compatibility with existing
diagonal constants is an actual arithmetic identity.

For each unordered distinct pair $P=\{A,B\}$, let

$$
 a_P=K_M(N;A,B),\qquad b_P=K_M(N+H;A,B),\qquad a_P+b_P=L_P.
$$

The lower expression $L_P$ includes every cell in the projected refined
rectangle. Reflection maps $P$ to $P'=\{\tau A,\tau B\}$ and imposes
$a_P=a_{P'}$, $b_P=b_{P'}$. The completed lower negation menu implies
$L_P=L_{P'}$ by summing its cell identities.

For a distinct pair, $P'=P$ is equivalent to $B=\tau A$. The other
possibility would require two different individually fixed cells, which
the interval partition excludes. Thus a self-reflected distinct pair is
exactly a pair with the supplied masked-root readout. Every remaining
reflection orbit has two members.

## 2. Two reflected exclusions force a very small rectangle

Write the odd extrema of $A,B$ as $a_0,a_1,b_0,b_1$ and their diameters
as $\Delta_A=a_1-a_0$, $\Delta_B=b_1-b_0$. The base and reflected
product-span widths are

$$
 W=a_1b_1-a_0b_0,
 \qquad
 W'=(H-a_0)(H-b_0)-(H-a_1)(H-b_1).
$$

They satisfy the exact relation

$$
                         W+W'=H(\Delta_A+\Delta_B).
$$

A span with odd endpoints and width at least $M-2$ contains every odd
residue class modulo $M$. Therefore excluding even one odd target class
requires $W\le M-4$, and likewise for $W'$. If both rectangles have
some phase exclusion, then

$$
 H(\Delta_A+\Delta_B)\le4H-8<4H.
$$

The diameters are nonnegative even integers. Hence
$\Delta_A+\Delta_B\le2$. One cell is a singleton and the other is
either a singleton or two consecutive odd points. This argument applies
already at $M=4$; at that width there is only one lower-half odd point
and no distinct pair requiring the case below.

## 3. Opposite excluded phases add no new lower relation

Suppose phase zero is excluded for $P$ and phase one for $P'$. Reverse
the phase names if necessary for the other case. The new equalities seem
to require $L_P=0$. If one of the two rectangles already excludes both
phases, the baseline lower-product-zero lemma supplies this relation.
Otherwise Section 2 applies.

If both cells are singletons, reflection preserves their product modulo
$M$. Exclusion of the two opposite targets therefore excludes their
product modulo $H$. Every lower singleton cell is directly product-zero.

For the remaining case write $A=\{a\}$ and $B=\{b,b+2\}$, after
transposition if needed. Their product span is

$$
                         [ab,a(b+2)].
$$

The reflected product span starts at $(H-a)(H-b-2)$ and ends at
$(H-a)(H-b)$. Its endpoint residues modulo $M$ are respectively
$a(b+2)$ and $ab$. Here oddness of $a,b$ and evenness of $H$ make the
discarded multiples of $H$ even. In particular both endpoint product
classes belong to both top spans. The two opposite exclusions imply

$$
               ab\not\equiv N\pmod H,
               \qquad a(b+2)\not\equiv N\pmod H.
$$

Now use the actual refined grid at modulus $H$. The singleton axis stays
a singleton. The two-point axis either splits into its two singleton
cells or remains one two-point cell. In the first case both lower
entries are directly product-excluded by the displayed noncongruences.

In the second case the cell cannot cross the lower half boundary, which
is a grid cut. Move each axis to its lower-half representative by the
existing half-turn transport, changing the phase target when one axis
moves. Write the representatives as $\{a_*\}$ and
$\{b_*,b_*+2\}$, and put $Q=H/2$. Then $0<a_*<Q$ and the two odd
points lie in $[0,Q)$. These representative cells are distinct: if the
singleton's half-turn partner lay inside the two-point cell, the common
grid would already have split that cell.

At modulus $H=2Q$, the representative product span has length $2a_*$.
Its lower-half reflection has length $2(Q-a_*)=H-2a_*$. Its endpoints
are the same two residues in reverse order. Thus their cyclic spans are
complementary arcs whose only common residues are their endpoints.
The transported target is neither endpoint, because half-turn transport
preserves the endpoint congruences. One of these two spans excludes it.
The lower product-zero equation and lower simultaneous-negation identity
therefore force the desired entry to zero.

At modulus two there is just one odd residue. At modulus four any
two-point odd mask crosses the required half boundary and splits into
singletons. Thus the unsplit complementary-arc case only arises where
$Q$ is even, as required by its endpoint calculation. No unhandled
small-width case remains.

This proves $L_P=0$ inside the fully augmented lower menu. It also
explains the feedback example in the earlier note: that relation is new
relative to the lower *baseline*, but redundant after the lower negation
extension is completed. The proof uses at most two refined lower cells
in this exceptional case, not an uncharged scan of a large rectangle.

## 4. Root constants are compatible with all refined lower equations

A separate compatibility is needed for the self-reflected pairs. Suppose
$B=\tau A$. Their prescribed values are

$$
 r_0=\#\{a\in A:a^2\equiv H-N\pmod M\}\pmod2,
 \qquad
 r_1=\#\{a\in A:a^2\equiv-N\pmod M\}\pmod2.
$$

Their sum counts precisely the roots of $a^2\equiv-N\pmod H$ in the
projected mask $A$, since the two top target classes partition that lower
congruence and the projection of $A$ is injective. The projected target
mask is $-A$ modulo $H$.

The lower menu already implies the masked-negative-root identity for
any union $U$ of its cells, not just for one cell. Indeed, write
$U=\bigsqcup_i C_i$ and consider the entries

$$
                         q_{ij}=K_H(N;C_i,-C_j).
$$

Simultaneous negation followed by transposition gives $q_{ij}=q_{ji}$.
In characteristic two, the off-diagonal terms in $\sum_{i,j}q_{ij}$
cancel. Each diagonal is the supplied negative-mask root parity in
$C_i$, using half-turn transport and the reflected-cell root row. This
includes cells whose reflection is itself: their compatible constants
are part of the stated menu. The remaining root counts sum to the roots
in $U$. Consequently $L_P=r_0+r_1$ follows from the lower menu even
when $A$ has many refined subcells.

Existing orbit-diagonal root values are also compatible with reflection:
multiplying a root by the involutive scale $H-1$ preserves its square
and maps its cell to the reflected cell. Their ordinary complementary
lift compatibility is unchanged. Every product exclusion agrees with
the assigned roots, since a root supplies an actual product in that span.
These statements are exact root identities, not an enumeration of all
points in the cells.

## 5. Complete upward parameterization

Begin at width one, where the sole odd inverse-cell value is one. Assume
the full lower menu has been parameterized. At the next width:

1. Assign the original orbit diagonals from their roots. Assign each
   self-reflected distinct pair from the two reflected-root constants.
2. For a two-member reflection orbit $\{P,P'\}$, combine the base
   product-zero flags from both members, separately for the two phases.
3. If neither phase has any exclusion, introduce one fresh independent
   bit $z$ and assign $a_P=a_{P'}=z$,
   $b_P=b_{P'}=z+L_P$.
4. If only phase zero is excluded, assign both phase-zero values zero
   and both phase-one values $L_P$. If only phase one is excluded,
   exchange these assignments.
5. If both phase flags occur, assign all four values zero. The baseline
   double-exclusion lemma or Section 3 already proves $L_P=0$ below.

Reconstruct all other full-grid entries by transpose and half-turn
transport. Reflection is satisfied by construction. Sections 3 and 4
prove that none of the forced cases imposes an extra lower constraint.
Full rows and columns follow from lower rows exactly as in the baseline
proof: each target orbit contributes $a_P+b_P=L_P$. Root and product
equations are satisfied as above.

Thus every assignment of the newly introduced bits extends every lower
formal solution, and every formal solution is obtained by reading those
bits at its unexcluded two-member reflection orbits. This is a bijective
parameterization of the **entire stated augmented menu**. Its free bits
are independent across widths. It does not assert that every such formal
solution is an arithmetic inverse permutation.

The width-two case has one lower-half representative, so only the
diagonal/root rules apply. At width three the same construction applies;
there can be no problematic unsplit two-point lower cell. Small roots
are acquired directly, before using the usual four-root bound at larger
widths.

## 6. Sparse output compilation and cost

Process the requested coefficient vectors from the top downward. In a
two-member reflection orbit, gather the two phase coefficients from both
members into $\alpha,\beta$. Its contribution is

$$
                        \alpha a+\beta b.
$$

When unexcluded, rewrite it as $(\alpha+\beta)z+\beta L_P$.
When a phase is excluded use the corresponding forced value. For a
self-reflected pair or a diagonal, use its root constants. Push each
remaining lower coefficient to the complete projected rectangle on the
refined grid. Four-corner updates and the lower prefix scan handle that
rectangle without expanding a separate symbolic expression for every
lower cell.

The result is a constant vector plus one coefficient vector per fresh
reflection-orbit parameter. An output is determined exactly when all its
free coefficients vanish. Otherwise toggling a parameter with nonzero
coefficient and reconstructing upward gives two solutions of the enlarged
formal system with different outputs. The actual base query associated
with each free parameter can also be retained, so the unresolved result
remains an exact arithmetic expression.

Let $s_k$ be the common one-dimensional cell count, $G=\sum_k s_k^2$,
$J$ the supplied interval-pair count, $q$ the output count, and $m$ the
maximum modulus width. Reflection maps the ordered lower-half cell list
in reverse order, so its cell and pair partners are available by shared
indices. Each orbit gathers only a constant number of full-grid entries.
There are $O(G+J)$ rectangle updates and $O(G)$ cell visits, as in the
baseline compiler. Endpoint closure remains $G=O(m(E+1)^2)$.

Two shared root towers, for $N$ and $-N$, supply both phases and all
new constants. Product-span tests, cut acquisition, sorting and output
vector work are charged. The baseline's conservative bound remains
applicable up to constants:

$$
 \widetilde O\bigl((G+J+1)(m+q+1)^2+m^4\bigr)
$$

bit work, plus reading unreduced input integers. A compact local
transcript has polynomial storage, for example
$\widetilde O((G+J+1)(m+q+1))$ bits. The refined-union root cancellation
uses a supplied interval range and shared reflection/root data; a fully
expanded dual coefficient vector over every original equation may cost
more and is not included in this sparse transcript bound. The small
opposite-exclusion certificate only touches the at-most-two lower cells
proved in Section 3.

This eliminates the earlier dense $O(G^3)$ fallback for the precise
augmented menu. It does not include arbitrary exact-scale alignments,
singleton evaluation added as a new rule, repeated tightening, or other
arithmetic equations. Those may strengthen the answer and must be
specified and charged separately. No implementation or general
factorization progress law is claimed here.

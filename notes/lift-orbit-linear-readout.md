# Sparse readout of the structural inverse-grid equations

The finite equation system proposed in
[shared-grid-linear-readout.md](shared-grid-linear-readout.md) has a more
specific structure than a general binary matrix. With a common grid on both
axes, closed under the physical half-turn, its exact structural equations
admit a recursive parameterization. Distinct half-turn cell orbits contribute
one free bit unless a public product-range exclusion fixes it. Complete rows,
columns, diagonal roots and higher-width exclusions introduce no additional
coupling between these free bits.

This gives a polynomial acquisition and **complete span test for this stated
finite equation menu**, without dense Gaussian elimination. It does not make
that menu complete for the actual inverse permutation. The evaluator is
proposed here; no implementation, numerical call or factor readout is reported.

## 1. Fixed grid and equation menu

Fix an odd integer $N$. At width $k\ge2$, let $M=2^k$ and $H=2^{k-1}$.
Use the common source/target grid from the earlier note, including all gaps,
the physical half boundary, and the half-turn partners of every cut. The
cells are sets of consecutive odd residues. Each cell in $[0,H)$ has a
distinct partner obtained by adding $H$; denote this pairing by $\sigma$.
Choose the lower-half cells as orbit representatives. At width one there is
only the odd residue one.

Let $n_0=N\bmod M$ and $n_1=n_0\mathbin\oplus H$. The equation menu is:

* transposition of each phase;
* half-turn/phase transport;
* the full row and column sums;
* diagonal values acquired by exact square-root membership;
* zero values when the ordinary product span of a cell contains no integer
  congruent to its phase target;
* adjacent-width complementary-lift equations, including every cell in a
  refined lower projection;
* the width-one value one.

Product exclusion here means the single endpoint-span test. It does not
include undisclosed exact counts, arbitrary new cuts, repeated quotient
tightening, or other additional equations. In particular, unrelated scaled
mask root identities, or additional source equalities not already derivable
from this menu, would enlarge it and need separate treatment.

All cells are nonempty; trim physical endpoints to their first and last odd
values before computing product spans. Lower grids refine the projection of
each upper representative. Thus an upper representative projects injectively
and becomes a consecutive union of lower cells, with fiber coefficients one.

## 2. One unordered pair of half-turn orbits

For distinct lower-half representative cells $A,B$, define

$$
 a=K_M(n_0;A,B),\qquad b=K_M(n_1;A,B).
$$

Transposition and half-turn transport identify all entries between these
two orbits with $a$ or $b$. In phase zero, the same-sheet entries are $a$
and the mixed-sheet entries are $b$; phase one exchanges them. The
complementary equation is

$$
                       a+b=L_{A,B}.
$$

where $L_{A,B}$ is the XOR of every lower base-phase cell in the projected
rectangle $A\times B$. If the lower grid refines either interval, retain
the complete rectangle of refined cells.

For supplied binary output coefficients $\alpha,\beta$, put $z=a$. Then

$$
             \alpha a+\beta b
                 =(\alpha+\beta)z+\beta L_{A,B}.
$$

The identity applies coordinatewise to output bit vectors. If $a=0$ is
known, the contribution is $\beta L_{A,B}$; if $b=0$ is known, it is
$\alpha L_{A,B}$. If neither is constrained, this contribution is
independent of the free bit exactly when $\alpha=\beta$.

[LiftOrbitReadout.lean](../formalization/Wimmelbilder/LiftOrbitReadout.lean)
checks these supplied-value identities, the two-solution toggle, and
constancy on the full two-lift fiber. It does not formalize acquiring grids,
product exclusions, root values, or the recursive parameterization below.

## 3. Shifted product exclusions add no stronger zero test

Write the positive odd extrema of $A,B$ as $a_0,a_1,b_0,b_1$, and put
$l=a_0b_0$, $u=a_1b_1$. The base product span is $[l,u]$.
Shifting $A$ by $H$ gives the product span

$$
 [l+Hb_0,u+Hb_1]\supseteq[l+Hb_0,u+Hb_0].
$$

Since $b_0$ is odd, $Hb_0\equiv H\pmod{2H}$. Thus, if the base span
contains an integer with the opposite phase target, the shifted span
contains an integer with the original phase target. Contrapositively,
**shifted-span exclusion implies corresponding base-span exclusion**.
The reverse implication is not asserted: the shifted span can be wider.
Shifting only $B$ gives the same argument with offset $Ha_0$.

For both shifts, the span contains $[l+\delta,u+\delta]$, where

$$
               \delta=H(a_0+b_0)+H^2\equiv0\pmod{2H}.
$$

Here $a_0+b_0$ is even and $H$ is even, including $k=2$. Hence a
both-shift exclusion implies base exclusion in the same phase. The argument
applies to either target and to transposed cells. Because the menu tests
**both phases of every base rectangle**, every shifted product-zero
equation is already present on the same identified variable.

Suppose now that both base phases are excluded. Their congruence classes
modulo $2H$ exhaust the class $N\bmod H$. Therefore $[l,u]$ contains no
integer congruent to $N$ modulo $H$. Every refined lower rectangle in
$A\times B$ has its product span contained in $[l,u]$, so every lower
summand of $L_{A,B}$ is itself product-excluded. The apparent extra equation
$L_{A,B}=0$ is consequently redundant. This remains true with arbitrarily
many additional lower cuts.

This is the key difference from an arbitrary system of equations $a+b=L$:
in that general system, fixing both upper values could constrain the lower
variables. For this specific product-span menu it cannot add such a new
constraint.

## 4. Diagonals, rows, and the full parameterization

For a single representative orbit $A$, both values are already fixed:

$$
 K_M(n_0;A,A)=\#\{a\in A:a^2\equiv n_0\pmod M\}\pmod2,
$$

and its mixed-sheet value equals the analogous diagonal root parity for
$n_1$. Their sum is the lower diagonal-root parity on $A$: each lower
square congruence falls into exactly one of the two upper target classes.
When $A$ is subdivided below, transposition cancels the off-diagonal lower
terms and leaves precisely the lower diagonal root sum. Any diagonal
product exclusion agrees with the root value, since a root supplies a
product in its span.

An upper row belonging to $A$ sums, for each target orbit $B$, the two
entries $a+b=L_{A,B}$. The representative target cells partition the whole
lower odd domain. Summing the lower complete rows over the cells of $A$
therefore gives $|A|\bmod2$, exactly the upper row condition. This includes
the orbit $B=A$. Transposition supplies the columns; phase and half-turn
transport supply the remaining upper rows. Thus upper rows and columns
contain no free-pair coefficient.

Proceed upward from width one. At each distinct representative pair:

1. If neither base phase is excluded, introduce a fresh, independent bit
   $z_{k,A,B}$ and set $a=z_{k,A,B}$, $b=z_{k,A,B}+L_{A,B}$.
2. If only the first phase is excluded, set $a=0$, $b=L_{A,B}$.
3. If only the second is excluded, set $a=L_{A,B}$, $b=0$.
4. If both are excluded, set both zero; Section 3 has already proved that
   the lower expression is zero.

Set orbit-diagonal entries to their root constants and reconstruct all
other entries by symmetry. Sections 3 and 4 prove that **every assignment
of the fresh bits extends to a solution of the entire stated grid system**.
Conversely, every solution is obtained this way, by reading its first
base-phase value at each unexcluded pair. The parameterization is therefore
bijective. Higher ancestors introduce their own free bits or forced values;
they cannot remove a lower free bit through this menu.

These formal grid solutions need not be inverse permutations. Actual
inverse-cell parities constitute one solution, which proves consistency.
Consequently, a free coefficient witnesses only insufficiency of these
linear identities for that output, not arithmetic ambiguity or a factoring
lower bound.

## 5. Exact output certificates without dense elimination

Process requested output coefficients from the highest width downward.
First gather all phase, transpose and half-turn copies into the coefficients
of each $a,b$. Resolve the orbit diagonals using their root values and
apply Section 2 in each distinct orbit pair. Record the coefficient of every
fresh bit, and push the remaining coefficient of $L_{A,B}$ to the lower
projected rectangle. Existing lower-width inputs are included in that same
coefficient table. At width one, accumulate the constant.

The result for each requested output is

$$
                     c+\sum_{k,A,B}\gamma_{k,A,B}z_{k,A,B}.
$$

All $\gamma$ vanish exactly when this equation menu determines the output.
The local rewriting trace supplies a dual certificate of its value. If a
coefficient is nonzero, choose that one fresh bit, keep all others fixed,
and reconstruct upward with two values of that bit. This gives two explicit
solutions of the structural equations whose requested values differ. A
verifier can replay either certificate without an inverse-cell evaluator.
Different requested outputs retain separate coefficient bits throughout;
one unresolved output does not invalidate a different resolved output.

There is also an exact compilation output when some coefficients remain:
retain the actual queries $z_{k,A,B}=K_{2^k}(N;A,B)$ with their full output
vectors, together with the accumulated root constant. This is an equivalent
arithmetic expression, even though the structural system allows more free
assignments than actual inverse counts. A subsequent separately charged
evaluator can resolve cheap remaining queries. Such evaluation acquires
additional information; the parameterization does not assert that arbitrary
free-bit assignments are arithmetically realizable.

Let $s_k$ be the number of common-grid cells at width $k$ and
$G=\sum_k s_k^2$. Let $J$ be the supplied Cartesian interval-pair count,
$q$ the number of output bits, and $m$ the maximum width. With $E$ supplied
axis endpoints, the active half-turn closure gives $G=O(m(E+1)^2)$.

There need be no exponential symbolic expansion. Each lower expression
$L_{A,B}$ is one consecutive Cartesian rectangle on the finer lower grid.
Apply its output vector by four-corner XOR updates, then perform one prefix
scan when that lower level is reached. Input rectangles use the same
overlay method. There are $O(J+G)$ rectangle updates and $O(G)$ table cells
to scan and classify. Canonical cut lookup, sorting, output-vector work,
and every endpoint arithmetic operation remain charged.

Each pair's two product-span tests use a constant number of $O(m)$-bit
multiplications/divisions. Roots for both targets at a width can be obtained
by lifting the at most four base roots at the preceding width and classifying
their two candidate lifts. Small widths are handled directly. Even doing
the two root acquisitions independently at every width remains polynomial.
A coarse bound for the above shared implementation is
$\widetilde O((G+J+1)(m+q+1)^2+m^4)$ bit work, plus reading the original
numerator and unreduced inputs. This bound permits deterministic comparison
maps; it is not an adversarial-time guarantee for unchecked Python hashes.

Retaining local table/certificate data and all free-bit output coefficients
uses polynomial space, for example
$\widetilde O((G+J+1)(m+q+1))$ bits for the direct transcript and descriptors.
A dual witness expanded into a coefficient vector over every original
equation can cost more; that optional dense expansion is not hidden inside
the sparse bound. Root computations, product tests, the common-grid
acquisition and the output overlay must be included in any actual ledger.

## 6. The next bounded milestone

The next implementation should acquire this exact equation menu and perform
the sparse substitution on a supplied finite residual family. It should
retain the equivalent free-query expression and return, separately for each
output, either a checked constant with its rewrite certificate or a nonzero
free coefficient with a reconstructible homogeneous witness. Resource caps
return no unresolved parity value.

The first declaration can use finite synthetic grids for complete algebraic
comparison with independently assembled binary equations, plus a fixed,
capped selection of already-frozen arithmetic expressions. It needs no new
origins, no new dyadic decomposition, and no terminal inverse enumeration.
Include refined lower grids, both-phase product zeros, orbit diagonals,
different output vectors and the surviving four-edge toggle. Compare exact
row-span determination on the bounded controls, not only evaluated answers.

For the arithmetic inputs, record grid acquisition work, number of free
orbit pairs, which pairs are killed by product exclusions, and each output's
nonzero free coefficients. The current one-pass post-grid product stage
may supply useful clipped input masks and explicit zero certificates, but
its completion is acquisition of an equivalent expression, not completion
of this readout. Additional cuts can increase $G$ and must be paid for.

If a requested prefix is resolved, include all caller-owned constants and
root obligations before claiming its parity. If it remains unresolved, the
witness identifies an exact orbit pair that needs a new arithmetic relation
outside this menu. That is a sharper next proof question than more uniform
origin trials or dense elimination on the same equations. In particular,
additional shared-source or scaled-mask relations should be tested for a
nonzero coefficient on such a witness before acquiring them in bulk.

One concrete next extension is negation closure. In the odd-index domain
of length $P$, negation sends a cut $e$ to $P-e$; together with the half-turn
this gives at most four images of each endpoint, so the grid stays
polynomial. For a lower-half cell $A$, its reflected lower-half partner is
$A'=H-A$. The unit $\kappa=H-1$ satisfies $\kappa a\equiv H-a\pmod{2H}$
on odd residues and $\kappa^{-1}=\kappa$. Hence the two queries between
$A$ and this partner have masked-involution readouts

$$
 \begin{aligned}
 K_M(N;A,A')&=\#\{a\in A:a^2\equiv H-N\pmod M\}\pmod2,\\
 K_M(N;A,A'+H)&=\#\{a\in A:a^2\equiv-N\pmod M\}\pmod2.
 \end{aligned}
$$

Simultaneous negation also identifies the other pair variables with their
reflected partners. These are additional exact equations, and they include
the negative-mask root block in
[translated-source-phase-geometry.md](translated-source-phase-geometry.md).
The baseline free-parameter classification above is not asserted to remain
complete unchanged after adjoining them; the extended recursive quotient
and its certificates require a separate proof and implementation.

For an expected factoring argument, the useful success event is a certified
answer to the adaptively visited prefix, not successful grid acquisition.
All acquisition and unsuccessful readout costs enter the local retry ratio.
The present note proves the finite menu's readout structure; it supplies no
uniform probability or expected cost law for resolving the arithmetic
prefixes.

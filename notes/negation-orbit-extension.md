# Negation adds information to the structural inverse-grid readout

Simultaneous negation and reflected-mask root counts enlarge the finite
equation menu in [lift-orbit-linear-readout.md](lift-orbit-linear-readout.md).
They are not consequences of that menu in general: a four-cell family at
every width $k\ge4$ has one baseline free parameter, and the new root
identity determines it. The entire extended menu can also be projected into
the baseline free parameters and solved by a polynomial-size binary linear
system. This is a proposed extension; no new producer call or numerical
experiment is reported here.

The existing [baseline implementation](lift-orbit-readout-implementation.md)
does not acquire these extra equations. A complete span test for either
menu is not a completeness theorem for arithmetic inverse counts or
factoring.

## 1. Coherent cuts and exact covariance

Fix odd $N$, $M=2^k$, and $H=M/2$. For $k\ge2$, close the common grid on
both axes under the physical half-turn and negation. If the full odd-index
domain has length $P=M/2$, negation of a point is
$j\mapsto P-1-j$, so its action on cuts is $e\mapsto P-e$.
Together with the half-turn, each cut has at most four images:

$$
 e,\quad -e,\quad e+P/2,\quad -e+P/2\pmod P.
$$

Retain both domain endpoints. Projection to a lower width commutes with
reflection, and the preceding half-turn becomes a full lower period.
Consequently the active closure still has $O(E+1)$ cuts per width when
$E$ is the number of supplied current-or-higher-width endpoints. New
lower-width inputs do not refine higher grids. This statement concerns
shared endpoint acquisition; it does not enumerate residues.

For lower-half cells define $\tau A=H-A$. The reflected cell is again in
the lower half, and $-A=\tau A+H$. The exact product-count identity is

$$
 K_M(n;A,B)=K_M(n;-A,-B)=K_M(n;\tau A,\tau B).
$$

The first equality maps a solution $(a,b)$ to $(-a,-b)$. The second uses
the existing simultaneous half-turn transport on odd operands. It holds
for either phase $n=N$ or $N+H$; all targets are interpreted modulo $M$.
Unlike a formal grid toggle, this is a bijection of actual solution sets.

More generally, in a commutative group, a supplied scale $\kappa$ with
$\kappa^2=1$ gives the bijection
$(a,b)\mapsto(\kappa a,\kappa b)$ between the corresponding product
solution sets. Module 117 checks this covariance and its parity consequence.

## 2. Equations in the baseline free parameters

For an unordered pair of distinct lower-half cells $P=\{A,B\}$ write

$$
 a_P=K_M(N;A,B),\qquad b_P=K_M(N+H;A,B),\qquad a_P+b_P=L_P.
$$

Here $L_P$ is the full refined lower-width rectangle, as in the baseline
note. Let $P'=\{\tau A,\tau B\}$. Simultaneous negation supplies

$$
 a_P+a_{P'}=0,\qquad b_P+b_{P'}=0.
$$

Equivalently, retain

$$
 a_P+a_{P'}=0,\qquad L_P+L_{P'}=0.
$$

The second equality follows from a completed lower-level negation system
by summing its refined cells. Keeping it explicitly is safe when all new
equations are projected into the baseline parameterization at once.

The baseline expresses $a_P$ as one of $z_P$, $0$, or $L_P$: it is a
fresh bit when neither phase is product-excluded, zero when phase zero
is excluded, and $L_P$ when only phase one is excluded. Thus reflection
can identify two free bits, fix one, or couple it to lower expressions.
Opposite forced-zero phases at $P,P'$ can also give a lower equation
$L_P=0$. It would be incorrect to keep only identifications between free
bits and discard such rows.

For a reflected pair $B=\tau A$, take $\kappa=H-1$. Since $H$ is even,
$\kappa^2\equiv1\pmod M$, and for odd $a$ its scaled image is
$\kappa a\equiv H-a$. Masked involution parity therefore gives

$$
 a_P=\#\{a\in A:a^2\equiv H-N\pmod M\}\pmod2,
$$

$$
 b_P=\#\{a\in A:a^2\equiv -N\pmod M\}\pmod2.
$$

For the second identity, $(H-1)(N+H)\equiv-N\pmod M$. It also follows
by moving the target mask to $-A$ in phase zero. These signs are distinct
from the usual diagonal target $N$. If a cell is itself fixed by $\tau$,
the new equations must be retained with its existing diagonal constants;
actual counts guarantee their compatibility.

Root acquisition needs only the additional dyadic target $-N$: the target
$H-N$ is its opposite lift. A shared ascending root tower can supply all
of them, with the small widths treated explicitly. This is an ordinary
arithmetic acquisition argument, not a claim that roots in every abstract
commutative group are cheap.

## 3. A strict gain at every width

Let $k\ge4$ and use exactly the four quarter cells, with lower-half
representatives

$$
 A=\{a\text{ odd}:0<a<M/4\},\qquad
 B=\{b\text{ odd}:M/4<b<H\}=H-A.
$$

No odd number lies on a displayed endpoint. The base product span has
extrema

$$
 l=M/4+1,\qquad u=(M/4-1)(M/2-1),\qquad u-l=M^2/8-M\ge M.
$$

It therefore contains both phase classes for every odd $N$. Neither phase
is excluded. The lower grids have only two half-turn partner cells, hence
no pair of distinct representative orbits and no free parameter. The
whole baseline system has exactly one free bit, from the top pair $A,B$.

Its lower value $L_P$ is zero: the projected pair consists of the two
half-turn partners modulo $H$, so its value is the parity of roots of the
opposite diagonal target in a half-domain. For $H\ge8$, an odd target
has either no roots or four roots, with two in each half. Consequently
$a_P=b_P=z_P$ in the baseline formal solution space.

For $M\ge16$, an odd target has square roots modulo $M$ exactly when it
is $1$ modulo eight. In that case its four roots are
$r,-r,r+H,-r+H$, with one in each physical quarter. To see the last
assertion, the two roots in a half are $r$ and $H-r$; their oddness keeps
them away from the even quarter boundary, and they lie on opposite sides.
Since $H$ is divisible by eight, both $H-N$ and $-N$ are $1$ modulo
eight exactly when $N\equiv7\pmod8$. Thus the new equations give

$$
                 a_P=b_P=[N\equiv7\pmod8].
$$

All formal variables are now determined. This is strict new row-span
information and complete readout for this scalable grid family. For
example, at $M=16,N=1$, the cells are $A=\{1,3\}$ and
$B=\{5,7\}$: both parities are zero, while the baseline equations allow
their common bit to be either value. This example is obtained by the
displayed algebra, not a numerical search. It establishes neither a
uniform completion law for arbitrary grids nor a factoring algorithm.

## 4. Why lower feedback must be retained

The following family diagnoses an exact elimination issue rather than a
hard arithmetic query. Let $H\ge32$ be a power of two, $M=2H$, and set

$$
 a=H/4+1,\quad A=\{a\},\quad B=\{1,3\},\quad N=7H/4+1.
$$

Use the minimally refined common grid containing these cells and closed
under reflection and half-turn. The top product span $[a,3a]$ excludes
phase zero $N$ but contains phase one $N-H=3H/4+1=3a-2$.
For the reflected pair the span is

$$
 [(H-a)(H-3),(H-a)(H-1)].
$$

Modulo $2H$, this span starts at $3a$, ends at $a$, and has length
$3H/2-2$. It excludes $3a-2$ but contains $N$: the forward distance
from its starting residue to $N$ is $H-2$. Hence the original pair has
$a_P=0,b_P=L_P$, while the reflected pair has
$a_{P'}=L_{P'},b_{P'}=0$. Their negation equations imply
$L_P=L_{P'}=0$.

At the lower modulus $H$, both targets $3H/4+1$ and $H/4+1$ lie in
$[a,3a]$. The cells $A,B$ are distinct lower-half representatives, so
this lower pair is baseline-free. In particular $B$ is not accidentally
split by the closure: its odd-index interval is $[0,2)$, and the new
endpoints are generated by $0,2,H/8,H/8+1$ and their reflections and
half-turns; none is one when $H\ge32$. The singleton $A$ remains a cell.
Thus an upper negation relation can remove a parameter that was free in
the lower baseline system.

This does not prove that the feedback is independent of the *augmented*
lower system. In this example lower negation and its reflected product
exclusion also determine the same bit. Nor is the singleton query hard:
one separately charged modular inverse and a membership test already
determine it, and an earlier normalizer may have applied that rule. The
example explains why a correct projected system retains lower rows; it
does not establish a new arithmetic difficulty or rule out a more sparse
analytic classification of the full extension.

## 5. A complete polynomial span test for the enlarged menu

Acquire the reflection-closed grids first and apply the baseline theorem
on those grids. Collect all cell variables into $x$. It provides a
bijective affine parameterization of the baseline formal solutions,

$$
                         x=c+Fz,
$$

with one coordinate of $z$ for each baseline-free pair. Let $Cx=d$ be
the supplied simultaneous-negation and reflected-mask root equations.
The enlarged menu is exactly

$$
                       (CF)z=d+Cc.
$$

Retain all projected rows, including forced opposite-zero rows involving
only lower parameters. Actual inverse counts supply a solution, so these
acquired exact equations are consistent. For a requested output
$t+gz$, Gaussian elimination determines it exactly when $g$ is in the
row span of $CF$. A dual combination supplies its value. Otherwise a
homogeneous vector changing $g$ certifies that this enlarged formal menu
does not determine the output. Such a vector need not come from a different
arithmetic inverse permutation.

Let $s_k$ count full common-grid cells and $G=\sum_k s_k^2$. There are
$O(G)$ original cell variables, $O(G)$ new rows and at most $G$ free
parameters. Each new row starts with a constant number of cell entries;
compile these rows as an additional $O(G)$ output coordinates through the
baseline rewriting procedure. This avoids expanding arithmetic residues
or treating a lower rectangle as a single coarse cell.

The resulting matrix has $O(G^2)$ coefficient bits. Dense elimination
uses $O(G^3)$ binary field operations, with $O(qG^2)$ additional work
for $q$ requested outputs and $O(G^2+qG)$ coefficient/provenance bits.
Wire indices, cut sorting, input reads, root acquisition and product tests
have separate polynomial bit costs. For example, substituting
$q'=q+O(G)$ into the baseline's conservative acquisition bound gives

$$
 \widetilde O\bigl((G+J+1)(m+q+G+1)^2+m^4\bigr)
$$

bit work before the dense span test, where $J$ is the supplied Cartesian
interval-pair count and $m$ the maximum modulus width; unreduced input
integer widths must also be charged. Endpoint closure gives
$G=O(m(E+1)^2)$. These are theoretical polynomial bounds for this
specified finite menu, not measured implementation counters. A future
implementation needs explicit caps and certificates for all these stages.

The new equations genuinely enlarge the baseline span, as Section 3
proves. They do not show that every remaining arithmetic query lies in
that span. A simpler independent-parameter description for every
reflection-closed grid is not proved here; the projected system preserves
the exact complete span test without making that additional claim.

## 6. Checked core and verification scope

[NegationOrbitKernel.lean](../formalization/Wimmelbilder/NegationOrbitKernel.lean)
imports the existing finite product-solution and scaled-involution theory.
It supplies:

* `involutiveScaleProductEquiv`, the actual product-solution equivalence
  under simultaneous scaling by a supplied $\kappa^2=1$;
* `involutive_scale_product_card` and
  `involutive_scale_product_parity`, the induced cardinality and parity
  identities;
* `involutive_scale_paired_root_parity`, the exact finite masked-root
  readout with target $\kappa N$.

The equivalence holds for arbitrary subsets of a commutative group.
`Nat.card` supplies the cardinality theorem; finite masks give its ordinary
finite-count interpretation. The root theorem uses an explicit finite
mask. No efficient arbitrary-group root algorithm is asserted.

The target and the registered umbrella, now 117 modules, passed the pinned
cached checker with exit zero. The four axiom reports use only `propext`,
`Classical.choice`, and `Quot.sound` (the equivalence needs no choice).
No numerical observation or fresh dependency build was executed.
The dyadic scale instantiations, quarter-root classification, grid
acquisition, lower feedback example, Gaussian procedure and complexity
bounds above remain ordinary proofs; they are not attributed to Lean.

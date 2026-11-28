# Fixed-origin phase separation and odd pooling

A single translated decomposition has an exact phase-separation invariant.
Pooling different origins is a different operation. This note proves the
separation, its limited single-split strengthening, and a scalable nested-box
example where three exact decompositions do create common phase support.
The statements are analytical: no producer calls or numerical tests were
made for this note.

The relevant frozen formulas are in
[`decompose_translated`](../code/translated_inverse_reference.py#L54),
particularly its folded masks and emitted rectangles, and the whole-half
orientation in
[`shared_inverse_residuals.py`](../code/shared_inverse_residuals.py#L360).
The latter also performs other operations; the separation theorem isolates
its width-preserving operations.

## 1. Separation at every native width for one origin

At native physical modulus $M=2^k$, $k\ge2$, put $h=2^{k-2}$. Odd indices
form the circle $\mathbb Z/(2h)$, with index $j$ representing $2j+1$.
For the supplied even physical origin $v$, write $s=(v/2)\bmod2h$.
At each node of this width the source constructs

$$
 A=L_0\mathbin\triangle L_1,\qquad
 B=R_0\mathbin\triangle R_1,\qquad D=A\mathbin\triangle B,
$$

where $A,B,D\subset[0,h)$. Before transport, the emitted rectangles
partition $A\times(h+D)$. Both coordinates are then translated by $s$,
with ordinary pieces split at the cyclic wrap. The same $s$ is used at all
nodes of a given width; their high-block offsets do not change it.

Define the cyclic half-circle

$$
 E_s=s+[0,h)\pmod{2h},\qquad E_s+h=(\mathbb Z/(2h))\setminus E_s.
$$

Every emitted source mask lies in $E_s$, and every target mask lies in
$E_s+h$. This holds for arbitrary internal interval unions and for every
wrap piece, without any connectedness assumption.

Let the subsequent whole-half orientations use flags $\varepsilon,\beta$
in $\{0,1\}$. Their index shifts are $\varepsilon h,\beta h$. The new
source and target lie respectively in

$$
                    E_s+\varepsilon h,
             \qquad E_s+(1+\beta)h.
$$

The numerator changes by $-(\varepsilon+\beta)M/2$ modulo $M$.
Thus its phase relative to $N\bmod M$ is
$\eta=\varepsilon+\beta\pmod2$. With $\chi_s=1_{E_s+h}$, every point
$(x,y)$ in the normalized rectangle satisfies

$$
                         \chi_s(x)+\chi_s(y)=1+\eta
                             \quad\text{in }\mathbf F_2.
$$

Consequently opposite-phase rectangles from this one origin have disjoint
Cartesian supports. In particular, every such pair is disjoint on at least
one axis. This is a source-geometry theorem, not a property inferred from
the four raw-origin controls.

Width-preserving clipping, product exclusion, constant removal and parity
cancellation only remove support, so they cannot break the invariant.
Refining the same rectangles into a common grid cannot create overlap.
A strict width reduction can erase the color bit; records inherited from
another width are therefore outside the native-width assertion. Combining
different origins is also outside it: their color functions need not agree.
Origins differing by a physical half-turn merely complement both colors
and retain the same separation partition.

Root obligations are not included in this residual-support assertion. The
exact full decomposition includes them and its constant contributions.

## 2. A genuine single-split limitation on odd pooling

There is a stronger statement when a single split starts from masks
$I,J\subset[0,h)$ and the transported pieces are all folded pointwise into
the canonical lower half. The phase-forgotten residual coefficient is then

$$
                F_0(x,y)+F_1(x,y)
                         =[x\in I]\,[y\in I\mathbin\triangle J],
$$

independent of origin. This follows because translation commutes with
fiber projection modulo $h$. The actual whole-piece orientation agrees
with pointwise folding, for example, when both masks are contained strictly
inside the lower half: the half-turn lifts have a gap at the canonical
half-boundary, so no emitted ordinary piece straddles it. This includes the
broad proper-factor boxes at their initial sufficiently padded width.
Arbitrary boundary-touching unions need not satisfy that extra condition;
the separation theorem of Section 1 still applies to them.

At a point in the fixed support, each origin contributes exactly one phase.
An odd number of such contributions still has phase XOR equal to one and
cannot have both pooled phase coefficients equal to one. Outside the support,
every origin is empty. Thus opposite phases observed under two origins do
not alone imply useful three-origin common support.

This statement concerns one split. Descendant blocks and the frozen
empty/full stopping rules can change which native-width terms are present.
They invalidate a general extension to all descendant levels.

## 3. A nested-box descendant counterexample

Let $d$ be a power of two. Use top odd-index domain $[0,32d)$, hence physical
modulus $64d$, and the same nested input masks for all three decompositions:

$$
                         I=[d,2d),\qquad J=[d,9d).
$$

Both lie strictly inside the canonical lower half $[0,16d)$. In the producer's
physical endpoint interface they are $[2d,4d)$ and $[2d,18d)$. The numerator
may be any odd integer. Consider native odd-index width $4d$, whose physical
modulus is $8d$, and physical origins $0,6d,2d$.

For origin zero, the unique native block containing $I$ has local masks

$$
 L=[d,2d),\quad R=[d,4d),\quad
 A=[d,2d),\quad B=[0,d),\quad D=[0,2d).
$$

Transport and whole-half orientation therefore produce phase one on
$[d,2d)\times[0,2d)$, with numerator $N-4d$ modulo $8d$.
Every earlier source-containing node has a nonfull target, so this event
is reached.

For physical origin $6d$, the index shift is $3d$. The source wraps to
$[30d,31d)$, and its native block is $[28d,32d)$. Its local masks are

$$
 L=[2d,3d),\quad R=[2d,4d),\quad
 A=[0,d),\quad B=[0,2d),\quad D=[d,2d).
$$

After translation, both axes lie in the upper native half. Shifting both
back gives phase zero on $[d,2d)\times[0,d)$, with numerator $N$ modulo
$8d$. Its source-containing ancestors also have nonfull targets.

For physical origin $2d$, the translated masks are $[0,d)$ and $[0,8d)$.
The target is full at the ancestor of odd-index width $8d$, so the source
stops there. There is no residual contribution at native width $4d$.

The three-way pool therefore has both phase coefficients one throughout

$$
                              [d,2d)\times[0,d).
$$

This is an actual symbolic counterexample for the frozen source formulas,
including their stopping rule, even though the original masks are nested
and interior to one canonical half. No source alias can cancel the displayed
native contribution: $I$ has width $d<2d$, so its residues modulo the native
half are distinct, and only the indicated block contains each source point.

This does not evaluate the retained inverse query or show a factoring gain.
In particular, this chosen interval family is not an assertion about every
proper-factor prefix box.

## 4. Fixed windows give a constant probability of structural fusion

For the same family, let $d=2^r\ge4$ and fix the native rectangle

$$
 X=[3d/2,7d/4),\qquad Y=[d/4,d/2).
$$

These are fixed before any origins are drawn. Let the origin **index** $s$
be uniform on $[0,32d)$, so its physical origin is $2s$. The following
three disjoint windows each contain $d/4$ indices:

$$
 W_1=[0,d/4),\qquad W_0=[11d/4,3d),\qquad W_e=[d,5d/4).
$$

For $s\in W_1$, the relevant local masks are
$L=[d-s,2d-s)$ and $R=[d-s,4d)$. Their folded values are
$A=[d-s,2d-s)$, $B=[0,d-s)$ and $D=[0,2d-s)$.
Orientation yields phase one on $I\times[s,2d)$, which contains
$X\times Y$.

For $s\in W_0$, the last native block has
$L=[5d-s,6d-s)$ and $R=[5d-s,4d)$.
Thus $A=[3d-s,4d-s)$, $B=[3d-s,2d)$ and $D=[4d-s,2d)$.
Both transported axes are upper-half pieces; orientation yields phase zero
on $I\times[0,s-2d)$, again containing $X\times Y$.

For $s\in W_e$, every point of $X$ lies in the lower translated native
block $[0,4d)$, whose target is full. That node, or an earlier full-target
ancestor, stops. The wrapped source portion corresponds to original indices
$[d,s)$, disjoint from $X$. Since $I$ has width less than the native half,
no other block can alias onto $X$ after orientation. Both native phase
coefficients are therefore zero throughout $X\times Y$.

Each window has probability $1/128$. For three independent uniform origins,
one in each window, in any of the six possible assignments, guarantees
common phase coefficient one on the **entire fixed rectangle**. Hence

$$
 \Pr\bigl(\text{common coefficient on all of }X\times Y\bigr)
                              \ge\frac{6}{128^3}.
$$

The windows are public. One may instead choose one origin from each
window, or simply choose the fixed index origins $0,11d/4,d$. This
constructs the displayed common block with certainty from the explicit
local formulas, using polynomial bit work in $\log d$; uniform sampling
inside the windows also costs polynomial work. The ambient whole-domain
probability is therefore not a necessary sampling cost for this family.
This local construction does not acquire or evaluate every other term of
the three full decompositions for free.

This is a constant-probability structural-fusion example at arbitrarily
large widths. Its particular projected block also has a polynomial root
readout, as follows; the remaining obligations need not become cheaper.
The window geometry and this probability lower bound are ordinary proofs,
not new numerical observations or Lean geometry theorems.

### The acquired common block is a square-root query

Complementary-phase fusion projects this common rectangle from physical
modulus $8d$ to $4d$. Each axis is already in the lower native half, so
its fiber-parity image is the same index interval. In the lower odd-index
domain $[0,2d)$, negation of the represented odd residue is

$$
                         j\longmapsto 2d-1-j.
$$

It maps $X=[3d/2,7d/4)$ exactly onto $Y=[d/4,d/2)$. Write
$\widehat X=\{2j+1:j\in X\}$ and define $\widehat Y$ similarly. Then
$\widehat Y=-\widehat X$ modulo $4d$, and the projected count satisfies

$$
 K_{4d}(N;\widehat X,\widehat Y)
   =\#\{a\in\widehat X:a^2\equiv-N\pmod{4d}\}\pmod2.
$$

Indeed $g(a)=-Na^{-1}$ is an involution on the odd residues. The original
condition is $a\in\widehat X$ and $g(a)\in\widehat X$; this intersection
is invariant under $g$, so its nonfixed orbits cancel in parity. The
fixed points satisfy the displayed square congruence. There are at most
four roots, and exact binary lifting followed by interval membership
checks costs polynomial bit work in $\log d$ and the supplied numerator
length. This reuses the existing masked-involution root readout; it is
not a new square-root algorithm.

Thus the windows give a constant probability of acquiring a tractable
common block, once its masks are supplied. They do not evaluate the
whole requested prefix: isolating this block retains the four unmatched
rectangle remainders of partial-mask fusion, along with all other source
terms, constants and root obligations. Their acquisition and readout
remain charged separately. Neither this local result nor root tractability
proves an expected-work decrease for the whole arithmetic factor family.

## 5. Exact odd pooling and the checked categorical law

If three complete expressions each equal the same requested prefix parity
$Q$, their XOR equals $Q$, since $Q+Q+Q=Q$ in $\mathbf F_2$. Pool all
constant terms and root obligations as well as residuals. Keep output
coordinates separate. A capped/incomplete decomposition cannot be substituted
as an empty expression. Pooling three complete sources is different from
restarting and keeping only one source.

At one fixed output, native width and point, Section 1 gives each origin one
of three coefficient categories: phase zero only, phase one only, or empty.
Let their probabilities under a supplied common origin law be
$p_0,p_1,p_e$, with $p_e=1-p_0-p_1$. For three independent draws, both pooled
phase bits are one exactly when the three categories are all different.
Consequently

$$
                      \Pr(\text{common})=6p_0p_1p_e.
$$

With one **fixed** baseline and two independent draws, the corresponding
masses are

$$
 \begin{array}{c|ccc}
 \text{baseline}&0&1&\text{empty}\\\hline
 \Pr(\text{common})&2p_1p_e&2p_0p_e&2p_0p_1.
 \end{array}
$$

The existing zero-origin plus two raw-origin layout has this latter
sampling structure, not three identically distributed origins. Its fixed
saved values are not probability estimates. The three-category laws apply
only to the native separated coefficients described above: a saved
normalizer's width reductions may already produce the fourth category
with both phase bits one. The formulas therefore do not automatically
apply to already-normalized frozen records. They refer to coefficients
at a fixed point; conditioning on a grid cell selected after seeing all
origins can change the categorical distribution and its independence.
The windows above avoid that issue by fixing $X,Y$ in advance and proving
one event simultaneously on all their points.

[TripleOriginOverlap.lean](../formalization/Wimmelbilder/TripleOriginOverlap.lean)
checks the actual triple-XOR common event on `Fin 3`, proves it equivalent
to three distinct categories, and evaluates all displayed finite product
weight sums. Rational weights need not be nonnegative or normalized for
these polynomial equalities. The product weights explicitly encode
independent draws; this is not a formula for arbitrary correlated origins.
The module also checks that the three-draw mass vanishes when $p_e=0$.
All six axiom reports use only standard Lean axioms; there are no custom
axioms, `sorry` or `native_decide`. The pinned target and registered umbrella
check passed without a numerical run or dependency build.

The next scoped candidate is odd pooling of compatible complete frozen
source families, followed by exact grid fusion and fully charged readout.
Neither the positive window example nor the categorical law supplies a
uniform arithmetic overlap rate, a terminal-evaluation bound, or a
factorization theorem.

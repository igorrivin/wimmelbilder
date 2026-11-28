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

### Wider simultaneous windows

The exact phase law in Section 6 strengthens the preceding bound while
retaining its explicit narrow-window proof. Reduce the origin index modulo
$4d$ and use the following three disjoint sets, repeated eight times in
the original domain $[0,32d)$:

$$
\begin{aligned}
 V_0&=[5d/2,7d/2),\\
 V_1&=[15d/4,4d)\ \cup\ [0,d/4),\\
 V_e&=[d/2,9d/4).
\end{aligned}
$$

Their probabilities are respectively $1/4,1/8,7/16$. They give the stated
category simultaneously at every point of the same fixed $X\times Y$.
Indeed let $t$ be the representative of $s\bmod4d$ with $x<t\le x+4d$.
For $s\in V_0$, $t=s$, and the integer endpoint bounds give
$y+2d<t\le x+2d$. For the upper component of $V_1$, $t=s$; for its
lower component, $t=s+4d$. Both give $x+2d<t\le y+4d$.
For $s\in V_e$, either $s>x$ and $t=s\le y+2d$, or $s\le x$ and
$t=s+4d>y+4d$. Thus this last window is empty. All endpoints are integral
because $4\mid d$; the open upper interval endpoints make these bounds
valid even at the extreme integer choices of $x,y$.

The phase law depends only on this native cut. An earlier full/empty stop
cannot remove a nonzero native contribution, and the unique source lift
prevents an additional block from cancelling it. Therefore repetition
modulo $4d$ is valid for the actual native residual coefficients, even
though the complete decompositions need not be periodic at other widths.

One independent origin in each of these wider sets, in any of the six
assignments, proves the stronger simultaneous bound

$$
 \Pr\bigl(\text{common coefficient on all of }X\times Y\bigr)
       \ge 6\cdot\frac14\cdot\frac18\cdot\frac7{16}
       =\frac{21}{256}.
$$

This improves only the specified event's constant. It is not an
expected-cost decrease; the fixed-point half-density diagnosis below
still applies to the same uniform whole-domain source law.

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

### The fixed three origins resolve the entire selected width

For the particular physical origins $0,6d,2d$ of Section 3, there are no
other native-width source blocks. Pooling gives phase one on
$I\times[0,2d)$ and phase zero on $I\times[0,d)$. Their common part is
$I\times[0,d)$; the unmatched phase-one part is $I\times I$.
Writing $\widehat I=\{2j+1:j\in[d,2d)\}$, the complete pooled residual
contribution at this width is therefore

$$
 K_{4d}(N;\widehat I,-\widehat I)
       +K_{8d}(N+4d;\widehat I,\widehat I)
   \pmod2.
$$

Both terms are masked-involution square-root counts. In fact, for $d\ge4$
they simplify further. At modulus $4d$, the mask $\widehat I$ is its
upper half. An odd square congruence has either zero or four roots, with
two in each half, so the first term is zero. At modulus $8d$, the same
mask is its second quarter. When roots exist, the four roots
$r,-r,r+4d,-r+4d$ occupy one point in each quarter; none is a quarter
endpoint because the roots are odd. The second term is therefore one
exactly when $N+4d\equiv1\pmod8$, equivalently $N\equiv1\pmod8$.
Thus the selected-width residual equals $[N\equiv1\pmod8]$.

This is an ordinary consequence of the standard odd square-root
classification modulo powers of two. It applies to these fixed three
origins, not to every successful wider-window draw. It resolves all
residuals at the one selected width; it leaves every other width and the
original source constants/root obligations in the full prefix expression.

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

## 6. The same example has exact half-density under uniform origins

There is an exact local cost diagnosis for the interval family above.
Fix integer indices $x\in X$, $y\in Y$ before sampling. Lift the right
endpoint $t$ of the native block containing the original source point
$x$ to the unique integer satisfying

$$
                       x<t\le x+4d.
$$

The block is $[t-4d,t)$ in original coordinates, with the obvious cyclic
interpretation at the top boundary. For a uniform origin index modulo
$32d$, this endpoint is uniform on the $4d$ integers in the displayed
range: each residue modulo $4d$ has eight origins. Also $x>y$ and
$x-y<2d$.

Only the points $y+2d$ and $y+4d$ of $J$ can have residue $y$ modulo
$2d$ inside this block. Its left endpoint is below both, and its right
endpoint is below the far endpoint $9d$ of $J$. Their folded membership
has parity one exactly when

$$
                       y+2d<t\le y+4d.
$$

Here $y\notin I$, so the folded source at the target coordinate contributes
zero to $A\triangle B$. The source point has one lift because $|I|<2d$.
An earlier empty/full-target stop cannot suppress a nonzero native folded
contribution; a full-source ancestor is impossible at this width.

Whole-half orientation does not alter this count. More explicitly,
for $2d<t\le4d$ it gives target $[0,t-2d)$; the source point has phase
zero when $t\le x+2d$ and phase one otherwise. For $4d\le t<5d$ it
gives target $[t-4d,2d)$ and phase one. At $t\le2d$ the relevant
source and target coincide, so their folded difference is zero; at
$t\ge5d$ the target is full and the native node stops. These formulas
give the exact categories

$$
\begin{aligned}
 \text{phase zero: }&y+2d<t\le x+2d,\\
 \text{phase one: }&x+2d<t\le y+4d,\\
 \text{empty: }&\text{all remaining cuts}.
\end{aligned}
$$

Consequently

$$
 p_0=\frac{x-y}{4d},\qquad
 p_1=\frac{2d-x+y}{4d},\qquad p_e=\frac12,
 \qquad p=p_0+p_1=\frac12.
$$

Let $U$ be the XOR of the two pooled phase bits and $G$ their common
indicator. For three independent categorical draws, the upper bit is
one exactly when the number of occupied draws is odd. Thus, for supplied
fixed-point upper and lower prices $C,D$,

$$
 \mathbb E[U]=p^3+3p p_e^2,\qquad
 \mathbb E[CU+DG]
       =C(p^3+3p p_e^2)+6D p_0p_1p_e.
$$

At the actual half-density this becomes

$$
                   \mathbb E[CU+DG]
                      =C/2+3D p_0p_1\ge C/2
                         \quad(D\ge0).
$$

A single uniform origin has expected upper occupancy charge $C/2$.
Even assigning zero cost to every common lower incidence therefore
does not decrease this particular expected upper-incidence price.
Positive common support alone is not a net-progress proof. The calculation
does not price shared root computation, correlated whole rectangles,
acquisition or all other widths, so it is not an actual-runtime lower
bound. Summing over fixed points preserves the equality, but conditioning
on a data-dependent cell does not inherit the same distribution for free.

The public-window policy in Section 4 is different: it forces the useful
categories instead of sampling the whole domain. A fixed occupied
baseline with two uniform new draws is different too: its upper
occupancy changes from one to one half at this point. Points where that
baseline was empty can gain occupancy. Neither local comparison pays
for the complete prefix expression without a full remaining-work ledger.

[TripleOriginCharge.lean](../formalization/Wimmelbilder/TripleOriginCharge.lean)
checks the actual `Fin 3` upper event, its finite product-weight sum,
the combined charge formula, and the half-density nondecrease under
explicit nonnegative category weights and lower charge. The source
geometry giving these category probabilities is ordinary proof. No
geometric probability or compiler-runtime claim is attributed to Lean.
The pinned target and registered umbrella check passed; all five new
axiom reports use only `propext`, `Classical.choice` and `Quot.sound`.
No numerical observation or fresh dependency build was executed.

## 7. What a net-progress result must compare

Write three complete source certificates as $Q=c_i+R_i$. Their pooled
certificate is their sum; it adds no new linear relation to a system
that already contains those three certificates. The readable common
block likewise uses the existing complementary-lift and masked-involution
identities. If all these rows are already acquired in a common finite
query system, the pooling step cannot enlarge their row span. It can
still expose an economical elimination to a greedy compiler. Acquiring
the different origins' cuts and certificates is itself additional work;
the observation does not establish redundancy in a smaller system that
does not yet contain them.

A concrete conservative comparison is the unresolved enumeration bound

$$
       V(\mathcal R)=\sum_{q\in\mathcal R}
                    \bigl(1+\min(|A_q|,|B_q|)\bigr).
$$

It is acquired from the supplied interval masks without enumerating their
points. Exhausting the smaller axis evaluates every remaining inverse
query with polynomial bit work per counted point, and one evaluated
query serves its whole output vector. Known constants/root queries can
be removed only after their checked values are paid for. This is a
conservative complete-evaluator bound, not an optimal shared-evaluation
cost and not the assertion that record count alone measures work.

The relevant bounded comparison would retain one complete baseline,
the three-source pool and the targeted-window pool, including every
constant, root obligation and unmatched rectangle. Charge all source,
grid and readout preparation, then compare the remaining $V$ (or a
separately certified stronger evaluator bound). Counting only removed
roots or only the common rectangle omits precisely the obligations
that can erase the gain. A positive full-expression decrease and a
controlled cost/rate for obtaining it would be a net-progress result.
Neither is supplied by the fixed-point calculation above. No such
additional experiment was run for this note.

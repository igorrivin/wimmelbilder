# A diagonal quotient for the actual prefix queries

The fixed-width upper-child schedule has a small exact coefficient state
before any gate-prefix acquisition succeeds. After $q$ reached bisection
cuts, all its original query and promise rows reduce to $O(n+q)$ diagonal
rectangle obligations modulo explicitly acquired product-zero rows. A new
readable catalogue is useful when its **intersection** with this local
space adds a valued relation. A global readable row cannot simply be
projected onto the local rectangles.

This is an ordinary derivation and acquisition interface. It changes no
experiment and proves no numerical rate of useful catalogue acquisition.
The needed one-step tightening and nonwrapping product bounds are those
of [the fixed-width schedule](fixed-width-factor-prefix-rows.md).
The actual injective coefficient-refinement map, finite row-sum
preservation and finite defect ledger are checked in `DiagonalPrefixQuotient`;
see [the precise formal scope](diagonal-prefix-quotient-formalization.md).
The interval and rank identifications and acquisition law remain ordinary.

## 1. Refine only the reached boundaries

Let $N>1$ be odd, $n$ its bit length, $K=2^n>N$ and
$S=\lfloor\sqrt N\rfloor$. Start with the nonempty integer annuli

$$
 [2^j,\min(2^{j+1}-1,S)],\qquad j\ge1.
$$

Retain all these intervals, including intervals outside the eventually
chosen branch. Insert each reached bisection cut as one further boundary.
After $q$ cuts there are $t\le t_0+q$ source cells
$A_i=[\ell_i,r_i]$, ordered by position, where
$t_0\le\lfloor\log_2 S\rfloor$. Every cell lies within one original safe
annulus and satisfies $r_i<2\ell_i$. Masks always select the odd physical
residues in the indicated intervals. An empty odd mask is permitted.

Give each cell its exact cofactor window

$$
 B_i=\left[\left\lceil N/r_i\right\rceil,
                 \left\lfloor N/\ell_i\right\rfloor\right],
 \qquad D_i=\mathbf1_{A_i}\otimes\mathbf1_{B_i}.
$$

The window may be empty. Its kernel value is still exactly

$$
 z_i=K_K(N;D_i)=\#\{d\in A_i:d\mid N\}\pmod2.
$$

No value $z_i$ has been evaluated by this construction. When $i<j$,
$r_i<\ell_j$, hence
$\lceil N/r_i\rceil>\lfloor N/\ell_j\rfloor$: the nonempty windows
$B_i$ are disjoint and occur in reverse order. Form the target partition
from **all** half-open boundary cuts
$L_i=\lceil N/r_i\rceil$ and $H_i+1=\lfloor N/\ell_i\rfloor+1$,
including cuts from empty windows and from empty odd masks. Retain the
resulting atoms inside the total cofactor range. There are $O(t)$ atoms,
acquired from $O(t)$ endpoint divisions. An empty window has $L_i=H_i+1$;
its cut must not be dropped. For example $N=13,A_i=\{3\}$ gives the empty
window $[5,4]$, but merging odd target values three and five into one gap would
straddle the quotient $13/3$ and spoil a uniform product-zero test.
Empty windows and empty odd atoms still give known zero obligations.

## 2. Which off-diagonal cells are actually zero

Acquire a zero certificate for a source/target atom pair only if its
integer product interval contains no lift $N+jK$. For nonempty odd masks,
use their actual smallest and largest odd elements to form extrema
$L,U$. The sufficient and exactly checkable test is

$$
 \left\lceil\frac{L-N}{K}\right\rceil
   >\left\lfloor\frac{U-N}{K}\right\rfloor.
$$

Empty masks are zero directly. There are $O(t^2)$ possible atom pairs;
their endpoint tests and the description of their zero rows take
polynomial work in $n,t$. The test can also certify zeros beyond those
needed below; it never assumes that a failed range test implies a
nonzero kernel value.

Within any one safe rectangle $I\times J$ of the fixed-width schedule,
all products lie in $(0,2N)\subset(0,N+K)$. For two distinct source cells
inside $I$, their cross rectangles with the corresponding cofactor
windows miss the ordinary product $N$: for $i<j$,
$r_i\lfloor N/\ell_j\rfloor<N$, and for $i>j$,
$\ell_i\lceil N/r_j\rceil>N$. A target gap lies wholly below or above
the cofactor window of each source cell, giving the same strict test.
All these rectangles remain inside the safe parent and therefore miss
every modular lift as well. They pass the displayed range test.

This argument does **not** make every cross-annulus rectangle zero.
Outside a common safe parent, its products may include $N+jK$ with
$j\ne0$. Such a cell enters the zero space only if its own extrema test
passes. No broad wrapping rectangle is given the semiprime value one.

Let $Z$ be the span of the acquired zero rows. Partitioning a safe
rectangle at the source and target boundaries, then removing just these
certified off-diagonal and gap cells, gives

$$
 Q_I\equiv\sum_{A_i\subseteq I}D_i\pmod Z.
$$

This applies to every original annular promise term and every reached
upper-child query. A query crossing annuli is itself safe, so the needed
cross-annulus cells inside that query pass their own range tests. Its
cofactor endpoints are the endpoints of its extreme $B_i$ windows; no
unlisted target boundary is required.

On the distinct odd-semiprime promise, the initial valued relation is
$\sum_i z_i=1$. Under a general odd input, all tensor reductions above
still hold, but this right-hand side is not supplied. Later certified
query values retain their correctly derived right-hand sides.

## 3. Intersect a readable block with the local state

At the current partition define the coefficient map

$$
 d:\mathbb F_2^t\longrightarrow V\otimes V,
 \qquad d(\lambda)=\sum_i\lambda_iD_i,
$$

where $V$ is an acquired common feature space containing all atom masks,
the readable catalogue $W$, and any separately supplied valued rows.
Let $P$ denote the span of those valued rows, with their values and
provenance retained. The actual local relation space is

$$
 \mathcal L_W=d^{-1}\bigl(W\otimes W+Z+P\bigr).
$$

Every member has an acquired value: a certificate expresses its full
coefficient tensor as a readable block, certified zero rows and valued
premises. The [whole-block elimination](gate-prefix-critical-path.md)
computes this intersection by exact linear algebra in shared coordinates.
If those coordinates came from a fingerprint, this conclusion is
conditional on their simultaneous faithfulness, with its declared error
and ideal-path coupling. The Gram constants and range-zero certificates
themselves are exact.

In particular, discard **none** of a global Gram tensor's outside-support
coordinates. They must cancel in the certified combination. Projecting
a readable row onto the diagonal cells would invent a new kernel value
and is not this construction. The same warning applies to transported
promise and zero rows: retain every transported term before intersecting.

The queried child is represented by the public incidence vector
$\lambda_I=[A_i\subseteq I]$. It is readable precisely when
$\lambda_I\in\mathcal L_W$ for this acquired menu. An observable
catalogue gain is an increase in $\dim\mathcal L_W$, and a target may
become readable well before all $t$ obligations are resolved.

There are $O(t)$ original atom features even if the catalogue is much
larger. With no extra outside features, a basis of $W$ can be extended by
at most $s=O(t)$ atom features. After its readable square is removed, at
most $2(\dim W)s+s^2$ tensor coordinates remain. The $O(t^2)$ zero rows
and all attempted reductions are still charged. Extra transported rows
or seeds can add outside features; their dimensions and costs are not
covered by the $O(t)$ atom count. Empty obligations cause no problem:
their coordinate vectors automatically belong to $\mathcal L_W$.

### Localize before paying for a Gram table

For the untransported local menu above, all $D_i$, zero rows and semantic
promise rows are supported on $A\times B$, where

$$
 A=[2,S],\qquad
 B=[\lceil N/S\rceil,\lfloor N/2\rfloor].
$$

Write $\mathcal F(A)$ for functions supported on $A$ and put
$W_A=W\cap\mathcal F(A)$, $W_B=W\cap\mathcal F(B)$. Over the binary
field, the exact tensor intersection is

$$
 (W\otimes W)\cap\mathcal F(A\times B)=W_A\otimes W_B.
$$

Indeed restriction outside $A$ has kernel $W_A$; choosing a basis of
this kernel and extending it to $W$ shows that first-leg support in $A$
forces membership in $W_A\otimes W$. Applying the corresponding
second-leg argument proves the equality. Because $d(\lambda)$ and
$Z+P$ already have local support, it follows that

$$
 \mathcal L_W=d^{-1}(W_A\otimes W_B+Z+P).
$$

Acquire these two localization kernels before any Gram entries. If
either is zero, the catalogue contributes no local relation beyond
$Z+P$, and no Gram payment is needed for this test. Localization is a
linear combination whose outside restriction vanishes; it is not a new
pair-readout rule for pointwise masked seeds.

The restriction fingerprints remain compact. In a translated base-three
descriptor's four-mask compiler, a branch has physical argument
$x=8v+t$. Restricting to a physical half-open interval $[L,U)$ simply
intersects its raw source interval with

$$
 [\lceil(L-t)/8\rceil,\lceil(U-t)/8\rceil).
$$

Clamp this to the original source range, and treat an empty intersection
as zero. An outside restriction uses at most two such intervals; guard
polynomials are clipped by the same endpoints. The base-five compiler
uses the identical argument with $4v+t$. Thus a constant number of the
existing exact compact-mask requests supplies each restricted fingerprint.
Acquire simultaneous faithful coordinates for the needed restricted
families, and pay all these calls and kernel reductions. A localized basis
may be a dense combination of the original descriptors: its Gram values
still require the underlying pair entries and coefficient work used in
that combination.

The support premise excludes arbitrary global root rows and transported
valued rows unless their full acquired combination has the stated support.
Also, if the available readable space is a **sum of separate tensor
squares** whose cross pairs are unknown, localizing each square separately
can discard useful cancellations between their outside components. Do
not apply this single-square formula to that situation block by block.

For the general menu one can still perform the full coefficient-space
intersection first, without evaluating proposed Gram or root constants.
If a target certificate is found, acquire the constants and underlying
pair entries actually used by that certificate before returning a value.
Its entire coefficient tensor must be verified; no outside projection is
allowed. All feature fingerprints, coordinate formation, failed
intersections and provenance costs are paid even when no scalar readout
is attempted.

## 4. One new cut injects at most one defect

Suppose cell $A_i$ splits into its two nonempty integer children. Their
new windows need not partition the old window; the missing target strips
are exactly the certified product-zero cells above. Consequently

$$
                 D_i\equiv D_{i,0}+D_{i,1}\pmod{Z_{\rm new}}.
$$

The coefficient refinement map duplicates that one coordinate:
$\lambda_i$ becomes $(\lambda_i,\lambda_i)$ and every other coordinate
is unchanged. It is injective, and the displayed tensor identity shows
that it sends every old valued relation to a new relation with the same
value. Target boundaries persist: the old $L_i$ is the right child's
lower boundary, and the old $H_i+1$ is the left child's upper boundary.
Every old zero atom therefore splits into atoms with the same certified
exclusion. Retain old readable descriptors and old certified rows; changes
of basis or storage do not justify forgetting their mathematical span.
Thus

$$
 \dim\mathcal L_{\rm new}\ge\dim\mathcal L_{\rm old},\qquad
 \psi_{\rm new}\le\psi_{\rm old}+1,
 \quad\psi=t-\dim\mathcal L_W.
$$

This remains true if a child mask or window is empty. Allowing its formal
coordinate and its known zero relation makes the injection explicit.
At a fixed partition, acquiring more correctly valued rows or a larger
readable space cannot increase $\psi$.

For a finite persistent trace, let $a_j\in\{0,1\}$ record a source-cell
split and let $g_j\ge0$ record a certified decrease of the defect, with

$$
                 \psi_{j+1}+g_j\le\psi_j+a_j.
$$

Telescoping gives

$$
             \sum_jg_j+\psi_T\le\psi_0+\sum_ja_j
                    \le t_0+q=O(n).
$$

This is a bound on the total available local rank progress, not a bound
on the number or cost of failed proposals. It counts no Gaussian writes
or cache accesses for free. If a policy discards certified mathematical
span, those losses must be charged as additional injections; the stated
$O(n)$ bound then no longer follows solely from the source cuts.

## 5. A precise paid-progress law to prove next

Consider an actual public, history-dependent acquisition policy on this
fixed $N$. While the current target is unreadable, let $C_j\ge1$ be the
whole paid cost of one attempt and $G_j$ its resulting local defect
decrease. Include descriptor proposals, fingerprints, all failed tests,
helper caps, Gram acquisition/cache access, zero/intersection reductions,
coefficient and provenance work, and retention. Suppose every reached
unreadable history satisfies the substantive inequality

$$
       \mathbb E[C_j\mid\mathcal H_j]
          \le B(n)\,\mathbb E[G_j\mid\mathcal H_j].
$$

Summing first over a stopped finite trace and using the deterministic
budget above bounds the expected acquisition work by
$B(n)(t_0+q_{\max})$, with the public cut bound
$q_{\max}=\lceil\log_2(S-1)\rceil$. Equivalently, one can retain
$B(n)(t_0+\mathbb E q)$ when the reached cut count is random.
Nonnegative limits give the same bound for the full persistent trace.
The unit charge per attempt excludes an infinite zero-cost stall, so the
expected attempt count is finite. Once $\psi=0$, every local query is
readable. The policy must continue acquiring while its target remains
unreadable, and stop attempting acquisition as soon as that target is
readable. An unresolved return is not successful termination; restarts
that discard certified state require their additional injections and
costs. Add separately the polynomial boundary,
branch and final-verification work outside the attempts. No independence
between attempts or prefixes is used.

A sufficient local formulation is expected whole-attempt cost at most
$\mu(n)$ and conditional probability at least $\eta(n)>0$ of a certified
gain of at least one. Then take $B=\mu/\eta$. These bounds must hold on
the actually reached histories, including all failure costs; they are
not averages over an unrelated input or seed distribution.

For sampled coordinates, one may instead couple to the exact ideal
trace and use the existing declared faithfulness/error and capped-retry
theorems. The law above is not justified by observing a spurious sampled
rank gain. Nor does a finite arithmetic certificate prove the law.

The constructive checkpoint is now specific: propose translated
gate-prefix descriptors from the current source/cofactor boundaries,
acquire their full readable relations, and measure their **certified
intersection gain** in this $O(n)$-injection local quotient. The present
derivation supplies the state, exact update and progress observable. It
does not yet supply a policy with a polynomial $B(n)$, or even guarantee
that the current bounded catalogue has a useful gain.

## 6. The semiprime promise further reduces the active defect

The distinct odd-semiprime promise gives an additional, semantic source
of valued rows. There is exactly one proper divisor in $[2,S]$, not just
an odd parity of an unknown number of divisors. After a truthfully
certified branch, let $I$ be the retained interval. Every source cell
outside $I$ individually satisfies $z_i=0$, and the cells inside $I$
have total integer count one. Install the individual outside-zero rows
and the active count-one row in $P$, with this promise and the certified
branch as their provenance. These are not product-range certificates in
$Z$, and individual zeros do not follow from a parity-zero sum alone.
The count-one branch principle is already formalized in
`PrefixParityIsolation`; this geometric consequence is ordinary.

No previous reached cut lies strictly inside the current nested interval:
at its creation the chosen branch retained only one side, and every later
interval stays on that side. Therefore the active source cells are exactly
the current interval's intersections with the original annuli.

Once a positive upper-child answer is selected, the current interval
$[\ell,r]$ has $r<2\ell$. Every subsequent nested child retains this
inequality. Such an interval intersects at most two original dyadic
annuli. Hence at most two source cells are active between queries; inserting
the next bisection cut creates at most three before its answer is known.
The outside-zero coordinate vectors and the nonzero active count-one
vector are independent relations. With $a$ active cells they give

$$
              \dim\mathcal L_W\ge t-a+1,
              \qquad \psi\le a-1.
$$

Thus the local defect is at most one between queries and at most two
just before a new answer, after the first positive upper selection.
The initial sequence of all-lower selections can still intersect
$O(n)$ annuli; the earlier global injection bound covers it. It may also
reach a singleton without any positive upper answer.

This bound concerns the local diagonal **output quotient**. Preserve
the old certified span and every outside-support component of proposed
global tensors. It does not assert that a constant-size readable
catalogue supplies the remaining one or two relations, that outside
feature coordinates disappear, or that their acquisition is cheap.
It sharpens the next constructive task: find a paid readable relation
that separates the next child in this small active quotient, using the
actual interval/cofactor boundaries and semantic promise rows.

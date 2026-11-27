# Incremental quadratic saturation with one persistent matrix

The operator
\[
 L(R)=\left(R+\sum_{i=1}^{V}x_iR\right)\cap F_2
\]
from [quadratic case saturation](quadratic-case-saturation.md) need not be
computed by rebuilding a complete cubic matrix after each rank gain. One
persistent echelon basis and a queue of new quadratic rows compute its
least fixed point. The fixed-chart coefficient-bit bound improves from
the earlier conservative \(\widetilde O(V^{11})\) to
\(\widetilde O(V^9)\), after acquiring an initial quadratic basis.
This is an inference-cost theorem, not a useful-rank or factoring theorem.

The abstract linear invariants and terminal leastness are checked in
[QuadraticWorklist.lean](../formalization/Wimmelbilder/QuadraticWorklist.lean).
The Boolean degree identification, echelon implementation and machine-cost
bounds below are ordinary proofs. No Python implementation is asserted to
be formally verified by that module.

## 1. Exact worklist algorithm

Work in the squarefree Boolean algebra
\(\mathcal B_V=\mathbb F_2[x_1,\ldots,x_V]/(x_i^2-x_i)\).
Let \(F_d\) consist of degree-at-most-\(d\) polynomials, and write
\[
 C_d=\dim F_d=\sum_{j=0}^{\min(d,V)}\binom Vj.
\]
Supply \(I\) quadratic input rows whose span is \(R_0\subseteq F_2\).
All rows must be consequences of the same genuine original assignments.

Order the \(C_3\) columns by degree, with cubic columns above quadratic
columns. Maintain a descending-leading-pivot echelon table \(E\), whose
span is \(S\subseteq F_3\), and a queue initially empty.

1. Insert every input row into \(E\) by clearing existing leading pivots.
   Whenever a nonzero remainder has a new pivot, store it unchanged.
   If its degree is at most two, append a reference to this stored row
   to the queue.
2. For each queued row \(r\), in a fixed order, form and insert
   \(x_1r,\ldots,x_Vr\), Boolean-reducing their monomials. Any new
   low-degree pivot rows enter the same queue.
3. Stop when all queued rows have had all \(V\) products processed.
   Return the span \(R\) of the low-degree rows in \(E\).

Old echelon rows are never altered or deleted. An inserted zero remainder
creates no queue entry. A cubic product that reduces to a new low-degree
pivot does create an entry. Every row in the queue is processed once,
including constant and affine rows; no multiplication of a degree-three
row is requested.

A resource stop retains sound partial rows, but is not a fixed-point
certificate. If a constant contradiction is found, an implementation can
report that verified contradiction without completing the queue; it must
not label the resulting incomplete space the saturated space.

## 2. Why every low consequence is processed

Distinct echelon rows have distinct leading pivots. In any nonzero linear
combination, the largest leading pivot among the chosen rows survives.
Consequently
\[
 R=S\cap F_2
   =\operatorname{span}\{e\in E:\deg e\le2\}.             \tag{1}
\]
This identity does not require a reduced echelon basis. It requires a
consistent degree ordering and no change to a row after it is queued.
In particular, a later inserted cubic row does not silently turn an old
cubic row into a new unqueued low row: every new low dimension appears as
a newly inserted low pivot.

There are only \(C_2\) low columns, so there can be at most \(C_2\) queue
entries in the entire fixed-chart run. The abstract finite cardinal
implication is checked as `worklist_queue_card_bound`; distinct pivot
labels and (1) are supplied by the ordinary echelon argument.

At queue exhaustion, every variable multiple of every low basis row has
been inserted. By linearity,
\[
 x_iR\subseteq S\quad\text{for all }i.
\]
It follows that \(L(R)\subseteq S\cap F_2=R\). The reverse inclusion is
immediate, so \(L(R)=R\). This is the checked abstract statement
`worklist_terminal_fixed`, under its explicit terminal-image premise.

## 3. The result is the least fixed point

It is not enough to compare persistent cubic rows directly to a quadratic
space: those cubic rows need not belong to that space. Instead let
\(U\subseteq F_2\) be **any** \(L\)-stable space containing \(R_0\), and
put
\[
 T(U)=U+\sum_i x_iU.
\]
Maintain the invariant \(S\subseteq T(U)\). It holds initially. Whenever
an inserted row produces a new low row \(r\),
\[
 r\in S\cap F_2\subseteq T(U)\cap F_2=L(U)=U.
\]
Every product \(x_ir\) therefore lies in \(T(U)\), preserving the
invariant. Thus the terminal \(R\) lies in every such \(U\). It contains
\(R_0\) and is itself stable, so it is the least stable extension.
The checked results `worklist_stable_envelope`, `worklist_low_le_stable`
and `worklist_terminal_least` formalize these implications for a supplied
low submodule and a family of linear operators.

This also proves equality with the earlier repeated-pass saturation:
monotonicity and finite-dimensional rank growth make its limit the same
least \(L\)-stable extension. The result does not depend on queue order,
input row order or pivot choices that satisfy the stated invariants.
Those choices can change finite work and intermediate resource exits.

There is an exact derivation-system interpretation. Allow arbitrary linear
combinations in \(F_3\), and apply multiplication by one variable only to
a consequence in \(F_2\). The persistent terminal space is the least space
closed under these rules and containing the input. The abstract invariant
`worklist_le_closed` proves containment in every such closed space.
This is a precise filtered inference system; no broader convention for
polynomial calculus is silently assumed. In particular, a convention that
also permits multiplying cubic rows whenever Boolean reduction lowers the
result back to degree three allows a different rule.

Every current matrix row has degree at most three, but its expanded
certificate in the original generators can have much larger degree after
iterations. Local inference degree and expanded certificate degree are
different quantities. Soundness follows from the local multiplications
and row additions, without expanding the latter certificates.

## 4. Bit work, storage and refreshed charts

Let \(Q\le C_2\) be the number of queued rows. There are exactly \(VQ\)
requested queue products and at most
\[
                         I+VC_2                         \tag{2}
\]
source-row insertion attempts. Each attempt clears at most \(C_3\)
pivots; an elementary dense row XOR costs at most \(O(C_3)\) bit work.
Thus a conservative coefficient-bit bound is
\[
             O((I+VC_2)C_3^2).                          \tag{3}
\]
If the input is already compressed to at most \(C_2\) independent rows,
(3) is \(O(V^9)\). Reading and compressing a larger supplied generator
list is additional work; its size is not hidden in \(V\).

A product \(x_ir\) can be constructed by visiting at most \(C_2\)
monomials of its low row, adding the one variable to each support and
cancelling duplicate monomials. Across the queue this is at most
\(VC_2^2\) term visits. Monomial encoding, column lookup, pivot indexing,
validation and shifts add polynomial bit costs. With explicit sorted or
directly indexed finite tables they fit a conservative
\(\widetilde O(V^9)\) overall bound after initial basis acquisition.
The arithmetic field is \(\mathbb F_2\); no unit-cost assumption is made
for unbounded integers.

The persistent coefficient table uses \(O(C_3^2)\) bits. Queue references
use \(O(C_2\log(C_3+1))\) bits; copying low rows instead would cost
\(O(C_2^2)\) extra bits. Source input, indices, pending products and optional
trace/certificate storage must also be charged. A replay DAG of parent
row references and elimination pivots has polynomial size; an expanded
original-generator certificate is not automatically included in these
bounds. Saving every dense intermediate row can substantially increase
storage and must have its own cap.

After an affine chart change, preserve every acquired quadratic row,
lifted through the original-variable anchors or an explicit substitution
map. Substitute all those rows and the immutable original equations into
the new chart, compress the resulting quadratic input, and start a new
worklist. Products, column indices and queue references from the old chart
are not reusable without a separate transport proof. There are at most
\(V_0\) independent affine dimension decreases. Applying (3) afresh gives
a loose \(\widetilde O(V_0^{10})\) closure-phase bound when each initial
basis is already acquired; input processing, substitution and final
candidate checking remain additional charged work.

## 5. What this does and does not acquire

This construction removes redundant matrix rebuilding from a stronger
sound inference procedure. It does not assert that its fixed point is the
full vanishing ideal of the original Boolean solutions, or that the
first-factor image becomes small on every multiplication instance.
The [bounded worklist implementation](quadratic-saturation-experiment.md)
now retains the full quadratic queue on both declared residual charts for
$N=10403$. It is distinct from the earlier one-pass calculation and
affine-only refresh. Both public affine readouts verify the two ordered
factor assignments; one queue exhausts and the other reaches its unchanged
XOR cap. All work performed before either readout is charged.

### A separate two-point certificate can settle an unfinished queue

Let $a\ne b$ be two independently reconstructed genuine parameter points,
and let $E:F_2\to\mathbb F_2^2$ evaluate a polynomial at these points.
The constant polynomial $1$ and any coordinate on which $a,b$ differ have
independent evaluation vectors, so $E$ is onto. Rank-nullity gives
$\dim\ker E=C_2-2$. If $C_2-2$ independent retained quadratic rows all
vanish at $a,b$, their span $R$ is therefore exactly $\ker E$.
Every coordinate multiple of a row in $R$ still vanishes at both points.
Consequently
\[
 \left(R+\sum_i x_iR\right)\cap F_2\subseteq\ker E=R,
\]
so $L(R)=R$. Together with the reachability invariant from Section 3, this
identifies the least fixed point containing the initial rows, even if the
producer has not processed its whole queue. It does not claim that its
stored cubic space contains every terminal variable product.

The [independent audit](../code/results/quadratic-saturation-audit.json)
binds this certificate on both actual charts: ranks $629=631-2$ and
$945=947-2$, two genuine points obtained from the public projected readout,
all low-row evaluations, and the explicit differing-coordinate witness.
The seed-0 producer remains `resource_limit`, with 783 of 945 low rows
processed. Semantic fixed-point certification is a separate conclusion;
it does not erase performed work or convert the resource exit into queue
exhaustion. Rank-nullity and the row-space identification here are ordinary
proofs, not claims that the Python evaluator was formalized.

[SemanticFixedPoint](../formalization/Wimmelbilder/SemanticFixedPoint.lean)
checks stability once the retained space is identified with the low
evaluation kernel, together with the explicit two-point surjectivity
witness. The dimension comparison itself remains an ordinary proof.

A general arithmetic theorem would need useful projected rank or a
conditional successful-update law on a publicly chosen factor-containing
class, with complete preparation, worklist and verification costs. The
next acquisition tests concern a broader declared multiplication family,
not a second implementation of this same closure. An early projected
readout may avoid processing unnecessary remaining queue entries, but
its invocation schedule and completed checks must also be charged; the
current experiments paid all their recorded work before readout.
For fixed deterministic input and a completed fixed point, merely
reseeding the queue cannot enlarge the result. No acquisition probability
is supplied by the polynomial stopping bound.

# Research status

This cumulative log retains earlier stages and their then-current targets.
For the present result and route, start with the [front page](../README.md).
The [critical path](crown-jewel-critical-path.md) and
[complexity table](complexity-for-blake.md) are maintained separately.

The research question is whether structured sources or coefficient-dependent dynamics can lead to a probabilistic algorithm whose expected bit complexity is polynomial in the bit length of a semiprime. A successful conditional reduction is progress toward this question; it is not a proof that the condition can be obtained efficiently.

## Current priority: prove polynomial expected work

We are prioritizing a uniform probability-and-bit-cost theorem before practical tuning. The large timings measure individual attempts, not expected time to find a factor. Every unit has a positive relation of at most the input bit length; the new [checked existence theorem](../formalization/Wimmelbilder/RelationExistence.lean) makes clear that efficient acquisition is the unresolved step. See [the acquisition target](relation-acquisition-target.md) for the precise quantifiers.

The [critical-path review](critical-path.md) now identifies the exact missing theorem and reviews the available constructions. The [conditional reduction](polynomial-reduction.md) proves expected polynomial bit work from uniformly frequent verified relations. The [matrix](acquisition-interface.md) and [graph](relation-graphs.md) constructions supply positive certificates; the [adaptive trace analysis](adaptive-power-selection.md) bounds one specified selector. The [image pool](image-collision-pool.md) and [shared-anchor forest](image-collision-forest.md) have exact conditional laws, with their image-size premise retained.

The latest conditional algebraic improvement is
[fixed-degree flat completion](degree-flat-completion.md): a sound
space $R\subseteq F_D$ with $F_D=R+F_{D-1}$ suffices without prior
saturation. Exact defect repair costs $\widetilde O(V^{3D})$ after
input-basis acquisition and gives the least stable space, with at most
$C_{D-1}(V)$ Boolean candidates. The higher-degree helper passes 236 exact
comparisons, in addition to the earlier quadratic prototype's 4,405.
Flatness acquisition is unproved; logarithmic projected rank or a
polynomial mean-cost/success ratio remains the weaker primary target.
An additional boundary-only alternative is now proved and probed: acquire
the quadratic preimage on observed factor bits, then use either a small
affine cover or a flat quotient to obtain checked divisor candidates.
Boundary flatness can hold at large affine rank; it is incomparable with
the small-affine-rank condition, not a claim of uniform arithmetic progress.

The [full cubic-source continuation](higher-boundary-completion.md) now
acquires genuinely new boundary equations in two of the four remaining
geometric states. All four degree-three boundary queues complete, with
flatness defects 14, 35, 32 and 35 and no additional factor. One acquired
cubic has an explicit new quadratic consequence obtainable by eligible
cubic multiplication. The [independent audit](higher-boundary-completion-audit.md)
distinguishes these completed boundary computations from the old capped
global queues. This gives a specific next inference step, without a
general progress-rate conclusion.

The [shared-basis implementation plan](eligible-cubic-implementation-plan.md)
improves the eligible-cubic closure bound to
$\widetilde O(IC_3^2+V^9)$ work and $\widetilde O(IC_3+V^6)$ storage.
Its restricted-kernel premise is Lean-checked, and its dynamic matrix
primitive passes 46,900 updates on 817 matrices. The complete ambient
engine is still to be implemented and independently checked.

A [shared-separator contraction](shared-boundary-tensor.md) now counts
the joint zeros of two acquired cubic boundary equations using two
eight-entry tables. It obtains 84 from 64 local evaluations and eight
products, matching the earlier independent count without a new full
assignment enumeration. This is one completed sharing example on an
actual acquired arithmetic boundary; a useful representation bound for
the full multiplication family remains open.

The same local masks now supply [all small pin queries](shared-boundary-moments.md):
29 moments recover all 99 one- and two-bit restrictions, with no new
polynomial evaluations in production. Independent replay checks every
count. The resulting support remains the 84-word relaxation, so the
original two-point isolation premise is not supplied by these counts.

The [four-state quotient](shared-boundary-syndrome.md) now preserves all
of those moments and restrictions through exact fiber sums. Independent
replay checks every contribution and count. Its smaller contraction uses
110 products rather than 154, with 40 doublings and quotient acquisition
separately charged. A noninvariant private mixed message is summed over
fibers; replacing it by a representative would give a wrong answer.

[Divided Frobenius](valuation-frobenius.md) provides another exact
inference route: $2^{k+1}\mid q$ iff $2\mid q$ and
$2^k\mid(q^2-q)/2$. Its pointwise certificates are Lean-checked and
recover the direct quadratic full-adder constraints. Degree and support
growth must still be charged; cheap evaluation alone does not establish
cheap consequence closure or the missing arithmetic acquisition rate.

The current arithmetic counting target now requires **parity alone**.
The two proper ordered-factor solutions have different first-factor bit
vectors, so scanning unary one-bit pins finds an odd count in at most
$n$ queries. That pin isolates a singleton. Each remaining bit is read by
adding just its own pin to the isolating pin, using at most $n-1$ further
queries that can run in parallel. The
[checked finite identities](../formalization/Wimmelbilder/TwoPointIsolation.lean)
support this deterministic isolation; the resulting target is an evaluator
for at most $2n-1$ networks with at most two unary pins each, with no
accumulating prefix or new comparator tensors.
See [parity isolation](parity-isolation.md).

The [packed moment backend](residue-moment-contraction.md) now implements
that readout in two shared-residue contractions: all first moments, then
one selected second-moment row. Its coefficient algebras have dimensions
$n+1$ and $2n$. For a fixed schedule whose identities remain valid over
these algebras, the lift costs $O(n)$ bit work per scalar operation.
The code tests full packed coefficients, retaining nilpotent terms that
scalar-zero pruning would discard. Its complete $N=15$ control recovers
$3$ in two actual passes; no polynomial contraction-width or large-input
factor claim follows. [MomentReadout](../formalization/Wimmelbilder/MomentReadout.lean)
checks the supplied-vector row identity, not the Python contraction cost.

A newer [reverse differentiation backend](reverse-moment-contraction.md)
reduces the readout after one formal DAG acquisition to $O(W+n)$ field or
two-bit-dual operations for $W$ gates. It tapes values and reverse adjoints
and separately charges graph indices, intermediate tables and acquisition.
In its bounded $N=15$ control, a seven-gate final DAG required 44,086 joined
assignments and 91,844 symbolic requests to acquire. Thus the improvement
is in extraction after acquisition, not a theorem that the arithmetic
circuit is cheaply found. [ReverseDifferentiation](../formalization/Wimmelbilder/ReverseDifferentiation.lean)
checks fixed-expression square-zero expansion and reverse/forward pairing;
shared-DAG implementation and machine costs remain ordinary arguments.

The current source target is more quantitative. [Local collision mass](local-collision-mass.md) has the checked identity $s=A+B-2Q$ and sufficient lower bound $s\ge|A-B|$ for two independent draws from an arbitrary joint local law. Uniform-marginal coupling and polynomial-cost rejection have explicit limits for this fixed pair event. [Norm-one torus sources](torus-local-concentration.md) supply an exact public sampler, complete fixed-power conditioning laws, and exact coefficient/readout probabilities. At $E=N+1$, the negative-character filter is erased from the powered-output distribution; raw gcd exits have a separate exact full-attempt formula. A public source with the needed inverse-polynomial local concentration remains unconstructed.

The [manuscript](../manuscript/conditional-annihilators-and-feedback.md) is theoretical. Numerical runs and their outcomes are retained in working notes and saved data, outside that manuscript. The critical-path review distinguishes explicit polynomial-size graph covers from succinct covers and does not impose an explicit-expansion bound on the latter.

## Weighted search and the counting target

The [adaptive prime-sum branch](weighted-sum-search.md) now has an exact
raw-base rejection law and a portable bounded implementation. Combined
theoretically with the known fifth-root fallback, its expected bound is
$\widetilde O(\min\{N^{1/5},1+(q-p)/N^{1/4}\})$. It is polynomial on
the promised family $q-p\le N^{1/4}(\log N)^C$ for fixed $C$; it does not
supply that gap for arbitrary inputs. Two additional Lean modules check
its certificate algebra and finite interval coverage. Successful controls
use separately constructed close-prime inputs; original-input bounded
misses remain in the working note.

The architect's [precision-two target](precision-two-counting-target.md)
remains a stronger sufficient route. Proper-factor prefix counts on a distinct
semiprime are at most two, so exact counts modulo four suffice. A
precision-preserving recursion with bounded unchanged-precision branching
would have polynomial cost. Existing contraction recovery raises precision
and does not provide the required identity or closure invariant. This
is an explicit open construction, independent of the source-rate route.
The new bit-isolation reduction no longer requires that precision: a
parity-preserving representation of its actual pinned queries is enough.

A concrete tractable contraction class is now implemented in
[`affine_mod4_contraction.py`](../code/affine_mod4_contraction.py).
For explicitly supplied local tables whose odd supports are affine Boolean
sets, write each table as $A_v+2B_v$. Its exact contraction modulo four is
the affine base count plus twice the single-insertion parities. Shared
rollback Gaussian elimination evaluates these terms in polynomial work
when the local tables have polynomial total size. The
[square-zero identity](../formalization/Wimmelbilder/SquareZeroContraction.lean)
and [affine-fiber parity criterion](../formalization/Wimmelbilder/AffineFiberParity.lean)
are checked in Lean; Gaussian implementation and cost bounds are separate
algorithmic arguments. Saved large controls are known-value contractions,
not factor-counting experiments.

For parity alone, the affine class needs only its base Gaussian system;
the even corrections require no readout. The missing step is a public
polynomial-size, parity-preserving representation of the one- and two-pin
multiplication instances in that class. The
[gauge compiler](affine-gauge-compiler.md) solves compatibility for a fixed
local gate library and proves that the unmodified schoolbook multiplier,
and one specified fusion, fail that particular gauge test. This does not
exclude a different representation or elimination scheme.

The [arithmetic frontier](arithmetic-parity-frontier.md) makes one elimination
explicit: a factor's odd reciprocal determines its partner modulo $2^m$,
where $m\le n+1$. A shared recurrence constructs its multilinear arithmetic
coefficients in $\mathrm{poly}(n)e^{2\sqrt{n+1}}$ work. The subsequent
carry-sensitive interval count is still unresolved; sparse arithmetic
coefficients do not make those Boolean tests affine. A stated fixed-degree
linear-consequence procedure would suffice if its completeness were proved.
It need only reduce to an affine candidate space of dimension $O(\log n)$,
since polynomially many candidates can then be reconstructed and rechecked.
Shared evaluation and exact candidate rechecking are now
[Lean-checked](../formalization/Wimmelbilder/BooleanConsequences.lean);
bounded-degree completeness remains open.

The live probes now include actual presentation changes in
[adder-presentations](adder-presentations.md): two-output direct adders
and sampled within-column compression trees, using the same capped
Boolean closure. [DirectAdder](../formalization/Wimmelbilder/DirectAdder.lean)
checks exact Boolean semantics and unique outputs. It also checks that
the direct equations are already degree-two consequences of the expanded
ones. Lower matrix size and different internal ranks therefore do not
by themselves establish more factor information or an iterated closure
advantage. Invertible affine coordinate changes and mere pivot seeds do
not randomize the full fixed-degree closure dimension.

For multiplication, the better readout projects a sound affine candidate
space onto first-factor bits. If its rank is $r$, enumerate just $2^r$
distinct first factors, compute a possible partner by division, and
simulate/recheck the uniquely determined original wires and pins.
[ProjectionReadout](../formalization/Wimmelbilder/ProjectionReadout.lean)
checks exact finite counting under explicit coverage and injectivity;
linear-image construction and multiplication semantics are ordinary proofs.
No such injectivity is assumed for arbitrary nonlinear systems.

A polynomial bound on $\mathbb E[2^r]$ suffices with polynomial expected
preparation and uniformly polynomial per-candidate checks, allowing rare
large ranks. A weaker direct-search target samples a public length class
and presentation and proves inverse-polynomial probability that the class
actually contains a factor and $r\le c\log n$, with polynomial capped
trial cost. Uniformly choosing among $O(n)$ classes incurs only that
factor in the probability. This route returns checked factors directly;
it need not solve every pinned parity query. Empty small-rank classes
are not successes. The generic expected-work target remains $\mu_N/s_N$
for the entire trial, with conditional-history bounds if state persists.

The earlier 96 bounded projected controls complete, including 77 incomplete
closures, under a 64-candidate cap. However, all unpinned degree-two
first-factor ranks remain $\alpha-2$, the full odd fixed-length range.
These are useful soundness and cost controls, largely bounded trial
enumeration, not evidence of a useful asymptotic rank law. That law is
unproved.

The new [affine case procedure](affine-case-closure.md) does acquire
additional first-factor information. It closes both halves of a chosen
linear form, merges their affine covers, and intersects with the current
cover. Original equations and global affine consequences remain retained;
capped branches keep conservative covers rather than becoming empty.
[AffineCaseSplit](../formalization/Wimmelbilder/AffineCaseSplit.lean)
checks this soundness mechanism and proves that the finite affine hull of
two binary points is exactly those points. Efficient acquisition of that
hull is not established.

Across six declared coordinate-split trials, three strict gains occur at
$N=60491$: projected ranks $6\to5$ and $6\to4$ for the two presentations.
The second permits the same 16-candidate readout that capped at baseline;
the remaining four trials retain their ranks. All 87 closure calls and
the unchanged cumulative budgets are recorded. A control of the
[shared-matrix procedure](case-split-derivations.md) acquires three global
affine rows and reduces internal dimension
$38\to31$ after refresh, but leaves first-factor rank $4\to4$. This
distinguishes arithmetic sharing from improved factor information. Its
degree-$D+1$ certificate applies to inherited raw row spaces, not arbitrary
iterated branch substitution.

The [random-direction theorem](random-affine-refutation.md) separates a
proved geometric rate from the missing arithmetic rate. At cover rank
$r\ge2$, a uniform nonconstant functional puts both true factor vectors
in one half with probability $(2^{r-1}-1)/(2^r-1)\ge1/3$. A single raw
ambient word has favorable probability at least $1/4$. The sampler is
public and the finite count is Lean-checked. Suppose complete trials have
conditional mean bit cost at most $M$ after every reached history.
If, conditional additionally on a favorable split, the trial commits an
empty-half refutation with probability at least $\eta$, expected rank reduction costs at most
$3\alpha M/\eta$ or $4\alpha M/\eta$, respectively, plus preparation
and final checking. This uses no cost-success independence. Caps, branch
order and installation of the update are part of the event; a partial
refutation is not sufficient.

The six random-mask controls complete 48 splits, including 27 same-half
diagnostics, but retain only one rank gain and no additional completed
16-candidate readout. Eight actual 2048-/4096-bit controls exercise only
the direction sampler. No inverse-polynomial effective-refutation rate
is inferred. Proving that rate, or another useful projected-rank law on
an actual publicly selected factor-containing class, remains the direct
search target; it does not require solving every pinned parity query.

The new [sparse structural theorem](sparse-acquisition-path.md) reduces the
unknown two-point hull to $r-1$ independent signed singleton/pair equations.
[SparseAffineSplit](../formalization/Wimmelbilder/SparseAffineSplit.lean)
checks their exact solution set, independence and sharp finite sampling
law. A polynomial catalog of $\binom{r+1}{2}$ forms preserves the one-third
geometric lower bound. The dynamic sparse wrapper is now implemented;
its 48 attempts cost 151 closure calls because repeated baselines are
charged. It produces one rank gain on the declared six-trial grid, with
no additional bounded divisor completion. The large controls test only
the sampler.

Complete catalog tests on two fixed rank-five covers for $N=10403$ find
10 geometrically favorable forms among 15, but zero effective refutations
or projected gains. This is an exact finite zero rate for those unchanged
states and that refuter, not a general obstruction. The
[full internal iteration](iterated-case-pool.md) changes the state more
substantively: on $N=2491$, its sparse pool reduces full dimension
$38\to29\to26\to1$ and projected rank $4\to4\to4\to1$, then checks the
two original assignments giving 47 and 53. The fixed-three comparison
stalls at full dimension 29 and projected rank four.

The whole-pool preflight on the two $N=10403$ direct presentations is
separately retained. [Batching](batched-case-pool.md) at most eight
selectors per call, with the same residual base and unchanged caps,
allows the actual inference to run. It reduces internal dimensions to
35 and 43, but both first-factor ranks remain five and both procedures
stop at no common affine gain. Repeated bases and the union are charged;
this is not an unexecuted pool being treated as a failure of its mathematics.

A sufficient remaining target is at least one useful catalog member at
every reached chart, with conditional probability $\sigma$ of installing
a new global affine equation and conditional mean trial cost $M$.
Uniform selection then gives a bound
$V_0\binom{\alpha+1}{2}M/\sigma$ plus preparation and checking, allowing
internal progress before projected rank drops. This uniform acquisition
premise remains unproved.

The [fixed-base pin-template cache](cached-case-matrix.md) now reproduces
exactly the old branch spaces. Five arithmetic batches reduce construction
terms from 9,004 to 3,030, but increase XOR bit work from 1,708,422 to
1,962,368 and add 65,040 full normal-form pivot tests. This is an exact
sharing tradeoff, not a new refutation rate or an established runtime win.
[PinTemplate](../formalization/Wimmelbilder/PinTemplate.lean) checks the
additive projection identities; matrix construction and cost are separate.

The stronger [quadratic case operator](quadratic-case-saturation.md)
$L(R)=(R+\sum_i x_iR)\cap F_2$ contains the common quadratic rows from
**every affine selector** in one polynomial-size cubic calculation.
Its iteration has at most $\dim F_2-\dim R$ strict rank gains on a fixed
chart. Learned quadratics must be retained through affine substitution.
[QuadraticCaseSplit](../formalization/Wimmelbilder/QuadraticCaseSplit.lean)
checks the selector identity, a strict AND example, and the abstract rank
bound; the operator/complexity theorem remains an ordinary proof.

An actual [one-pass cubic calculation](cubic-affine-quotient.md) on the two
stalled $N=10403$ charts acquires low-degree ranks 196 and 222 from old
ranks 41 and 46, including two and one new affine rows. Installing those
affine rows in a [separate degree-two refresh](cubic-affine-refresh.md)
reduces internal dimensions $35\to33$ and $43\to37$, but both first-factor
ranks remain five and both 16-candidate readouts stay capped. These
records precede the subsequent full retained-quadratic worklist.

That [worklist](quadratic-saturation-experiment.md) is now implemented.
Its [incremental proof](incremental-quadratic-saturation.md) gives a
$\widetilde O(V^9)$ fixed-chart bit bound after initial basis acquisition;
[QuadraticWorklist](../formalization/Wimmelbilder/QuadraticWorklist.lean)
checks the abstract least-fixed-point invariants and queue bound.
On the same two $N=10403$ presentations, affine ranks reach 34 of 35
and 42 of 43, both first-factor images have rank one, and the unchanged
16-candidate readout verifies $(101,103)$ and $(103,101)$ against the
original circuit. This is two public continuations of one declared input,
not a general family result.

The canonical queue exhausts at 629 processed low rows. Seed 0 reaches
the unchanged 20-million-XOR cap after 783 of 945 low rows, while its
sound partial output already permits the checked readout. The recorded
source-insertion counts are 22,061 and 33,753; all costs before readout
remain paid. The independent auditor replays 20,381 row certificates and also
reconstructs prior public acquisition. Its large 2048-/4096-bit controls
calculate actual circuit dimensions only; they perform no large closure
or factor run.

A separate audited certificate proves low-space stability for both
records: $C_2-2$ independent rows vanish at two genuine reconstructed
parameter points, and $1$ plus a differing coordinate make the evaluation
map onto $\mathbb F_2^2$. Rank-nullity identifies the quadratic evaluation
kernel, hence an $L$-fixed point. This semantic conclusion preserves the
seed-0 producer's resource status and does not claim queue exhaustion.
The points are acquired through public projected readout and original
rechecking, rather than supplied to inference.

The next primary question is useful rank on a broader declared public
multiplication family, or an actual fixed-input presentation/progress law
with all costs charged. Early projected readout could avoid unnecessary
queue tails, but was not used to discount the present runs. A separate
[eligible-cubic rule](cubic-degree-drop.md) has a checked generic
four-variable strictness certificate; its stronger algorithm is not
implemented or tested on multiplication here.
[WorklistGenerators](../formalization/Wimmelbilder/WorklistGenerators.lean)
checks exact operator-basis invariance. For a deterministic saturated
space, changing only these multipliers or queue seeds supplies no new
complete inference, although capped work can differ. Arithmetic
completeness remains unproved.

The [active-column and early-readout stage](early-quadratic-readout.md)
now has all 16 predeclared trials saved. Four baseline readouts succeed
($1517,2257$, both presentations), and six additional early readouts
succeed ($4757,8509,17947$, both presentations). Six trials at
$32881,67591,130813$ retain XOR, logical-storage or column caps. Every
performed acquisition and readout remains charged. No actual family
worklist reaches queue exhaustion; success stops the six useful runs
early, and resource limits stop the other six. Four tiny comparisons
separately check completed active versus full-universe spaces. These
records broaden finite evidence, not a uniform success law.

All low columns are present initially; append-only cubic columns embed
by zero extension into the full polynomial space. Thus completed algebra
is unchanged, even though active width and capped trajectories differ.
The new [Lean module](../formalization/Wimmelbilder/EarlyQuadraticReadout.lean)
checks the low-intersection embedding identity and the monitored-state
readout implication. Early readout preserves the final successful event
on the same continued trajectory, with each invocation charged; it does
not prove domination of a differently budgeted capped algorithm.

The [geometric-refresh family](geometric-quadratic-family.md) now runs the
same sixteen declared inputs with a fixed $7/8$ shrink threshold. A
refresh retains all learned quadratics **and all unprocessed initial
generators**, then changes the chart without resetting the aggregate caps.
There are four baseline factors, eight later factors and four caps over
54 phases and 42 installed refreshes. The two additional successes over
the early-readout family are canonical $32881$ and $67591$. No actual
arithmetic run reaches queue exhaustion. The
[independent audit](geometric-quadratic-family-audit.md) checks exact
transitions, pending inputs, derivations and public candidate readout.

The saved source's bounded temporary-list construction precedes its first
storage guard; every actual guard passes, but universal preallocation
safety is not claimed for those lists. One baseline call was repeated to
repair a driver tuple/list comparison, giving seventeen actual public
calls for sixteen outcomes; its work is retained separately. Common
aggregate caps and these qualifications are part of the result. No
uniform success rate follows from the two new finite gains.

The next proof question is arithmetic rather than another equivalent
matrix ordering. The [boundary/flatness note](boundary-moments-and-flatness.md)
provides a precise dual boundary-extension target and a stronger public
flatness condition. The new [flat repair](flat-quotient-completion.md)
removes the need to acquire saturation first. In a quotient of dimension
at most $V+1$, it closes affine-alias, idempotence and commutator
defects under the coordinate operators. Their lifted invariant space is
exactly the remaining least $L$-saturation. The completed quotient has
commuting idempotents with cyclic vector $1$, whose joint characters are
exactly the genuine solutions, including empty solution sets. The
conservative coefficient-bit cost is $\widetilde O(V^6)$ after input-basis
acquisition; all source and representation costs remain charged.

The separate algebraic prototype matches an independent repeated-$L$
calculation and literal solution counts in 4,405 controls. Nonzero repair
is needed in 4,262; 189 use a section whose representative of the unit is
not the literal constant. The added system
$R=\mathrm{span}\{x,y,xy+z,xz,yz\}$ shows why aliases are essential:
its coordinate operators already commute and are idempotent, but the
alias $\nu(xy)=\nu(z)$ must still be killed. No arithmetic input or
flatness probability is inferred from these controls. The prototype
returns rows and is not integrated into the arithmetic worklists; general
joint-eigenspace readout is now implemented in the separate boundary
probe's flat controls.
[FlatQuotientDescent](../formalization/Wimmelbilder/FlatQuotientDescent.lean)
checks abstract operator descent, not the entire implementation or cost.
Exact boundary rank one and flatness remain stronger than needed
logarithmic projected rank or a polynomial conditional cost/success ratio.
A spurious boundary functional diagnoses only the tested space's
exactness, not a general complexity obstruction. The new
[AffineRefresh](../formalization/Wimmelbilder/AffineRefresh.lean) theorem
also checks least-space image and preimage transport under explicit
filtered-projection hypotheses, rather than only fixed-image stability.

The [boundary construction](boundary-quadratic-projection.md) acquires
$R_B=F_2^y\cap\phi^{-1}(R)$ from a linear kernel, where $\phi$ substitutes
the observed affine first-factor bits. It requires neither injective
coordinates nor full-space flatness. Flat $R_B$ has at most $\alpha+1$
Boolean zeros after exact repair; they include every true factor, and
extra candidates are removed by public divisor checks. The boundary
pair-product model has affine rank $\alpha$ but only $\alpha+1$ zeros,
so this is a different sufficient criterion from enumerating an affine
cover. [BoundaryProjection](../formalization/Wimmelbilder/BoundaryProjection.lean)
also checks that every low boundary-closure consequence lifts into the
completed ambient inference space. Kernel construction and any lifted
feedback are additional paid work.

The [twelve-record probe](boundary-quadratic-probe.md) and its independent
audit continue the original early-readout partial spaces, not the
geometrically refreshed ones. This separate continuation retains six old
factor successes and six old inconclusive caps.
Canonical $8509$ reduces boundary affine dimension $4\to2$; no final
arithmetic boundary space is flat. The probe implements operator splitting
on separate generic flat systems, while literal residual enumeration is
diagnostic only and never supplies factor candidates. The audit checks all
216 kernel relations and 84 divisor candidates, with additional shifted-
section readout controls. Saved ranks, generated rows and inherited work
ledgers are not a complete new bit-operation or physical-memory ledger.
No new arithmetic success rate or larger-degree generalization is claimed.

A separate [carry-column compiler](carry-column-system.md) now streams
an exact quadratic representation with $O(n\log n)$ Boolean variables
and $O(n^2)$ terms. Actual 2048- and 4096-bit streams contain 1,090,516
and 4,286,450 terms; their known factors only verify diagnostic assignments.
They perform no counting or factor search. Arithmetic constraints use
$O(\log n)$-bit modulus $M$, even though the desired count precision is
one bit; reducing those equations modulo two is invalid. The checked
[carry telescope](../formalization/Wimmelbilder/CarryColumns.lean) supports
the ordinary count-preservation proof. A
[module-saturation alternative](affine-refresh-formalization.md#3-the-compact-carry-equations-need-a-different-coefficient-ring)
has at most $b\dim F_2$ strict enlargements over $\mathbb Z/2^b$, but
needs correctly charged torsion-aware module operations. The stable flat
space $\langle2x\rangle$ over
$\mathbb Z/4[x]/(x^2-x)$ has only the Boolean solution zero while its
quotient retains a $\mathbb Z/2$ component. This invalidates direct
quotient counting, not polynomial candidate acquisition: module flatness
is equivalent to reduced field flatness, and the field candidate list can
be checked against the original equations.

The new [precision-reduction theorem](precision-reduction-and-candidates.md)
identifies the actual limitation for the carry compiler. Every pinned odd
operand pair extends to the modulo-two equations. Plain module $L$ reduces
inside the field closure of those equations, leaving first-factor rank
$r=\alpha-2$ and terminal boundary flatness defect $\binom r2$.
On balanced classes, neither the flatness nor small-affine-rank field
readout becomes useful from this rule. Additional content division at
the correctly reduced precision is sound and can escape this containment;
no valuation-aware implementation or rate theorem is claimed. This scope
does not exclude other higher-precision inference. An additional exact
carry-free window description leaves just operand bits and joint quadratic-residue
interval tests. [CarryWindows](../formalization/Wimmelbilder/CarryWindows.lean)
checks its finite recurrence and endpoint identities. The new
[exact window counter](carry-window-counter.md) uses Boolean restriction
and a deterministic trie of complete canonical residual states; its cost
is polynomial per distinct state. All declared bounded counts agree with
literal products, but no nonterminal cache reuse occurs.

For completed low-interleaved counting with this exact normalization,
a surviving-prefix argument now proves at least $2^{t-1}$ distinct states
when $b+1\le t$ and $2t+2\le\min(\alpha,\beta)$, exponential in the balanced
regime. This concerns that order and constant-pruning/key rule, not other
orders or semantic aggregation. Indeed the full parsimonious two-solution
tensor has rank at most two across every variable cut. Its compact semantic
decomposition exists, but no public polynomial-cost acquisition from the
local arithmetic description is supplied. Stronger exact aggregation or
another explicitly analyzed representation remains a constructive target;
a small final support alone does not give it.

The roadmap in
[critical-path.md](critical-path.md#9-next-measurable-proof-questions)
separates three sufficient alternatives: a useful direct projected-factor
rank law, tractable shared-residue/moment elimination, or another acquired
parity-preserving arithmetic representation. None requires all the others
to work. The representation, complete trial cost and useful probability
must be proved together; the current data do not establish them.

## Checked chain of implications

Write `n` for an input bit bound. Let `a > 0` be an annihilating order bound for an element `x`, let `E` be an existing exponent, and let `S > 0` be a compiled source.

1. The prime divisors appearing in differences of `1,b,...,b^m`, for `m >= 2`, are exactly those appearing in `b` and `b^k-1` for `1 <= k <= m`.
2. If `a < 2^n` and every prime dividing `a` divides `S`, then `a` divides `S^n`.
3. It suffices to cover the primes of `a/gcd(a,E)` to obtain `a | E*S^n`.
4. In any monoid, `x^a = 1` then implies that the stream starting at `x^E` and repeatedly raising to `S`, for `n` steps, ends at one.
5. In a finite process with at most `B` available controls per state, a successful control word of length at most `d` gives success probability at least `B^(-d)` under fresh uniform choices from the available controls.

These statements are proved in [Lean](../formalization/README.md). The fifth statement explicitly assumes reachability. It applies to a joint state with one shared control; it does not require independent local components.

## What the large measurements establish

The order-source experiment ran twelve full streams at actual 2048- and 4096-bit input sizes, using three fixed recipes and two paired raw draws per size. All missed. Six separately computed final powers agreed with the streamed endpoints. Two further native Lean evaluations reproduced full-stream endpoints at these sizes.

For these fixed sources, residual image orders give exact upper bounds on raw success probability, ranging from `2^(-1018)` to `2^(-2040)`. These bounds include initial nonunit draws and the halving branch. They use the certified factors diagnostically and are not estimates from twelve misses. They do not apply without further argument when the source itself depends on the sampled element.

The coefficient-feedback experiment completed sixteen trajectories of three readouts and two additional degree-24 acquisitions. All missed. There were 42 distinct experimental quotient powers after exact-query reuse. The observations establish feasibility at small quotient degrees, not a general reachability estimate.

## Next mathematical targets

- Prove that a publicly generated source covers enough residual order support with inverse-polynomial probability, while charging its construction and representation costs.
- Alternatively, prove that an inverse-polynomial fraction of initial joint states admit separating control words with inverse-polynomial `B^(-d)`. Together with the checked control theorem, this would give an explicit success bound.
- For sample-dependent sources and feedback, count the actual joint law. A uniform-source estimate cannot be reused after conditioning on a relation extracted from that same source.
- Separate space savings from arithmetic savings. Shared tables and streamed exponents help only to the extent that the costs of construction, lookup, readout, and coverage are all bounded.
- Seek a uniform useful-rank or conditional progress theorem beyond the saved 16-trial family. Sound full-space flatness now suffices through exact repair before stability; boundary flatness gives another candidate route, incomparable with small initial affine rank. None has a uniform arithmetic acquisition law. A polynomial cost/success ratio remains the common sufficient target. Keep completed queues, capped partial output, semantic certificates and early readout distinct. The stronger eligible-cubic rule remains an unimplemented alternative.
- Construct a polynomial-size, parity-preserving representation for the required one- and two-pin arithmetic queries, prove a tractable shared-residue elimination law, or prove useful direct projected-factor acquisition. The last alternative needs good rank on an actual publicly sampled length class, not every pin set. Few final solutions alone establish none of these bounds.

No finite collection of failed seeds rules out a probabilistic algorithm.
For fresh independent trials on each fixed input, the relevant expected
restart work is the ratio $\mu_N/s_N$ of mean bit cost to success probability;
cost and success within a trial may be correlated, and rare expensive runs
are allowed. Conditional bounds are needed when state persists between
trials. See [expected weighted search](expected-weighted-search.md).

## Scope of this repository

This is a curated starting point from a longer mathematical discussion. It includes the currently checked Lean development and portable versions of the latest experiments. It does not claim to archive or formalize every earlier round. Complexity assessments and the manuscript distinguish checked theorems, ordinary mathematical proofs, observations, and open premises.

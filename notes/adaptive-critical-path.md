# An adaptive mathematical route, with explicit branch points

The next decisions concern **what information is acquired, how it is
represented, and what the readout can certify**. They are not a calendar
schedule. Several reductions and one actual shared contraction are
complete; the required arithmetic expected-work theorem is not.
This roadmap concerns distinct odd semiprimes, on each fixed public
input $N$ of bit length $n$. Length classes and presentations must be
constructed or sampled publicly, with their costs included.

**The current priority is theory only.** Implementation milestones,
experimental comparisons and control plans retained below are historical
or deferred until the theoretical proof is complete. They are not the
current work schedule; no new numerical run is proposed here.

The [complete critical path](crown-jewel-critical-path.md) now fixes the
endpoint: an unconditional classical polynomial expected-time algorithm
for every semiprime. Every acquisition and progress statement used in
that endpoint must be proved. The active proof search is acquisition of
the initialized binary digit selector; the other branches below are retained mathematical
alternatives.

## Current tensor branch

The recorded route has three concrete arithmetic branches. The active
binomial branch now has a public cutoff pool and a binary descent with
only one continuing child. Its remaining target is paid acquisition of
the scalar sign, with a fully initialized matrix recurrence as an exact
representation. Whole-chain caps give expected
$O(n^2(T(n)+\mathrm{poly}(n)))$ once the promised mean $T(n)$ is
proved. The square-root cofactor tree remains an alternative. The other two branches still need useful
original-prefix progress:

| Branch | Established structure or algorithm | Next decisive statement | What changes the route |
|---|---|---|---|
| [Binary selector chain](binary-digit-selector-descent.md) | A normalized quotient-digit polynomial gives the correct componentwise sign. Gcds return a factor or a literal sign selecting one original parity subprogression; $O(n)$ states per root suffice | Acquire the initialized scalar or a useful sign/factor output with polynomial conditional mean | The matrix-product input is known. A short recurrence must still be acquired at its numerical length. Whole-chain caps charge off-promise work; exact sum evaluation may be replaced only by a proved sign or factor guarantee |
| [Block cofactor descent](progression-cofactor-descent.md) | The actual cofactor moments select the unique vanishing block; a factor exit or at most three square-root-length children preserve a separating path. The complete tree has polynomially many nodes in $n$ | Prove a public pair-or-factor job with polynomial conditional mean on separating rectangle calls | The tail is queued before acquisition. A common cap charges all other calls, even without an off-promise correctness or completion guarantee. The three-coordinate update still requires acquired subtree products; its size alone proves no acquisition bound |
| Joined carry rows | Exact three-state tensors, or six with the range guard; an exponential identity minor at the joined horizontal cut | Acquire the joint suffix-weighted original-prefix contraction, or avoid this unrestricted retained boundary | A polynomial-state horizontal chain is ruled out for the stated block. Full-suffix preprocessing, different two-dimensional orders and actual visited-state/profile bounds remain separate possibilities |
| Complete alignment readout | Polynomial complete menus for the patched family, now with a uniform local no-gain theorem; moment/product catalogues for broader partitions | Retain an independent selector on low cells and prove an actual useful local certificate without losing the original queries or hiding its acquisition | Outside phases alone cannot progress in the proved top-class regime. A new low-cell selector changes the coarse geometry; its scale acquisition and query readout must both be established |

The [binomial boundary reduction](binomial-boundary-factor-reduction.md)
now cancels the whole alternating internal prefix exactly:
$A_N(B)=1-(-1)^B\binom{N-1}{B}\pmod N$.
For $N=pq$, $p<q$, it equals $q$ whenever
$p\le B<\min(2p,q)$. The public cutoffs
$B_j=\min(2^j,\lfloor\sqrt N\rfloor)$ always include one such boundary.
Thus single-scalar acquisition at these $O(n)$ public boundaries is a
sufficient route. The active cofactor descent supplies a factor-only
alternative without requiring the complete parent scalar. There is also
a [proved constant-success cutoff law](binomial-public-cutoff-density.md):
choose $S=\lfloor\sqrt N\rfloor$ with probability $1/4$, otherwise
choose uniformly from $1,\ldots,S$. The block residue
$1-(-1)^j\binom{q-1}{j}$, $j=\lfloor B/p\rfloor$, cannot vanish in
two adjacent blocks. This gives success probability at least $1/4$ for
every fixed $N$, provided the scalar is acquired exactly.

If $T_N(B)$ is its conditional mean acquisition cost, the remaining
arithmetic target is the actual weighted mean
$T_N(S)/4+3\sum_{B=1}^{S}T_N(B)/(4S)$, together with paid sampling,
preparation and verification. A whole-trial mean $\mu_N$ gives expected
factoring work at most $4\mu_N$ by fresh retries, even when cost and
success in the same trial are correlated. Rare expensive cutoffs or
internal tensor profiles are allowed by this mean; the endpoint's
quarter mass remains charged. A bounded padded sampler instead gives
success at least $1/8$. The cutoff theorem does not guarantee the
correctness or useful-output probability of an approximate or capped
scalar procedure. The contraction takes place in $\mathbb Z/N\mathbb Z$;
the earlier characteristic-two cancellation cannot be transplanted to it.

The [public singular stride](semiprime-singular-stride.md) now sharpens
the target. On the separating band,
$(-1)^B\binom{Nt-1}{B}=1-tq\pmod N$ for $t\ge1$. Thus an
$N$-way section at offset $N-1-B$ has a degree-two denominator and
a public zero-second-difference recurrence. Acquiring the remaining
initial slope would expose $q$. The representation's small dimension
is proved; its public initialization is not.

Two actual acquisition interfaces are now available for comparison.
The [harmonic contraction](thin-band-harmonic-product.md) reduces the
normalized product exactly to $NH_B$; a two-coordinate transfer acquires
the unnormalized factorial and harmonic numerator, whose final division
is singular. The [shared factorial blocks](binomial-factorial-block-acquisition.md)
instead return a factor directly on that branch, with the classical
$\widetilde O(\sqrt p\,n+\mathrm{poly}(n))$ early-stop bound.
That gives a concrete paid baseline. An improvement must acquire the
scalar or its proper-gcd event while avoiding the degree-sized block
arrays and retaining their shifted-index dependence.

The [binary-section construction](binomial-cartier-sections.md) also
has exact closed updates, but keeps $B+1$ explicit numerator
coefficients. Its checked invariant prevents pole cancellation for
unit strides. It places no such restriction on stride $N$, whose
gcd is the whole modulus and whose actual affine collapse is proved
above. The next search should therefore address singular-section
initialization or reciprocal-weight/block-product readout, rather than
repeat a unit-stride cancellation test.

Three proposed initialization shortcuts now have precise outcomes.

* [Nearby known offsets](singular-section-offset-initialization.md)
  provide cheap coefficients and shared Pascal relations, but those
  data admit every affine slope. A successful use of offsets must add
  arithmetic information beyond that relation family.
* [Matrix boundary probes](binomial-matrix-boundary-probes.md) retain
  the factor through a rank-one perturbation or reversal. Ordinary
  traces of the nilpotent correction alone discard it. The useful
  probes still require an acquired weighted prefix; their short matrix
  descriptions do not supply its value.
* [Normalized trace](singular-section-normalized-trace.md) gives a
  legal public coefficient readout. Retaining the constant-coefficient
  functional avoids an unnecessary precision lift; an integral trace
  modulo $N^2$ also suffices. Its full sequence of power indices has
  exact recurrence order $N$ for every legal unit parameter. The
  degree-two denominator belongs to the stride variable at one fixed
  power index. The next contraction must exploit the requested index
  or promised window, rather than seek a small fixed linear realization
  of all powers.

These tests have not improved the factorial-block acquisition bound.
They leave the singular-section numerator as one sufficient acquisition
target. The active cofactor route replaces that request by a pair that
preserves a factor in a shorter progression query; its capped-pass mean
bound is specified in the complete critical path.

The [retained unit evaluation](truncated-binomial-sparse-oracle.md)
sharpens the readout: on the separating band, one value of the actual
truncated polynomial at any public unit already gives $q$ by a gcd. Its correctness is checked
in SparseJetEvaluation.lean. The
[signed halving identities](binomial-signed-query-halving.md) also
isolate the exact residual contractions. For an even separating cutoff
$B=2b$, the smaller coefficient $\binom{(N-1)/2}{b}$ already has
gcd $p$, so a factor-producing child permits an immediate exit without
acquiring the residual. A public even cutoff pool covers that case.
This is a readout simplification; the child acquisition still requires
a complexity proof. The next representation must specify its public
updates, acquired entries and full cost ledger before any proposed
rank or progress estimate is counted toward the final theorem.

There is now an exact [shared-prefix compiler](odd-product-residue-batching.md#4-a-positive-shared-prefix-compiler-for-one-fixed-progression):
for $v$ declared prefixes of one fixed progression through $L$, whole-family
acquisition costs $\widetilde O(\sqrt L+v)$ ring operations. The block and
tail dataflow is Lean-checked; the shared interval-tree acquisition and
cost are ordinary. This removes repeated single-query charges, including
unequal tails. The all-residue candidate still has the classical
degree-plus-value table size. Its aggregate resultant remains an
alternative target with both coefficient/value expansions avoided.
The active cofactor pair instead selects a block label and passes to
shorter children. All later batches and factor exits remain charged.

The public list also permits a weaker completion-cost criterion. Fairly
interleave its $O(n)$ resumable computations, with bit-level scheduling,
state access and verification paid. One proof-selected guaranteed-band
job completing in $T$ charged slices yields a verified factor within
$O(nT+\mathrm{poly}(n))$ pool work, regardless of whether other jobs
finish. Finite $\mathbb E T$ gives the corresponding expected bound
without independence between job costs. Any machine-simulation overhead
belongs in $T$. This makes a uniform scalar algorithm with a polynomial
bound only on the separating-band promise sufficient; the scheduler
does not know that promise's successful index. It also avoids requiring
polynomial cost at the endpoint $S$ or across the whole random-cutoff
mean. Optional shared state does not remove its acquisition charges.

The next algebraic object is the
[linked-index squaring query](binomial-shared-query-interface.md),
$\sum_{i+j=B}F_e(i)F_e(j)$ for $F_e(k)=\binom ek\pmod N$.
Its addition tensor has two carry states, but both coefficient queries
must remain attached with their actual restrictions. Seek a
binomial-specific update that acquires a value or verified factor and
controls this full shared state through the powering path. Vandermonde
closes the symbolic descriptor; it does not yet evaluate the scalar.

For the alignment branch, $h$ here denotes the moment-valuation cutoff, not
the source length class. The [odd-moment catalogue](odd-mass-moment-scale-catalogue.md)
and [bounded-valuation extension](bounded-valuation-moment-scale-catalogue.md)
replace scale guessing on a **supplied partition** by deterministic paid
acquisition. The precise candidate-occurrence bound is
$L_h=\sum_{t\le h}2^t b_t^2$, with coarse work
$4^E2^h\mathrm{poly}_k(n,e,E,q)$. Full menus are guaranteed for every
scale whose overlap graph has a component moment of valuation at most
$h$. High-valuation or zero-moment domains remain outside that coverage;
their possible usefulness is not disproved. A
[single-overlay floor recurrence](one-overlay-floor-moments.md) acquires
first moments directly in $O(en^3)$ schoolbook work, as an ordinary
algorithm awaiting implementation.

[Fixed-overlay products](fixed-overlay-mask-products.md) now remove zero
first moments as a product-acquisition obstacle. A signed dyadic logarithm
reduces the product to fixed-dimensional polynomial-weighted counts, and a
finite exponential recovers it. Root multiplicity is then controlled by
mask-cardinality valuation. The
[principal-coset sampler](principal-coset-alignment-sampling.md) can avoid
listing those roots: its acquired matching-pair mass $Q$, mask mass $c$
and stabilizer size $s$ give exact success probability $cs/Q$ when an
alignment exists. Enumerating diagonal mask pairs also spans every polar,
so the complete all-scale coefficient family is acquired soundly with
chosen high probability at a paid cost involving $4^E$ and the actual sum
of ratios $\max(1,Q/(cs))$. That sum can be exponential even when an
alignment exists; it is the next shared-family cost, not a proved bound.

A complementary [boundary primitive](overlay-boundaries-and-emergent-directions.md)
gives an exact all-scale catalogue if a small common integer difference
operator and sparse atom boundaries are acquired. Its periodic kernel is
retained through an explicit zero-valued binary subspace. A one-overlay
example proves that every product of unit-direction differences can have
exponential support, although a new nonunit direction compresses it.
Thus discovering emergent directions is a real extra theorem, not an
automatic consequence of a short generating function. Boundary discovery
and coset sampling may be combined only with all setup and failed work
charged. Neither acquisition result yet guarantees useful prefix gain.

There is now a concrete positive
[half-turn boundary family](half-turn-kernel-boundary-catalogue.md).
Pair the original interval cells after adding half-turn cuts. On pairs
spanning different old atoms, retain the physical-half selector; within
one old atom, allow a large-coefficient modular half-selector. This is an
actual refinement of the entire old partition, with at most $2E$ atoms.
The operator $(1-X^2)(1+X^{K/2})$ has sparse atom boundaries independent
of the overlay phase. Its binary kernel span has a fully known pairing
of rank at most two. The
[coarse quotient graphs](paired-selector-coarse-alignment.md) sharpen
the fixed list to at most $8e^2$ candidates, where $e\le E$ is the number
of paired cells. There is at most one free outside paired cell; its
phases determine which fixed coarse components split by exact edge-parity
conditions. The candidates plus the valued kernel family acquire the
complete all-scale menu in polynomial work. For a fixed-size template
and fixed slopes, a fixed number of phase variables can therefore use
the endpoint compiler with a fixed complete scale list.

The [low-return obstruction](patched-half-turn-low-return-obstruction.md)
now answers that phase question negatively in its stated regime. In the
top dyadic class with $L\ge16$, the two-child template has $e\le9$.
With all size-at-most-eight atom stars, every coarse scale other than
one has all nonsmall vertices in its hub component. The complete fine
menus reduce to the identity/half-turn menus and the known kernel/star
baseline. For a median parent interval with at least twenty odd points,
a paired-triangle dual survives even the refined product-range-zero rows.
The complete two-label relation space is exactly $\{00,11\}$; both
one-hot labels and the full parent mass remain for every outside phase.
Averaging those phases cannot supply progress on these histories.
The theorem excludes additional prior valued relations and arbitrary
low-cell refinements.

The minimal selector escape retains the physical-half selector $H$ and
an independent affine half-selector $G$ on the low cells, rather than
replacing $H$ there. The resulting at-most-$4e$ atoms preserve all old
interval queries. The periodic mask $H+G$ splits the quotient cells into
modular masks, so the interval low-return proof no longer applies.
This also removes the proved interval-catalogue shortcut: compact
descriptions alone do not acquire its complete scale family. The next
proof must exhibit a useful local relation against the surviving duals
and pay for the needed carry-mask acquisition; merely adding ambient
rank or changing coordinates is insufficient.

The [safe-subdivision ledger](safe-subdivision-modulus-work.md) rules out
a separate cost shortcut. For disjoint safe interval leaves with source
masses $m_i$, the retained-modulus conditions give the old chart
envelope $L_i\ge m_i-1$, hence
$\sum_i(1+L_i)\ge M_0$ for every choice of cuts. Random subdivision
cannot make that particular independent upper-bound surrogate
polynomial when the original mass is exponential. This is not a lower
bound on actual execution; it identifies the need for shared
cancellation or a smaller acquired leaf evaluator. The exact
[half-turn transfer](half-turn-mask-formalization.md) retains an
inverse lift-bit weight, so merely moving mixed terms to a smaller
modulus does not provide that missing contraction.

For unrestricted moment-derived families, endpoint-seed compilation
remains a different interface. That compiler fixes its
scale coefficients before varying endpoints; moment-derived scales change
with those endpoints. Its readable-seed counting theorem cannot be invoked
for this nonlinear policy without another reduction. One may instead choose
a public partition, acquire its moment catalogue and test its original
queries, paying each unsuccessful choice. For fixed $k$, the acquisition is
polynomial when $E,h=O(\log n)$, but useful readout remains an arithmetic
question. The whole-path alternative is a joint visited tail for
$2E+h$, including every attempted prefix, rather than uniformly small
partitions or a product of separate size/progress means.

[Point-refinement lifting](point-refinement-moment-lifting.md) settles a
preservation issue: nested full-partition refinement keeps every old
alignment row, scalar and original query. Isolating one point per supplied
scale makes that family odd-moment visible, and a bounded supplying-row
certificate gives a small existential refinement. The isolated points
encode the missing scales, so this is not a public acquisition policy.
Universal low-cutoff coverage would require $2E+h\ge n-1$; the useful
task is selective coverage and progress, not converting every scale.

All three branches must end in verified information and a cost law on
each fixed $N$'s actually reached histories. A compact row, power circuit
or complete catalogue alone does not supply that law. For carry and
alignment readout, the branch-changing criterion is useful local relation
or candidate-mass progress per fully paid trial. For the binomial route,
the separating cutoff is guaranteed and the missing bound concerns its
scalar acquisition. Failures and retained shared state are charged in
each case.

The next composition question now has a concrete
[retained carry-row tensor](retained-carry-row-profile.md).
The full row has an exact three-state description, or six states with its
range guard, preserving every factor bit and both endpoints. Its actual
three-state functions, unique paths and whole-word readout are Lean-checked.
The same full row requires affine profile at least $2^{m-3}$; the guarded
row requires at least $3\cdot2^{m-5}$. These representation-specific bounds
do not prove that a preprocessed factoring tree visits that boundary.
They do show why compact state tensors should remain available through
amalgamation. The joined state space now has a concrete
[horizontal-cut obstruction](joined-carry-horizontal-cut.md). For an
anchored block with $t$ selector bits and $m\ge2t+1$, crossing actual
low/high assignments gives a $2^{t-1}$ identity minor even when the
multiplicand and endpoint bits are interleaved. Every crossed assignment
retains its guard. Thus constant states per row do not remain polynomial
in a matrix-product chain representing this entire joined block.
The bound does not say the direct $3^t$ tuple construction is optimal.
It also does not apply to a complete network after joining its suffix,
other legal preprocessing, or a genuinely different two-dimensional
contraction order. The remaining task is the shared weighted inverse
rectangle with its suffix, rather than another compression of that
unrestricted horizontal message.

Expected profile control now has an exact
[rank-deficit histogram target](rank-deficit-profile-tail.md).
Across the actual visited prefix family, let $M_d$ count retained terms
whose rank deficit is at least $d$, and let $J$ count charged occurrences.
Then $S=J+M_0+\sum_{d=1}^D2^{d-1}M_d$.
At polynomial finite $D$, the critical tail
$2^d\mathbb EM_d\le B(n)$ gives
$\mathbb ES\le\mathbb E[J+M_0]+DB(n)/2$.
The existing caps therefore allow rare large profiles without asking every
seed to be small. The next arithmetic checkpoint is this count-weighted
tail under legal projection and cancellation; changing only an invertible
coordinate chart preserves the ranks of the same list.

The current progress gate is now broader than a readable median bit.
[Robust relation-code hulls](robust-fiber-hull-template-descent.md) split the
source into four safe pieces and accept any local relation space whose every
code fiber has a short interval hull. Full coefficient flags decide this
robust gate; actual margin/star values are acquired afterward. The alternating
row gives two fibers, each losing an outer piece. The rounded robust gate
is exactly the union of four fixed-target readability pools:
$1000,1100,1010,1110$. Its actual odd-rank cuts,
rounded bound and at most $3n$ accepted steps are Lean-checked. Keeping one
hull restores at most 15 base cells each trial. The same conditional
$O(n^2B/\eta)$ expected bound applies, with a new arithmetic robust-pool law.

A complete arithmetic exclusion now narrows the scale search.
[Inverse matchings](small-order-scale-overlay-obstruction.md) preserve every
original label for a low-displacing small-order group, even with arbitrary
endpoint choices and bounded-atom stars. This covers noninvolutive principal
unit groups; merely increasing their numerical coefficients is insufficient.
The finite functional is checked in Lean. Its assumptions include inherited
base zeros and the current parent promise, so extra verified information can
change the conclusion.

The next concrete proposal is
[targeted large-order scales](targeted-large-order-scale-sampling.md).
Public source/window points with prescribed mod-sixteen classes yield a
scale with an actual low return, order at least $2^n/8$ and four scaled
roots, in polynomial bit work. These properties escape the stated group
obstruction but do not prove useful alignment or robust hull progress.
The next decision is whether their complete joint relations produce a
nonempty robust endpoint pool, or admit another actual query-zero repair.
A single witnessed incidence is insufficient evidence of progress.

The [complete one-overlay certificate](one-overlay-complete-domain-repair.md)
now tests more than that incidence. Connecting every nonsmall vertex within
each forced overlap block reduces the whole two-scale menu, modulo known
small-atom stars, to one packet. An actual outside triangle can absorb that
packet while preserving every original local relation. This is conditional
on exact atom counts, witnessed connectivity and the named baseline.
The [fixed controls](one-overlay-connectivity-controls.md) have completed:
six small known-star certificates were obtained, while all four genuine
wide searches completed but remained inconclusive on nonsmall connectivity.
The outside-triangle success branch was not exercised. These outcomes
validate the specified acquisition and retained-prefix checks; they do not
give a wide no-gain certificate, useful target progress or a sampling law.


The current expected-work target allows rare expensive representations.
[Conditional paid progress](cost-weighted-prefix-progress.md) gives
$\mathbb E[\text{acquisition work}]\le A(n)n\log2+B_N$ from the
actual-history law $\mu_t\le A(n)\Delta_t+b_t$, with a bounded total
expected allowance $B_N$. The finite history partition, telescope and
stopped-count deductions are Lean-checked. The actual rational harmonic
potential also gives a checked finite $A(n)n+B_N$ bound from integer
candidate masses. One can weaken a uniform ratio
bound further to a progress-weighted occupation integral, while explicitly
paying zero-drift work. This concerns the joint reached process, including
retained profiles and failures; separate mean profile and initial-progress
estimates do not suffice. The remaining arithmetic task is to acquire
relations satisfying one of these laws.

[Fixed modular overlays](fixed-overlay-alignment-acquisition.md) provide
a broader polynomial acquisition interface. Keep $e$ interval base cells
and overlay a fixed number $k$ of modular predicates: at most $e2^k$
Boolean atoms preserve all original queries, even for numerically large
multipliers. Lean checks the exact finite quotient-count correspondence and realized
atom bound. Unique-quotient encodings reduce atom and overlap counts to
lattice counting in dimensions at most $k+1$ and $2k+2$. A proved
fixed-dimensional counting algorithm therefore supplies complete valued
readout for any paid polynomial-size list of declared scales. This is an
ordinary construction, not the implemented interval engine or an all-scale
catalogue. It changes acquisition without supplying the required gain law.

The next search can now avoid rejection by endpoint rarity.
[Endpoint-seed compilation](fixed-template-endpoint-seed-compilation.md)
constructs the entire structurally readable seed set for fixed base geometry,
overlay count and public multipliers/scales. Projection and fixed-number
Boolean operations give polynomial counting and seed selection. A checked
bounded-support theorem extends existence/search to a polynomial-size
explicit scale list: at most $D=(e2^k)^2$ supplying scales suffice at a
successful seed, so enumerate subsets of that bounded size. The growing-list
extension does not assert a full-union count. This moves the arithmetic
checkpoint from endpoint density to nonemptiness of affordable templates.
The initial compiler omits seed-dependent point stars and refined product
zeros; the original target is never a known equation. A subsequent
[bounded-atom extension](bounded-atom-star-seed-compilation.md) now adds
all star rows for atoms of any fixed bounded size. Ordered-point witnesses
compile their size flags through linear projections, while numerical
inverse partners and all row values are acquired after endpoint selection.
Refined product-range zeros still require another encoding.

[Constant-geometry median descent](constant-geometry-template-descent.md)
now specifies a policy that keeps this compiler's dimension fixed. Retain
only the certified child interval after a readable median cut, paying the
proof chain and discarding old global rows. Each trial has at most nine base
cells. At most $n$ accepted cuts suffice; a conditional useful-template rate
$\eta$ gives at most $n/\eta$ true-class trials in expectation. Capped class
passes and verified outputs give $O(\Lambda nB/\eta)$ expected total cost,
where $B$ pays every trial and $\Lambda=O(n)$ padded class slots. Doubling
caps remove the need to know $\eta$. The next arithmetic checkpoint is a
public template family with this reached-history nonemptiness law. It must
be proved for this policy, which does not retain all old relations; a law
for a different persistent-partition policy cannot be substituted.

A sufficient coverage branch is now
[hidden-seed dual hitting](scaling-chain-template-coverage.md). At one
existential endpoint seed per reached interval, suppose every baseline
witness to target unreadability is hit by a public random scale with
probability at least $\varepsilon$. A polynomial list then makes that seed
readable with constant probability: at most $D$ strict rank increases and
mean waiting at most $D/\varepsilon$ suffice. Alternatively the union bound
gives failure at most $2^D e^{-\varepsilon m}$. Actual finite duality,
the witness count and the weighted unreadability cover are now Lean-checked;
the independent-draw and expected-rank deductions remain ordinary.
The compiler finds some
successful seed without knowing this witness beforehand. Establishing the
arithmetic hit bound is one concrete next theorem. Directly bounding the
probability that some seed works after sampling is a weaker alternative;
a different seed may serve each list. Root coverage or finitely many span
gains alone does not supply either law.
For a fixed unreadable interval partition, the complete endpoint catalogue
limits each dual's uniform-scale hit probability to $4E^2/|H|$ on a scale
set $H$. An exponentially large uniform chain therefore needs a different
mechanism. This fixed-seed bound does not cover adaptive endpoint choice or
Boolean atoms with many physical runs; it motivates compressed overlays
and catalogue-directed scale selection on known public partitions. The
catalogue of an unknown witness seed cannot be acquired in advance for free;
joint endpoint/scale design needs its own argument.

The [joint wrapped-repair theorem](shared-mask-wrapped-repair.md) gives a
corresponding negative test for specified templates. Broad shared atoms and
private last wraps of a denominator antichain produce one simultaneous
zero-query repair for all supplied diagonals and polars. Its actual finite
column construction and valued query-image equality are Lean-checked.
The full component menu remains outside that obstruction. A proposed source
must be assessed with its whole joint target signature, not one packet at a
time.

The [nine/seven packet calculation](nine-seven-baseline-dual-separation.md)
shows why the next search must test joint query progress. One supplied
diagonal breaks a paired low-cell triangle dual, but a wrapped triangle
with zero original-query signature repairs it. In general the local gain
is the rank of the packet map on the baseline kernel minus its rank on
the zero-query subspace. A useful family must prevent those joint repairs;
ambient rank growth alone is insufficient. Complete scale-component and
multi-scale families remain possible extensions.

Two conditional bounds now separate large accepted gains from persistent
small gains. The accepted-trial bound is
$\widetilde O(n^6/\rho)$ **without a movement-moment hypothesis**.
For a policy retaining every cut, mean fractional contraction $\delta$
instead gives
$\widetilde O(n^6/\delta^4+(n/\delta)^5+(n/\delta)^{2\theta+1})$,
at most $\widetilde O((n/\delta)^6)$, for $2<\theta<5/2$.
Both require an inverse-polynomial arithmetic rate on the respective
exact policy's reached histories, with remaining overhead charged.
For persistent refinements the rate need not be known: eight fresh passes
per doubled cap preserve the same soft expected bound.
The [sparse moment construction](sparse-moment-alignment-compression.md)
compresses the complete augmented alignment matrix through shared rational
moments. Its $O(E^4)$ sparse incidences feed a small matrix in
$\widetilde O(E^4)$ work; fast linear algebra and complete component
acquisition give $\widetilde O(n^5)$ per temporary partition with
$E=O(n)$. Every compressed relation is sound. Full row-space preservation
has a proved constant probability for each acquired matrix.

The same note's capped-pass coupling makes the remaining arithmetic
hypothesis concern only the ideal exact policy's reached states.
With its public inverse-polynomial useful-acceptance lower bound $\rho$, at most
$O(n/\rho)$ trial slots and sufficiently accurate compression give
verified-factor pass probability at least $1/2$. Random finite-field
construction and failed passes remain paid. This is a reviewed ordinary
algorithmic construction, awaiting its own implementation; it does not
change the planned retained-cut experiment or any frozen engine.

The useful-gain search now has an actual geometric test:
[outer-cell triangles](outer-hub-triangle-obstruction.md) certify a
protected class of labels with identical complete-menu signatures.
The hub is fixed automatically for $N\le2^n-3$. If all currently
allowed refined labels have such untouched witnesses, the trial has
no mass gain. Thus positive movement somewhere in the partition is
insufficient; a useful construction must break relevant paired duals
or add a genuinely stronger row family. The theorem is conditional on
acquired geometry and does not assert that all sampled cuts fail.

The valued-moment interface is now Lean-checked for every draw. The
[retained-cut replay](retained-prefix-central-rank-controls.md) is complete:
16 fixed controls and 47 acquisitions, with exhaustive central-rank
distributions at ten finite histories. All ten have zero readable-cut
and one-third-reduction probability, yet positive mean fractional
shrinkage. All local relation tables agree with the baseline.
This directs the next theorem toward small persistent gains or a
stronger acquired batch, rather than repeating the same large-gain test.
These finite histories do not give a uniform drift law. A separate
implementation of fast compression requires its own fixed controls.

The [baseline progress calculation](baseline-mean-mass-progress.md) now
settles what its small gains can accomplish: a uniform central cut has
mean fractional removal at most $7/M$. A family with two growing primes
needs $\Omega(\sqrt N)$ baseline-only cuts, for every central-rank
sequence. Complete alignment and further valued rows are outside this
bound. Thus the useful next search must acquire information beyond
baseline endpoint exclusions; faster reuse of that baseline alone cannot
supply the missing inverse-polynomial drift.

The [simultaneous-boundary construction](safe-batch-alignment-endpoints.md)
gives one precise interface for such a search. Both masks of a supplied
aligned packet must have admissible boundaries; their cuts can then be
inserted together, preserving all endpoints. The inverse endpoint tests
are Lean-checked. Finding a packet that changes local candidate signatures
is still required. A broader full-partition refinement that splits the
outside cell is another possible change, requiring its own construction
and preserved-query proof before drawing any gain conclusion.

The [auxiliary refinement and length-class construction](auxiliary-full-partition-refinement.md)
now supplies that ordinary preserved-query proof and an implemented core
using a publicly supplied dyadic source-length class:
under an explicit factor-in-class promise, one central query has constant
initial cell count even at actual 2048/4096-bit widths. For class mass at
least seven, the baseline provably makes no central-cut progress, giving
a clean test for additional alignment information. A general algorithm
must pay for selecting among $O(n)$ classes, cap false-class attempts,
and return only verified proper divisors. Its thirty fixed small controls
have passed; the six declared actual-width acquisitions are running.
Their observations belong in the working controls note.

A [verified class refutation](class-refutation-and-conditional-filters.md)
can certify original parity zero if its count-one class row is the sole
unverified premise. The finite affine deduction and unique-event bridge
are Lean-checked; a producer proof-DAG interpreter remains to be integrated.
Sound conditional filters can be pooled across all classes without assuming
all their count-one hypotheses are true.

The [explicit median three-preimage packet span](median-three-packet-obstruction.md)
has a support obstruction: its new preimage legs miss the original query
vertices, leaving the paired hub dual intact. This does not bound the
complete refined alignment menu. The next targeted packet should put both
common-preimage legs in the query geometry and test the original local
relation space, rather than counting new rows alone.

The next expected-work checkpoint now has a more economical
[accepted-trial policy](accepted-mass-trials.md): retain a proposed cut
only after a verified factor or certified $M'\le2M/3$. There are at
most $O(n)$ accepted reductions, so every disposable trial has
$E,q=O(n)$ even on paths with many failures. The complete mean cost
divided by useful-acceptance probability pays for a transition.
With conditional mean $\widetilde O(n^6)$ and success at least $\rho$,
this gives $\widetilde O(n^7/\rho)$, plus preparation and final enumeration.
The policy loses information from discarded cuts; its own acceptance law
must be proved.

The [movement-supported quotient](movement-supported-alignment-quotient.md)
can improve that conditional exponent while preserving the complete
prefix family. Let $u$ count the cells moved by any alignment. Eliminate
the untouched-edge graph by a forest, retaining component balances and
the promise, then compute the complete eligible target-combination kernel.
Separation uses only at most $uE$ incident edges. Its prospective cost is
$\widetilde O(E^3(n+1)^2+(1+u^2)E^4)$.
An actual-history moment $\mathbb E[u^2\mid\mathcal H]=O(n)$, together
with all other trial costs of mean $\widetilde O(n^5)$, changes the
accepted-trial total to $\widetilde O(n^6/\rho)$.
The quotient proof and costs are ordinary; this specialized implementation
has not replaced the frozen dense-coordinate engine.

The proof target is therefore concrete: for each reached accepted state,
bound useful mass-reduction probability and full mean cost under the
same public cut law. For a finite uniform rank pool $J$ with useful
subset $G$, its exact fresh-reset cost is $\sum_{j\in J}c_j/|G|$.
The new Lean central-rank theorem guarantees new cuts, not membership in
$G$. The valued-refinement theorem proves that certified old information
is preserved, not that enough new information appears.

The retained-cut primitive and its declared independent replay are now
complete. The already saved 2048/4096-bit geometry controls remain
separate; no new wide acquisition occurred in this replay. The next
arithmetic question is whether mean fractional removal can be bounded
at every later history, or whether several simultaneously acquired cuts
produce new useful relations. Persistent cuts have $E_t,q_t=O(n+t)$;
the killed-mass tail and capped moment coupling pay for this growth.
An expected constant number of removed integers alone does not supply
inverse-polynomial fractional progress at exponential candidate mass.
Changing the policy still requires its own reached-history law.

The acquisition target now has an explicit
[diagonal prefix quotient](diagonal-prefix-quotient.md). Refining only
reached cuts leaves $t=O(n+q)$ safe cell obligations; full tensor
intersection with readable and correctly valued rows supplies their
known relation space. Each split injects at most one defect. On the
semiprime promise, certified branches give individual zeros outside the
chosen interval. After the first positive upper branch the active defect
is at most one between queries and two before the next answer.

This gives the next probability theorem a specific form: while a target
is unreadable, expected whole-attempt cost must be at most $B(n)$ times
expected certified local gain. A polynomial $B$ would give $O(nB(n))$
expected acquisition work, plus the separately charged branch work.
All failed proposals, coordinates, reductions and provenance belong to
that cost. The small defect alone supplies no useful sampler. For the
untransported common-support menu, outside-support kernels can reject an
unhelpful catalogue before Gram acquisition; global rows retain the full
intersection and cannot be projected onto the local cells.

A [public boundary pool](boundary-directed-carry-pool.md) now acquires
scales with the exact next-child pattern throughout its parent. For
candidates with one common pattern, the
[shared kernel test](aligned-prefix-kernel.md) finds a localized witness
by testing coefficient sum on an acquired outside kernel; it needs no
random subset search. The initial pool has at most thirteen scales for
$S=\lfloor\sqrt N\rfloor\ge25$. For $S\ge36$, explicit outside
quotient-two and quotient-three bands reproduce every inside evaluation
row, so its entire unshifted seed/guard catalogue has zero source
localization. Repeated sampling within that span cannot help. The
[translation-period obstruction](boundary-pool-translation-period.md)
also rules out the extra-$T_3$ tier for $S\ge96$, and more generally
all supplied translations with small enough odd common period. The next
public tier uses an odd translation near $S$ (at most sixty raw
descriptors). Its [low-slope reduction](low-slope-source-localization.md)
now confines every source-supported function to a polynomially acquired
finite candidate set. For the atom-constant local diagonal menu, direct
arithmetic on that set supplies every relation this tier could add;
a large field probe is not needed merely to obtain those relations.
Useful candidate coverage, a different feature family, or the separate
full intersection with global transported rows remains the acquisition
target. The generic clipped filter's [controls](local-gate-support-filter-controls.md)
completed 151 small and twelve wide outcomes; eight wide matrices
completed and four capped, all at GF(16) points. These validate the
implementation, not a wide support rank or actual-prefix gain.

The next shared acquisition step now has an exact
[outside-image criterion](prefix-amalgamation-joint-progress.md): pool
feature spaces before localization, because matching outside values can
produce supported directions missing from every separate kernel. Its
dimension-free criterion is Lean-checked; useful progress still requires
the actual diagonal tensor intersection. Separate containers cannot be
unioned to bound that pooled kernel.

The [global transport compiler](global-transported-prefix-intersection.md)
also supplies a concrete alternative. Include zero rows $Q+\rho_aQ$ for
unknown atom rectangles, with public endpoint-exchange scales $a=y/x$.
First test the complete coefficient intersection at $W=0$, retaining
symmetric/root rows and all corrected constants; then test enrichment by
pooled readable features. This separates actual transport gain from
the cost of gate Gram acquisition. The supplied menu has polynomial size;
neither checkpoint yet has a proved positive fixed-input gain law.

The public endpoint builder's [finite controls](boundary-gate-catalogue-controls.md)
now pass all 46 small outcomes and complete all four wide catalogues at
2048/4096 bits. Their 88 wide derived-map identities are checked globally
by the independent carry signatures. This closes catalogue acquisition
for the prescribed recipes; it does not measure pooled support or target
gain. The executed source, checker, declaration and bound specification
bytes are frozen at this checkpoint.

The [dependency presentation](transport-dependency-gram-compiler.md) now
sharpens the transport checkpoint. Independent labelled copies cannot
add a base-query value. Useful transport therefore requires actual
dependencies whose elimination constrains the base block. Pairwise
copy intersections have a deterministic modular-interval incidence
construction; their certified kernel supplies a sound partial test,
while joint dependencies may require more. Bilinear descent and its
finite generator criterion are Lean-checked. A new bounded literal
coordinate implementation has now passed its
[39-case physical-pair controls](global-transport-prefix-controls.md).
All twenty regular first-query menus completed and had nonzero copy
dependencies, but none added a diagonal relation beyond the baseline.
This fixed small-domain result does not establish a general probability
law. It directs the next test to dependencies that survive effective-base
elimination, including their interaction with readable tensor rows.

The pairwise stage now has a [sparse exact construction](sparse-copy-component-acquisition.md).
Integer boundary differences either close a component or locate a crossing
edge. Smallest-active processing needs at most $2r$ comparisons and
$O(r\log r)$ charged atom visits, giving
$O((n+1)^2(1+r\log(r+2)))$ schoolbook acquisition per relative scale
for the default path without count preflight and with $O(n)$-bit raw scales.
The complete pairwise graph need not be expanded. Relative-scale templates
can be shared for a fixed partition; their lifting and the later Gram
constraints still enter the cost. The [pure core](sparse-copy-intersection-implementation.md)
has now passed [independent certificate replay](sparse-copy-intersection-controls.md)
on all 189 prescribed small outcomes and twelve complete 2048/4096-bit
cases. The wide reference acquires the entire overlap graph by floor
counts and checks every sparse witness and seal. This closes the declared
pairwise acquisition checkpoint; it does not establish prefix gain.

The [paired-overlap and point quotient](transport-convolution-and-point-quotient.md)
specifies the next gain test. Two compatible copy equalities acquire a
base-to-base zero row. First remove a fixed public point baseline, including
singleton source atoms, retaining the exact scalar correction on every
whole row. Then measure what the readable block and transported rows add
to the remaining target quotient. In particular, projection can change a
zero-valued transport row's right-hand side. The full-convolution envelope
supplies a separate rejection diagnostic only after every declared valued
baseline row is included; literal full-space histograms are not a wide
acquisition algorithm.

This gives the averaging question a concrete primitive bound. With
$L_N=\sum_{v\in\mathcal D_N}(1+r_v\log_2(r_v+2))$ over distinct
completed relative-scale templates, expected work is at most
$\mathbb E[A_N]+O((n+1)^2\mathbb E[L_N])$. All unsuccessful and
repeated acquisition, requests, lifted rows, Gram work and readout enter
$A_N$. Small successful-path means can be used with the existing caps
and restart theorem; no independence of size and useful gain is assumed.
Proving those means and useful success for the actual prefix policy is
the remaining probabilistic step.

The [complete alignment reduction](sparse-complete-alignment-acquisition.md)
removes one redundant branch: paired-overlap zero rows equal scaled
alignment polars modulo ordinary symmetry. Their full scale range is
already covered by the boundary-anchor catalogue. Replacing its dense
graphs with sparse components gave an expected acquisition bound. The
[shared dual-bin algorithm](dual-guided-alignment-readout.md) now makes
complete local-family acquisition deterministic: at most $E^2$
independent row hits and $q$ terminal relation/dual decisions suffice.
Its soft bit bound is $\widetilde O(E^3(n+1)^2+E^6)$ for $q=O(E)$.
For $E,q=O(n)$ this is $\widetilde O(n^6)$ for one partition;
rebuilding at $O(n)$ reached partitions costs $\widetilde O(n^7)$.
The actual component-bin/span algebra is Lean-checked; the full
arithmetic search and costs remain ordinary.

The [one-hot readout](onehot-prefix-semantic-readout.md) sharpens the
next arithmetic decision. Exactly one source cell contains the smaller
prime. From the complete original-valued relations, compute the candidate
set $J$. A prefix is determined exactly when its indicator is constant
on $J$, which can happen outside the original linear relation span.
Adding every excluded-cell zero gives all such consequences in one pass:
the actual linear-map preimage identity proves saturation on the
unchanged family. The finite semantic and saturation statements are
Lean-checked. New partition cuts or additional readable families can
give further information; resampling a completed all-scale alignment
menu cannot.

The integrated prefix solver has passed its
[39 prescribed controls](prefix-alignment-readout-controls.md). All twelve
complete small menus have identical original, point and full-alignment
local relation/value spaces, one unresolved direction and two surviving
cells. Their full-menu duals are checked against every odd scale by the
independent oracle. Candidate mass is 4, 5 or 6. Eleven cases have no
moved nonsingleton cells at any catalogue scale; the twelfth has one
such scale but its dual still survives. These are fixed-partition
observations, not a test of the proposed random refinement law.

The actual 2048/4096-bit inputs have 3,073/6,145 full cells and
9,443,329/37,761,025 dense tensor coordinates. Both geometry checks
completed and stopped at the prescribed zero-variable cap before rows
or graph acquisition. No wide alignment or prefix answer is inferred.
The next acquisition test changes the partition or readable family,
retaining the existing certificates and all paid work.

The [candidate-mass corollary](onehot-candidate-mass-progress.md) now
makes that alternative explicit. Filters on different interval partitions
intersect with additive endpoint count. If actual nested updates have
conditional fractional mass reduction at least $\delta(n)$, their
threshold stopping time has an exponential tail, controlling every fixed
moment of the growing shared state. With $O(1)$ new cuts per update and
the complete alignment rebuild, this gives conditional expected
$\widetilde O((n/\delta)^7)$ work, plus separately paid preparation,
policy and final bounded enumeration. The next arithmetic question is
whether a public refinement rule attains inverse-polynomial $\delta$,
or the more general paid-mass law. A split alone preserves mass; only
sound exclusions count as gain. The present first-prefix engine does
not yet implement this nested random policy.

The [central-rank policy](central-candidate-cut-policy.md) supplies a
specific next sampler. Choose a rank in the middle third of the actual
candidate integers and insert the cut immediately after that candidate.
At most one source and two cofactor boundaries are new. Read its
weighted safe-obligation query after complete acquisition and one-hot
intersection with retained exclusions. A determined answer removes at
least one third of the old candidate mass. Thus a reached-history
readable-event probability $\rho(n)$ gives $\delta=\rho(n)/3$ and
conditional expected $\widetilde O((n/\rho)^7)$ rebuild work. The next
implementation would generalize the current first-prefix geometry to
retained cuts; the next arithmetic theorem must bound this actual
readability probability, or establish the weaker direct mass law.
An unchanged completed menu supplies neither probability by reseeding.

The [retirement-size moment](sparse-retirement-moment.md) further bounds
actual sparse visits by $2r+\frac12\sum_j k_j\log_2 k_j$, where the
retired groups partition the original vertices. Small retired groups
therefore reduce the paid acquisition mean. This refines the cost side
of the averaging theorem; the target-membership/progress condition is
unchanged.

The [base-five refinement](base-five-quarter-prefix.md) supplies another
readable block: two compact-mask calls per descriptor, physical half and
quarter prefixes, and exact mixed readout with proper periodic lower
lifts. Its arithmetic core is Lean-checked; this variant has no numerical
implementation yet. Literal sections and products with finer guards
remain separate. Base-three and base-five squares may both enter the
valued span, but their mixed Gram block is not assumed known.

The immediate acquired readout family is now
[translated carry-orbit prefixes](carry-orbit-prefix-contraction.md).
Each descriptor has a constant number of existing compact-mask
fingerprints at the common Frobenius point $z^4$. Every pair has an exact
polynomial-cost root readout, so a supplied finite feature space $W$
has a fully readable $W\otimes W$. Two coarse residue masks extend the
family to the actual physical half-prefix and all its multiplicative
translates. Arbitrary physical thresholds still need an acquired
representation; the current source adapter is not a completed factor
prefix evaluator.

The [gate-prefix critical path](gate-prefix-critical-path.md) contracts
this entire coordinate block and adjusts each known row's right-hand
side before reducing the remaining coefficients. It preserves all target
outputs, annular promise terms and product-zero rows.
[Cached endpoint lifts](cached-orbit-prefix-readout.md) sharpen the
arithmetic to $O(Rh^3+Ph^2)$ for $R$ acquired descriptors and $P$ requested
pairs. The implementation uses cached lifts with eager pair readout;
its [declared controls](gate-prefix-controls.md) have passed at small and
2048/4096-bit widths. A lazy
persistent pair cache remains a proposed integration. Reuse across visited
prefixes gives the direct expected-work target
$\mathbb E[A_N]+O(h^3\mathbb E[R_N]+h^2\mathbb E[P_N])$, without
independence between these variables. Here $A_N$ includes input and
fingerprint acquisition, cache access, coordinate construction, repeated
elimination, provenance, unsuccessful proposals and verification. With
whole-path means of degrees $a,r,p$ and $h\le n$, the resulting degree
is $\max(a,r+3,p+2)$; there is no extra query-count multiplier.

The next arithmetic target is a public catalogue-acquisition law for
the actual fixed-$N$ upper-child queries: it must make their retained
coefficient tensors readable, or prove paid target-specific progress,
with polynomial expected total work. A small mean catalogue size alone
does not bound pair counts or elimination, and changing a fingerprint
seed does not improve ideal target readability. Large individual
profiles are allowed by the existing joint-profile and retry criteria;
those criteria do not supply the missing arithmetic law.

For an affine-list node, the relevant hull cost contains the joint
quantity $(T+1)\Phi$, where $\Phi=\sum_i2^{R-r_i}$ controls both
$T$ and $2^\Delta$. Its expected sum over acquired nodes, rather than
a product of marginal means, is the direct target. A successful-only
first moment of total charged size can instead support capped restarts
when every real capped attempt has bounded work and preserves the
bounded successful paths. A compulsory comparator's minimum affine
profile cannot average below its pointwise exponential lower bound;
retaining its compact prefix tensor changes the charged representation.

In a parallel typed enrichment route,
[two separated correction blocks](two-block-carry-amalgamation.md),
$E_3^bT_sE_3^a$, use only one intervening quotient and hence a
three-dimensional affine-band problem for a raw seed. Output-prefix
clipping adds no dimension. Its index, actual-path and uniqueness
identities are Lean-checked; extending the implementation to these
general bands is the next local acquisition step.

The [cyclic inverse](cyclic-gate-inverse-amalgamation.md) also has an
$O(h)$-node recursive expression despite the large full mixed algebra.
Its quotient-constant readouts are acquired at polynomial cost when the
lower width is $O(\log h)$. A general requested coefficient instead
requires an explicitly identified weighted inverse-square carry sum.
Keep the implicit input-polynomial evaluation and that contraction
charged. The gate-prefix family bypasses that general coefficient
extraction by direct root contraction. The inverse remains a possible
tool for acquiring target decompositions; neither its short circuit nor
the new family licenses expansion of the entire operator algebra.

Another acquired closure concerns the canonical correction alphabet
$1,3,K-3,K-1$ at one width $K=2^h$. Its actual repeated carry paths
and reflected lifts are Lean-checked. Every correction-only expression
has form $A(E_3)+SB(E_3)$ with degrees below $h$, so an $L$-node DAG
compiles in $O(Lh^2)$ coefficient work. For $R$ supplied seeds this
gives at most $2hR$ transformed-mask descriptors; their fingerprints use
the existing compact-mask evaluator. The transformed random field point
has at most three preimages, uniformly in the correction depth, so its
expected evaluation cost increases by at most a constant factor.

The next structural decision is to identify these blocks in the actual
root-certificate trace and keep intervening translations and lifts
explicit. Acquiring the entire mixed algebra is too large: on reflection
pairs, $T_3,E_3$ generate a matrix algebra of dimension $2^{2h-4}$.
This does not bound the cost of a supplied DAG or a reached query.
The [mixed-algebra calculation](mixed-triple-operator-algebra.md) explains
why the next bound should concern selected expressions and their joint
visited cost, rather than full algebra closure. Cross-width canonical
menus also require the explicit phase of the chosen lift.

The current half-turn completion has two sharper next steps. A single
fixed-scale carry now has a polynomial acquisition route through a
three-dimensional lattice generating function, with exact binary-field
specialization. The padded integer bands, explicit corner geometry and
complete normal description are now Lean-checked. The
[signed cone construction](single-carry-cone-acquisition.md) gives a
determinant-decreasing acquisition and exact leaf numerator rule, with
polynomial total encoding. Bounded native acquisition and supplied-term
specialization are implemented; the global generating-function identity
uses the pinned external algorithm rather than replay of every cone
split. Extending to the general two-block bands gives the next local
operation. Repeated carry images still require a shared representation
whose total acquisition and coefficient work are controlled.

For a fixed coefficient tuple $(\alpha,p,c,K)$, the new construction
preserves an entire interval-prefix family with one shared catalogue.
Changing endpoints or $\beta$ changes only the eight vertices and the
leaf numerator ceilings; the signed ray bases are reused. At a fixed
field point their denominator jets are also reused. Implement this
family interface after the single acquisition, so the expected ledger
pays catalogue construction on first discovery and numerator updates
on each request. The number of distinct acquired tuples and coupled
dimensions remain the averaging question; all prefixes need not be
enumerated in advance.

[Whole two-sheet scale words](two-sheet-carry-composition.md) now have
an exact acquired normalization: retain the lift modulo $2K$ and
compose before expanding the four tensor blocks. Entire opposite-leg
certificate transports and translated readable packets respect this
rule. Section selection is explicitly different and can multiply carry
operators. The next implementation should preserve these types, so
coherent translations never acquire artificial carry depth; only actual
extractions and new seed families enter the remaining growth estimate.

Inverse-lift extractions also have an exact reduction: alternating
$E_a,E_{a^{-1}}$ words shorten to at most two operators, and a root
row with its transpose shares a single carry predicate. Apply these
typed rewrites before measuring new acquisition credits. Their fixed
width and inverse-lift conditions must remain explicit; arbitrary
same-letter and different-width corrections still need a growth law.

For that second step, the
[expected acquisition-credit criterion](expected-dimension-credit.md)
allows large individual profiles. The actual trace satisfies
$d_{t+1}+r_t=d_t+a_t$; charge acquisitions by $I_t=2d_ta_t+a_t^2$
and removals by $D_t=2r_td_{t+1}+r_t^2$. Proving
$\mathbb E\sum I_t\le\theta\mathbb E\sum D_t+B$, $\theta<1$,
and a full-work bound against the removal credits yields the explicit
expected bound in manuscript Section 131. The finite weighted implication
is Lean-checked. Its missing premise is an actual public acquisition law,
not a bound on every seed or every unvisited prefix. If work is instead
polynomial only after capping joint size, use the successful-size
first-moment and restart route of Section 128.

The next branch has two complementary proof obligations. The public
middle-third schedule supplies an exact conditional cut law. Its fixed
seed controls retain random-bit proposals, local incidence acquisition,
all contractions and every resource stop. A polynomial expected-size
bound must concern the actual representation before each fresh cut and
recursive contraction; the cut-count identity alone does not supply it.

A second branch now has an exact closure rather than only small isolated
messages. [Comparator-chain amalgamation](comparator-chain-amalgamation.md)
uses the label law $H_aH_b=H_{(a+b+1)\bmod 2^k}$ and a two-state borrow
tensor. Repeated joins in this typed family take $O(k)$ bit work each,
including construction. Large affine profile therefore need not trigger
a representation cap.

The [carry embedding analysis](comparator-carry-embedding.md) identifies
the actual row family: guarded modular permutations with the same
retained multiplicand. Their exact natural-count series label is
$(r,v),(s,w)\mapsto(r+s,v+2^r w)$. Range guards follow from the full
initial state, and every outside incidence remains retained. The full
endpoint still asks for the sum over unknown multiplicands.

The [new mask constructions](carry-mask-composition.md) now supply
tractable cases of that target. Two interval masks with supplied modulus
are counted by Euclidean floor sums. With free incoming state, a selector
interval admits an exact sum over an unknown multiplicand progression.
With initial state zero and a supplied selector prefix, every earlier
carry is affine in one progression parameter; state intervals, low
prefixes and factor bit pins have polynomial acquisition/count/unranking.

The [rounded-quadratic bound](carry-prefix-pools.md) also reduces the
unknown-multiplicand pool's unranking cost from a general $O(B^4)$ bound
to $O(B^3)$ for broad selector windows. It locates the rank in a proved
short interval before exact count queries. It does not enumerate the
progression or use a factor-dependent window.

The remaining coupled operation is now
[inverse-interval parity](inverse-interval-parity-path.md): count odd
$a$ in a public interval for which $Na^{-1}\bmod2^m$ lies in another
interval. In nonwrapping boxes this is exactly the original product
condition. The existing affine modular count has a constant multiplier;
it does not apply to a variable-dependent inverse. Fixing every selector
prefix separately likewise leaves an uncontrolled number of fibers.

The [acquired chart counter](inverse-affine-charts.md) now evaluates this
interface completely when its declared resources suffice. Square-zero
inverse charts reduce to the existing affine floor sums, with all chart
construction charged. Its general chart bound is exponential. A distinct
[involution identity](inverse-aggregation-formalization.md) merges scaled
copies of the same mask directly in parity, using at most four modular
square roots. The [boundary correction](inverse-mask-peeling.md) extends
this to masks with a cheaply acquired small symmetric difference.
For disjoint positive nonwrapping interval masks, however, every scale's
boundary size is at least the smaller mask cardinality (when both are
at least two). A new checked primitive-ray theorem explains that scoped
limitation. Boundary enumeration is therefore useful for suitable
intermediate modular masks, while the original oriented boxes need a
different aggregate.

The probabilistic requirement can be localized to these reached queries.
[Certified local retries](prefix-retry-composition.md) give the sum of
mean-cost/completion-probability ratios along the actual prefix path.
They do not require one seed to make all queries cheap, or a bound on
every unused prefix. A useful next randomized policy must change the
acquired aggregation and prove this pathwise expected bound; merely
retrying the deterministic chart traversal leaves its cost unchanged.

That decomposition is now [actually acquired](inverse-dyadic-cancellation.md):
the half-turn recurrence produces $O(m)$ root and residual interval
obligations in polynomial work. Only two smaller-modulus diagonal terms
recurse; unmatched cross-half terms remain explicit. The complete chart
evaluation has bound
$$
 O\!\left(B^2+m^3+\sum_j(L_j+1)m_j^3\right).
$$
The actual-width construction controls acquire all descriptors and retain
all residuals; their available chart bounds do not improve. The next
policy should therefore change these residuals or their evaluation,
rather than only reorder a fixed tree.

[Translated dyadic origins](translated-inverse-reference.md) are now
implemented and checked. Conjugating inversion and both masks by an even
translation preserves the half-turn recurrence; general negation
shortcuts do not survive that conjugation. The completed policy stops
only at empty/full masks. Its [exact symbolic profiles](dyadic-origin-profiles.md)
acquire the geometric score of every origin with a constant number of
affine pieces per level and polynomial total work, without enumerating
the origins. One origin still correlates all smaller dyadic cuts.

The [prefix-budget pool](prefix-cost-pools.md) then counts, ranks and
unranks admitted origins in work polynomial in the numerical budget.
It can acquire a nonempty exponentially rare pool without paying the
inverse of its ambient density. The finite recurrence identities are
Lean-checked; profile acquisition, endpoint closure and algorithmic cost
bounds have ordinary proofs. Thus rarity alone is no longer the missing
premise for this supplied cost class.

There is, however, an [all-origin obstruction](origin-score-obstruction.md)
for the present additive score. Nested first-quarter factor masks retain
two disjoint masses $a,b$ at the top for every translation, and the score
is at least $\min(a,b)$. This is of order $\sqrt N$ for the initial
factor boxes. No averaging over origins or exact admission-pool search
can make that particular proxy polynomial. The bound concerns the
separately charged chart/four-boundary menu; it is not a lower bound on
actual residual running time or joint tensor evaluation.

The next checkpoint is therefore a **stronger actual residual evaluator
or joint contraction** that uses relationships among the retained
obligations before charging their costs separately. Keep both arithmetic
endpoints and all shared incidences. Prove an exact family merge or
evaluation rule, then charge its construction, updates and readout. A
useful new score must bound that actual joint computation; improving the
sampler for the disproved proxy is not the critical path.

The [restricted shared-residual normalizer](../code/shared_inverse_residuals.py)
is now implemented: numerator shifts, product exclusion, one simultaneous
tightening per width, strict product-span modulus reduction, duplicate
XOR and complementary-lift fusion preserve each prefix's output incidences.
Its [deterministic acquisition bound](shared-residual-acquisition-bound.md)
is at most $5(R+P_0)$ events for $R$ supplied descriptors and initial
incidence potential $P_0=\sum_Q m_Q|\alpha_Q|$. Every acquired mask has
at most $C+m$ intervals, for initial piece bound $C$ and width bound $m$.
Full bit work and immutable certificate storage are polynomial in the
supplied sizes; terminal inverse-query evaluation is not included.

The next implementation checkpoint is to **evaluate or jointly contract
the retained queries**, preserving the output-incidence vectors, or to
extend the rewrite rules with a proved acquisition law. Adding dyadic
expansion or arbitrary mask grouping requires a new bound; those operations
are absent from the completed restricted normalizer. The
[endpoint-tightening theorem](product-tightening-cost.md) also shows why
repeated same-width tightening cannot be hidden inside a polynomial local
step. Strict descent by itself is not a bound for a more general branching
procedure.

The [active endpoint-grid compiler](shared-endpoint-grid-implementation.md)
now implements that partial-mask fusion. With $G$ acquired cells and $J$
input interval pairs, it uses at most $J+4G$ rectangle updates and $2G$
terminal records. Only current/higher-width endpoints and their inherited
projections refine each grid. Its completed controls preserve all outputs;
the sum of separate terminal evaluation bounds is still large, and cell
subdivision can increase it.

The [next bounded composition](post-grid-product-pass.md) is now implemented:
**one restricted product-normalizer pass on fixed batches of terminal
cells, then two exact mask-recompression passes**. Smaller product boxes
can expose zeros and tighter spans. The mask passes preserve every output
and cannot increase record or interval-piece count. Their effect on a
separate-query evaluation bound need not be monotone. Keep the earlier
complete representations and charge all acquisition before selecting the
least certified remaining cost. This finite composition has polynomial
acquisition; indefinite alternation still needs an endpoint and
round-growth argument.

The [linear equation menu](shared-grid-linear-readout.md) now has a
[complete sparse readout theorem](lift-orbit-linear-readout.md). Each
unordered pair of half-turn cell orbits reduces to $a+b=L$; product
exclusions either fix the pair or leave one independent formal bit.
Shifted zeros, diagonal roots, complete rows and higher-width equations
introduce no further coupling for this exact menu. Descending
substitution determines precisely which output coefficients cancel,
using polynomial acquisition and $O(G+J)$ rectangle updates instead of
a dense general matrix. The local two-lift algebra is Lean-checked.

**The certifying sparse compiler is now implemented and independently
replayed.** It retains unresolved actual inverse queries and separate
output vectors, returns checked constants when their free coefficients
vanish, and otherwise supplies formal witnesses. The
[controls](lift-orbit-readout-controls.md) compare small outputs with
independently assembled full matrices and retain every large resource
exit. Acquisition success and complete factor-prefix readout remain
separate outcomes.

The [negation extension](negation-orbit-extension.md) gives a strict gain
at every width: reflected-root equations determine a baseline-free
quarter-mask bit. Its [new sparse classification](negation-orbit-sparse-readout.md)
now replaces dense elimination. Opposite reflected exclusions force
very small rectangles; the apparent lower feedback is already implied
by the completed lower negation menu. Root compatibility holds for
refined unions. Each unexcluded two-member reflection orbit contributes
one independent bit, preserving the baseline $O(G+J)$ update count.
The stronger sparse compiler is implemented and passes the independent
small augmented-matrix comparisons. The fixed large comparison uses the
two retained pre-grid factor-prefix families, with a declared fourfold
geometric envelope for reflection closure and every original caller
root and constant included.

**Exact scale acquisition has advanced beyond sampling.**
For [arbitrary interval unions](boundary-collision-alignment.md), sparse
integer boundary differences characterize every exact alignment.
The stronger [one-anchor acquisition](boundary-anchor-alignment.md)
reduces the search to at most $2(r_A+r_B)$ scales: one nonzero boundary
must collide with a negative term, whose slope is two or odd.
Checking their exact integer cancellations acquires the whole matching
set in quadratic bit work in the interval count and word width.
This covers even-cardinality masks and an empty matching set.
The implementation checkpoint is complete: independent exhaustive small
checks and the fixed large-width controls pass. The
[controls note](boundary-collision-alignment-controls.md) records the
declaration, all outcomes and costs. These controls exercise alignment
acquisition, whose inputs contain no unknown factors.

Two further constructions separate acquisition from stronger equations.
The [weighted reflection test](whole-mask-low-rank-readout.md) uses one
shared one-dimensional mask basis to test the symmetrized weight of every
output. Passing outputs need at most eight root candidates, avoiding the
Cartesian grid for that upper obligation. This is cheaper acquisition
of information already in the negation menu; all lower terms stay charged.

The [cell-union alignment closure](cell-union-alignment-closure.md)
instead enlarges the menu. At most $4E^2$ endpoint-derived scales cover
every nonconstant alignment among all $2^E$ masks in a supplied
partition. A bipartite cell graph and its component equations encode
all aligned unions. The complete finite alignment span therefore has
polynomial acquisition, with explicit graph, root, row and elimination
costs. Its certifying prototype now passes independent small references
and all twelve declared 2048/4096-bit modular-width controls; the
[controls note](cell-union-alignment-controls.md) retains the original
packaging failure and the corrected checker's saved-case reuse.
Requested-output span membership is the readout criterion;
full determination of every cell is a stronger diagnostic.

The [exact random-compression refinement](randomized-sparse-alignment-elimination.md)
reduces the conservative elimination bound from $O(E^8)$ to expected
$O(E^6)$ binary operations. Sparse random combinations, followed by a
complete kernel check, preserve the acquired row space with probability
greater than $3/4$ per attempt and never accept an incorrect span.
Graph/root acquisition is shared across attempts. This is an ordinary
algorithmic proof; the first prototype keeps its deterministic baseline,
and implementing the randomized refinement is a separate bounded stage.

The [uniform dyadic classification](uniform-dyadic-alignment-collapse.md)
sharpens that checkpoint. For sufficiently coarse equal dyadic cells,
the all-scale alignment span already equals the four-symmetry span.
Uniform partitions test acquisition but cannot show a new row from
this extension in that range. The prototype therefore also includes
nonuniform endpoints from the three-band preimage construction, where
the unique scale three is acquired. The comparison must use the same
partition and preserve every requested output coordinate.

The [eight-point separation proof](cell-union-new-information.md) now
settles the four-scale comparison analytically: at every width $k\ge5$,
the three-band matched rectangle supplies a new row, including on every
refinement. It gives one new known combination of five ordinary
source-prefix queries on at most seven cells. Its finite orbit algebra
and interval inequalities are Lean-checked. The numerical comparison
now verifies acquisition and certificates, including this gain at both
large widths. The broader old compiler also
contains product and lift constraints, so gain over that menu and gain
on the actual saved factor-prefix families still need their own checks.

The next actual-prefix composition groups all retained inverse queries
by width and compiles each entire output coefficient vector on the common
active-endpoint partition. It charges extraction and every failed attempt,
retains every unresolved remainder, and falls back to the original whole
width group on a cap. This uses the acquired active descriptors without
reconstructing the old full grid. The single-width implementation and
independent checker have passed their declared controls; the composition
must still pay for the actual retained family.

A second representation now avoids expanding modular masks into interval
bands. The [exact generating-function recurrence](modular-mask-generating-functions.md)
evaluates one compact modular-affine interval mask in polynomial work,
including singular field points. Its actual weighted-floor identity is
Lean-checked. Explicit binary fields and fixed-family identity bounds are
proved. The exact evaluator and its independent small finite-sum checks
are now complete. The first wide producer completed, but its independent replay reached the declared cap; the saved outcome is recorded in the controls note.
This changes acquisition cost; arithmetic prefix readability still needs
its own theorem.

The [shared-width basis](shared-width-mask-tensor-readout.md) now lifts
every original interval query directly to one fixed top modulus. For
$R$ features and $C$ supplied scales, at most $(C+1)R$ compact
descriptors acquire the binary coordinates for every diagonal/polar root
row. Their tensor products use $d^2$ coordinates, without an interval-cell
partition. The two-index recovery algebra is Lean-checked; exact mask
evaluation, random basis acquisition and total bit bounds are ordinary
proofs. The exact mask evaluator is implemented. Independent checking of
the partial-feature tensor readout is a deferred implementation checkpoint.

The [orbit and progress criterion](shared-mask-progress-criterion.md)
then gives a useful route distinction. Four scales $1,3,5,7$ already span
the full arbitrary-mask coefficient space, so a growing scale catalogue
is not inherently necessary. Full mask closure can nevertheless be
exponential. For a fixed actual target block, track instead the quotient
dimension $\delta_t$ left outside the acquired source span, measuring old
and new rows in one common feature basis. A conditional positive drift
of this bounded defect, paired with a bound on complete update cost on
successful seeds, supplies the required successful-only first moment.
The actual acquisition policy and its drift remain to be constructed.

An [invariant cyclic feature space](cyclic-feature-root-completeness.md)
now has a complete readout theorem: the four scales determine every
tensor target in that space. The bilinear core is Lean-checked. Once its
action matrices are acquired, cyclicity is equivalent to coinvariant
dimension at most one, which costs polynomial Gaussian work to test.
Full closure of an odd-cardinality mask is exponentially large, but a
common-singleton correction removes odd augmentation with directly known
query corrections. Neither theorem requires the search to acquire full
closure. An earlier proposed experiment compared partial source-span
progress on the original query block using direct compact queries and
retained decompositions under separate full costs. That comparison is
deferred under the current proof-only priority.

The [bounded partial-feature plan](partial-feature-search-plan.md) now
specifies that comparison. Direct original queries need at most seven
nonconstant features, while the retained representation keeps every saved
term and its external constants. Both menus include exact marginals and
the semiprime-promise count $Q_{\rm initial}=1$; this known total does
not supply the left-child answer. A fixed two-pivot scale box and a
predeclared uniform-pivot control vary actual source relations. Shared
fingerprint randomness is separate and cannot improve the ideal span by
itself. The core source is now implemented and statically reviewed;
independent checker implementation, fixed small controls and a fresh
executable declaration would be required for a later run. This remains
deferred until the theoretical proof is complete.

There is now a proved [expected evaluation improvement](compact-mask-expected-evaluation.md)
for those compact masks. The Euclidean denominator exponents are bounded
by the mask modulus, so a uniform field point invokes exact series fallback
with a bounded small probability. At the stated field dimension, expected
arithmetic cost is $O(k^2D^2+D^3)$ per descriptor. Sharing the point across
the family needs no independence assumption for this cost sum. The exact
div/mod bound is Lean-checked. This lowers acquisition cost without
assuming that the acquired equations determine an arithmetic prefix.

The [bounded-radius shared pool](bounded-radius-shared-root-pool.md) now
removes the need to guess which original feature pair is useful. All
two-pivot menus at radius $L$ have exactly the same joint span as one
root construction on the full shifted feature family. Its catalogue has
$O(R(L+1)^3)$ entries. Known rows also transport under reciprocal scales
with unchanged values; the actual finite-sum identity is Lean-checked.
This permits explicitly added product exclusions or promise rows while
preserving their original terms and constants.

The next radius theorem may be probabilistic: a polynomial conditional
mean of $L_*+1$ on useful acquired families, with inverse-polynomial useful
probability, suffices after truncation and restart. No high radius moment
is required by that capped procedure. Acquisition, abandonment and all
readout work must still fit its polynomial whole-attempt bound; the law
must include acquisition failures. Here $L_*$ is the analytical least
useful radius: the algorithm builds directly at the public cutoff and
does not need to compute $L_*$. An optional singleton guarantees eventual
readability for every acquired family, while leaving the mean-radius
bound unresolved. The proposed first two-pivot experiment is a deferred
smaller comparison, separate from this all-pairs extension.

Two new structural reductions sharpen the next acquisition target. The
[upper-child schedule](fixed-width-factor-prefix-rows.md) represents
every actual query by one cofactor-tightened rectangle at the fixed
modulus $2^n$. Its initial count-one promise is an $O(n)$-term annular
row; all branch corrections are explicit product-zero strips. The
arithmetic predicate identities are Lean-checked. This is a new query
schedule, separate from the previously declared wider-box controls.

The [ideal calculation](two-generator-root-deficiency.md) then identifies
the full four-root quotient for every invariant mask space. After common
singleton peeling and embedding in the augmentation ideal, the full
root defect is exactly one. Two residue characters compute the target's
remaining coordinate, and one directly known four-point row removes it.
The annihilator/determinant mechanism is Lean-checked. The actual finite
pool can still have larger defect: those remaining directions measure
root relations that have not yet been acquired.

The next algebraic checkpoint is therefore a short root-row expression
for the corrected upper-child tensor, or a useful conditional mean law
for finding such expressions. Every mask in that expression must retain
a compact evaluator and its acquisition cost. A two-generator module
description does not supply this: generic division by $1+[5]$ exposes
parity prefixes along a geometric orbit. The current smaller prototype
should first complete its declared independent controls; an extension
using the new schedule, peeling and point row needs its own explicit
menu and cost comparison.

The [principal-subgroup norms](principal-subgroup-mask-norms.md) now
provide a concrete extra source family: sums over exponentially many
translates compile to one modular interval predicate. All principal
norms of $R$ original masks cost $O(Rk^2)$ bit work. One-leg transfer
supplies polynomially many balance and double-norm zero rows, with its
actual finite-kernel identity Lean-checked. These rows should be compared
with the existing menu in a common basis. The next mathematical question
is whether they shorten corrected prefix certificates or improve a
useful-radius law. Repeating these norms alone gives zero, so the next
extension must retain their interaction with the original masks.

The [half-turn certificate lift](halfturn-root-certificate-lifting.md)
now controls one such interaction. A coefficient expression in the lower
root menu lifts through retained seed preimages; its remainder descends
into one shared lower kernel space. Adjoining $qE$ before descending
does not increase the retained dimension: it becomes
$\dim E-\dim(E\cap qE)$. This removes an exponential branching charge
from the dimension analysis when no other features are acquired. Gross
new acquisition has a separate square-potential bound on all mixed
incidences. The next two construction questions are therefore specific:
acquire those lower coefficient expressions, and evaluate/transform the
resulting linear combinations of bounded-source restricted masks within
the charged representation. A scalar lower answer cannot supply the
coefficient lift, and new source families remain in the acquisition law.

[Coefficient completion by root packets](halfturn-root-certificate-completion.md)
now gives explicit low-by-low polar certificates and a shared lower-table
construction. Complete and interval-clipped scale packets have an
implemented polynomial readout using at most four lower roots. The full
lift fiber can therefore remain implicit, even through repeated mixed
section lifts. The other lift, extending both operands by zero, has an
exact correlated carry correction. Acquiring those carry coordinates
and a complete lower coefficient table is the next concrete operation.
Canonical section closure can add directions beyond the earlier kernel
space; every such addition is charged by the acquisition potential.
Small pointwise cost of a carry predicate does not yet provide its
whole-family coordinates or generating value.

The following structural checkpoint is a decomposition/progress theorem:
do the reached prefix expressions admit enough such aligned pieces while
the complete retained representation has polynomial expected visited
size? Exact alignment can be absent. Every remainder and root readout
must stay in the expression; matching one piece does not discard the
rest. The existing cap-and-restart theorem permits rare large profiles
without requiring every seed or unused prefix to be small.

The [successful-seed refinement](success-weighted-shared-work.md)
weakens the next probabilistic target further: it suffices to bound
$\mathbb E[S_N\mid G_N]$ polynomially and to have inverse-polynomial
$\Pr(G_N)$, provided a public capped attempt preserves the small
successful paths and has polynomial work on every outcome. The finite
weighted implication is now Lean-checked. Failed ideal seeds may have
unbounded profiles; actual failed attempts still pay their guarded work.
No conditioning oracle is part of this construction.

The [persistent tensor ledger](persistent-prefix-tensor-cost.md) and
[one-probe path coupling](shared-probe-prefix-coupling.md) make this
sharing more concrete. Stable basis labels allow old coordinates to
extend by zero; distinct coefficient positions telescope to the final
joint row/basis size. Fixing non-probe randomness and following the ideal
semantic path permits one uniform point to serve all its lazy feature
acquisitions, with an error bound using that union's binary rank. The
path induction and actual finite address telescope are Lean-checked.
The next implementation must preserve those labels and abort on guard
failure, rather than choose a different point-dependent continuation.
The next arithmetic theorem must bound successful joint acquisition and
readout, including dependent and failed proposals. Averaging individual
prefix sizes separately can charge the same retained objects repeatedly;
the proposed bound instead follows this shared visited ledger directly.

The [uniform-scale count](uniform-scale-root-blocks.md) now separates
another candidate policy. A scaled root block captures a fixed solution
edge with probability $C/|G|$, where $C$ is the rectangle's solution
count. For a one-edge prefix it has exactly one useful scale. The
bijection and root-parity identity are Lean-checked. Consequently a new
uniform-scale pool alone does not supply the desired rate on that family;
a targeted scale source or a shared relation must be justified by a
different success/progress calculation.

The [source-geometry theorem](translated-source-phase-geometry.md) now
distinguishes the sampling operations. A single origin has disjoint native
phase supports; width-preserving clipping and subdivision cannot create
overlap. Odd pooling of complete sources preserves the requested parity,
and descendant full-target stops can give the empty category needed for
three-origin fusion. For a specified nested interval family, three public
origin windows acquire a fixed block whose lower query is a negative-mask
count, read by at most four modular roots. Uniform ambient sampling finds
that block with probability at least $21/256$, independently of its scale.
Three fixed origins make all residuals at the selected native width equal
$[N\equiv1\pmod8]$. Other widths and all original roots/constants remain.
The exact uniform-origin charge calculation nevertheless keeps the
upper-incidence expectation at one half, so positive local overlap is
not yet a decrease of a complete-expression cost. The next theoretical checkpoint is closure or charged progress for the remaining
pieces and for the actual factor-prefix family. A local readable block
alone is not full-prefix retry success.

For each fixed $N$, it suffices to prove polynomial expected total joint
work along the prefixes actually visited. Some seeds and intermediate
states may be expensive. With fixed query reset laws, the reached-path
sum $\sum_{x\in P_N}\mu_x/s_x$ gives the query contribution; with
adaptive sharing, bound the conditional costs or the complete expected
ledger directly. Charge shared preparation once and every subsequent
update, failed attempt and verification when it occurs. Neither a
uniformly cheap seed nor a bound on every unused prefix is required.

One sufficient route is the [visited-size first-moment criterion](expected-visited-contraction.md):
bound $\mathbb E[\sum_{v\text{ visited}}(1+\Phi_v)]$ by a polynomial,
then cap that cumulative sum and restart. Polynomial acquisition from
bounded inputs must include the node that crosses the cap, preparation,
termination detection and readout. The finite weighted cap algebra is
[Lean-checked](visited-profile-cap-formalization.md); the needed arithmetic
mean bound and the coupling to an implemented execution remain to be proved.

The same note now isolates the **overlap moment** of shared cell
coefficients, whose finite charge identity is Lean-checked. An alternative
ordinary sufficient criterion is multiplicative drift of a compact score:
polynomial-cost exact updates, an inverse-polynomial fractional decrease
conditional on reached history, and polynomial readout at zero give
expected update count $O((1+\log W_0)/\delta)$. An exponentially large
but compact initial score is therefore permissible. Neither current
acquisition completion nor the number of fusion events supplies that
drift or a prefix-readout success probability.

Counts of the existing relaxations and their samplers do not yet supply
that joint evaluator or its expected-work law. If an intermediate
network has only logarithmically many coupled binary states, explicit
contraction is polynomial, provided its acquisition and node count are
also controlled.
A sharper capped alternative is a bound on the **expected maximum**
number $R_{\max}$ of simultaneous binary state indices over the complete
execution. If $\mathbb E[R_{\max}]\le c\log_2 n$, cap at
$\lceil2c\log_2 n\rceil$: Markov gives at least one-half completion
probability, and explicit state-table work is polynomial under that cap.
This requires polynomially many nodes, width detection before expansion,
and the full exact readout; it does not require a bound on the uncapped
expectation of $2^{R_{\max}}$. Individual node means do not imply the
maximum bound.

These are changes to the route, not a forecast of the missing theorem.

## What is already available

- Public multiplication circuits and carry descriptions preserve their
  stated arithmetic solutions. The coefficient precision of a carry
  equation must not be confused with count parity.
- Sound fixed-degree inference, exact boundary preimages, affine
  projection and checked divisor readout are implemented. A supplied
  flat space at any fixed degree has an exact polynomial completion and
  candidate readout; acquiring that flatness is a separate task.
- The stronger eligible-cubic rule has a proved implementation plan and
  checked restricted-pivot update primitives. Its full persistent
  arithmetic engine has not yet been implemented by those checks.
- One actual tensor-sharing operation is complete. The two acquired
  source14 relations have private pairs $(x_0,x_4)$ and $(x_5,x_6)$ and
  common separator $(x_1,x_2,x_3)$. Two eight-entry tables contract to
  exactly84 zeros, using64 local evaluations rather than a new enumeration
  of all128 joint assignments. The separator is retained, not replaced
  by independent copies. This counts the acquired two-relation system,
  not the original two-factor solution set.

The last item is a concrete reason to continue the sharing approach.
Its [producer, certificates and proof](shared-boundary-tensor.md) supply
an example, not a general separator-width bound.

The current mathematical extension is
[affine-supported quadratic phases](quadratic-phase-path.md).
A single multiplication-column parity has full pointwise linear-syndrome
rank, yet its pinned count has a two-integer product formula. More
generally, terms \(w[Ax=b](-1)^{q(x)}\), with quadratic \(q\), are closed
under products, pins and private-variable summation. Initial
multiplication gates are short sums of these terms. This changes the
target from small syndrome tables alone to a bound on the actual phase
products, eliminations and merges processed by a compiler.

The next branch is concrete: preserve the shared operand variables while
adding original column/carry constraints, and measure term growth before
and after normalization. If those lists grow, test a different exact
elimination order or a proved block identity; a small final scalar is
insufficient. If a randomized construction succeeds only for some
presentations, its full acquisition and restart costs enter the
fixed-input \(\mu_N/s_N\) bound. The existing eligible-cubic and candidate
sampling branches remain available, but are not prerequisites for
exploring this closed message class.

The [positive affine comparison](rank-two-affine-compiler-audit.md) is
now implemented and independently replayed on the same declared suite.
It keeps exact positive integer multiplicities after every projection.
The [orientation analysis](rank-two-orientation-path.md) supplies three
exact source cuts and a public linearizing-span certificate: rank $r$
reduces every required pinned count to $2^r$ affine systems. Raw balanced
partial-product gates require a linear-size common rank before arithmetic
simplification, so simply varying those global cuts does not provide the
needed logarithmic certificate.

One completed operation merges equal-weight parallel affine
cosets into their affine union. This is now implemented, with exact
weighted identities checked in Lean. The fixed scaling comparison
finishes 13 of 60 queries under its cap, versus 11 for identical-support
merging; the wider cases remain inconclusive. The results are working
notes, not a growth theorem.

The next acquisition target is an entire implicit affine family
$\sum_\sigma w[Ax=b+B\sigma]$. Its exact reduction is one affine
constraint with kernel multiplicity; it can avoid generating $2^d$
children. The finite sum is now Lean-checked. Seek this structure in a
consumed multiplication block, retaining every coupling to its boundary.
First certify the common matrix and weight and affine selector dependence;
then bound how many such families are acquired and joined along the
required pinned contractions. If matrices or weights still depend on
selectors, the block does not yet satisfy the certificate. A bounded
number of valid splits or a stronger exact representation would be needed.
The [parallel-coset analysis](parallel-coset-path.md) sets out this branch.

The current arithmetic step is more specific. The
[selector-fiber construction](selector-fiber-path.md) replaces a full
multiplication presentation by public carry states satisfying
$2C_{j+1}+N_j=C_j+b_j a$. Oddness forces $b_j=N_j+C_{j,0}$, and the
switched-adder identity removes internal carries without branching.
The result has $\alpha\beta$ variables and the same number of sparse
cubic equations; telescoping and unique state extensions prove parsimony.
The source builder and four-piece affine interface are now implemented:
each residual is split at its shared affine selector, with both explicit
rank-two witnesses transported through preprocessing. The full sparse
source has also been traversed at actual 2048- and 4096-bit input sizes;
these are acquisition controls, not large factor counts.

Parity-only affine contraction and complete adaptive factor readout are
now implemented and independently checked. A public factor-swap proof
omits the unpinned balanced-class query; it does not answer any pinned
query. The new source should be compared using complete readout work,
including all query acquisition and retained caps. If eliminating wires
only transfers growth into cubic supports, seek a block representation
or a proved useful bounded-degree closure, preserving the full residual
constraints. The main quantitative target remains polynomial acquired
and processed representations, or a fixed-input expected cost/success
bound for an explicitly randomized construction.

The [carry-state trials](carry-state-factor-runs.md) located the caps in
joins or private elimination. **Global affine refresh is now implemented**
and checked: an acquired singleton parity factor is solved against all
current factors, and its forced pivots leave the live domain. This creates
no term branching. The [matched refresh trials](refreshed-carry-factor-runs.md)
record all new readouts and caps, rather than treating fewer joins as a
factorization result by itself.

The **protected factor-boundary compiler and direct moment reader are now
implemented**. Original factor bits retain affine reconstructions; only
private states are summed. Every remaining boundary product is charged
before the shared reader runs. Exact boundary truth, including zero
outside the chart image, is independently checked rather than inferred
from scalar agreement. The [protected trials](protected-carry-factor-runs.md)
record complete acquisition and readout costs.

The [common-hull XOR compressor](common-hull-compiler-path.md) is now
implemented. Its Gaussian criterion recognizes every two-term affine
XOR reduction; a union-rank cutoff rejects ineligible pairs early.
The [complete-readout comparison](common-hull-factor-runs.md) records
both gains and regressions under exactly matched budgets. Exhausted
pair compression still need not minimize the list.

The **exact bounded-rank signature index is implemented**. It replaces
low-rank pair scans by self/hyperplane keys, with a complete charged
Gaussian fallback for higher and cross-threshold ranks. Its matched
comparison retains all index construction and maintenance, including
cases where this overhead reaches the work cap earlier. An index bound
in supplied term count is not yet an arithmetic term-growth bound.

The next acquisition branch concerns whole lists. Their deterministic
common equation core can be extracted and imposed globally even without
a mergeable pair. A separate randomized construction acquires the actual
XOR support's affine hull in expected work polynomial in supplied T,V
when the equation-rank spread Δ is logarithmic. The
[derivation](affine-core-acquisition-path.md) gives the exact sampling law,
minimum-weight proof and conditional stopping bound. It distinguishes
certified common-core equations from sampled equations carrying a stated
failure probability.

Tensor amalgamation supplies a concrete structural question: can shared
interfaces and affine selector bundles control both term volume and
rank spread under successive joins? Private parity elimination cannot
increase spread among surviving terms; a join's extra spread is governed
by variation of the equation-space intersections at its shared interface.
The sharper quantity Φ=Σ_i 2^(R−r_i), R=max_i r_i, bounds both T and
2^Δ. Pair compression and private parity projection never increase it;
a join gives Φ_out≤2^ω Φ_A Φ_B. The
[amalgamation route](tensor-amalgamation-route.md) gives these proofs and
the support-size sampling law with success at least 1/Φ. The new Lean
module checks the supplied-rank propagation inequalities.

A public balanced contraction tree satisfying the actual acquired
recurrence Φ_out≤C(Φ_A+Φ_B), for constant C and bounded source profiles,
would have polynomial profiles and total work. A conditional mean
recurrence also gives polynomial expected work through an explicit profile
cap, a union of Markov bounds and fresh restarts, provided each bounded-input
node is publicly acquired with polynomial work. The [balanced carry tree](balanced-carry-tree-path.md) is now implemented:
it acquires normalized leaf incidences, assigns private coordinates to
their first/last-occurrence ancestor, and records complete interface and
size information. The [fixed comparison](balanced-carry-factor-runs.md)
retains every declared cap and completed-node ratio. An explicit raw
incidence planner has also been measured and independently replayed at
the saved large input sizes; it does not replace normalized planning.

The [carry-prefix analysis](carry-prefix-amalgamation.md) refines the
invariant. A genuine isolated addition marginal has a polynomial disjoint
prefix representation and exact polynomial sampler, despite exponential
minimum affine profile. Its prefix sharing is a three-state tensor with
unique internal paths. Thus small profile is one sufficient regime,
not a necessary complexity condition.

The next structural target may use conditional mean term count, or the
size of an acquired shared representation, directly. The same annotated
tree bound and Markov cap/restart argument apply when actual node work
is polynomial in supplied sizes. Randomized legal block schedules must
have an explicit public seed law; the current deterministic orders do
not estimate that expectation. Preserve the prefix/selector identities
and every outside incidence when constructing such schedules, then
record complete trial work and success as well as local size changes.
The [random balanced-cut law](random-balanced-cut-path.md) now fixes one
such public distribution: middle-third integer cuts and local occurrence
extrema give exact conditional crossing probabilities. It preserves source
order and logarithmic height. That law concerns incidence; proving the
corresponding expected message-size or work law remains the next step.
A short factored description is useful only with a charged contraction
and readout, retaining the same shared selectors and constraints.

A separate degree certificate in the same analysis works before private
joins. On a supplied affine term of dimension d, Gaussian intersections
bound the degree D of the entire remaining product. If d>D+2, that
contribution vanishes in every required factor moment. This would retain
the moment invariant rather than the full boundary indicator. All
certificate inspections must be charged. A depth-first final-product
reader is a separate storage alternative if final joins become the
bottleneck; it does not bound the number of intersection attempts.

The [global growth analysis](global-affine-refresh-path.md) gives a more
specific proof route. The potential “live coordinates + active factors”
permits at most V+I strict steps. Singleton restriction and eligible
one-factor private sums do not increase affine-piece volume; only joins
can do so. After exhausting those simplifications, test a pair join and
its subsequent forced cleanup. The structural target is that some such
move returns to a polynomial total-piece budget in every reached
nonterminal state. A polynomial candidate catalogue then gives a
polynomial algorithm, or an inverse-polynomial progress probability under
uniform sampling. Existence of one short path alone would not suffice
for arbitrary earlier choices. Alternatively, bound the complete public
factor trial's mean cost divided by its verified-factor probability.

## Theoretical dependencies and deferred engineering

The implemented checkpoints below are retained context. The current
tasks are the mathematical acquisition, contraction and progress proofs;
the experimental arrows are not instructions to execute a new phase.

```mermaid
flowchart TD
    P["Public arithmetic constraints; charge acquisition"] --> T["Acquired cubic carry-state source"]
    T --> M["Implemented global affine refresh"]
    M --> B["Implemented protected boundary and shared moments"]
    B --> C["Implemented exact partner indexing"]
    C --> H["Implemented balanced tree; exact shared prefixes"]
    H --> S["Bound total acquired work or expected trial cost"]
    P --> E["Parallel branch: eligible-cubic inference"]
    E --> R["Test projected rank and boundary flatness"]
    R -->|"usable candidate representation"| D["Verify candidate divisors"]
    R -->|"no direct readout"| T
    S -->|"exact useful readout contract"| D
    S -->|"growth or excess spurious candidates"| A["Change acquisition, representation or presentation"]
    A --> P
```

**Earlier tensor checkpoint: preserve the full shared conjunction.**
The eight-state example establishes one exact aggregation. Subsequent
constructions extend the collection of constraints or the elimination
sequence while recording retained separators and tables. Table equality, residual
reuse and eliminated private variables must be proved to preserve the
same joint problem. Local marginal probabilities are not a substitute
for that proof.

The final readout contract must remain explicit. An exact contraction
of the full parsimonious factor network supports the established parity
moment recovery. A contraction of fewer sound constraints generally
counts spurious points too; the two-point isolation theorem does not
apply to that larger support. Such a representation is useful if it
produces only polynomially many candidates for original checks, or if a
separate verified sampling/readout theorem supplies adequate factor
success. An inexpensive count of a huge spurious set alone is not that
readout.

The earlier concrete moment-reuse test completed: the29 moments consisting of
the total count, seven first moments and21 distinct mixed moments from
the already saved local validity masks determine all99 assignments
of at most two unary pins (including the unpinned query) by exact
inclusion–exclusion. The intended comparison is shared acquisition plus
moment readout against99 independent contractions, with every new
operation charged. The [producer and independent replay](shared-boundary-moments.md)
agree on all moments and restricted counts, with no new polynomial
evaluation in production. In parallel, exact shared-state/rank/affine compilation
methods are being assessed for a family theorem; a citation or generic
low-rank description will not replace arithmetic acquisition.

**Readout decision: take the cheapest sound readout the state supports.** If
the acquired first-factor affine image has dimension
$r\le c\log_2 n$, enumerate its at most $n^c$ distinct words and check
proper divisibility and public class constraints. Internal affine
nullity need not be small. Alternatively, if a boundary space is flat at
fixed degree $D$, exact repair supplies at most
$C_{D-1}(\alpha)$ candidates, even when its affine rank is large.
These are alternative sufficient tests, not requirements to satisfy
simultaneously. Candidate verification is essential: sound boundary
constraints can have zeros that do not extend to the original circuit.

**Deferred implementation milestone: stronger inference.** The
[eligible-cubic plan](eligible-cubic-implementation-plan.md) maintains
one shared global reduced basis and exact per-variable restriction
kernels. It targets
$P(S)=S+\sum_i x_i(S\cap K_i)$, using cubic columns only. The checked
primitives do not yet verify its persistent queue, versioned provenance,
atomic caps or arithmetic driver. A later acceptance test would require
equality with independent small reference closures, including eligible
combinations absent as individual old basis rows. The proposed four
ambient continuations and their budgets remain deferred until the
theoretical proof is complete.

The smaller boundary prototype is a validation step: its $P$ closure is
contained in the already completed boundary $L_3$ closure. It cannot
improve the previously completed boundary readouts by itself. The ambient
continuation is the new acquisition test, because it may expose further
relations before projection. This distinction prevents a successful
primitive demonstration from being called new arithmetic progress.

## How recorded outcomes constrain the theory

| Observed outcome | Mathematical implication | Next decision |
|---|---|---|
| Verified factor after a small cover or flat readout | This particular public acquisition/readout succeeds | Retain its complete cost and test the proposed general rank/flatness invariant |
| Cap during source reconstruction or kernel warm-up | The prescribed acquisition did not finish at this budget | Improve representation or scheduling, or disclose a new budget; do not call it a fixed-point failure |
| Cap after sound partial inference | Retained equations remain usable, but closure is unknown | Attempt a separately charged readout or representation change; preserve the cap and all pending work |
| Completed $P$ fixed point, with no usable direct readout | This fixed inference space has stopped growing | Change inference, tensor aggregation or genuine public presentation; repeating its completed deterministic queue adds nothing |
| Small tensors with controlled join costs, but many spurious zeros | Representation is cheaper, acquisition/readout still too weak | Retain more original constraints or prove a useful candidate/sampling law |
| Fast growth of separators or retained entries | This contraction schedule lacks the desired cost bound | Seek a different exact aggregate, elimination order or presentation, with all rebuilding charged |
| A reproducible gain on finite controls | A construction or local mechanism is demonstrated | Formulate the invariant it suggests; do not infer a fixed-input probability theorem from the sample |

A new presentation can change the inference or contraction being run.
A random seed that changes only the processing order of the same exact
completed operator cannot create a larger terminal space, although its
capped cost can change. A proof of affine-coordinate invariance for one
operator must not be transferred to a different rule without checking
its hypotheses.

## Deferred experimental ledger

If experimental work resumes after the theoretical proof, every declared
trial must retain the following, including misses and resource exits:

| Ledger | Required entries |
|---|---|
| Public selection | $N$ bit length, operand class, presentation rule, declared seed law, and every cap; no factor-dependent selection |
| Acquisition and inference work | Inherited acquisition plus newly paid reconstruction, rows, term visits, XOR/bit charges, lookups, certificates and output; logical payload separately from measured physical memory |
| Algebraic state | Source variables, active columns, independent row ranks, pending inputs/updates/queue, projected rank $r$, tested degree $D$, and flatness defect $\delta_D=\dim(F_D/R)-\dim\mathrm{im}F_{D-1}$ |
| Tensor state | Actual shared variable labels, separator sizes, retained nonzero/total entries, entry bit lengths, join products/additions, index work and peak live tables; count scalar components and multiplicities |
| Readout | Candidate contract and cap, number actually checked, original equation/class checks, verified factor or explicit inconclusive result |
| Completion status | Checked early factor, completed exact closure/contraction, or the precise resource stage; no conditioning away expensive or unsuccessful trials |

A bound on the largest separator is useful only together with the
number of tables/steps, their entry bit lengths, and all join/index work.
For example, polynomially many dense binary tables of width
$O(\log n)$ permit polynomial table work under an appropriate charged
elimination schedule. Arbitrary sparse joins need their own bound;
small final output does not control intermediate work.

## Target theorems that would finish a route

There are several alternatives; proving every one is unnecessary.

1. **A uniform useful-representation theorem.** For every promised $N$,
   a public construction acquires, in polynomial work, either a small
   verified-candidate representation or an exact factor-counting network
   whose *total* contraction and readout work is polynomial. A suitable
   rank, flatness or retained-width invariant would establish the relevant
   part of this statement. The invariant must address the actual
   arithmetic family, not only generic systems or the finite controls.

2. **A useful-trial theorem.** Let a complete fresh public trial include
   length-class/presentation selection, acquisition, all caps and readout.
   If its mean cost is $\mu_N$ and verified-factor success probability is
   $s_N>0$, proving $\mu_N/s_N\le n^C$ uniformly in $N$ suffices for
   expected-polynomial restarts. Cost and success within a trial may be
   correlated. A sufficient special case is polynomial bounded trial
   cost and an inverse-polynomial probability of jointly selecting a
   factor-containing class and acquiring a usable representation. Low
   rank on an empty class does not satisfy that event.

3. **A conditional progress theorem for retained state.** Supply a
   nonnegative, nonincreasing potential tied to a useful readout, a polynomial initial
   bound, a uniform inverse-polynomial progress rate conditional on every
   reached history, and a corresponding conditional expected work bound.
   For example, at most $\alpha$ necessary rank decreases, each committed
   with probability at least $\eta$ and conditional mean trial work at
   most $M$, give the bound $\alpha M/\eta$ for that phase. This requires
   that completing the decreases reaches the specified readout, and that
   the probability includes actual budget/order/installation behavior.
   Internal row-rank growth that ends at an unusable fixed point is not
   such a potential by itself.

These targets say precisely how the route may change. If stronger
inference reliably shrinks the candidate boundary, prove that structural
or probabilistic law. If exact tensor sharing controls retained state
instead, prove its total-work invariant and readout contract. If either
works only for some public presentations, include their sampling and
rebuilding in the conditional or restart law. The implemented affine refresh and proved moment interface now specify
the next construction. The join-and-cleanup volume or complete-trial
cost/success law is the remaining global arithmetic target.

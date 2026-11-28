# A bounded partial-feature comparison on saved prefix queries

This is a next-stage design, not an executable declaration or a numerical
result. It makes no producer calls. The exact field evaluator must first
pass its separately declared controls. A future producer, independent
checker, complete cap table, source manifest and explicit request/seed
manifest must be reviewed and frozen before this plan is executed.

The target is a decrease in the quotient dimension of the **same requested
output block**, with all acquisition and failed-attempt work paid. It is
not complete orbit closure. The relevant proofs are the
[shared-width construction](shared-width-mask-tensor-readout.md) and the
[actual-history progress criterion](shared-mask-progress-criterion.md).

## 1. Fixed inputs, top widths and two exact representations

Use the two already saved public inputs of 2048 and 4096 bits, in that
order. Keep the four original output labels, in their existing order:
`factor_initial`, `factor_left_half`, `quarter_matched`, `long_skew`.
The first two are factor-prefix queries; the other two are controls.
There is no new input, selected origin, known factor or omitted output.

The original recipes are fixed in
[check_inverse_dyadic_cancellation.py](../code/check_inverse_dyadic_cancellation.py).
For input bit length $n$, the factor queries have width
$k=n+\lceil n/2\rceil$, target interval $[2,N)$, and incoming interval
$[2,\lfloor\sqrt N\rfloor+1)$. The left-half query replaces that upper
endpoint $u$ by $\lfloor(2+u)/2\rfloor$. These are physical-residue
intervals; conversion to odd-index intervals uses the frozen convention
$[l,h)\mapsto[\lfloor l/2\rfloor,\lfloor h/2\rfloor)$.

For any counted positive pair, its product is at most
$\lfloor\sqrt N\rfloor(N-1)<N^{3/2}<2^k$. Thus congruence to $N$
modulo $2^k$ is exactly the integer equation $ab=N$. This is the existing
public wrap guard, not a newly guessed smaller modulus. The two controls
have width $n$ and retain their original modular meanings.

**Primary representation: direct original queries.** Fix top width $k$
once. Lift every original lower-width interval query directly to that
top: the incoming interval is embedded literally, and its target becomes
the corresponding periodic modular-affine predicate. In general a lower
numerator $N_\ell$ uses $\gamma=N_\ell N^{-1}\bmod2^\ell$ in the
target; the supplied original queries here have $\gamma=1$. Acquire and
check this equality from their metadata. Do not periodically repeat the
incoming interval. The four direct tensors require at most seven distinct
nonconstant original features, because the factor target is shared; add
the constant-one feature explicitly. This is the smallest primary source
family and avoids acquiring the old decompositions again.

**Secondary representation: all retained queries.** Independently extract
the completed negation readout's full retained family from its bound
archives: 120 and 119 supplied terms, respectively. Decode each referenced
cell from its original width record. Lift every interval pair directly to
the same top width $k$, including its actual numerator phase. Preserve all
four coefficient bits, every width and every term. There are at most 240
and 238 original nonconstant feature descriptors before exact syntactic
deduplication. This is a separately capped comparison, not a prerequisite
for the direct route. No selected-width truncation is allowed.

The direct tensor is already the whole original query. Its value must
**not** receive the decomposition constants a second time. The retained
tensor represents only its saved residual expression; whole-query readout
must add the inherited residual constant, negation-stage constant,
original source constant and every caller-owned root contribution.
Keep those four ledgers and the original root bindings distinct. A caller
root cap prevents whole-query certification in that representation. The
direct route does not need to evaluate an alternative decomposition's
roots, but keeps its provenance for comparison. It has replaced the whole
expression by the original exact query, not discarded unresolved terms.

## 2. One small feature recipe, with a genuine selection control

For each representation build the complete original target-feature list
first. Canonicalize descriptors by their tuple of top source domain,
modulus, reduced slope/intercept and target endpoints; retain a stable
first-occurrence order from the original output/term/source-then-target
traversal. Syntactic deduplication is charged. Do not assume two different
tuples denote independent functions. Keep the constant separately.

The canonical pivot baseline selects the first two distinct nonconstant
features in that order. In the direct representation these are the
incoming and target masks of `factor_initial`. A family with fewer than
two uses all its available nonconstant features. The only selection
control chooses a uniform unordered subset of the same size from the
same original list. Use one such control per representation and input;
do not search for a better subset. Thus there are eight bounded attempts:
two inputs, two representations, and canonical versus uniform pivots.

Within an attempt, compare just two nested generator spaces. Put

$$
 S_0=\{1\},\qquad
 S_1=\{3^i5^j7^h\bmod2^k:-1\le i,j,h\le1\}.
$$

Acquire negative powers by modular inversion, enumerate the 27 exponent
triples lexicographically, and deduplicate residues with paid comparisons.
There is no larger radius, adaptive replacement, or second catalogue.
For the selected pivots $p_1,p_2$, let

$$
 \mathcal F_j=\mathrm{span}_{\mathbb F_2}
       \bigl(\{1\}\cup\{T_s p_i:s\in S_j,\ i=1,2\}\bigr),
 \qquad (T_s f)(a)=f(s^{-1}a).
$$

The displayed generators number at most 3 and 55. This is deliberately
a **partial** feature expansion. Other original features remain in the
target representation but are not automatically admitted as generators
of the complete root menu. In particular this is not the 27-fold
expansion of all 240 possible retained-query features.

Use the fixed root scales $C=\{1,3,5,7\}$, reduced and deduplicated at
small widths. For each generator list acquire its diagonal and polar root
rows for every $c\in C$. They give the complete root-row span for
$f\in\mathcal F_j$ and these four scales, not for arbitrary masks or the
whole catalogue span. There are at most 24 baseline and 6160 enriched
rows before redundancy removal.

The group is abelian, so the larger radius-$L$ box has at most
$(2L+1)^3$ labels. This counting fact is only a descriptor bound. Neither
it nor the square-class completeness theorem says that radius one spans
the features required by these particular prefix queries.

## 3. Shared coordinates and explicitly enlarged source equations

Acquire one joint catalogue consisting of every original target feature,
the constant and the enriched generators' four scaled copies. The
identity-scale copy is the generator itself; keep one catalogue entry
for that occurrence rather than copying it into a fifth separate list.
The same catalogue and one fingerprint are used for **both** sides of
the baseline/enriched comparison. A safe raw bound is 228 features for
the direct representation and 461 for either retained representation;
duplicates remain charged if not removed. These upper bounds include
the constant even if it was already present.

For every catalogue feature $h$, also acquire the exact permutation
marginal identities

$$
 K(h,1)=K(1,h)=\epsilon(h),\qquad
 \epsilon(h)=\sum_{a\in U_{2^k}}h(a)\pmod2.
$$

Obtain $\epsilon(h)$ by the exact point-one mask evaluator, or an explicitly
bound equivalent integer-count primitive; charge all these evaluations.
Include these same marginal rows in both compared source menus, so a
delta change measures the added pivot root rows. This is an expressly
enlarged menu, not a claim about the frozen four-root menu alone.
Do not silently add product-zero claims for compact masks. Ordinary
interval product tests would be a separate declared menu extension.

Both menus also receive the named **semiprime-promise equation**
$Q_{\rm initial}=1$. For distinct odd primes $p<q$ with $N=pq$,
exactly $p$ belongs to $[2,\lfloor\sqrt N\rfloor+1)$, and its
partner $q$ belongs to $[2,N)$. The public product bound above removes
modular wrapping, proving this count without knowing either factor.
In the direct representation the right-hand side is one; in the retained
representation it is one XOR the complete acquired constant contribution
for that output. This equation does not supply the left-half answer or
assume balanced factors. Generic controls without the distinct-semiprime
promise omit it. Its contribution is present in both compared menus and
is not reported as a gain from the enriched root rows.

Field fingerprints acquire binary coordinates, not extension-field
linear coordinates. On the simultaneous faithful-fingerprint event,
the tensor-coordinate map is injective. Generate the original four target
matrices and both source menus in this common ambient space. Retain exact
row-combination provenance and augmented constants. An inconsistent root
or marginal row is a failed attempt, never a chosen truth value.

For each menu $V_j$, record

$$
 \delta_j=\dim(V_j+\langle Q_0,Q_1,Q_2,Q_3\rangle)-\dim V_j.
$$

Also retain all newly known combinations of the four outputs, not just
individually determined bits. The actual factor-prefix coordinates are
reported separately from control coordinates. A rank comparison between
different ambient fingerprint bases is not an admissible substitute.
No target disappears merely because its current sampled coordinate is
zero; that event carries the explicit identity-error allocation.
In particular, formal non-determination of the initial row by an earlier
restricted root menu was not a failure of the known semiprime count-one
statement. The added promise row records that additional arithmetic fact.

The retained representation adds its fully acquired external constants
to these equations before comparing original-query readouts. Quotient
dimensions across direct versus retained representations need not agree:
they are different coefficient expressions with different known source
identities. Compare their determined **whole original outputs** and all
paid work, while comparing $\delta_0,\delta_1$ only within each common
representation. Keep the cheapest completed readout only after paying
for every attempted acquisition and bound-selection step.

## 4. Seed law and bounded acquisition

The feature-pivot seed changes the ideal source menu; the fingerprint seed
does not. A fingerprint only affects whether false functional dependencies
are accidentally accepted. Separate their ledgers and seed domains.

Proposed fixed seed recipe: pivot seed
$32452843+100n+10r$, fingerprint seed
$49979687+100n+10r+p$, where $r=0,1$ denotes direct/retained and
$p=0,1$ canonical/uniform pivots. Bind the precise PRNG implementation and
integer-seed convention in the future declaration. For the uniform pair,
draw a uniform index in $[0,\binom R2)$ by bit rejection, with a fixed
128-proposal cap, then decode the lexicographic unordered pair. A cap is
retained rather than replaced by a deterministic pair. Ideal fair-bit
sampling gives the stated uniform law; a fixed finite PRNG-seed control
is not evidence for that probability law over arithmetic inputs.

Choose the field dimension as the least power of two
$D\ge\max(2,K+k+128)$ after the entire catalogue is fixed. Draw one
uniform $D$-bit field element, accepting zero and one; exact singular
evaluation is required. The fixed-family probability of any false binary
dependency is below $2^{-128}$ under ideal uniform sampling. No field
point is rejected because it is expensive or because the measured span
looks unfavorable. With eight attempts, union the eight error allocations;
do not treat repeated use of one point inside an attempt as independent
evidence. Small literal controls should compare ideal and fingerprint
spans on declared small domains, and retain any false-dependency event.

This plan is not yet a budget declaration. Before calls, fix cumulative
per-attempt limits for source loading/hashing, descriptor construction,
modular inversions, field construction and **all** point-one/fingerprint
evaluations, roots, binary row/provenance acquisition, tensor updates,
output reduction, verification, serialization and archived bytes.
Preflight the raw $K$, $D$, source-row count and tensor dimension before
expensive field work. Do not reset a budget per feature or discard an
expensive abandoned evaluator path. If the field API requires more than
one batch, all repeated field construction and certificates count, with
one enclosing attempt budget; no implicit shared-field cache is free.

The primary direct catalogue bound is modest, but 4096-bit input controls
can still require dimension 8192. The current schoolbook evaluator may
cap before coordinates are acquired. No wide completion is implied.
A representation-level cap leaves the original target expression intact
and reports no delta/readout for that attempt. Fatal extraction, checker
or archival failures stop the remaining predeclared attempt order with
a bounded failure record. There are no retries in this finite experiment.

Compact XOR feature peeling is **not** part of this first recipe. In
particular no acquired feature is replaced by a presumed disjoint union,
and no singleton peel is treated as equivariant under the unit action.
Any later exact peel must retain its correction kernels and costs.

## 5. Binding, validation and interpretation

The future declaration must bind this plan, the final producer/checker,
the evaluator and its arithmetic dependencies, exact source inputs,
descriptor/pivot/scale ordering, eight seed records, all caps and fresh
artifact destinations before the first evaluation. The present source
anchors are:

| Existing source | SHA-256 |
|---|---|
| `code/results/inverse-dyadic-cancellation-declaration.json` | `54ee5174634eef269a975b0ed9633cffc7ff22cedbd2a1d2f35d5cfacd103f11` |
| `code/check_inverse_dyadic_cancellation.py` | `9797596fc07783d1d1f0d7117033043933acd5b476678d58a5fa19c279410999` |
| `code/results/negation-orbit-readout-declaration.json` | `00589b9c496ca94927abfc5e2f40ecb1c4bf791e045cded49ad0ad2b92e299e5` |
| `code/results/negation-orbit-readout-large-summary.json` | `dedb0cb1b05282ed7bc515da342e9ef510f77e88c0109f9b2f223d7871863eba` |
| `code/compact_mask_evaluator.py` | `4499837b88c56a05ae4cf934c5ba721c586c7276ff58252f00d22e97a3aae694` |
| `code/results/prefix-parity-reduction-checks.json` | `8fdefd9d360619b40f16f18a0e34d45dafc7cc16e914a7c07dd237daf0d737fc` |

The last saved certification record binds the original input fixture and
its checked Proth/Pocklington, distinctness and product certificates. The
new sampler and coordinate construction receive only the public inputs;
diagnostic factor values are not used to choose pivots or field points.
The named promise equation is valid on that input class, while the root
and marginal identities continue to have their broader odd-input scope.

The retained-family extractor must verify the complete ordered chunk
manifest and raw-stream digest, not just a convenient final fragment.
Every acquired term and caller root retains its original index and
coefficient vector. Parsing/hash work is reported separately from new
arithmetic. No decomposer, factor search or previous producer is rerun.

Before any wide calls, a separate frozen small suite should include the
same direct/retained lifting identity, nonzero lower numerator phases,
literal function-coordinate rank, original tensor row truth, all four
root and marginal constants, output provenance, uniform-subset decoding,
and early/late caps. Only the bounded small oracle may enumerate domains.
The exact small list and large budget table remain to be acquired and
reviewed; this note does not authorize execution.

For each eventual attempt retain the source representation, original target
hash, pivot and probe identities, raw catalogue size, sampled dimension,
source rows, $\delta_0,\delta_1$, individual and combined output readouts,
all ledgers and caps. A positive delta drop with paid work is a concrete
partial-closure observation. Neither a few successful catalogues nor
unchanged/capped ones establish the conditional progress probability or
expected total cost required for factoring. No complete invariant closure
or unvisited-prefix guarantee is assumed.

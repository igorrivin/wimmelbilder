# Compact-feature readout: core API and accounting design

This is the source-only design for `code/compact_feature_readout.py`.
It is not a numerical declaration. The core will implement the fixed
[partial-feature menu](partial-feature-search-plan.md); archive extraction,
selection of actual public query families and verification of arithmetic
premises belong to a separately bound driver. Frozen evaluator/readout
sources remain unchanged. No invocation is authorized by this document.

## 1. Supplied core inputs

```python
readout_compact_features(
    N, bits, features, target_terms, output_count, pivots,
    *, probe_seed, known_rows=(), caps=None)
```

The fixed physical modulus is $M=2^{\mathrm{bits}}$, its odd-index domain
is $[0,P)$ with $P=M/2$, and $N$ must be odd. Reducing $N$ modulo $M$
is paid before root work. The core never factors $N$ or assumes that it
is semiprime.

Each feature has exactly `modulus,slope,offset,lo,hi` and denotes

$$
 f(2x+1)=[\mathrm{lo}\le(\mathrm{slope}\,x+\mathrm{offset})\bmod p
                              <\mathrm{hi}],\qquad 0\le x<P.
$$

Validate $p\mid P$, $p>0$, $0\le\mathrm{lo}\le\mathrm{hi}\le p$,
reduced slope/offset in $[0,p)$, and unit slope modulo $p$. At $p=1$
the reduced slope is zero and the two masks are constants. Normalize
every empty/full mask to the corresponding constant descriptor, with a
retained input-to-catalogue map; otherwise deduplicate identical tuples
only. Semantic coincidences are handled by the shared binary fingerprint.
There are no intersections of multiple predicates or implicit interval
unions in this first core.

A target term has exactly `left,right,outputs`, referring to original
feature indices and a positive bit vector below $2^{\mathrm{output_count}}$.
It contributes $f_{\mathrm{left}}(a)f_{\mathrm{right}}(b)$ to each
indicated output. Preserve all targets, including repeated terms and
coordinates that later cancel. Output constants remain driver-owned.

`pivots` is a supplied list of distinct original indices, with default
`max_pivots=2`. A future explicitly declared override may admit more;
the current experiment still uses at most two, and all generator/catalogue
limits remain in force.
The core records it but performs no pivot search. The driver implements
the already declared canonical or uniform-subset law before the probe is
drawn. A probe seed is a bounded nonnegative integer, with the precise
`random.Random(seed).getrandbits(D)` convention recorded. Such a fixed
seed is a reproducible control; the probability theorem assumes an ideal
uniform field point conditional on the already fixed catalogue.

Each known row has exactly `terms,value,label,premise`: a finite list of
original-index pairs, one binary right-hand side, and bounded descriptive
strings. The row asserts the parity of that XOR of kernels. The core
validates syntax and records the premise; it does **not** certify its
arithmetic truth. In particular, a driver may add `factor_initial = 1`
only with its explicitly checked distinct-semiprime promise. Generic
nonsemiprime mode omits that row. A retained-expression row must already
incorporate every applicable constant/root correction into its supplied
right-hand side. No promise row is silently manufactured by the core.

## 2. Fixed acquisition and menu

Use $S_0=\{1\}$ and the lexicographically enumerated radius-one box
$S_1=\{3^i5^j7^h:-1\le i,j,h\le1\}$ modulo $M$. Acquire inverses,
products, reductions and deduplication with charged integer operations.
The root scales are the distinct reductions of $1,3,5,7$.

The baseline and enriched generator lists are the constant one and the
selected pivot images under $S_0,S_1$. There are at most 3 and 55 raw
generators. The joint catalogue also contains all original target/premise
features and all four scale images of the enriched generators. The action
uses $T_c f(a)=f(c^{-1}a)$, so its descriptor is acquired by the precise
odd-index affine substitution, not a guessed physical translation.
Original feature indices and every image provenance are retained.

For every catalogue feature, validate the exact full-domain marginal

$$
 \epsilon(f)=(P/p)(\mathrm{hi}-\mathrm{lo})\pmod2.
$$

It follows from unit slope and $p\mid P$; computing it requires no field
point-one evaluation. Add $K(f,1)=K(1,f)=\epsilon(f)$ to **both** menus.
The constant is in the catalogue even if no target contains it. Supplied
known rows also occur in both menus.

Acquire one fingerprint for the complete joint catalogue. Choose a power
of two field degree satisfying both the fixed-family error condition
$D\ge K+\mathrm{bits}+128$ and the expected-mask evaluation condition.
Construct/evaluate through the frozen
[compact-mask API](compact-mask-evaluator-implementation.md), using source
domain $[0,P)$ and the exact descriptor. There is no point rejection;
zero, one and singular points retain their exact paths. Split requests
into consecutive batches of at most 128, with the same degree and point.
Every repeated field construction is paid. A cap of any batch aborts this
core attempt without a readout.

Binary elimination on the $D$-bit evaluations selects actual catalogue
features as basis columns and records each catalogue coordinate. All
elimination is over $\mathbb F_2$. On the faithful-fingerprint event these
are true function coordinates, so outer products give faithful tensor
coordinates. The two menus use exactly the same coordinates and targets.

For each root scale $c$, acquire all roots of $c^{-1}N\bmod M$ by bounded
bit lifting, including widths one and two. Evaluate every generator mask
at those roots by its compact descriptor. Diagonal source rows have these
root parities; polar source rows have right-hand side zero. A generator
list of size $s$ gives at most $|C|s(s+1)/2$ rows before redundancy.
Retain root-target and membership evidence. This is the complete root-row
span of the specified generator space, not every mask in the catalogue.

Use deterministic binary row reduction with explicit source-row provenance.
Record both source ranks, each original output's reduced row and right-hand
side, the quotient dimensions $\delta_0,\delta_1$, and all certified binary
combinations among the outputs. A second reduction on the target remainders
gives the quotient rank and combination witnesses. Individual determined
bits are only one part of this information. The source menus are nested,
so $\delta_1\le\delta_0$ must hold within the acquired common coordinates.

## 3. Conditional semantics and result prefixes

The schema will be `compact-feature-readout-v1`. Every result retains
the input/premise bindings, seed/probe descriptor, caps/work, current stage,
active operation and committed certificate prefix. Shared certificate
sections will cover normalized features/image provenance, scale catalogues,
GF batch transcripts, binary feature coordinates, root evidence, source
equations/reduction provenance and target reductions.

A `complete` result means the stated sampled-coordinate computation has
completed. Its source-span and readout conclusions remain conditional on
faithfulness of the one shared fingerprint and truth of the explicit
known-row premises. The result must carry that scope beside its baseline
and enriched readouts. It is not an unconditional certificate that every
sampled zero is a functional zero, nor a factorization result.

If a coefficient-zero/right-hand-side-one equation is encountered, return
`inconsistent_sample` with its exact reduction witness and no readout.
This can indicate a false sampled dependency or an invalid supplied
premise; it does not select an answer. A `resource_limit` result omits all
final **top-level** menu/target answers and retains the paid acquisition
prefix. In particular, a late cap can retain a completed
`certificate.menus` entry with its delta and values; this is not a
successful whole-result return. A
completed earlier GF batch or equation is not converted into a complete
attempt. No automatic retry, scale expansion or point replacement occurs.

For complete coordinate calculations, a remaining homogeneous witness is
a formal linear-algebra witness for the specified source rows. It need
not be another actual inverse graph. Original source/target provenance
and caller roots/constants remain available to the external driver for
whole-query reconstruction and independently verified readout.

## 4. Proposed caps and cost boundaries

Before implementation freeze, the cap keys and precise counters will be
reviewed against allocation order. A conservative initial proposal is:

| Resource | Proposed limit |
|---|---:|
| Physical word width / input integer width | 8192 / 16384 bits |
| Original features / joint catalogue | 512 / 1024 |
| Target terms / output coordinates | 4096 / 16 |
| Known rows / total known-row terms | 64 / 4096 |
| Generator count / GF batch size | 128 / 128 |
| Field degree / GF batch calls | 8192 / 16 |
| Tensor coordinates / source equations | 262144 / 20000 |
| Root candidate trials | 200000 |
| Outer selected bit work | $10^{18}$ |
| Outer logical payload / certificate | $8\cdot10^9$ / $6\cdot10^9$ bits |

Frozen GF limits provide additional arithmetic/allocation caps. Global
budgets for GF work, entered field operations, frames and series products
are passed down as remaining allowances, so consecutive batches cannot
silently reset a cumulative limit. All returned helper work, including a
preflight-capped operation, remains in the ledger. The driver additionally
pays source extraction, hashing, metadata conversion and artifacts.

Before calling a helper, reserve an explicit outer slot for its permitted
logical payload and small wrapper metadata. Its full returned result is
attached to that slot before any potentially failing outer accounting.
On adoption, retain the reported certificate/result allowance and release
only the unused reservation. Thus a paid helper outcome survives a later
outer cap without a free unbounded fallback dump. Helper scratch and
retained outer data have explicit simultaneous accounting; none of these
logical limits is a measurement of Python resident memory.

Preflight catalogue/field bounds before field work, tensor dimension before
allocating coordinate rows, and equation/provenance lengths before each
row construction or XOR. Charge $q$-bit output updates, tuple/key scans,
sort/comparison work, field-coordinate reduction, matrix outer products,
root lifting, row reduction and final materialization. Deterministic
comparison-based maps or a charged linear-scan realization establish a
polynomial bound; Python dictionary lookup alone is not an adversarial
machine-bit complexity proof.

The source has polynomial acquisition cost in the supplied catalogue,
generator, tensor/provenance and word dimensions, but these finite defaults
do not promise completion on either wide saved family. The expected field
evaluation theorem applies only after the complete descriptor family is
fixed and under its stated point law. It does not prove a target-span drop
or the expected complexity of a complete factor search.

## 5. Independent review and later declaration

The checker should independently evaluate small functions on the full odd
domain, construct the original diagonal/polar/marginal/premise rows, and
compare exact source and target spans. It should independently replay
feature image arithmetic, binary coordinates/provenance, roots and all
partial/capped records. Small fixed probes may expose false fingerprint
dependencies; such cases must retain their conditional/inconsistent
status, not be mislabeled as arithmetic errors or silently retried.

The direct/retained archive driver, exact source/seed manifests, generic
versus certified-semiprime modes, fixed small controls and numerical cap
overrides require a separate frozen declaration. No saved-family extraction,
root acquisition, evaluator call or prototype experiment occurs while this
design and source are under review.

## 6. Source-only implementation handoff

The new [source](../code/compact_feature_readout.py) is implemented and
syntax-checked, with no numerical invocation. It follows the public API
above and additionally exposes `_readout_at_probe` solely for independent
controls. That private entry retains production field dimension, caps and
exact evaluator calls but accepts a validated fixed field point and marks
`probe.source = 'test_supplied'`; its probability exponent is `None`.
The public entry has no point override or retry. This makes deliberate
false-fingerprint and inconsistent-sample controls possible without
searching for special seeds.

The source's exact cap names/defaults are its exported `DEFAULT_CAPS`.
In addition to the table above it declares `max_pivots=2`, 256 seed bits,
4096 string characters, cumulative GF limits of $10^{18}$ selected work,
one million entered field operations, 100,000 frames and one million
series products, and at most $4\cdot10^9$ logical helper payload bits.
The helper's other frozen arithmetic caps still apply. Raw equation count
is checked before GF work, and actual tensor dimension is checked before
tensor-row allocation. These are proposed first-source defaults, not an
executed large-case budget.

Certificate fields are shared once: `inputs`, `catalogue`, `images`,
`scale_box`, `root_scales`, `generators`, `gf_batches`, `sampled_values`,
`feature_basis`, `coordinates`, `roots`, `marginals`, `equations`,
`target_rows` and `menus`, with fields appearing only as their acquisition
commits. Image records retain source ID, scale, inverse and result ID.
Root records retain completed lifting levels and generator membership.
Equation records retain exact coefficient rows, right-hand sides, source
kind and each menu's completed reduction/provenance. Target reductions
retain source-combination witnesses, quotient relations and explicit
homogeneous witnesses for sampled nonmembership.

The work ledger distinguishes entered GF calls, returned complete calls
and fully adopted calls. A returned complete helper outcome is counted
before any later outer charge can cap; its full result is already attached.
`gf_selected_work` is the cumulative helper budget counter, while the
single outer contribution is `gf_helper_bit_work`. This avoids counting
the same helper work twice when summing charged `*_bit_work` fields.
Pre-reserved helper capacity is a logical simultaneous-payload claim,
not an allocation of an equally large byte buffer. Actual helper work
is charged once; unused capacity is released after its reported result
allowance is retained.

Bit work for Python bigint tensor assembly, row/provenance XOR and pivot
tests is charged from the full live widths. The resulting supplied-size
bound is polynomial; it is not silently identified with an optimal
bit-matrix implementation's bound. The source itself neither hashes nor
serializes its return. The independent driver must bind all dependencies
and pay for those operations separately.

There is also a useful one-sided conclusion. A functional source-span
relation would survive every linear evaluation map. Therefore sampled
**nonmembership** certifies functional nonmembership in this specified
coefficient-row span, even without injectivity. Positive membership,
readout values and quotient-dimension gains still carry the fingerprint
condition. Neither conclusion states that the remaining formal witness
is another inverse graph, or that no other arithmetic equation could
read the target.

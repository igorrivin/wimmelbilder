# Independent audit of the fresh early-readout family

The independent auditor
[check_early_quadratic_family.py](../code/check_early_quadratic_family.py)
checks the complete declared family produced by
[early_quadratic_family.py](../code/early_quadratic_family.py).
Its [saved results](../code/results/early-quadratic-family-audit.json)
retain all sixteen outcomes. The auditor imports only the earlier
independent polynomial/circuit audit library, whose hash it records; it
does not import an inference producer or call its matrix routines.

The finite outcome is **four baseline factor exits, six factor exits after
new affine rows, and six inconclusive resource exits**. No arithmetic trial
is labeled a queue fixed point. These are declared controls, not samples
from a distribution supporting a general factoring-rate estimate.

## 1. Public inputs and starting-chart certificates

The eight inputs were fixed by the separate
[fixture](../code/fixtures/quadratic-family-inputs.json). For each factor
length from six through nine, choose its smallest prime and pair it with
either the next prime or the largest prime of that length. Each input uses
the canonical direct-adder tree and the previously declared seed zero:

\[
1517,\ 2257,\ 4757,\ 8509,\ 17947,\ 32881,\ 67591,\ 130813.
\]

The inference interface receives only \(N\), the two public lengths, and
the tree seed. The auditor verifies the exact seeded token selections and
every rejection-sampling word. It rebuilds the original direct multiplier
equations from the public schedule, including oddness, exact-length and
full-product pins. It then independently reconstructs all degree-two
prefix row spaces, verifies their acquired affine consequences, and checks
the returned anchored chart. All sixteen prefixes are retained
`inconclusive: degree_stalled` results; none is silently declared solved.

The initial charts therefore have a proof relative to the actual immutable
multiplier equations. They are not arbitrary matrices whose rows are merely
assumed to describe factorization. The audit covers 128 prefix rounds and
1,372 seeded random words.

Only after all inference and readout certificates have been checked does
the diagnostic fixture enter verification. Its twelve primality
certificates cover every integer divisor from two through the integer
square root, totaling 125 remainder checks. Independent enumeration of the
four small length intervals confirms the first/next/largest recipe and all
sixteen declared trial labels. These factor certificates never supply a
production row, chart, selector or candidate.

## 2. Dynamic columns preserve the exact Boolean polynomials

For a source chart with \(V\) variables, all
\[
 C_2=1+V+\binom V2
\]
squarefree columns of degree at most two are present initially, ordered by
degree and then numeric support. Cubic columns are appended on first
encounter. The audit checks:

* the exact initial low-column prefix;
* injectivity and degree three of every appended support;
* its index, first-occurrence order and originating attempt;
* the active-column count when each basis row was inserted;
* partial append records belonging to a capped, unfinished attempt.

There is no renumbering of old columns. In particular, a saved coefficient
bit continues to denote the same Boolean monomial after later appends.
Absent full-universe columns represent zero coefficients; unseen product
terms are allocated rather than dropped. Within-cubic order may differ
from a fully preallocated matrix, while all cubic columns remain above
every quadratic column.

Every successful row has an initial-generator or earlier-low-row product
origin and a bitset of earlier row IDs used in elimination. The auditor
reconstructs the exact Boolean product and row XORs, checks the new leading
pivot, and verifies SHA-256 of the **minimal-width little-endian encoding
of the nonzero row**. Later zero columns do not change this encoding.

Across the twelve nonbaseline worklists, this verifies 248,296 retained row
certificates, 13,967,201 elimination edges, and 560,514 append records.
Induction over the acyclic row IDs proves soundness relative to the
certified original system. The same argument applies to installed rows
before an early factor or resource exit; it does not require queue
completion.

The auditor also verifies FIFO low-row origins, zero-remainder attempts,
low/affine row lists, pending cap metadata and the retained counter bounds.
An unfinished attempt installs no additional uncertified row. Its
performed counters are retained; the audit does not turn those counters
into a claim about universal Python resident-memory or elapsed-time limits.

## 3. Exact readout triggers and independently checked candidates

The first readout occurs on the initial chart. Thereafter it occurs exactly
when a new nonconstant affine pivot enters the persistent basis, using
**all** affine basis rows then available. The audit verifies the complete
sequence of 247 checkpoint events, their basis-ID lists, attempt indices
and queue positions. There are no unrecorded retries or reordered
checkpoints selected after seeing a divisor.

A constant-one pivot is handled separately as a contradiction certificate,
without calling the divisor readout. A small generic control checks this
shortcut. With that convention there are at most \(V\) nonconstant affine
triggers and one initial checkpoint, hence at most \(V+1\) calls.

At each actual checkpoint, the auditor independently eliminates the affine
rows into the original-wire chart and recomputes its first-factor affine
image. A projected rank \(r>4\) produces no candidate enumeration: the
readout retains `resource_limit: projected_candidates`. The enclosing
checkpoint's `no_factor` label means no verified factor was produced, not
that the represented system has no factors.

For \(r\le4\), the auditor enumerates the same \(2^r\le16\) **distinct**
first-factor vectors, repeats every bound and division check, and sets the
partner to \(N/d\) when division succeeds. It simulates every original
adder wire from the public token schedule, rechecks the immutable original
equations, and verifies the reconstructed assignment belongs to the current
retained chart. Every reported factor therefore has a direct public
certificate independent of the diagnostic prime fixture.

All 160 candidate divisions and 8,428 original-equation term checks match.
The audit also reproduces the projection/basis XOR counters, chart XORs,
reserved readout-bit charges and cumulative readout limits. A factor exit
must be the last checkpoint of its trial. A baseline success must have no
worklist; a new success must be linked to its actual new-affine event.

## 4. All declared arithmetic outcomes remain distinct

Both trees have the following classification unless separated below.
The displayed ranks are the first-factor projection ranks at the baseline
and final recorded checkpoints, not the full internal chart dimensions.

| Input | Tree | Projection ranks | Verified outcome |
|---:|---|---:|---|
| 1517 | Canonical and seed 0 | \(4\to4\) | Baseline factors |
| 2257 | Canonical and seed 0 | \(4\to4\) | Baseline factors |
| 4757 | Canonical and seed 0 | \(5\to4\) | New-affine early factors |
| 8509 | Canonical and seed 0 | \(5\to4\) | New-affine early factors |
| 17947 | Canonical and seed 0 | \(6\to4\) | New-affine early factors |
| 32881 | Canonical | \(6\to6\) | XOR cap |
| 32881 | Seed 0 | \(6\to6\) | Logical-payload cap |
| 67591 | Canonical | \(7\to5\) | Logical-payload cap |
| 67591 | Seed 0 | \(7\to7\) | Active-column cap |
| 130813 | Canonical and seed 0 | \(7\to7\) | Logical-payload caps |

The six new factor exits certify useful consequences beyond the degree-two
baseline on these inputs. The six caps remain inconclusive; rank five in
one capped trial does not fit the unchanged sixteen-candidate limit. No cap
was raised and no arithmetic input was added to rescue an outcome.

None of these arithmetic worklists exhausted its queue. Early factor
verification does not prove that the retained quadratic space is
\(L\)-stable, and a cap does not prove that further inference cannot help.
The earlier two-point semantic fixed-point certificate is not automatically
transferred to these earlier partial spaces.

## 5. Completed generic spaces and column-order independence

Four bounded generic systems complete their dynamic worklists. For each,
the auditor independently rebuilds and iterates
\[
 L(R)=\left(R+\sum_i x_iR\right)\cap F_2
\]
in the full degree-three universe. It does this with both canonical and
reversed cubic-column order. All eight comparisons agree with the actual
dynamic low space as exact row spans. Literal solution checks confirm
vanishing of every retained quadratic.

For these completed queues, the auditor also directly reduces every
variable multiple of every final low basis row into the persistent cubic
space. Together with degree-ordered distinct pivots this proves the
terminal fixed-point condition. Seven resource controls and the separate
constant-one control explicitly do not claim queue exhaustion.

This agrees with the ordinary transport theorem: changing coordinates
within the cubic block preserves the least completed low fixed point,
while it may change intermediate pivots, cost and output under a cap.
The finite comparisons do not prove a uniform useful-rank law for
multiplication.

## 6. Symbolic representation bounds and formal scope

Let \(A\) be the largest active column count, \(P\le A\) the number of
retained pivots, \(Q\le C_2\) the number of queued low rows, and \(I\) the
supplied generator count. Before any stopping event there are at most
\(I+VQ\) source insertions. Elementary coefficient/proof elimination is
bounded by
\[
 O((I+VC_2)A^2),\qquad C_2\le A\le C_3.
\]
This bound is supplemented by monomial construction, append/index lookup,
hashes, acyclic proof storage, prefix acquisition and every readout. Stored
row coefficients and prior-ID masks need at most \(O(PA+P^2)\) logical bits;
column supports, attempts and checkpoint records require their own storage.
The saved audit checks the declared counters and caps, not an unbounded
unit-cost dictionary model.

The 2048/4096-bit entries reuse only the earlier independently derived
count descriptors of the actual direct F2 multiplier. Their raw variable
counts are 3,145,728 and 12,582,912, so the initial quadratic-column counts
are 4,947,803,897,857 and 79,164,843,491,329. No circuit, prefix or matrix
for those inputs is allocated or run. Dynamic cubic allocation does not
remove its initial quadratic-column requirement. A future prefix might
reduce a particular chart, but this audit makes no prediction of that
reduction or of active cubic support on large inputs.

[EarlyQuadraticReadout.lean](../formalization/Wimmelbilder/EarlyQuadraticReadout.lean)
checks abstract active-coordinate intersection transport and the monitored
readout implication. It does not verify this Python code, the saved proof
traces, callback costs or an arithmetic completeness theorem. The worklist
soundness/leastness and early-readout scope are stated in
[early-quadratic-readout.md](early-quadratic-readout.md).

For the same continued trajectory, early checking preserves an available
verified factor event. This is not a comparison between two differently
capped implementations: extra readout work and changed cubic pivot order
can alter where a budget stops. General expected polynomial factoring still
requires a useful presentation/class acquisition or rank theorem, with the
whole trial's cost included.

The audit binds its own source, the frozen independent library, producer
source/results, twelve compressed proof sidecars, fixture and dependency
hashes. Per sidecar it declares a 64 MiB compressed and 512 MiB uncompressed
audit limit before loading. Reproduction uses:

```sh
python3 code/check_early_quadratic_family.py
```

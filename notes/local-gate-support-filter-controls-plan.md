# Separate clipped-gate and local-support controls

This is a finite, source-only control design. It does not authorize or
record any producer/reference calls. The producer design is
[local-gate-support-filter-plan.md](local-gate-support-filter-plan.md).
Both new producers and all helper, checker, packaging and specification
bytes must be bound in a fresh declaration after independent review.
Published gate-prefix controls are not rerun or overwritten.

## Fixed calls

The proposed small phase has **151** calls: 115 regular, 12 invalid and
24 resource controls. Its 48 regular clipped calls comprise the 80
canonical descriptors with $0<a<K$ at widths three and four, in consecutive batches
of eight, evaluated at each of the four field points 0,1,2,3 in GF16;
and eight additional residue-boundary/empty-region batches. Every call
has three explicit physical regions. These test literal clipping rather
than a kernel rule for the clipped functions.

For each odd numerator 9,11,...,31, use the ten labelled features with
translations +1,-1 and lengths 0,1,2,M,2M-1, where M=2^(h-2).
Two public seeds 0,1 and three injected points 0,1,2 give 60 calls.
Use error_bits=8; the internal injected path retains the same degree
and resource policy but has no sampling guarantee. Four more calls
cover empty clipped catalogues, empty clipped region lists, an empty
filter catalogue and duplicate/zero labelled filter columns.

Three named false-probe controls are derived before execution. At N=9,
F1 is the singleton {9}, F3 is {9,11,1}, and F4 is {9,11,1,3}.

* F4 at point one has zero full fingerprint but nonzero outside
  fingerprints; Q retains rank one whereas F alone has rank zero.
* Span(F4,F1) at point one has a sampled localized combination despite
  its actual localized space being zero. This is a false outside-zero
  observation, not a certified support gain.
* Span(F3,F4) at point zero loses their true singleton-{3} localized
  combination. A zero sampled localized rank is therefore not an
  unconditional impossibility certificate.

The 12 invalid cases test negative/overlarge/syntactically invalid
points and degree, touching or reversed region intervals, inconsistent
feature widths, invalid numerator/error/seed inputs and an unknown cap.
External point/degree failures must enter zero gate helpers.
The 24 cap recipes are fixed from source preflights: 17 clipped-layer
caps and seven filter caps, including four- and five-column limits on
the six-column all-zero sampled elimination trace. Thus one cap occurs
after the first completed localization and before the second. No cap
threshold is selected from a trial outcome.

The proposed wide phase has **12** clipped calls: widths 2048 and
4096, numerators N=K/2+3 and K-3, and supplied GF16 points 0,1,2.
The numerators specify the same whole/outside-A/outside-B regions as
the filter, but the wide phase does **not** invoke the filter or claim
its high-degree fingerprint guarantee. Each call uses eight features
with translations +1,-1 and lengths 0,1,M,2M-1. These are zero, a
coset, a single carry band or a three-band preimage; their clipped
generating values have independent constant-band arithmetic-progression
references. Actual wide integer arithmetic is charged, but this is not
a large-field evaluation or factor-prefix readout experiment.

## Independent answers and replay

For small masks the oracle literally computes the defining translated
orbit XOR: start at a^-1*x modulo K, evaluate the original gate
[x mod8 in {1,3}][K<=3x<2K], and iterate inverse-three. It never uses
the producer's two-carry identity to obtain expected mask values.
Restrictions are applied to each physical odd point. Independent
Q-Horner field acquisition and polynomial arithmetic use the frozen
compact-mask checker, not the producer's BinaryField.

Literal truth columns give actual full/outside function spaces. A
separate lowest-pivot elimination obtains sampled ranks; small catalogue
nullspaces and localized images are also exhaustively checked over all
coefficient vectors (at most 2^10). Producer highest-pivot rows are
replayed from their original coefficients, including partial reducing
columns. Full-only loss, actual localized ranks and sampled localized
ranks are reported separately, never silently equated at false probes.

For wide references, r=1 is the guarded interval [ceil(K/3),ceil(2K/3));
r=M is the full {1,3} mod8 coset. The r=2M-1 mask is the inverse-three
translate of r=1: intersect that same guard with the three intervals
[ceil((3q+1)K/9),ceil((3q+2)K/9)), q=0,1,2. Reflection maps [L,U) to
[K-U+1,K-L+1) and residue t to -t mod8. Clip these finite bands directly
and evaluate their progressions by a separate binary geometric sum.
No wide domain or long orbit is enumerated.

The checker validates every entered frozen gate outcome and each
committed raw-mask output, using literal values at small widths and a
bounded-quotient progression oracle at wide widths. The latter uses the
signed slopes $\pm1,\pm3,\pm9$ of these specific raw requests and checks
its at-most-32 quotient bound before enumeration. Independent Euclidean
chain/jet prefix replay is an additional check. It may itself hit its
declared audit cap; that is retained as
an unverified attempt, never converted to a verified result. It also
replays clipped request incidence, partial assembly XORs, exact binary
provenance and work adoption. All nested reference ledgers survive
exceptions. A complete value check alone is not described as a full
helper-transcript audit.

## Caps, failure policy and execution boundary

Every case expands the current producer defaults; the small caps only
lower the specifically named resource. No wide cap increase is selected
after an outcome. Proposed checker ceilings are 100 million reference
operations, 20 million literal iterations, 10^18 selected reference-bit
work, one billion logical reference bits and 3,600 seconds per phase.
Field references use the same continuing audit ledger. Nested gate
references additionally check the remaining parent operation/work
allowances and simultaneous parent-plus-child logical payload before
their arithmetic; their paid counters are adopted in a `finally` block.
Only counter/cache-count snapshots remain after each child, not its
power or root cache objects. Entered work charges may cross a limit on
the rejected operation, which is retained without executing that operation.
The fixed producer field-operation/work caps can terminate wide cases;
completion is not promised. A wide producer `resource_limit` is a
continuing, prefix-audited diagnostic outcome with no complete value.
Any unexpected invalid status or independent-audit failure is fatal.

Preparation and the declaration use fresh local-gate-support-filter
destinations. The numerical driver will use fixed 32 MiB raw JSONL
chunks and a separately capped failure-metadata ledger, following the
published bounded packaging helper. The inherited archive limit is
256 MiB total raw bytes per phase; each complete record is separately
limited to 64 MiB, metadata/decoder inputs to 8 MiB, packaging selected
work to $10^{16}$ and the failure ledger to $10^{14}$. All helper caps
are copied in full into the declaration. Summed producer selected work
has a separate $10^{21}$ phase bound. The 3,600-second check is at
call/audit/archive boundaries, with producer/audit work caps active
inside calls; it is not an operating-system interruption guarantee.
The driver preserves every full paid
producer result if packaging permits, otherwise a no-answer failure
capsule with exact input binding, status/work, completed prefix counts,
partial archive locator and all unattempted labels. It must never dump
an unbounded fallback after its archive cap. The wide phase requires a
verified all-passed small summary and its bound archive bytes.

Unexpected arithmetic/audit/failure-retention errors are fatal with no
retry. Expected producer caps remain outcomes. Neither source nor plan
is an execution declaration yet. The completed oracle/recipe/driver
source is under static review. Its metadata preparation, exact expanded
manifest and numerical phases require separate authorization; no such
stage has run.

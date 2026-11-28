# Acquired carry-prefix controls

Both declared phases passed once, retaining all **1,939 outcomes**.
The small phase returned 1,406 complete results, twelve expected invalid
results, one expected API rejection and twelve expected resource exits.
All 508 wide calls completed under their unchanged declared caps.
There were no repairs, retries, replacement cases or unattempted suffixes.

The result concerns the actual translated masks $T_aF_r$, their physical
generating values at small field points, and their exact inverse-kernel
Gram entries. It does not establish that an arbitrary factor-prefix
tensor belongs to this family. No large GF call or factorization attempt
was made.

## 1. Protocol and immutable sources

The [producer](../code/gate_prefix.py),
[independent checker](../code/check_gate_prefix.py),
[implementation note](gate-prefix-implementation.md) and
[control plan](gate-prefix-controls-plan.md) received independent static
review before execution. The source already included the cached
half-prefix lifts: one endpoint-dependent modular power per acquired
feature, followed by quadratic-width pair arithmetic and two root calls.
No source or bound plan changed after declaration.

Metadata preparation ran once and retained six expected checks: a finite
float/wide-integer/partial-result archive, three rejected nonfinite
floats, one rejected oversized integer and one byte-cap rejection. It
called neither producer nor reference arithmetic. Declaration followed
successful inspection. The small phase ran once, and the large phase ran
once after its successful small-stage prerequisite and archive binding
checks. The parent executed these four commands; subsequent inspection
read the saved records and hashes without rerunning their arithmetic.

| Artifact | SHA-256 |
|---|---|
| [Producer](../code/gate_prefix.py) | `8cc14daf1634ff52cbf4610590bb9ce0ee3e58495716e9fa4bb4636b956b12bf` |
| [Checker](../code/check_gate_prefix.py) | `94922b1c838c5f0c7a93df606cec683ce174d14cbe1cd5b992cac6e31770fc04` |
| [Preparation](../code/results/gate-prefix-preparation.json) | `1d78bdb2c8dc9b2f94580b6fac0fc29c4c78cf88e63dc6ce1dee003f0e316245` |
| [Declaration](../code/results/gate-prefix-declaration.json) | `37225c073ff3ca94ccca8cf6d89112358d70ba3da8ab2b8411383935f8809285` |
| [Small summary](../code/results/gate-prefix-small.json) | `55baee5f03541488ba07203a7d531c6302a7108612c87be03851d3169701c4f7` |
| [Large summary](../code/results/gate-prefix-large.json) | `82194d8f289bf91c1b2614cc46074a5e280979a2607c8150855191b08f1e689c` |
| [Closing ledgers](../code/results/gate-prefix-closing-ledgers.json) | `76c4c68175d1432d210a88010a994adbc3eaabf800bb3453d4582bc473d0ec46` |

The declaration binds six source files, the two experiment plans and
preparation, and expands all 1,939 requests and effective cap dictionaries.
The frozen GF evaluator is `4499837b…`, inverse/root helper `16e2da5f…`,
packaging helper `33353368…` and its imported root-packet source
`4f746bf3…`. The bound implementation and controls plans are
`b4666371…` and `39dd54ab…`. Full hashes, byte counts and paths remain in
the declaration. The one malformed-cap request is retained as malformed.

## 2. Small physical masks, field values and inverse graphs

For $h=3,4$, the family contains every odd canonical translation
$1\le a<2^h$ and every endpoint $0\le r<2^{h-1}$: 16 and 64 features.
The checker formed each mask from its original finite orbit sum, without
using the producer's carry compiler as its truth oracle.

| Regular operation | Calls | Independent comparison |
|---|---:|---|
| Descriptor acquisition | 80 | Coherent lifts, normalized parameters and literal masks |
| Four-mask compilation | 80 | Exact compiled expression at all physical residues |
| Point membership | 1,152 | Every canonical physical residue, including even points |
| Nonempty field batches | 80 | 1,280 feature values at all sixteen GF(16) points |
| Nonempty Gram matrices | 12 | 1,536 matrix entries against literal inverse graphs |
| Empty-family Gram / field | 2 | Exact empty outputs |

The field oracle used separate arithmetic modulo
$X^4+X^3+X^2+X+1$. At width three, every odd numerator was checked on
the complete 16-feature family. At width four, every odd numerator was
checked on the fixed eight features with translations one/three and
lengths zero, one, four/seven. Thus the full width-four feature-pair space
was not exhaustively checked. The matrices contained 832 acquired
upper-triangular pairs; symmetry-expanded entries were checked directly.
The cases include sums $r+s$ crossing the feature period, which tests
retention of the coherent half-prefix phase.

The independent ledger records 189,568 literal orbit steps, 19,712
compiled-expression point checks and 8,192 literal inverse-graph source
entries, plus direct-power/root replay and input processing. These are
checker operations; the producer's domain-enumeration counter stayed zero.

The 13 invalid/API controls all produced their specified outcomes. All
twelve cap controls also matched their specified resource exits. The
one-root-helper cap retained its completed inverse; the zero-pair cap
retained its compiled feature. The one-GF-call cap retained the acquired
field and prepared side point, and the zero-side-payload cap retained its
acquired field and entered side ledger. No resource result supplied a
top-level completed descriptor, value list or Gram matrix. These are
fixed early and late positions, not an exhaustive test of every possible
stop inside every dependency.

Across the entire small phase, 7,119 root-helper calls completed: 5,455
inverses and 1,664 square-root calls. There were 164 complete frozen GF
calls: 83 empty field-acquisition stages and 81 mask-evaluation stages,
including the empty-family call and paid prefixes of capped calls.
They completed 5,120 raw-mask requests. The extra empty stages are
explicitly charged; no acquired field was silently reused across calls.
These controls exercised 3,584 scalar attempts and zero jet attempts.
The frozen evaluator's separate controls cover its singular fallback;
this suite does not claim fresh jet-path coverage.

## 3. Wide descriptor-layer identities

Write $K=2^h$, $M=K/4$. For each $h=2048,4096$, the fixed family used
translations $1,3,-1$ and endpoints
$$
 0,\quad1,\quad M,\quad2M-1,\quad2M+1,\quad2^{2h-1}+1.
$$
The last input has $2h$ encoded bits and is fully read before reduction.
Each of the eighteen features received one descriptor call, one compiler
call and twelve fixed point-membership calls. Each width also received
two complete 18-by-18 Gram calls at the actual $h$-bit odd numerators
$N=K/2+3$ and $N=K-3$.

| Residue width | Descriptor | Compiler | Membership | Gram matrices | Complete calls |
|---|---:|---:|---:|---:|---:|
| 2048 | 18 | 18 | 216 | 2 | 254 |
| 4096 | 18 | 18 | 216 | 2 | 254 |

Here $h$ is the residue bit width for modulus $2^h$; the modulus itself
has $h+1$ binary digits. The numerators have exactly 2048/4096 bits.
They are explicit odd arithmetic controls, without a semiprime promise
or factorization-success interpretation.

The independent wide oracle used
$F_0=0$, $F_1=e$, $F_M=\mathbf1_G$ and
$F_{2M-1}=T_{3^{-1}}e$, plus period reduction. Seed/coset Gram entries
were obtained from their distinct augmentation and involution identities,
using a separate exhaustive binary root lift. They were not recomputed
by the producer's three-prefix contraction. Direct reference powers
independently checked the full and half lifts, including unreduced pair
sums; exact powers and root sets were cached only within each case, with
lookup and storage costs charged.

All 1,296 matrix entries agreed, covering 684 upper-triangular pairs.
At both widths the matrices for $K/2+3$ and $K-3$ had respectively 40
and 64 one entries. These are entries of this declared Gram family,
not answers to an unacquired outside prefix tensor.
The 432 requested membership points are a fixed finite sample of the
wide domains, with repetitions retained as specified. The domains were
not enumerated. The checker recorded 245,696 binary root-candidate trials
and 2,080 root-prefix memberships during certificate replay.

All 2,520 producer root-helper calls completed: 1,152 inverses and 1,368
square-root calls. Feature compilation occurred 576 times because each
API call pays its own inputs and each Gram call acquires its own family.
No large field construction, raw-mask GF evaluation or native lattice
acquisition was attempted.

## 4. Work, timing and storage

Each producer call used its declared cumulative budget. The checker,
input decoding, serialization/compression and hashing have separate
ledgers; their costs are not inferred from producer timing.

| Phase | Producer selected bit work | Audit selected bit work | Audit counted operations | Closing packaging selected work |
|---|---:|---:|---:|---:|
| Small | 95,362,617,291 | 122,543,953,664 | 2,224,691 | 8,470,347,136 |
| Large | 1,052,777,529,352,524 | 1,934,817,360,902,144 | 2,318,509 | 23,473,150,084,096 |

The [closing ledger](../code/results/gate-prefix-closing-ledgers.json)
records terminal packaging totals including final summary writes/hashes.
The summaries' earlier snapshots were 8,424,219,872 and
23,473,131,000,352 respectively. Preparation's closing packaging charge
was 4,315,967,264. Declaration construction/hashing/serialization charged
633,155,056,448, with a separate 143,168 preparation-loading charge.
Later read-only integrity scans and this report's metadata extraction
are outside those original phase ledgers and reran no arithmetic.

Small GF/helper-side selected work was 6,221,581,976: 6,151,444,484 from
the two-stage frozen helper calls and 70,137,492 from side-field work.
That amount is already included once in the producer total; its two
named reporting fields are aliases, not additional costs. Likewise the
root-helper allowances, 154,921,984 small and 13,548,633,440,256 large,
are included in the producer total. Observed frozen-helper proxies are
diagnostic subsets of these precharged allowances, not extra charges.

| Width | Producer selected bit work | Summed producer seconds | Maximum logical reservation, bits |
|---|---:|---:|---:|
| 2048 | 126,482,500,647,958 | 3.455201 | 421,909,888 |
| 4096 | 926,295,028,704,566 | 21.175690 | 819,847,552 |

The small phase's maximum logical reservation was 4,039,950,598 bits,
including a prospective frozen-helper arena claim; maximum retained
payload was 46,275,200 bits. These are encoding/reservation allowances,
not measurements of Python resident memory or actual allocations of
those arena sizes. The counters are conservative selected-work proxies,
not native instruction counts.

Stored phase times were 5.058757 seconds small and 77.163062 seconds large,
including source/declaration loading, independent audit and in-phase
archival, but excluding the final summary write. Summed producer-only
intervals were 0.649647 and 24.630891 seconds. The four wide Gram producer
calls took respectively 0.427883, 0.320480, 1.708813 and 1.560338 seconds
in width/numerator order. These observations are neither expected-work
estimates over an unspecified seed law nor extrapolated factoring times.

## 5. Archives, scope and reproduction

| Archive | Records / chunks | Decoded bytes | Compressed bytes |
|---|---:|---:|---:|
| Preparation | 1 / 1 | 2,546 | 1,402 |
| Small | 1,431 / 1 | 13,608,038 | 536,029 |
| Large | 508 / 2 | 34,839,430 | 1,611,476 |

Raw chunks are capped at 32 MiB and may split a JSONL record. Every full
per-call result, helper/side prefix, effective cap dictionary, independent
verification verdict and producer interval remains archived. The parent
independently verified all compressed/raw archive byte counts and hashes.
This note's separate read-only inspection checked current source/spec
bindings, reconstructed the stored JSONL stream hashes and extracted the
reported counts, times and ledgers. It invoked no producer or reference
routine.

The completed arithmetic result is exact acquisition and Gram readout
for the declared carry-prefix family. The proof gives the universal
coherent-lift and finite contraction identities; these controls test
their implementation on the stated cases. Small GF values are exact
supplied-point evaluations, not a probabilistic tensor-membership verdict.
Wide results require no field fingerprint. Neither finite phase proves
the separate fixed-family expected-evaluation or shared-probe coupling
theorem, nor an averaging law for arbitrary visited factor prefixes.
Representing an outside target tensor, choosing a useful feature family
and paying its acquisition remain separate tasks.

Reproduction uses `prepare`, `declare`, `small --execute` and
`large --execute` with `python3 code/check_gate_prefix.py`, in a disposable
checkout whose generated `gate-prefix-*` destinations are fresh. The
large phase requires the matching successful small summary and archive
bindings. Preserve these published outcomes; do not overwrite them or
rerun the default CLI in this populated checkout. Intermediate progress
snapshots are not terminal evidence.

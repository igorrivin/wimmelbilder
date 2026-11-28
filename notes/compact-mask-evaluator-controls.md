# Exact compact-mask evaluator: declared controls

The small phase completed once under its frozen declaration: 129 regular
batches returned all 15,260 requested values, and twenty resource controls
returned their expected capped prefixes. In the separately authorized
large phase, the 2048-bit producer completed all twelve requests, but
independent arithmetic replay exhausted its fixed operation budget.
There are **zero verified large batches**; the 4096-bit batch was not
attempted. The complete producer result and the replay failure are retained.
A separately declared final-output audit subsequently verified saved
coordinates zero and one, then reached the same reference-operation cap
while checking coordinate two. Ten coordinates remain unverified.

The [producer](../code/compact_mask_evaluator.py) evaluates weighted
polynomials and modular-affine mask generating functions exactly. Its
[independent checker](../code/check_compact_mask_evaluator.py) checks
literal small sums, independent field constructions, retained arithmetic
certificates and declared resource boundaries. These controls do not
evaluate an inverse-kernel rectangle, acquire a random identity-test
success rate, or read out a factor.

## Frozen inputs and preparation

The [declaration](../code/results/compact-mask-evaluator-declaration.json)
contains every request, budget and reference recipe before execution.
It binds these sources:

| Artifact | SHA-256 |
|---|---|
| Producer | `4499837b88c56a05ae4cf934c5ba721c586c7276ff58252f00d22e97a3aae694` |
| Independent checker | `72820bcaeaf77041340a022655056c806143a86042fa892670737f1871a8daf4` |
| Frozen JSON/hash/gzip helper | `12b3e058eac9a66a7420a970c27b757b1b8933c30958febc00fcb46d8b59b458` |
| Declaration | `b64bd3bcebd7f9cd9daf8cb23cc6dd373c28d236f955958a0474b9fca93d3e18` |
| Small summary | `daaf4e2094d25bd4b568154e07197365ea6ebc0107252a0234cc481543d20f2c` |

The declaration also binds the five proof/design notes, including the
[source interface](compact-mask-evaluator-implementation.md) and
[independent checker plan](compact-mask-checker-plan.md). Those notes
describe their pre-execution state and remain unchanged; their statements
that the implementation was then unrun are historical preparation records.
This note supplies the subsequent outcomes.

Source preparation used syntax checks and independent static reviews,
with no producer or arithmetic-reference calls. Before declaration, a
separate packaging-only smoke check passed two exact JSON round trips for
progress/failure records, including finite timing floats and a 65,536-bit
integer. It also rejected three nonfinite floats and one metadata-byte-cap
overflow. These six packaging checks are not evaluator batches. The
bounded serializer is reused from the earlier V2 checker; its previous
mathematical oracle is not called.
The two temporary round-trip files contained 19,784 and 163 bytes and
were removed afterward. No complete operation ledger was saved for this
preparation smoke check; its work is not included in the phase totals.

There is one producer call per declared batch, no retry, no replacement
request and no changed cap after outcomes. Fresh result and artifact paths
are checked before calls. Expected producer resource exits retain their
paid prefixes and continue to the next fixed batch. Checker or archival
failure stops the remaining list and preserves a bounded failure capsule.
No such failure occurred in the small phase.

## Completed small phase

The [small summary](../code/results/compact-mask-evaluator-small.json)
binds all 149 gzip certificates and their compressed and decoded hashes.
The independent value references sum the original definitions directly;
they do not use the producer's weighted Euclidean recurrence.

| Family | Regular requested values |
|---|---:|
| Degree-two weighted polynomials | 7,560 |
| Degree-two modular masks | 5,760 |
| Degree-four weighted polynomials | 1,800 |
| Degree-four modular masks | 128 |
| Degree-eight longer Euclidean chains | 12 |
| **Total** | **15,260** |

These values occupy 122 regular batches. Seven additional empty batches
check required degrees 0, 1, 2, 3, 5, 9 and 17, bringing the complete
regular count to 129. The twenty separate cap controls cover every
producer cap, partially acquired fields/chains, scalar arithmetic, jet
preflight and arithmetic, and final output materialization. Their
predeclared stage requirements all passed. Ten earlier individual values
remain in those cap certificates; they do not turn the twenty incomplete
batches into complete answers.

All three required singular controls occurred: a nonbase denominator zero
with mixed input weights, simultaneous input weights one, and an exactly
zero answer obtained by jet extraction. There were 1,009 scalar singular
exits and 1,003 completed jet evaluations across regular and cap batches;
the remaining attempts retain their declared resource prefixes. The
checker verified numerator vanishing below the denominator order and the
actual coefficient quotient, in addition to the independent literal value.

Independent field checks reconstruct every retained explicit polynomial
by homogeneous Horner evaluation. Small degrees 2, 4, 8, 16 and 32 receive
separate polynomial irreducibility checks. The finite-field arithmetic
references use coefficient lists or Karatsuba multiplication and polynomial
extended Euclid, distinct from the producer's schoolbook multiplication
and powering inverse. The general field-construction proof remains an
ordinary theorem; this finite suite does not enumerate a large field.

| Small-phase quantity | Recorded value |
|---|---:|
| Producer calls | 149 |
| Complete / resource batches | 129 / 20 |
| Producer selected bit-work | 10,214,105,818 |
| Independent replay selected bit-work | 94,074,048 |
| Peak producer logical payload | 9,810,187 bits |
| Artifact serialization selected bit-work | 969,144,452 |
| Recorded progress-metadata selected bit-work | 3,007,142,324 |
| Compressed / decoded certificate bytes | 700,522 / 9,813,256 |
| Recorded producer-call wall time, summed | 1.456 s |
| Recorded phase wall time | 26.613 s |

The packaging work rows sum the named bit-work counters, not depth or
scratch gauges. Repeated progress snapshots wrote 30,826,606 bytes. The
summary's metadata ledger records those completed progress writes; it
does not recursively include serialization of the final summary itself.
The phase clock ends before that final summary write. It also excludes
declaration creation, source checks before phase entry, packaging-only
smoke work and the subsequent peer audit. The declaration is 1,124,579
bytes and the small summary 394,848 bytes. Bound source and specification
sizes are retained separately in the preparation ledger.

These are selected logical work accounts and measured times for this
machine. They are not instruction counts or physical Python-memory limits.
Audit, source loading, hashing, serialization and producer costs remain
separate; completion of the mathematical evaluation does not make its
certificate free.

A separate read-only peer audit verified the declaration, all source and
specification bindings, every one of the 149 compressed/decoded archive
hashes, archive-to-summary equality, cap-stage requirements and full
ledger sums. The artifact directory contained exactly the bound files.
This peer audit did not rerun producer or arithmetic-reference code.

## Large phase: producer completion and replay cap

The two declared large batches use modular precisions 2048 and 4096 and
field dimensions 4096 and 8192. Each has twelve
requests, in fixed order, using field points 0, 1, 2 and 3. The analytic
references are parity progressions for slopes plus or minus a half-turn,
three ordinary bands for slope three, paired weighted-polynomial identities
and all-one-weight identities. They do not enumerate the source domains.
The complete request list and expected formula for each coordinate are
in the bound checker plan and declaration.

The first producer call returned `complete` with all twelve values,
27 completed internal evaluations, five completed jet evaluations and
zero enumerated domain points. The checker verified 51 chain frames and
four internal evaluations before its reference-operation counter reached
1,000,000,001 against the declared limit of 1,000,000,000. It stopped at
`independent_replay`, retained the full acquired producer certificate and
did not attempt the second batch. Four checked internal evaluations are
not a verified twelve-request batch. No final large summary was produced.

| Retained first-large-call quantity | Recorded value |
|---|---:|
| Producer calls / verified batches / unattempted batches | 1 / 0 / 1 |
| Producer selected bit-work | 147,509,965,895,281 |
| Partial independent replay selected bit-work | 1,156,907,673,312 |
| Peak producer logical payload | 13,196,982 bits |
| Diagnostic-archive serialization selected bit-work | 5,091,046,294 |
| Diagnostic compressed / decoded bytes | 56,087 / 317,712 |
| Failure capsule bytes | 29,078 |
| Elapsed time before failure packaging | 2,159.360 s |

The elapsed time includes producer execution and partial replay. A separate
producer duration was not retained in the failure capsule. The packaging
ledger covers the diagnostic archive, not the subsequent serialization of
the capsule that contains that ledger. These costs are additional to the
completed small phase; neither its totals nor this failed large attempt
are replaced by a later check.

The [failure capsule](../code/results/compact-mask-evaluator-large-artifacts/failure-0000.json)
has SHA-256
`5f4eeb8ac775e6729b51d6e3e62c6deb1a740bebc7f8c8bc05feb1bb4df17b2e`.
Its [full producer diagnostic archive](../code/results/compact-mask-evaluator-large-artifacts/failure-0000.json.gz)
has compressed SHA-256
`1e9dd93f8a1c483a55696e2c450652c957d8f5e567e0912771b6161544873264`
and decoded SHA-256
`aadb99536f85c16edcd9f01fa0a6029204401cbe0cad78d1f7cd6924b2feb67e`.
A separate read-only peer audit verified those bytes and lengths, the
frozen source/specification/declaration bindings, the exact first declared
case, the retained producer/work agreement and the unattempted second-case
label. It did not rerun the producer or arithmetic reference, nor certify
the saved values. The subsequent analytic-value-only check below is a
distinct protocol and does not complete this stopped transcript replay.

Producer defaults were unchanged: field dimension at most 8192, one million
field operations, one million series products, sixteen million live
coefficients, two billion certificate bits, four billion logical payload
bits and a selected bit-work limit of $10^{18}$ per batch. All requests
in a batch share those limits; scalar work abandoned for exact jets remains
charged. Independent replay and packaging have separate declared limits,
including a 512 MiB decoded artifact cap and 4 GiB phase cap. Here the
producer completed within its own caps; the separate replay cap caused the
stop. No source, request, field point or budget changed, and there was no
retry. A producer resource exit would instead retain a producer prefix
without a complete value list.

The underlying acquisition theorem concerns polynomial work in supplied
bit lengths and field dimension. These finite controls test an exact
implementation under explicit caps. No conclusion about general
inverse-kernel evaluation or expected factorization time follows from a
completed batch, and these fixed field points are not random identity
probes.

## Separate analytic-output audit: two verified coordinates

The [new audit plan](compact-mask-output-audit-plan.md) declared a distinct
verification method for the saved 2048-bit result. It reuses the exact
analytic progression formulas and independent field arithmetic, while
omitting intermediate rational/jet-array replay. It makes **zero producer
calls**. The original full-transcript failure remains unchanged.

Before its declaration, one metadata-only smoke loaded the three immutable
inputs, passed two temporary JSON round trips, and rejected four nonfinite
float forms and two oversized integer forms. No field construction,
analytic-value routine or producer was called. Its
[preparation ledger](../code/results/compact-mask-output-audit-metadata-smoke.json)
has SHA-256
`80595d8289280e4b1f5bf6e283dfc212f625d89b342ea64184cb70ace9d7f17d`;
its input/JSON selected work is 21,411,500,040 and its serialization
selected work 134,295,390. These preparation costs are separate from the
subsequent audit. Temporary files were removed; closing-record
serialization is explicitly outside that ledger.

The [new declaration](../code/results/compact-mask-output-audit-declaration.json),
SHA-256 `61d78c384e29c5f2227e0a7def3e8d1c49e8eb35c23e2095406a6976551dcd25`,
binds the output-only source
`d7b878c99ab08ac37c22110e885367645f92c41ed74ba43a07258cc791ca0ea6`,
the unchanged reference helpers, plan, exact old request list and
inherited artifact hashes. It keeps the original one-billion-operation
and $10^{18}$ reference-bit-work ceilings. No source, recipe or budget
changed after the audit began.

The field-construction list was independently reconstructed. Saved
coordinates **0 and 1**, both half-turn progression masks at field points
2 and 3 respectively, matched their exact analytic values. The audit
then reached reference operation 1,000,000,001 during coordinate 2,
before completing its expected value. It stopped once, with coordinates
2 through 11 unverified. No complete output-audit summary was produced,
and the 4096-bit producer batch remains unattempted.

| Separate output-audit quantity | Recorded value |
|---|---:|
| New producer calls / completed output comparisons | 0 / 2 |
| Selected reference/input bit-work | 3,191,419,643,378 |
| Peak reference/input logical payload | 174,073,488 bits |
| Recorded progress-serialization selected bit-work | 359,626,114 |
| Completed progress bytes written, cumulatively | 29,339 |
| Final progress / failure capsule bytes | 16,440 / 10,242 |
| Elapsed time before failure metadata packaging | 889.506 s |

The [failure capsule](../code/results/compact-mask-output-audit-failure.json)
has SHA-256
`5dc60debe455453c5a068501d46a512450a7f7629e813e8cc3f4bef5637c37f3`.
Its [last completed checkpoint](../code/results/compact-mask-output-audit-progress.json)
has SHA-256
`6e1ec4608fe7e3e7b5983802e7fd131395dc040047028460dc588271b29d3b58`.
The checkpoint retains the two exact expected/saved equalities; the
failure retains those comparisons, the incomplete third request and all
remaining indices. Final failure-capsule serialization is not recursively
included in its own packaging ledger.

A read-only peer audit checked source/specification/declaration and
inherited artifact bindings, the checkpoint hash, both retained equality
records against the original saved outputs, the pending index and cap
counter. It performed no field or analytic arithmetic. The two methods'
costs remain cumulative: this partial final-value audit neither replaces
the earlier replay work nor completes its transcript certificate. Two
verified coordinates do not make a verified twelve-request batch or an
inverse-kernel readout.

## Reproduction

In a disposable checkout with the frozen declaration and all its source
bindings retained, and this stage's result destinations absent:

```sh
python3 code/check_compact_mask_evaluator.py small --execute
python3 code/check_compact_mask_evaluator.py large --execute
```

The large command requires the matching successful small record. Preserve
the committed declaration and artifacts. A changed source, request family,
budget or output destination needs a separate reviewed declaration;
the fixed-path driver deliberately refuses to overwrite an existing phase.

To reproduce the separate output-only protocol in a disposable checkout,
retain the old saved artifact and both frozen declarations, with only the
new output-audit result/progress/failure destinations absent:

```sh
python3 code/check_compact_mask_outputs.py verify --execute
```

This invokes no producer and uses its own immutable declaration. Existing
outcomes are preserved; repeating either audit under changed conditions
requires a separate declaration.

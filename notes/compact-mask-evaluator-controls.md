# Exact compact-mask evaluator: declared controls

The small phase completed once under its frozen declaration: 129 regular
batches returned all 15,260 requested values, and twenty resource controls
returned their expected capped prefixes. The separately authorized large
phase is **pending**: its two fixed batches use modular precisions 2048
and 4096 and field dimensions 4096 and 8192. No wide outcome is asserted
in this version of the note.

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

## Large phase and limits

The two declared large batches remain pending here. Each has twelve
requests, in fixed order, using field points 0, 1, 2 and 3. The analytic
references are parity progressions for slopes plus or minus a half-turn,
three ordinary bands for slope three, paired weighted-polynomial identities
and all-one-weight identities. They do not enumerate the source domains.
The complete request list and expected formula for each coordinate are
in the bound checker plan and declaration.

Producer defaults are unchanged: field dimension at most 8192, one million
field operations, one million series products, sixteen million live
coefficients, two billion certificate bits, four billion logical payload
bits and a selected bit-work limit of $10^{18}$ per batch. All requests
in a batch share those limits; scalar work abandoned for exact jets remains
charged. Independent replay and packaging have separate declared limits,
including a 512 MiB decoded artifact cap and 4 GiB phase cap. A wide cap
will retain its prefix and suppress the complete batch value list, without
authorizing a retry or a change of field point.

The underlying acquisition theorem concerns polynomial work in supplied
bit lengths and field dimension. These finite controls test an exact
implementation under explicit caps. No conclusion about general
inverse-kernel evaluation or expected factorization time follows from a
completed batch, and these fixed field points are not random identity
probes.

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

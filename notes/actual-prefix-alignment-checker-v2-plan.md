# Actual-prefix alignment controls: version 2 metadata repair

This is the separate version 2 protocol for
[check_prefix_alignment_readout_v2.py](../code/check_prefix_alignment_readout_v2.py).
It inherits the exact arithmetic controls, independent oracles, prefix
replay, budgets and failure policy in the immutable
[version 1 plan](actual-prefix-alignment-checker-plan.md).
The producer remains the unchanged
[prefix_alignment_readout.py](../code/prefix_alignment_readout.py), SHA-256
`32f9b29240bfc58a9fa1ba8224bd0c8b897711c7b87ebfbb895ff07eeda06994`.
This document and the new checker are source-only until separately reviewed
preparation and declaration commands are authorized. No arithmetic phase is
authorized by source availability.

The original metadata preparation and declaration completed. The original
small command then stopped at its exact declaration-equality assertion,
before assigning the case list or entering any producer or arithmetic
reference call. Its saved failure has `stage="declaration"`, `calls=0`,
`current_call_entered=false`, no archive and empty arithmetic ledgers.
The original large phase was unattempted. All original files remain unchanged.

The exact cause is a Python/JSON container mismatch. Version 1 returned
`control_factors=FACTORS`, where `FACTORS` is a tuple of tuples. Serialization
correctly stored arrays, but decoding returned lists. The values agree;
Python's exact metadata equality therefore failed. Version 2 constructs
`control_factors=[list(pair) for pair in FACTORS]`. The factors are still
control-only metadata and are never passed to the producer.

Before writing the new declaration, version 2 encodes the **actual complete
declaration object** with the frozen bounded packaging encoder, decodes those
bytes with its bounded metadata decoder, and requires exact equality. Both
passes are charged to the existing packaging/loading ledgers. The extra
decoder's 2 MiB record limit is stricter than the inherited 8 MiB metadata
limit; this fixed declaration is below both. The run-time equality assertion
remains unchanged. There is no relaxed comparison, cap increase, producer
repair or result reuse.

The new declaration additionally binds the immutable version 1 source,
plan, preparation summary and archive, declaration, failure capsule and
closing-ledger transcript under `superseded_v1`. These are provenance files,
not replacement observations. Their hash/load costs are charged normally.
The saved failure and closing transcript are
[failure](../code/results/prefix-alignment-readout-small-failure.json) and
[closing ledgers](../code/results/prefix-alignment-readout-closing-ledgers.json).
Their SHA-256 hashes are respectively
`d16020c319290a03fde377652d10b4beec97c5af962a2a4ffe03b35a1b6f9b39` and
`56c4710c6413779dd00a4cdf4ca7668368b1ccc56b4a9486413beb5474c6c7a2`.

The arithmetic protocol is unchanged: **37 small calls** comprise the same
12 fixed semiprime inputs, four invalid inputs, three constructor rejections,
15 active zero-cap controls and three late-cap controls. **Two wide calls**
use the same certified 2048/4096-bit inputs and zero-variable geometry cap.
Every input, producer cap, reference limit, archive bound, independent
all-unit oracle, forest test, separator/proof replay, complete relation/value
comparison, one-hot postprocess and candidate odd-point mass calculation is
identical to version 1. No old arithmetic outcome exists to retry or reuse.

All new destinations have the prefix `prefix-alignment-readout-v2-`.
The preparation, declaration, summary and structural archive schemas are
versioned; the unchanged producer still returns its original schema. The
large gate accepts only the new successful small summary and its bound new
declaration/archive. Old successful metadata cannot satisfy that gate.
Every phase requires fresh destinations and keeps the inherited no-retry
policy. Expected invalid/cap cases continue the fixed list; unexpected
producer, reference or packaging failures stop the remaining suffix.

The same six-check metadata preparation includes the explicit slice-record
round trip. The new complete-declaration round trip is an additional
declaration-stage assertion, not a producer/reference call. The only
authorized command sequence after the required reviews is:

```sh
python3 code/check_prefix_alignment_readout_v2.py prepare
python3 code/check_prefix_alignment_readout_v2.py declare
python3 code/check_prefix_alignment_readout_v2.py small --execute
python3 code/check_prefix_alignment_readout_v2.py large --execute
```

Each exit and saved binding must be inspected before authorizing the next
phase. Preparation and declaration perform zero producer/reference calls.
The interpretation of any later arithmetic outcomes remains exactly the
scope in the version 1 plan; in particular, wide geometry caps are not wide
alignment readouts or factor-prefix answers.

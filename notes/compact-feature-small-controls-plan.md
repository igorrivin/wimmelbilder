# Fixed small compact-feature controls

This is the source-only plan for
[`check_compact_feature_readout_small.py`](../code/check_compact_feature_readout_small.py).
It makes no producer or reference calls. The driver must be reviewed and
its exact source-bound declaration written before one execution is
authorized. There are no wide inputs or inherited-archive extractions in
this stage.

## 1. One fixed list and two independent comparisons

The list begins with the independent oracle's 28 fixed cases, in its
existing order: widths one through six and the two prescribed seeds,
constant-only features, a small certified semiprime premise, two
deliberately unfaithful probes, a faithful XOR-only target relation and
an explicitly invalid supplied premise. Twenty-five use the public seeded
API and three use the separately labeled fixed-probe interface.

The oracle constructs original literal predicate functions and original
marginal/root/polar equations independently. Its lowest-pivot matrix
calculation is separate from the producer's sampled coordinates and
highest-pivot proofs. A complete result must agree with the sampled
calculation. Agreement with the literal functional calculation is required
on faithful fingerprints; an unfaithful consistent calculation remains
conditional, and is not reported as an exact inverse value. The two
deliberate zero probes test precisely that distinction.

Next come 36 fixed controls: 26 zero-cap cases in producer cap-key order,
two partial root-lifting cases, four statically computed late work caps,
two controls at the actual 128-request GF batch boundary, and two unused
zero-cap controls. Thus the entire declaration contains exactly 64 calls:
26 public-seeded calls and 38 test-only supplied-probe calls. None is
selected or retried after observing an outcome.

Every case stores the complete expanded producer cap dictionary, expected
status set and any expected reason/stage/counters. The zero series-product
cap is deliberately unused at the fixed polynomial-basis point two:
all mask denominator exponents are at most the small modulus, below the
field element's minimal-polynomial degree. It may complete, as must the
separate empty-pivot and direct-point-zero/zero-frame controls. These are
not incorrectly classified as cap failures.

## 2. Late and cumulative controls derived before execution

For the constant-only case $N=k=q=1$, no input features, no pivots and
probe zero, the joint catalogue has one feature and the acquired field
degree is 256. The helper takes only point-zero branches. Its exact
charged work is a finite sum of known validation widths, degree-doubling
loop lengths, fixed mask-normalization charges and output charges; it
does not depend on any field polynomial coefficient or observed run.
`point_zero_helper_work` records this accounting formula without
evaluating a predicate or constructing a field.

`constant_only_thresholds` adds the explicit outer charge formulas.
Four fixed work caps stop, respectively:

* after a complete helper return and its paid-work adoption, before value
  retention, so completed-helper and adopted-helper counts differ;
* after the first source equation has been reduced in both menus;
* after the baseline target menu completes, during the enriched menu;
* after both certificate menus complete, at final answer materialization.

The last case must retain the paid certificate prefix while omitting
top-level final menus. Every formula and its resulting integer budget is
stored in the declaration; no preceding trial is consulted to set a cap.

The batch-boundary cases use width eight, all 128 singleton predicates
and no pivots. The added constant gives exactly 129 distinct catalogue
descriptors, processed as 128 plus one under the unchanged default batch
size. Probe zero is intentional. One call completes both helper batches
and subsequently detects an inconsistent sampled marginal. The other
sets the total GF work allowance to the first batch's independently
derived point-zero charge. The second batch is still entered with zero
remaining work and returns a cap. Both paid helper outcomes, repeated
field constructions and the remaining allowance are independently
replayed. These controls make no randomized success claim.

## 3. Fixed budgets and immutable inputs

The 28 initial cases use the frozen producer defaults. Each resource case
changes only the displayed fields in its fully expanded dictionary.
No producer cap is raised or reset inside an attempt. The frozen
compact-mask evaluator is reused with cumulative remaining allowances;
its rebuild and failed work are counted every time.

The independent small oracle has its own fixed budget and literal-domain
cap of eight bits. Its audit object is owned by the driver, so an
exception retains the paid counters; nested GF audit work must also be
adopted on failure. Producer and independent-audit work are separate.
The fixed phase limit is one hour checked between calls, with no claim
that it interrupts a currently running bounded operation.

Per-case decoded artifacts are limited to 512 MiB, and the whole phase
to 2 GiB. The driver retains a gzip JSON artifact for each complete,
inconsistent or expected-capped call, with full inputs, result and audit.
Metadata is limited to 16 MiB and failure capsules to 4 MiB. The reused
frozen serializer performs bounded preflight and two streaming passes,
records raw/compressed byte counts and hashes, accepts finite timing
floats, and uses no combined unbounded byte string. Integer conversion
uses the declared bounded 20,000-digit policy and restores the caller's
policy. These are logical limits, not measured Python resident memory.
The phase packaging cap includes artifact work and cumulative progress
metadata work. A final metadata write preflights its full charged
serialization against the remaining phase allowance before opening the
file. Its own counters are not recursively serialized into that same
file; failure capsules have their separate declared bounded allowance.

The declaration binds the producer, independent oracle, this driver,
both compact-mask sources, the frozen packaging helper and the three
design notes. Hashing/metadata work and all source bytes are recorded
separately from producer work. Every destination must be absent before
the first call. The declaration command only constructs metadata; the
arithmetic command requires a matching reviewed declaration and explicit
`--execute`.

## 4. Failure and interpretation policy

Expected producer outcomes continue through the fixed list. An unexpected
producer outcome, independent-audit failure or archival failure stops
all remaining calls. The failure capsule retains the exact current case,
status/stage/rejected reservation and paid work where a producer result
was returned, the independent audit counters, existing artifact bindings,
timings and unattempted labels. An unexpected uncaught producer exception
is explicitly marked as lacking its internal work dictionary; elapsed
time and the attempted-call record remain. No such exception is silently
treated as a completed or capped result.

If an acquired outcome fails its audit, one diagnostic archival attempt
may preserve it under the same remaining artifact budget. An artifact
cap itself is never bypassed with another unlimited dump. A separately
bounded metadata capsule records the failed archival attempt. Progress
and final-summary failures likewise retain the previous artifacts and
partial paths, without a numerical retry.

The final report distinguishes sampled versus functional quotient
dimension, genuine supplied-premise validity, individual determined
outputs and determined XOR combinations. The correct small semiprime
row appears in both menus, so it is not counted as an enriched-root gain.
No finite result estimates an input-uniform success probability or
establishes expected polynomial factorization cost. Numerical outcomes
belong in a later controls note.

## 5. Metadata-only preparation

After source review, one fixed `prepare` invocation exercises the reused
serializer without calling a producer or arithmetic reference. It writes
and reads back two fresh, at-most-64-KiB gzip artifacts: a finite timing
float with a 65,536-bit integer, and a partial/failure-shaped diagnostic.
It rejects three nonfinite floats and one deliberately insufficient
byte allowance before creating those four files. The record retains each
attempt's ledger, artifact bindings, fixed resource limits and the driver
and packaging-source hashes. The directory is fresh-only and cannot be
silently overwritten or retried. A conservative decimal-parse charge and
the fixed payload construction are included. The closing preparation
record has a separate stated serialization budget, since a record cannot
recursively contain its own exact final emission ledger; that final ledger
is also printed by the command.

This smoke is preparation only. It does not write the numerical
declaration and is not one of the 64 feature calls.

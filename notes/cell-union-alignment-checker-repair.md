# Cell-union checker V2: packaging repair and exact continuation

The first authorized small-phase invocation of the frozen V1 checker
completed exactly one producer call, `small-k1-uniform1-N1`. Its independent
all-unit/all-union replay passed, and its case archive was successfully
written. The next progress checkpoint failed: the JSON preflight accepted
integer certificate data but rejected the floating-point wall-clock timing
fields. The driver's failure capsule contained a timing field and failed
for the same reason. This is a driver packaging defect; it is not a
producer resource exit or an arithmetic failure.

All V1 sources, specifications, declaration and the completed artifact
remain unchanged. A separate factual capsule records the observed failure,
the one attempted call, its retained work, and the 199 unattempted small
cases. There was no large call. The preserved bindings are:

| Artifact | SHA256 |
| --- | --- |
| V1 checker | `82ec86c5880d8e7d6f3f0c40f2378c40c7baf9a2ea8da22d3ca03f5ed595d9ee` |
| V1 declaration | `8aafe5e0cb63a0f66116a14704d7df779ff444cbc896e1843609952332306ab4` |
| First compressed case | `863026bc57e11aff03ee56945d80b3db9c4b1c5e751733cc462f611069e38921` |
| First decoded case | `afb7d2dfc37224af33be6629d50e93c1909c077739c213735800cf4aa3b71d1c` |
| External failure capsule | `f8a87c663d9570beeb1dfd5cbfe638331f96c0c2ccc4bc9478ac8161b08a13a0` |

The first call paid 54,442 producer selected bit-work units and reached
42,908 logical payload bits. Its source rows, proof DAG and independent
audit ledger remain in the 1,722-byte compressed / 5,600-byte decoded
archive. The failed invocation's elapsed time and its in-memory packaging
ledger were not saved; they are not reconstructed or reported as zero.
The failed attempt and its retained archive remain part of the experiment.

## 1. Narrow source change

The new source is
[check_cell_union_alignment_v2.py](../code/check_cell_union_alignment_v2.py).
Its arithmetic oracles, producer, source equations, elimination replay,
output checks, fixture recipes and numerical caps are unchanged. V2
asserts exact structural equality of all 179 regular, 21 cap, and twelve
large fixture records against the frozen V1 declaration, and exact equality
of the audit caps.

The JSON preflight now accepts only finite Python binary64 floats, charging
$2\cdot64^2$ selected conversion units per value for the two serialization
passes. Nonfinite values are rejected, including by the JSON encoder's
`allow_nan=False`. Floats are diagnostic timing metadata only; all
arithmetic certificates and exact answers remain integer/Boolean data.
The existing packaging ceiling is unchanged. The source binds V1 alongside
V2, the producer, both immutable helpers, and all earlier specifications.

## 2. Reuse instead of another producer call

Before continuing the small list, V2 verifies the frozen declaration,
failure capsule and first-case compressed hash. It decompresses at most
5,601 bytes, checks the exact 5,600-byte decoded binding, and checks that
the archived input equals the first declared fixture. It then replays the
independent certificate checks on that result. This incurs a new, recorded
verification cost; the producer is not called again for case zero.

The summary distinguishes one inherited producer call from the 199 fresh
small calls. The total producer work includes the original first call
exactly once. Its earlier audit ledger is retained separately from the new
replay ledger. V2 does not invent the missing original producer timing:
the reused row has `producer_seconds=None`. The twelve later large cases
are unchanged and still require a successful small summary and explicit
stage clearance.

V2 uses entirely new declaration, progress, summary and archive paths:

```sh
python3 code/check_cell_union_alignment_v2.py declare
python3 -u code/check_cell_union_alignment_v2.py small --execute
python3 -u code/check_cell_union_alignment_v2.py large --execute
```

These are continuation commands, not a claim that the calls have run.
The declaration is `code/results/cell-union-alignment-v2-declaration.json`;
the result/archive names likewise include `v2`. No V1 result is overwritten.
Fresh artifact directories are required, no repeated producer case is
permitted, and all previously declared stop/no-rescue rules remain in force.

This repair changes packaging and provenance handling, not the mathematical
menu or its expected outcomes. Static review and timing-serialization-only
checks precede a new frozen declaration. Arithmetic continuation requires
the separate internal gate recorded by the parent agent.

# Exact final-output audit of the retained 2048-bit batch

This is a separately declared verification method for the saved first wide
batch. It makes no producer call and does not resume or replace the earlier
full-transcript audit. That audit stopped at its one-billion-reference-operation
cap; the original source, declaration, failure capsule and diagnostic archive
remain immutable. The 4096-bit batch remains unattempted.

The proposed new source is `code/check_compact_mask_outputs.py`. No new
verification invocation is authorized by this note. Its source, this plan,
all reused helpers, exact input artifact and budgets must pass static review
and be bound in a new declaration first.

## 1. Immutable input and exact comparison

The only input result is
`code/results/compact-mask-evaluator-large-artifacts/failure-0000.json.gz`,
SHA256 `1e9dd93f8a1c483a55696e2c450652c957d8f5e567e0912771b6161544873264`.
Its compressed size is 56,087 bytes; decoded size is 317,712 bytes and
decoded SHA256 is
`aadb99536f85c16edcd9f01fa0a6029204401cbe0cad78d1f7cd6924b2feb67e`.
The bound failure capsule is
`5f4eeb8ac775e6729b51d6e3e62c6deb1a740bebc7f8c8bc05feb1bb4df17b2e`;
the original declaration is
`b64bd3bcebd7f9cd9daf8cb23cc6dd373c28d236f955958a0474b9fca93d3e18`.

The verifier checks that the saved request list is exactly the first wide
case in that declaration, that its producer status is complete, and that
there are twelve retained values. It independently reconstructs every
explicit field polynomial by homogeneous Horner evaluation and compares
the degree, modulus and complete construction list. The field degree is
4096. The general irreducibility argument remains the ordinary proof in
[explicit-binary-field-polynomials.md](explicit-binary-field-polynomials.md);
this verifier does not enumerate the field or run a new large irreducibility
search.

For each of the twelve original requests, independently compute its final
value using the frozen checker's `analytic_value` function and independent
`ReferenceField` arithmetic. The references are the same exact, predeclared
mathematical identities as in
[the original checker plan](compact-mask-checker-plan.md):

* The signed half-turn affine masks split into two parity classes. Their
  translated or reflected target intervals yield a constant number of
  clipped arithmetic progressions, including the reflected endpoint `+1`.
* The slope-three masks use the three explicitly clipped integer bands.
* Source exclusion gives the point-zero result; parity of progression
  lengths gives the point-one result.
* The paired-exponent fundamental requests have values zero or the stated
  field power; all-one weights give the parity of the source length.

The geometric sums use binary block concatenation. Field multiplication,
reduction and powering use the independent bit-polynomial arithmetic of
`check_compact_mask_evaluator.py`, not the producer's weighted Euclidean
recurrence. Every expected value must equal the saved output exactly.

This audit deliberately does not replay the intermediate rational and jet
arrays. A successful final-value audit establishes these twelve exact
output equalities; it does not convert the earlier incomplete transcript
replay into a complete one, certify every producer counter, or add a
4096-bit outcome. No sampled zero test, factorization or inverse-rectangle
count is performed.

## 2. Fixed budgets and failure preservation

Keep the original reference arithmetic ceilings: one billion reference
operations, $10^{18}$ selected reference bit-work units and $4\times10^9$
logical reference-payload bits. The new operation sequence evaluates only
the twelve exact analytic formulas and the shared field construction; it
does not receive a larger arithmetic allowance. Logical input/serialization
reservations and work are tracked separately and included in the report.
Input hashing, JSON scanning and conversion use distinct counter labels but
also count against that same cumulative operation/bit-work allowance. Output
packaging has its separate bounded ledger. Finite timing floats in the old
failure metadata are accepted with an explicit conversion charge; NaN and
infinity are rejected. The 8,192-bit input-integer guard covers the complete
bound declaration as well as the selected result, not just its field values.
These are selected operation and logical payload accounts, not Python RSS
or a count of every host instruction.

The reader permits at most 1 MiB of compressed input and 2 MiB of decoded
input, while also requiring the exact smaller bound lengths and hashes
above. Hashing and decompression use bounded chunks. Reserve the decoded
buffer, parsed scalar/container allowance and streaming scratch before
loading; reject overlong integer tokens before decimal conversion. The
artifact's unchanged content hash is checked before parsing. JSON output
uses the already frozen finite-float-aware, bounded serializer, with
progressive emitted-byte ledgers. No old mathematical control is rerun.

The new declaration, progress, result and failure paths use the distinct
`compact-mask-output-audit` prefix. Fresh destinations are required. Each
finished expected-value comparison receives a checkpoint. Any reference
cap, unequal value, I/O failure or metadata cap stops this audit and keeps
the completed comparison prefix, current request, work, original input
bindings and remaining request indices. There is no retry, point change,
producer rerun or automatic transition to the unattempted wide batch.

The final report must label three separate facts: the producer's retained
completed result, the earlier capped full-transcript replay, and this new
final-value verification status. Costs from all three remain recorded.

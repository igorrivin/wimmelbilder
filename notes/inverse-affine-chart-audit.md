# Independent inverse-chart audit

The frozen chart implementation passed an additional independent audit in
[audit_inverse_affine_charts.py](../code/audit_inverse_affine_charts.py).
The [saved result](../code/results/inverse-affine-chart-audit.json) binds the
auditor, producer, floor-sum implementation, independent floor-sum reference,
and earlier producer control record by SHA-256.

The auditor reconstructs the low-bit chart partition, residue inverses,
arithmetic-progression ranges, product-range exclusions, one-pass interval
tightening, singleton decisions, and affine leaf parameters. Its floor-sum
reference uses the complementary reciprocity recurrence, separately from the
producer's recurrence. For widths at most 16, literal inverse maps also check
complete answers, individual chart counts, and affine images. Partial traces
are checked through the published stage; capped results must contain neither
an answer nor a parity.

One execution made **13,001 additional producer calls**, including exhaustive
small interval families, fixed-seed larger controls, 290 recorded budget
controls, and two additional input-preflight controls. It checked 27,379 trace
records, 469,246 literal chart candidates, 150,720 literal affine images, and
12,717 complete small answers. All passed. There were 212 resource exits
after preflight and 68 preflight exits; these are inconclusive results, not
zero answers. The trace includes 181 partially processed chart records.

Four supplied 2048-/4096-bit controls check the full-image aggregation in
either orientation; each completes at one chart. A separate 2048-bit
half-interval control stops at its declared 31-node cap. These test arithmetic
and cap handling, without supplying factorization evidence. The small
half-interval family at widths 4 through 16 also attains the predicted
exponential affine-leaf count.

This was one successful audit execution, with no failed or abandoned audit
runs and no source changes during execution. It is additional work beyond the
producer's own controls. It does not rerun the ten saved public factor trials
or check every primitive work charge in their 82 queries. Their answers and
readout ledger have a [separate audit](inverse-interval-factor-runs.md).
The independent chart checks certify the recorded identities and controls;
they are not a machine-checked correctness proof of the Python implementation
or a universal polynomial bound on acquired chart count.

Reproduce from the repository root into a fresh local record:

```sh
python3 code/audit_inverse_affine_charts.py \
  --output code/results/inverse-affine-chart-audit.local.json
```

The reviewed producer source is
`7a494bead4aaf2ad0fc2ac701214563343eb1c565d096feccdfa8ff3e6e8b7be`.
The auditor source is
`549d7677ba8b406b028e2c269489e94c62d225f54d1a3f46093bd2aadb95ebbe`.

# Independent audit of geometric quadratic refresh

The [independent checker](../code/check_geometric_quadratic_family.py) verifies
the saved [geometric-refresh family](geometric-quadratic-family.md) without
importing its producer or any inference producer. It imports only the two
frozen independent auditors and binds their hashes. The
[audit result](../code/results/geometric-quadratic-family-audit.json) retains
the certificate counts, exact phase comparisons, resource controls and
separate experiment-work accounting.

This is a bounded certificate audit. It does not infer useful rank,
flatness, or polynomial expected factorization time on other inputs.

## 1. What is checked at a coordinate change

For each phase, the checker independently reconstructs the public direct
multiplier and its deterministic or seeded compression plan. The entire
initial circuit, degree-two prefix and original-wire chart must equal the
frozen earlier family. Each later phase starts from the exact chart and
quadratic input produced by its predecessor.

Successful matrix rows are reconstructed from their generator or
variable-product origins and their indicated earlier-row XORs. The checker
verifies the pivot, degree, minimal-width row hash, append-only cubic
column sequence and FIFO multiplication order. A cap can leave an
unfinished attempt; no consequence is taken from that unfinished row.

At every new affine pivot, the complete current affine space is read out
first. A factor exits before any refresh. Otherwise a refresh occurs
exactly at

\[
                         8V_{\rm new}\le7V_{\rm old}.
\]

The checker independently solves all affine rows. The resulting map
\(z=d+Kw\) satisfies every affine equation, and reading the retained free
coordinates is its inverse on their solution set. It verifies both inverse
identities, the composed original-wire chart, and its original-coordinate
anchors.

The next quadratic input is checked polynomial by polynomial, including
zero images. Its sources are **every retained low basis row and every
unprocessed initial generator**. Each processed initial generator is
independently checked to lie in the retained low span. This last condition
matters when the first affine input triggers a restart before the rest of
the input equations have entered the matrix.

These checks preserve the preceding solution set bijectively. They do not
merely verify that known factor assignments survive. Factor certificates
are consulted only after all public chart, derivation and readout audits.

## 2. Completed spaces, incomplete runs and budgets

Five small generic systems are also checked against independently repeated
full-universe low closure, with both canonical and reversed cubic-column
orders. To compare in the original coordinates, the checker lifts the
terminal low rows through their anchor coordinates and adds the quadratic
kernel of the composed affine map: its affine kernel equations times one
and each original variable. The resulting spaces agree exactly, and
literal solution sets and injective reconstruction agree as separate
checks. The pending-input example would have eight rather than four
solutions if its unprocessed AND equation were discarded.

The ten resource controls include an insertion budget that remains spent
after refresh, the phase ceiling, and a rejected transition reservation.
That rejection installs neither a new chart nor a substituted system.
The constant-one control stops without another readout.

For the recorded arithmetic phases, the checker verifies cumulative
counter differences, all completed-transition term/XOR/bit counters, and
the shared inference and readout caps. Previously paid work and retained
proof history remain charged after a cubic matrix is discarded. A peak
storage allowance is maximized across phases, not added as if it were
arithmetic work. The `transition_*` counters are subsets of inference
counters and are not added a second time.

The source has a disclosed allocation-order limitation: its temporary
low-column and source-reference lists are constructed just before their
first temporary-payload guard. The checker certifies that every actual
transition's guard passes. The largest actual temporary allowance is
1,968,788 logical bits at source dimension 99; the declared dimension-128
envelope is 4,235,776 bits. This does **not** establish a universal
before-allocation guard for those lists. The executed source remains
unchanged. Logical bit bounds exclude Python allocator/object overhead.

## 3. Retained observations

The sixteen declared outcomes consist of four baseline factors, eight
later checked factors and four inconclusive caps. The independent replay
checks:

| Certificate | Count |
|---|---:|
| Phase traces | 54 |
| Installed affine refreshes | 42 |
| Reconstructed independent rows | 273,257 |
| Earlier-row reduction edges | 20,533,910 |
| Appended cubic columns | 752,932 |
| Exact substituted low/pending polynomials | 20,841 |
| Carried pending initial generators | 5,793 |
| Exact readout checkpoints | 293 |
| Candidate divisions | 192 |
| Actual completed queue fixed points | 0 |

The canonical N=32881 and N=67591 cases change from old capped runs to
verified factors. Every old factor exit is retained in this grid, but
that is an observation about these declared runs, not a dominance theorem
under common caps. The remaining caps are N=32881 seed zero (XORs),
N=67591 seed zero (active columns), and both N=130813 trees (XORs and
logical payload respectively).

All actual factors come from the public first-factor affine image and
literal divisor/original-equation checks. No actual trial is certified
here as a completed quadratic fixed point. The subsequent diagnostic
check verifies the twelve public fixture primes by complete bounded trial
division and checks both factor assignments against all saved charts,
retained rows and substituted images.

A driver comparison initially confused an in-memory tuple with its JSON
list representation. It stopped after the baseline-only canonical
N=1517 call, before any worklist. That one deterministic call was repeated
after the comparison fix. Thus there are **seventeen actual public calls
and sixteen retained declared outcomes**. The audit includes the extra
plan, construction, prefix and baseline-readout counters. It does not
invent an elapsed time for the unsaved attempt or count it as another
sampled factoring observation.

## 4. Symbolic large descriptors and formal scope

For balanced raw direct multipliers at 2048 and 4096 bits, the checker
reuses the independent count-only circuit recurrence. The raw parameter
counts are 3,145,728 and 12,582,912, far outside this producer's
128-variable phase cap. No such circuit, prefix or matrix is allocated.

For a hypothetical geometric sequence \(V_{j+1}\le7V_j/8\), the descriptor
checks the exact integer form of

\[
 \sum_jV_j^9\le\frac{8^9}{8^9-7^9}V_0^9.
\]

The maximal positive-dimension chains have 101 and 112 entries for those
two raw counts. This bounds a sum of phase-size powers, not an actual
large execution. Input acquisition, substitution, chart composition,
certificate storage and readout remain separate costs; a useful-rank or
flatness premise is still absent.

[AffineRefresh.lean](../formalization/Wimmelbilder/AffineRefresh.lean)
proves abstract least-space transport and low-preimage recovery under
explicit compatibility/kernel hypotheses, plus a finite geometric
dimension bound. It does not verify this Python implementation or prove
an arithmetic acquisition rate. The concrete chart and polynomial checks
above are ordinary executable certificate verification.

## 5. Reproduction

The auditor accepts the bounded result JSON or its deterministic gzip
package. It binds the artifact bytes and decoded result bytes separately,
then verifies every independently hashed phase sidecar. Result loading is
capped at 64 MiB compressed and 128 MiB decoded; each phase certificate is
capped at 64 MiB compressed and 512 MiB decoded. These are audit I/O caps,
not inference budgets.

```sh
python3 code/check_geometric_quadratic_family.py \
  --output code/results/geometric-quadratic-family-replay.local.json
```

The small exact comparisons can be replayed alone with `--small-only`.
No broader arithmetic grid or increased inference cap is part of this
audit.

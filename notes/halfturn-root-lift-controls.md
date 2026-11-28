# Half-turn and complete scale-packet controls

The declared small and large phases both completed once. All 3,874 regular
small packets passed, all nine prescribed resource exits retained their
prefixes, and all 222 packets using the saved 2048- and 4096-bit numerators
completed. These are exact checks of a restricted root-packet construction,
not factor-prefix readouts or a probability estimate for factorization.

The [plan](halfturn-lift-controls-plan.md) was fixed before execution.
The producer implements
[complete and clipped scale packets](halfturn-root-certificate-completion.md);
the independent checker also tests the paired diagonal, paired polar and
two-polar invariant-block identities. No old numerical phase was rerun.

## 1. Frozen protocol and bindings

The producer is `code/root_lift_packets.py`, SHA256
`4f746bf3dbc63504d9878aa4a75a3f64fc8cac5ee3eefc2136263f0acfb12869`.
The checker is `code/check_root_lift_packets.py`, SHA256
`3335336841195281a0a4ef1a805ffd2461f13c684b56a0e2885f8c668dc88951`.
It reuses only the frozen root/inverse helper
`inverse_involution_parity.py`, SHA256
`16e2da5fec85c1348b786ea5bc84bbc1ade52b91cec533348dd881f4f014ff23`.

The immutable [declaration](../code/results/halfturn-root-lift-declaration.json)
has SHA256
`e86f8ad7b8c365607adcd56d7cd177cacca95629507efca88b22adf88f98c047`.
It binds the plan, all three sources, the saved public-input file and the
metadata preparation record. Only public $N$ values and their bit lengths
enter the large fixtures. No factor, primality test or new factorization
certificate is used.

Before declaration, the producer received static preflight corrections:
dictionary lengths are bounded before key-set construction, and its
numerator is explicitly truncated to the lower width before calling the
frozen lower helper. Thus a full packet does not hide a generic upper-width
remainder inside a claimed lower-width arithmetic bound. No producer call
preceded the final source freeze.

One [metadata-only preparation](../code/results/halfturn-root-lift-preparation.json)
passed two JSON round trips, three nonfinite-float rejections and
byte/container/integer guard rejections. It preserved a 16,384-bit integer
and restored the temporary decimal-digit setting. Its two retained files
have 5,009 and 78 bytes; producer and arithmetic-reference calls were both
zero. Preparation work was 51,549,726,816 logical units. The separately
reported closing-record work was 478,336, with 1,161 emitted bytes; that
closing work is explicitly outside the record's pre-closing snapshot.

Each numerical destination was checked fresh. The large phase required
the successful small summary with the same declaration and verified small
archive bindings. Sources, recipes and caps did not change between phases;
there was no retry or outcome-based cap increase.

## 2. Small coefficient and root checks

The [small summary](../code/results/halfturn-root-lift-small.json), SHA256
`328326df32a79e35666188c5495284a4dbfcb221a578e25e4bbc73479a64b9d0`,
records 3,883 producer calls: 3,874 complete and nine expected resource
exits. The regular list is 3,738 exhaustive interval cases, 128 fixed raw
predicate/window cases at widths five and six, and eight equal-width
empty/full cases. Those last cases include the one-unit lower base.

Separate checker-only controls use every lower binary function at the
declared tiny widths. They compare literal physical tensor entries and
modular products, not a producer-supplied row parameterization.

| Independent comparison | Comparisons passed |
|---|---:|
| Complete scale-packet root sum | 3,836 |
| Paired top diagonal roots versus the lower root sum | 1,096 |
| Complete-packet coefficient tensor | 88,872 |
| Paired-diagonal tensor | 132,128 |
| Paired-polar tensor | 132,128 |
| Two-polar invariant-block tensor | 132,128 |
| Three-coordinate output-vector tensor | 132,128 |
| Literal polar inverse-kernel value zero | 16,656 |
| Literal invariant-by-invariant inverse-kernel value zero | 16,656 |

All small work, including these controls, is recorded. The checker visited
2,668,794 literal entries. It counted 23,016 scale leaves in its algebra
controls and 22,922 in its direct packet-value checks; these are deliberately
small exhaustive enumerations.

The nine cap controls cover every producer cap at zero, interruption inside
the lower helper's membership callback, final output publication, and three
clipped-packet intermediate stages. A cap returns `value_mod2 = null`.
Completed helpers and candidates remain certificates, not a completed
packet answer. There were 3,937 entered producer helper calls and 3,936
completed helpers; the interrupted callback accounts for the difference.
No unexpected producer or checker failure occurred.

## 3. Actual-width packets and independently known roots

At each top width $k=2048,4096$, the original saved odd numerator $N$ was
retained. Fixed public anchors were $3$ and the declared power-of-two-plus-
three value. The scale was constructed from $N/a_0^2$; this forces a
known root without using any factor of $N$.

For one-step packets, $H=2^{k-1}$. The checker acquired both top root sets
with the frozen helper and compared them with independently explicit sets
generated by $a_0$ and $a_0+H/2$. The first and second lower quarters
gave opposite odd top contributions; the lower half gave cancellation of
two odd contributions. This checks both summands of the identity, not only
zero-valued examples. The target-three controls supplied empty root sets.

Complete multilevel packets used $h=8,32,64$ and represented all upper
scales congruent to the specified lower scale. Their implicit scale count
is $2^{k-h}$; its recorded bit length ranges from 1,985 to 4,089 in these
multilevel cases. No large scale leaf was enumerated. The scalar answer
comes from at most four lower roots, retaining the actual mask membership.

Thirty clipped cases used half windows, empty windows and prescribed
one-point windows. They tested actual upper scales $Nx^{-2}\bmod2^k$.
The two half-window values XORed to their already acquired full-packet
value; the included and excluded one-point windows had values one and
zero. Their full-packet records were reused without duplicate calls.

| Top width | Packet family | Calls | Value one | Value zero |
|---:|---|---:|---:|---:|
| 2048 | One-step | 24 | 9 | 15 |
| 2048 | Full multilevel | 72 | 27 | 45 |
| 2048 | Clipped multilevel | 15 | 6 | 9 |
| 4096 | One-step | 24 | 9 | 15 |
| 4096 | Full multilevel | 72 | 27 | 45 |
| 4096 | Clipped multilevel | 15 | 6 | 9 |

All 222 calls completed. There were 252 producer helper calls: one lower
root helper per packet, plus 30 upper inverses for the selected clipped
roots. The checker made 96 additional top-width root calls; these are
separately charged new controls, not part of the producer's packet cost.
Expected roots were obtained from the fixed closed forms, not by treating
the same helper as its own oracle.

The checker also inspected 8,880 prescribed point pairs, including both
sheets and acquired mask endpoints. Of these, 2,034 had nonzero packet
coefficient values. Paired and invariant-block comparisons bring the
point-entry counter to 10,800. These are finite pointwise controls at large
width, not exhaustive verification of an exponentially large tensor.
The general coefficient identity comes from its proof.

The [large summary](../code/results/halfturn-root-lift-large.json) has SHA256
`8f7244302a7697916edabc69ab4b20353e4ad80aaa37227953f59229b3710dd7`.
The numbers of zero and one answers describe these deliberately specified
fixtures. They are not sampled success frequencies.

## 4. Work, storage and retained artifacts

The declaration bounds each phase by 10,000 producer calls, 20,000 helper
calls on each separately counted side, 20 million literal entries,
two million high-width point entries, $10^{14}$ cumulative producer work
and $10^{14}$ checker work. Packaging has its own $10^{16}$ budget and
failure emission its own bounded $10^{14}$ ledger. The producer's per-call
limits are $10^{12}$ work and 10 million logical payload bits.

| Recorded quantity | Small phase | Large phase |
|---|---:|---:|
| Producer logical work | 1,120,924,688 | 294,462,464,408 |
| Independent checker logical work | 3,294,721,314 | 31,868,865,496,000 |
| Packaging/hash/checkpoint logical work | 2,622,832,736 | 1,091,287,978,208 |
| Largest producer payload reservation, bits | 265,216 | 2,359,040 |
| Checker arena reservation, bits | 192,000,000 | 192,000,000 |
| Sum of producer-call seconds | 0.1024 | 0.2129 |
| Phase seconds before final-summary serialization | 3.6862 | 7.0009 |
| Raw archive bytes | 6,915,043 | 2,062,757 |
| Compressed archive bytes | 155,418 | 130,685 |

These logical work counters are conservative accounting proxies, not a
measurement of processor instructions. Root helpers have prepaid whole-call
allowances; their smaller observed proxies are retained as diagnostics and
are not added a second time. The checker arena is a fixed logical
reservation, not observed memory occupancy or a Python process-memory bound.
Producer timings exclude source loading, fixture acquisition, independent
checking, top-width checker helper calls and serialization. Full-phase
timing includes those stages but excludes writing its final summary.

Each phase produced one gzip archive chunk, below the fixed 32 MiB raw
chunk boundary. The small archive has 3,884 JSONL records, including its
separate algebra record; the large archive has 222. Their manifests bind
both compressed and uncompressed bytes. Checkpoint serialization is also
charged, so packaging cost is not inferred from final archive size alone.

After each phase, a separate read-only integrity pass rechecked every
source/declaration binding, compressed and raw archive digest, raw offset,
line count, packet index, status total and summed producer-work ledger.
These passes took approximately 0.086 and 0.026 seconds and are outside
the saved phase work/timing counters. An additional metadata scan summed
producer times and payload maxima. None of these inspections called a
producer, root evaluator or arithmetic reference again.

## 5. What is established here

Complete and interval-clipped diagonal packets now have implemented exact
root readout at the declared input scales, with all their implicit scales
retained in a compact descriptor. Small literal checks also support the
paired polar and invariant-block coefficient identities. Earlier methods,
budgets and unsuccessful records remain unchanged.

This does not acquire a complete coefficient certificate for a general
factor-prefix tensor. It does not close the family under every correlated
carry correction, bound the number of new functions on an adaptive prefix
path, or prove the successful-path moment needed for polynomial expected
factoring time. Those acquisition and shared-work requirements remain the
mathematical next step.

The source and recorded certificates are independently checked at the
stated finite scopes; the Python implementation itself is not Lean-verified.
The local bilinear formalization has its separately documented hypotheses.
Neither its theorem nor the large point samples replace a full source
correctness proof or an acquired general prefix certificate.

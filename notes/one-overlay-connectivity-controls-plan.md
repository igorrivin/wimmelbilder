# Bounded one-overlay certificate controls

This fixes thirty-four small cases and four genuine wide cases before any
producer or independent-reference call. The new producer API is
`one_overlay_certificate(N, h, seed, proposals_per_cell=16, c=8, caps=None)`.
The driver remains disabled until final independent source/protocol review.
Root owns the separately gated preparation, declaration, small and large
stages. The existing auxiliary-prefix experiment is unchanged.

The target is the [one-overlay repair certificate](one-overlay-complete-domain-repair.md):
complete atom counts, witnessed connectivity of all nonsmall vertices in
each forced block, and either a known-star packet or an outside repair
triangle. It is a coefficient no-gain certificate for the named baseline
and two-scale menu, not a factor answer or a claim to acquire every star RHS.

## 1. Fixed inputs and public geometry

Use $c=8$ throughout. The six main small pairs $(N,h)$ are

$$
 (899,4),\ (1591,5),\ (2021,5),\ (2491,5),\ (3953,5),\ (4087,5).
$$

Their audit-only factorizations are respectively $29\cdot31$, $37\cdot43$,
$43\cdot47$, $47\cdot53$, $59\cdot67$ and $61\cdot67$. The producer
does not receive these factors. Two seed integers, zero and one, give the
twelve small cases in the displayed input order, then seed order.

The four wide cases are the existing certified 2048-bit and 4096-bit inputs
in `code/fixtures/orders-inputs.json`, each with the same two seeds. Bind
that file and its saved certificate record
`code/results/prefix-parity-reduction-checks.json`; do not generate inputs,
factor them or rerun primality. Use the public class exponent
$h=N.\mathrm{bit\_length}()/2-1$. The saved certificates establish the
factor-in-class premise for this research control.

In every case set $K=2^n$, $n=N.\mathrm{bit\_length}()$,
$L=2^h$, $R=\min(2^{h+1}-1,\lfloor\sqrt N\rfloor)$, and let $M$
be the odd mass of $[L,R]$. Preserve the existing public median convention:
the lower piece contains $j=\lceil M/2\rceil$ odd points and the cut is
immediately after the $j$th point. Form the two actual safe source pieces
and their own reciprocal windows. The fixed $W$ is the upper piece's safe
cofactor window, not a global quarter interval or a surrogate geometry.

The full base partition uses all those source/window odd-index boundaries,
$0,K/2$, and the point-one boundary. It has at most nine nonempty cells.
One overlay gives at most eighteen atoms. Original source/window labels and
safe query tensors are retained as unions; they are not redefined by the
overlay. The audit checks the last-cell and inherited-range hypotheses of
the repair note directly from the geometry.

## 2. Exact bounded seed expansion and scale proposal

The two control seeds are deterministic, not independent random trials.
No empirical success probability will be inferred from them. Define the
single byte message for the case by concatenating:

1. ASCII `one-overlay-connectivity-v1` followed by one zero byte;
2. the eight-byte big-endian length of the canonical big-endian encoding of
   $N$, then that encoding;
3. eight-byte unsigned big-endian $h$, seed, proposal count per cell, and
   $c$.

After computing the public progression and base-cell masses, sum all
requested bit lengths for the fixed schedule below. Reserve and expand
`SHAKE256(message).digest(ceil(total_bits/8))` once. Consume the stream in
byte order, high bit first, without padding between ranks; ignore only the
final unused low bits. At requested length zero the rank is zero and the
cursor does not move. Retain each draw's purpose, cell/slot labels, starting
bit offset, length and resulting rank, and charge hashing and encoding.
This defines exact reproducible controls without claiming that SHAKE output
is an information-theoretically independent bit source.

For the scale, use the residue table
$N\bmod8=1,3,5,7\mapsto t=9,3,5,7\pmod{16}$. Choose the least odd
$r\in\{1,3,\ldots,15\}$ for which both the upper source progression
$A_r$ and the window progression $W_{tr}$ are nonempty. The constant
eight-candidate scan is paid. If none exists, retain an `inconclusive`
outcome with reason `no_eligible_pair`; do not choose another input or
scale law.

The small no-pair case is fixed in advance: for $(1591,5)$ the upper source
is $\{37,39\}$, the odd window is $\{41,43\}$, and $t=7$. Neither
source residue has a matching window residue modulo sixteen. Both seeds
must therefore stop with `inconclusive/no_eligible_pair` before scale,
atom-count or edge acquisition. They are not replaced. For the other five
small inputs, the selected progressions have singleton subpools:

| $N$ | Least eligible $r$ | $u$ | $v$ |
|---|---:|---:|---:|
| 899 | 11 | 27 | 33 |
| 2021 | 7 | 39 | 51 |
| 2491 | 1 | 49 | 51 |
| 3953 | 1 | 49 | 73 |
| 4087 | 1 | 49 | 71 |

Thus the two small seeds vary the subsequent edge proposals, not the
selected scale. The table is an elementary pre-run recipe check, not an
observed producer result.

For each progression of mass $m$, use its first
$m'=2^{\lfloor\log_2m\rfloor}$ points and the corresponding number of
rank bits. The first two draws, labelled `S` and `T`, select
$u\in A_r$ and $v\in W_{tr}$. Set $\beta=vu^{-1}\bmod K$ and acquire
its inverse. Verify the actual low edge $\beta u=v\pmod K$ and residue
$\beta\equiv t\pmod{16}$. The proved order/root-residue conclusions
are mathematical certificates; this control need not exponentiate through
the full order or acquire the root set.

With genuinely independent fair bits in place of the deterministic digest,
these two ranks would be uniform on the specified Cartesian power-of-two
subpool. That separate proposal law is not the probability law of the two
fixed control seeds.

## 3. Full atom inventory and bounded edge search

Count both $I\cap F$ and $I\setminus F$ for every base cell, where
$F=\beta^{-1}W$. Use exact two-dimensional modular floor sums. Retain
zero counts as well as every positive atom's stable label `(base,F-bit)`.
The full inventory must sum to $K/2$, reproduce each base-cell mass and
give the same total mass for $F$ and $W$. Classify atoms as small using
the exact threshold eight.

Enter the forced edge $u\mapsto v$ first. Then, for left orientation
followed by right orientation, visit base cells in increasing physical
order and make sixteen proposals per cell. If its odd mass is $m$, put
$m'=2^{\lfloor\log_2m\rfloor}$. Every slot samples its first $m'$ odd
points using $\log_2m'$ subsequent digest bits, labelled `L` or `R` with
its actual cell and slot indices. This is the prescribed largest-power-of-two
prefix subpool, not a claim of uniformity on the full arbitrary-size
interval. Some points can be outside the sampled subpool; failure to
connect the required vertices remains inconclusive.

A left point records $x$ and $\beta x\bmod K$; a right point records $y$
and $\beta^{-1}y\bmod K$. Verify both atom memberships and the forced
block equation for every proposal. Retain duplicates, already-connected
edges and their costs. Maintain a deterministic forest on side-labelled
atoms; discard no proposal because it was unhelpful. All prescribed
proposals are attempted unless a declared resource cap stops the case.
There are at most $1+32\cdot9=289$ proposals and at most $2E-2\le34$
retained forest edges.

After the fixed search, test that each forced block's nonsmall vertices
lie in one witnessed component. Also report the stronger all-vertex
connectivity flag separately. If the quotient condition holds, test the
packet-known-star branch and, when applicable, the two outside counts and
the explicit triangle on a nonsmall $W$ atom. Only a fully verified branch
reports a rejection certificate. Missing connectivity, size hypotheses or
the low-domain parent-range hypotheses gives an exact `inconclusive`
diagnostic. It is not positive alignment gain.

## 4. Exact input controls, ceilings and retained outcomes

After the twelve main small cases, use `(N,h,seed)=(15,1,0)` to check
`inconclusive/insufficient_source_mass`. Then use the following ten invalid
controls, each changing only the named argument of the default request
`(899,4,0,proposals_per_cell=16,c=8,caps=None)`, in this order:

| Label | Changed argument |
|---|---|
| N-bool | `N=True` |
| N-even | `N=900` |
| class-zero | `h=0` |
| class-above-root | `h=5` |
| seed-negative | `seed=-1` |
| too-many-proposals | `proposals_per_cell=17` |
| zero-small-threshold | `c=0` |
| caps-list | `caps=[]` |
| unknown-cap | `caps={"unknown":1}` |
| overwide-cap | `caps={"max_operations":1<<64}` |

All ten return `invalid`, including invalid cap constructors. No exception
is expected from a declared constructor control. Exact integer types are
required; the API excludes booleans. Valid inputs have odd $N\ge15$,
$1\le h<n$, $2^h\le\lfloor\sqrt N\rfloor$, unsigned 64-bit seed,
$0\le\mathrm{proposals\_per\_cell}\le16$, and unsigned 64-bit $c\ge1$.
The cap dictionary has only known keys and unsigned 64-bit values.

The last eleven small cases change one cap in the same default request:

| Cap | Value | Expected retained stop |
|---|---:|---|
| max_input_bits | 9 | Observed input width 10, before `input_words` |
| max_integer_bits | 43 | Input preflight requires 44 bits |
| max_base_cells | 0 | Complete base geometry retained |
| max_atoms | 0 | First exact count retained, entered atom uncommitted |
| max_payload_bits | 0 | Initial input precharge rejected |
| max_certificate_bits | 0 | Initial input precharge rejected |
| max_bit_work | 0 | Initial input precharge rejected |
| max_inverse_steps | 1 | One completed Newton step, next step entered |
| max_floor_steps | 1 | One completed floor iteration, next entered |
| max_edge_proposals | 2 | Forced edge and first sampled edge retained |
| max_finalizations | 0 | All prescribed proposals retained, no certificate |

Each requires `resource_limit` with exactly the named cap as its reason
and a checked `{cap,requested,limit}` rejection. Thus the small total is
$12+1+10+11=34$. The four wide cases remain in width order, then seed order.
Main small cases allow certified or inconclusive outcomes, except the two
predeclared no-pair cases. Unexpected default small resource exits are
fatal. Wide cases allow certified, inconclusive or retained resource exits;
the next fixed wide case is still attempted after any of those outcomes.
No case is added, retried, repaired or replaced.

The per-invocation producer ceilings are pre-run limits, not measured
costs or promised completion times:

| Quantity per invocation | Ceiling |
|---|---:|
| Input integer bits | 8192 |
| Intermediate integer bits | 32768 |
| Base cells / actual atoms | 9 / 18 |
| Scale proposals / point-edge proposals | 1 / 289 |
| Expanded seed bits | 3,000,000 |
| Exact floor-sum requests | 128 |
| Total floor-sum Euclidean iterations | 1,100,000 |
| Total Newton inverse steps | 64 |
| Finalizations | 1 |
| Selected charged operations | 10,000,000 |
| Selected charged bit work | $10^{14}$ |
| Live logical payload / retained certificate bits | $2\cdot10^8$ / $10^8$ |

The source records accepted precharges for input, inverse helpers, seed
hashing, count calls, point maps, lookups, duplicate edges and forest updates.
Before retaining an admitted $N$, `input_words` reserves $8(n+256)$ bits
and charges $64(n+256)$ bit work; the $4(n+1)$ intermediate-width guard
precedes parity arithmetic. An overwidth input retains only its width.
`begin` first retains the entered operation and requested precharge, then
tests operations/work/storage caps. A rejected general precharge is not
added to the accepted operational totals. A later operation-specific guard
can reject after that operation's precharge was paid. The independent
checker replays these distinctions. Every call separately prepays the
source's diagnostic allowance of $10^6$ selected bits and 262,144 retained
bits, plus the driver's fixed entry allowance in section 6.
For every non-constructor outcome, it reconstructs exact selected operation,
bit-work, retained-certificate and payload-reservation totals from entered
events, saved widths and the already checked floor-step states. Constructor
diagnostics are checked separately. Exactness concerns this accounting
model, not machine instructions, CPU time or resident memory.

A count cap preserves its current paid Euclidean state and all
previous counts. A point/forest cap preserves the entered proposal and
acquired point/membership prefix. A resource exit has no completed rejection
certificate or target-answer field. The certificate is present exactly
when status is `certified_no_local_gain`. Unexpected ordinary exceptions
return `internal_error` with bounded exception type and acquired state;
that status is archived and stops the phase. An external `BaseException`
before producer return can prevent recovery of its internal local state;
the driver retains the entered-case and phase prefix, and never retries it.

## 5. Independent checks and publication boundary

For each small case that acquires a scale, independently enumerate physical odd points to recover
all atom counts and the **complete** bipartite graph. Compare the witnessed
forest and nonsmall connectivity claim to that graph. Build every component
diagonal/polar in full atom tensor coordinates and independently compare
the entire original local relation space with the baseline. Check the
explicit rejection dual, or known-star packet decomposition, against every
row. This oracle must not infer the full graph from the sampled edges.
For a no-pair outcome, independently enumerate the short source/window
progressions and verify their absence of a matching residue instead.

For wide cases, independently verify the exact one-overlay counts using a
distinct floor-count recurrence, both modular inverses and every actual
point edge. Replay the forest and all nonsmall vertex coverage. Reconstruct
the triangle or known-star coefficient certificate directly. No unit-domain
enumeration, full-overlap graph acquisition, arbitrary root values or
complete target-value table is claimed for these controls.

Use one cumulative independent audit ledger. It has 100,000,000 charged
operations, $10^{19}$ selected bit work, 128,000,000 logical live bits,
32,768 intermediate bits, 8192 input bits and 3,000,000 seed bits. Literal
enumeration is restricted to at most 12 input bits; geometry is bounded by
nine cells and eighteen atoms. A separately reserved 16,000,000-bit arena
covers persistent checked summaries. Per-case scratch is released only
after its producer and audit objects are archived; cumulative counters and
peaks persist. The checker uses a last-ordinate reciprocal floor recurrence,
distinct from the source's forward Euclidean loop. Replaying that source
loop checks prefixes and charges, while the distinct recurrence checks its
mathematical result. No reference failure is accepted as a producer answer.

## 6. Bounded driver, bindings and phase gates

The new driver is `code/run_one_overlay_connectivity.py`; the producer is
`code/one_overlay_connectivity.py`, and the independent validator is
`code/check_one_overlay_connectivity.py`. The latter has no executable CLI.
Preparation binds all three sources, this plan, and the two saved fixture
files. The fixed fixture SHA-256 values are respectively
`8272fd5ec84c4cfc96b850a6b55d43dad72ee83e095aa6c2ed571fc9abf52af2`
and `8fdefd9d360619b40f16f18a0e34d45dafc7cc16e914a7c07dd237daf0d737fc`.
Metadata checks compare the saved eight checked prime certificates and
twelve modular-power checks, input values and factor widths; they do not
repeat any primality, producer or arithmetic-reference calculation.

Preparation verifies fresh destinations, bounded JSON round-trip,
oversize-record/unsupported-shape/nonfinite/fresh-path rejections, and the
actual 34/4 metadata design's encode/decode equality. Declaration requires
successful matching preparation, retains its byte/hash binding, and
round-trips the actual declaration through the bounded encoder/decoder
before writing. Every numerical phase rechecks exact declaration equality
and all current source/plan/fixture bindings. Large additionally requires
the accepted 34-case small summary, absence of its failure capsule, exact
case order/status/reasons, and every saved producer/audit binding and header.
It does not rerun any small arithmetic. Final source bindings are checked
again before each success summary.

The separately charged driver limits are:

| Quantity per stage | Ceiling or prepayment |
|---|---:|
| Metadata / individual producer or audit JSON | 8 MiB / 128 MiB |
| Persistent emitted JSON per stage | 2 GiB |
| JSON nodes / nesting depth | 2,000,000 / 64 |
| JSON integer width / decimal-token digits | 12,288 bits / 4096 digits |
| Selected IO/conversion operations / bit work | $10^9$ / $10^{17}$ |
| Logical live IO/conversion storage | $2^{37}$ bits |
| Recipe construction prepaid work | $10^{10}$ bits |
| Metadata setup prepaid work / storage | $10^7$ bits / 4,000,000 bits |
| Each producer entry, including invalid constructors | 1,048,576 bits |
| Persistent recipe and summary arenas | 16,000,000 bits each |
| Accepted producer work plus diagnostics per phase | $4\cdot10^{15}$ bits |
| Emergency acquired-producer JSON / separate bit work | 128 MiB / $10^{17}$ |
| Final failure capsule / separate bit work | 8 MiB / $10^{15}$ |

The IO ledger charges bounded shape walks, a quadratic
$64(w+1)^2$ integer-encoding envelope, byte encoding/decoding, quadratic
decimal-token conversion, loading, hashing and emission. Repeated checks
are charged again. Read buffers, encoded buffers and decoded object arenas
are reserved before allocation and remain live until their contents are
released. The conservative retained-object factor is 512 bits per decoded
byte; these are logical bounds, not measured Python heap or RSS. Temporary
metadata round-trip output is separately charged. Producer and reference
operational work is separate from this ledger; contained primitive charges
are not added a second time. Closing CLI ledgers include the final summary
serialization omitted from the summary's own pre-write snapshot. Later
stdout formatting, transcript capture and external audits are outside the
selected IO proxy.

The driver writes each full acquired producer object **before** independent
verification, reloads its bounded saved bytes, checks exact equality, then
invokes `verify_result(result,request,audit,literal=...)`. Its audit report
and compact checked outcome are saved afterward. Inconclusive outcomes and
all declared caps remain outcomes. Unexpected statuses, audit failures,
global budget exhaustion or packaging failures stop the remaining suffix.
`pending_including_active`, entered call count, active index and completed
count distinguish the current attempted case from genuinely unattempted
cases. The failure capsule retains that prefix, acquired checked diagnostics,
paid counters and active IO/reference state. If the acquired producer has
not been successfully archived, a separate emergency ledger first attempts
one bounded producer write. Failure of that attempt does not consume the
separate final-capsule allowance. Arbitrary filesystem failure can prevent
both writes; the closing diagnostic retains their counters and locators.
No failed phase is accepted merely because a partial or completed-looking
summary exists beside its failure capsule.

Fresh artifact paths are `code/results/one-overlay-connectivity-` followed
by `preparation.json`, `declaration.json`, `small.json` or `large.json`.
Each numerical phase has its own `small-artifacts/` or `large-artifacts/`
directory, with `case-NNNN-producer.json` and `case-NNNN-audit.json` pairs.
Failures use `prepare-failure.json`, `declare-failure.json`,
`small-failure.json` or `large-failure.json`; acquired emergency objects use
`small-emergency-producer.json` or `large-emergency-producer.json`.
The driver creates no progress files and owns no closing-transcript path;
root captures closing stdout separately. Existing destinations are never
overwritten.

After the exact source/plan seal and root's sequential review, the CLI
commands are `python3 code/run_one_overlay_connectivity.py prepare`, then
`declare`, then `small`, then `large` with the same executable prefix.
Each gate must succeed before the next command. Root reviewed the exact
producer, checker, driver and plan, then enabled only the driver before
preparation. Its enabled bytes enter the recorded source bindings. No
source, plan, case, cap or result may be changed or retried after the first
stage executes; a revised protocol requires fresh versioned files and paths. Numerical observations belong in a new
controls note, never in the mathematical theorem or the frozen auxiliary
experiment.

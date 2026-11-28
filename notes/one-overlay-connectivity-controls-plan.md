# Proposed bounded one-overlay certificate controls

This is a prospective recipe and resource contract, before source/API design.
It proposes twelve small cases and four genuine wide cases. It is not an
executable declaration. The proposed API is
`one_overlay_certificate(N, h, seed, proposals_per_cell=16, c=8, caps=None)`.
A separate source review must fix the API controls,
independent checker, source bindings and fresh artifact paths before any
preparation or numerical call. The existing auxiliary-prefix experiment is
unchanged.

The target is the [one-overlay repair certificate](one-overlay-complete-domain-repair.md):
complete atom counts, witnessed connectivity of all nonsmall vertices in
each forced block, and either a known-star packet or an outside repair
triangle. It is a coefficient no-gain certificate for the named baseline
and two-scale menu, not a factor answer or a claim to acquire every star RHS.

## 1. Fixed inputs and public geometry

Use $c=8$ throughout. The six proposed small pairs $(N,h)$ are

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

## 4. Proposed ceilings and retained outcomes

These are pre-run resource ceilings for source/API review, not measured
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
| Selected charged operations | 10,000,000 |
| Selected charged bit work | $10^{14}$ |
| Live logical payload / retained certificate bits | $2\cdot10^8$ / $10^8$ |

Inverse-helper work, seed hashing, all rejected precharges, count calls,
point maps, lookups, duplicate edges, forest updates and output must be
included. A count cap preserves its current paid Euclidean state and all
previous counts. A point/forest cap preserves the entered proposal and
acquired point/membership prefix. A resource exit has no completed rejection
or target-answer field. Cases are not retried, repaired or replaced.

The exact API invalid-input and active-cap fixtures must be added at the
source-design review, before freezing the checker. They must cover a
partial count, a post-count edge prefix and a finalization stop, not merely
zero caps on inactive operations. This draft does not authorize running
the sixteen main recipes without those reviewed gates.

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

Use one cumulative independent audit ledger and separately bounded
metadata/serialization and emergency-retention ledgers. Reuse immutable
archive primitives selectively; retain full acquired prefixes and exact
pending/entered/completed counters. Fresh preparation and declaration must
bind all sources, fixtures, exact cases, ceilings and destination paths;
declaration serialization must round-trip exactly before any main phase.
Root owns sequential execution after those reviews. Numerical observations
belong in a new controls note, never in the mathematical theorem or in the
already frozen auxiliary experiment.

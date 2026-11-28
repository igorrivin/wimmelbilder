# Deterministic signature index: independent audit

The signature index passes the independent correctness audit. It finds
exactly the eligible partners among the indexed ranks, preserves the
complete fallback across the threshold, and removes every live index
record on successful or capped exits. The declared arithmetic comparison
nevertheless regresses: seven policy runs return factors, compared with
nineteen in the matched common-hull baseline. The lower product count does
not compensate for the measured signature and index work.

Reproduce the audit with:

```sh
python3 code/check_signature_hull.py
```

The result is `code/results/signature-hull-audit.json`. It records the
auditor, producer, reference, declaration, and result bindings. Additional
audit work is disclosed in
`code/results/signature-hull-audit-development.json`. No previous producer
experiment is rerun or modified.

## Canonical signatures and row insertion

For a rank-$r$ equation space, the signatures are the space itself and all
its codimension-one subspaces. There are exactly $2^r$ keys. The independent
reference enumerates coefficient kernels and reduces their full vector
sets; it does not reuse the producer's adjusted-row construction.

The suite checks all 373 nonempty affine supports in dimensions zero
through four, giving 2,077 keys, and four rank-five/six controls giving
192 more keys. Every key is canonical, distinct within its family, and
has the required dimension. The supplied extra form is reduced against
the key and reconstructs the original row space. The self key has extra
form zero.

All 96,981 ordered pairs of the small affine supports are checked. Keys
are shared if and only if the independently computed common-hull
codimension criterion holds. Distinct eligible spaces share exactly one
key; identical rank-$r$ spaces share all $2^r$ keys. Literal symmetric
difference supplies a second independent check of eligibility in this
exhaustive range. There are 14,880 distinct eligible pairs, 373 identical
pairs, and 81,728 ineligible pairs.

The fast affine-row insertion primitive is compared with independent
Gaussian elimination in 10,742 cases. They include 2,077 contradictions
and 2,077 redundant insertions. New rows zero and one are included. A
constant row one is rejected as an input *consistent affine support*;
the frozen generic augmented-row-space routines retain their separate
linear-vector semantics.

## Streaming, threshold crossings, and removal

The same 640 fixed-seed lists are evaluated at thresholds
$0,1,2,3,4,6$, giving 3,840 streaming runs and 23,808 literal point
comparisons. Their 29,778 incoming terms give 6,086 retained terms. Every
output preserves pointwise XOR and every retained pair is ineligible for
the complete two-support affine rewrite.

These controls exercise 7,809 verified signature hits, 11,287 fallback
pair tests, and 3,151 cross-threshold tests. Lists containing only indexed
ranks never use Gaussian fallback. Named cases force a low term followed
by a high term and the reverse order, as well as two high terms. Other
cases merge or cancel an owner and then reuse its former keys, testing
removal rather than only first insertion.

The six-point nonconfluence example remains: the orders
$(0,1,2,3,4,5)$ and $(0,4,1,3,2,5)$ leave two and three irreducible terms.
Exact key lookup therefore does not make the chosen representation
minimal or independent of input order.

Each completed stream checks its input/merge/cancellation identity and
its certificate acquisition labels. Signature hits use two indexed
spaces; fallback certificates include at least one space above the
threshold. Every certificate is independently checked as an augmented
row-space identity, regardless of how its partner was found.

## Index resources and cap exits

Both live index gauges are zero after every checked stream. On a completed
stream, released record counts equal inserted record counts. Peaks remain
within the declared derived limits:

$$
\text{records}\le(\text{max terms}+1)2^\kappa,
\qquad
\text{logical payload bits}\le\text{max steps}.
$$

Every step allowance below completion is tested on a 530-step
merge/removal/reinsertion example. All 530 calls raise the step cap and
restore both live gauges to zero. Separate controls check the record and
payload reservation preflights, ordinary list/coefficient/input caps,
all six explicit signature-rank caps, and twelve malformed inputs.
The reservation tests distinguish storage rejection before installation
from an arithmetic step limit after a charge.

The live/peak fields describe the declared logical index payload. They
are not measurements of Python memory. The implementation charges key
construction, ownership lookup, insertion, removal, and disposal proxies;
the audit does not interpret Python dictionary access as a proved
constant-time operation against arbitrary hash collisions.

## Integrated boundary checks

The new compiler passes 1,048 full-boundary contractions on 262 systems
under both source policies and private orders. The independent reference
sums original equation indicators over the private coordinates, then
compares every original factor word with the returned injective chart.
Words outside the chart image must have zero parity. These checks include
2,528 chart assignments, 5,776 outside-image assignments, and 16,168
restrictions on at most two factor bits. The original small carry sources
have 40,032 exhaustively checked assignments.

Including the compiler cap controls, 1,072 returned contraction records
have their index cleanup and metadata checked. Their 574 recorded
nonparallel certificates comprise 550 signature acquisitions and 24
fallback acquisitions. There are 270 nested and 304 intersecting
identities. The completed system traces contain 164 refresh passes and
378 removed pivots. All 23 compiler cap controls pass and export no
boundary.

An AST comparison confirms that the new global refresh changes only its
coalescer import, and the public driver only its compiler import, apart
from docstrings. The independent boundary and trace checks exercise the
new imported implementation. The frozen moment reader and its existing
audit remain bound as dependencies.

## Exact public replay and the observed regression

The single declared run contains the same forty input/source/order
policies and the same source, class, and trial limits as the preceding
common-hull comparison. The threshold six was fixed before the run.
Every class contraction and requested moment readout is independently
replayed, with exact equality of statuses, descriptors, traces,
decisions, and operation counters.

All seven completed boundaries agree at every factor word with integer
division references. All thirty-three capped contractions expose no
boundary, trigger no moment readout, and restore their live index gauges
to zero. Ten independent integer references use 17,888 divisions. The
audit checks 1,976 transported source certificates and 74,976 affine-image
assignments, including the certificates acquired before resource exits.

All 508 recorded nonparallel merges are independently verified: 271
signature hits and 237 Gaussian-fallback merges, or 207 nested and 301
intersecting identities. A valid local certificate recorded before a cap
does not constitute a completed global contraction.

| Policy | Verified returns | Contraction steps | Moment steps |
| --- | ---: | ---: | ---: |
| Disjoint, ascending | 1/10 | 28,794,585 | 184 |
| Disjoint, descending | 2/10 | 29,806,988 | 356 |
| Overlap, ascending | 2/10 | 28,602,287 | 376 |
| Overlap, descending | 2/10 | 28,898,946 | 356 |

Seven previous return policies still complete; twelve now reach their
caps; no previously capped policy gains a return. Successful distinct
inputs are $1517$, $4757$, and $17947$, so the largest completed input in
this variant has 15 bits. The matched baseline completed five distinct
inputs and nineteen policies, with a largest input of 17 bits. These
fixed deterministic trials estimate no general randomized success rate.

The new totals are 116,102,806 contraction steps, 1,272 moment steps, and
4,500 term products. The baseline used 73,677,902 combined contraction and
moment steps and 22,371 products. These product counts describe the actual
completed and truncated traces; fewer products alone are not evidence of
lower total acquisition cost. Source construction separately records the
same 3,879,096 steps for forty builds.

The new traces generate 254,331 signatures, install 120,910 index records,
and charge 27,531,796 logical stored-payload bits cumulatively. The largest
observed live index has 832 records and 294,122 payload bits; the largest
single key has 726 payload bits. Eight caps occur during source-list
construction, six during global refresh, fourteen during bucket joins,
and five during private elimination. The data are retained without
changing the threshold or repeating the producer experiment.

## Public branches and audit accounting

Four additional audit-only public calls cover $N=51$, $N=15$, $N=49$, and
$2^{33}+1$. The first two skip three and one empty length classes and
then recover $3$ from first moments. The square check returns $7$ for
$49$. The input-size preflight rejects $2^{33}+1$ without acquisition.
All six acquired boundaries/readouts are independently replayed. These
controls add 4,980 public contraction steps and 44 moment steps, separate
from the fixed experiment.

There was no failed audit attempt, producer correction, or retuning in
this stage. The primitive suite ran once before the full audit and once
within it. Across both passes there were 766 directly issued signature
generator calls including rank-cap controls, 21,484 direct row insertions,
193,962 pair-key comparisons, and 8,772 directly issued stream calls
including caps. The full audit also made 1,124 integrated contract calls,
19 moment-reader calls, and 178 source builds, including the four public
branch calls and their independent replays. Internal kernel calls and
malformed-input controls are separately scoped in the development ledger.
The producer's disclosed embedded primitive checks are another separate
activity; they are not folded into these audit counts.

The index establishes exact bounded-rank partner acquisition and complete
fallback. It does not bound the representation generated by multiplication
contraction. The observed cost regression leaves that mathematical
acquisition problem unresolved.

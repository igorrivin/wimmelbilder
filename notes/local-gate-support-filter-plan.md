# Exact clipped gate fingerprints and a coefficient-first local support filter

This is an implementation design, not an executed experiment or a new
target-readout theorem. Its two **new**, syntax-checked source modules are
`code/clipped_gate_prefix.py` and `code/local_gate_support_filter.py`.
The published `gate_prefix.py`, compact-mask evaluator, checker and
bound notes/results remain unchanged. Independent algebra and resource
reviews passed; an independent checker, finite recipe, caps and declaration
must precede producer/reference arithmetic calls.

The concrete purpose is to acquire the two support-localization kernels
for an explicitly supplied carry-prefix catalogue before paying for any
Gram entries. The [diagonal-query quotient](diagonal-prefix-quotient.md)
proves when these kernels are a valid prefilter for the untransported
local coefficient menu. This first implementation does not construct
the later local tensor intersection with valued zero/promise rows.

## 1. Inputs and public query geometry

The public filter API is

```text
local_gate_support_filter(N, features, probe_seed, error_bits=128, caps=None)
```

Here $N\ge5$ is odd, $h=\mathrm{bitlength}(N)$, $K=2^h$,
$S=\lfloor\sqrt N\rfloor$. Each feature is an ordinary three-key
`{h,translation,length}` input to the frozen base-three compiler; all
widths equal this $h$. Inputs are fully validated before reduction or
modular powering. The core accepts an **explicit finite catalogue**.
The public boundary-directed catalogue recipe is a separately bound
driver obligation, not an implicit oracle or a hidden choice inside this
API. Duplicate function descriptors retain their coefficient indices.

The exact physical support intervals are
$$
 A=[2,S+1),\qquad
 B=[\lceil N/S\rceil,\lfloor N/2\rfloor+1).
$$
An interval with no odd points represents the zero support. All masks
are functions on the canonical odd residues modulo $K$; an interval's
even physical endpoints are handled literally. Reversed/empty cofactor
windows are normalized to the empty mask, not to a nonempty gap.

The geometry certificate additionally retains the safe original annuli
$[2^j,\min(2^{j+1}-1,S)]$ and their one-step cofactor windows. If
$S>2$, it retains the actual first upper child
$[\lfloor(2+S)/2\rfloor+1,S]$ and its cofactor window. These are the
literal half-open rectangles from the fixed-width schedule; a broad
wrapping initial rectangle is never substituted for their sum. No
semiprime promise or scalar query value is inferred from these inputs.
Computing $S$, all endpoint divisions and these $O(h)$ descriptors is
charged before the catalogue is evaluated.

## 2. Exact clipped evaluator

The lower-level proposed API is

```text
evaluate_gate_restrictions(h, required_degree, point, features,
                           regions, caps=None)
```

Every region is a canonical disjoint union of at most two half-open
physical intervals inside $[0,K)$. Empty regions are allowed. All
features have the explicit common width `h`, which also specifies the
ambient domain for an empty catalogue. Touching intervals must be merged
before entry; the core rejects a noncanonical interval list. The result
is the exact value matrix
$$
 V_{i,j}=\sum_{\substack{0<x<K\\x\text{ odd}}}
       f_i(x)\mathbf1_{\text{region }j}(x)\,
                \mathrm{point}^{(x-1)/2}.
$$
This supplied-point API makes no probabilistic support or identity
claim. It evaluates clipped functions; it does **not** grant them a new
inverse-kernel readout rule.

Acquire each frozen `compile_masks` result once, charging the entire
child outcome, its two modular inverses, work and retained certificate.
For one of its four branches write $x=8v+t$ and
$\rho=(t-1)/2$. A physical interval $[L,U)$ replaces the original raw
source interval by its intersection with
$$
 [\lceil(L-t)/8\rceil,\lceil(U-t)/8\rceil).
$$
The raw slope, offset, modulus and target band are unchanged, and the
monomial prefactor remains $z^\rho$. In particular no rebasing of $v$
is performed: a nonzero source lower endpoint is passed directly to the
frozen evaluator at $z^4$. Each optional coset guard is clipped by the
same residue-specific intervals and contributes
$$
 z^\rho (z^4)^l\sum_{j<u-l}(z^4)^j
$$
for its clipped interval $[l,u)$. Binary geometric concatenation handles
zero and one without division or point rejection. Empty clipped pieces
have exact zero contribution and retain an explicit empty-piece record.

The filter requests precisely three regions: the whole unit domain,
its part outside $A$, and its part outside $B$. Their physical interval
lists have lengths one, at most two and at most two. Therefore at most
twenty nonempty raw-mask requests per catalogue feature suffice. Empty
pieces may reduce the actual count by a deterministic clipping rule;
no request is selected using a field value. Original/outside-A/outside-B
outputs are assembled at the **same** field point and retain their
individual request/guard coefficient incidences.

## 3. Field acquisition, shared budget and prefixes

The fixed field policy follows the reviewed gate implementation. One
empty frozen batch acquires the explicit Q-polynomial field; a separately
metered `BinaryField` arena computes $z^4$, prefactors and guards. The
raw requests run in fixed consecutive batches of at most 128. Each
batch reconstructs the field and pays for it. Degree and modulus must
match before its values are adopted. No underlying frozen helper global
or cap dictionary is monkeypatched.

Every child call receives remaining cumulative work, operation and
request allowances. Before entering it, reserve its capped temporary
and retained payload claim. Attach the returned paid result before any
outer adoption charge can fail. Retain immutable input-to-request
incidences, clipped endpoints, empty pieces, completed child results and
partial assembly XORs. The side meter remains one continuing meter;
its work is adopted in failure handlers as well as at successful stage
boundaries. Root-helper proxies already included in a frozen gate-child
allowance are not charged a second time.

The proposed defaults retain input width 16,384 bits, residue width
8,192, 64 input features, three regions with at most two intervals each,
field dimension 8,192, batch size 128, and 32 total frozen GF calls.
Joint GF/side selected work and total selected work are capped at
$10^{18}$, with one million field operations and one million series
products. Gate-child compilation calls, actual requests, frames,
coefficient operations and certificate bits have separate explicit
cumulative caps. The current fully expanded defaults are:

| Cap | Value |
|---|---:|
| `max_word_bits` | 8,192 |
| `max_integer_bits` | 16,384 |
| `max_features`, `max_gate_calls` | 64 each |
| `max_regions`, `max_intervals_per_region` | 3, 2 |
| `max_pieces`, `max_total_gf_requests` | 2,048, 1,280 |
| `max_gate_child_payload_bits` | 32,000,000 |
| `max_field_dimension` | 8,192 |
| `max_gf_calls`, `max_gf_batch_size` | 32, 128 |
| `max_gf_bit_work`, `max_bit_work` | $10^{18}$ each |
| `max_gf_field_operations`, `max_gf_series_products` | 1,000,000 each |
| `max_gf_frames` | 100,000 |
| `max_gf_helper_payload_bits` | 4,000,000,000 |
| `max_side_payload_bits` | 16,000,000 |
| `max_certificate_bits`, `max_payload_bits` | 8,000,000,000; 16,000,000,000 |
| Filter-only `max_seed_bits`, `max_error_bits` | 256, 4,096 |
| Filter-only `max_linear_columns`, `max_linear_steps` | 1,024; 1,000,000 |

The GF work/operation counters include the continuing side meter and
all repeated field setups. `gate_selected_bit_work` is the subset paid
for frozen compiler calls; their two inverse-helper allowances are
already included. Counts record entered versus completed operations
where a cap can intervene. Payload units in this table are **bits**.
Helper, side and total logical payload budgets are
separate, with the conservative simultaneous bound including every
retained child certificate. Final numerical cap values must be fully
expanded in the reviewed source and later declaration; these defaults
are not promises of wide completion. A child payload claim is made
before entry, then shrinks to its retained paid outcome plus a fixed
metadata allowance. The side arena is a separate continuing claim.
The wrapper charges acquisition of that fixed metadata allowance before
building each new child record/cap dictionary; only the helper's own
payload allowance is a claim whose work is later adopted from the child.

Resource exits omit the complete restriction matrix and filter answer.
Completed nested values and basis prefixes remain diagnostic records.
Malformed input returns a validation status; malformed cap dictionaries
may reject before operation entry. All counters, active input/request/
column indices and rejected preflights remain available. Loading,
serialization, independent audit and actual process memory are separate
from selected-work and logical-payload accounting.

## 4. The localization computation

Let $R$ be the number of supplied descriptors. Write the three sampled
binary matrices as maps from coefficient space:
$$
 F,O_A,O_B:\mathbb F_2^R\longrightarrow\mathbb F_2^D.
$$
Their columns are the polynomial-basis bits of the original and two
outside-region values. Use the **stacked** full-feature coordinate map
$Q=(F,O_A,O_B)$ into $\mathbb F_2^{3D}$. A true zero function always
maps to zero in all three components, even at an unfaithful probe.
Compute the coefficient kernels with deterministic insertion-order
binary elimination, retaining provenance in the original $R$ labels.
No field multiplication substitutes for binary coordinate or tensor
linear algebra.

For $X=A,B$, compute $K_X=\ker O_X$, then reduce the stacked images
$Q\lambda$ of its coefficient-basis vectors. The reported image rank is
always the exact sampled-algebra quantity
$$
 \rho_X=\mathrm{rank}(Q|_{K_X})
       =\dim K_X-\dim\ker Q.
$$
It is **not** merely the outside-kernel dimension. Duplicates and actual
zero features can create many coefficient relations while adding no
localized functions. The inclusion $\ker Q\subseteq K_A\cap K_B$
holds algebraically for every supplied point. On a simultaneously
faithful evaluation the quotient is exactly
$W\cap\mathcal F(X)$ for $W=\mathrm{span}\{f_i\}$.

The full polynomial component $F$ is retained separately, with its rank
and kernel as diagnostics. Its kernel need not lie in an outside kernel
at an unfaithful point. Such a loss of information in $F$ alone is not
mistaken for a function relation: the stacked map retains the missing
outside components. The result records any full-only kernel vector with
nonzero stacked image as a diagnostic, not as a retry trigger. No source
claim equates a merely zero field value with a zero function.

For each nonzero localized-basis candidate, retain its original
coefficient vector, stacked evaluated image and its zero outside image.
Independence of nonzero sampled images proves actual functional
independence, but their claimed vanishing outside the support remains
conditional on faithfulness. A reported zero localized rank likewise
does not unconditionally prove that the true localized space is zero.

When the faithful ranks satisfy $\rho_A=0$ or $\rho_B=0$, the
untransported local menu obtains no new relation from $W\otimes W$;
its Gram acquisition can be skipped. A positive pair of ranks only
permits the next coefficient-first tensor intersection. It is not a
resolved target or a guaranteed defect decrease. In particular this
source makes **zero Gram and zero square-root calls**. Its frozen gate
compilations do make and charge modular-inverse calls. Localized basis
vectors may be dense in the original catalogue; their later Gram cost
must include the underlying descriptor pairs actually used.

Elimination needs $O(R^2(D+R))$ bit work with direct binary vectors and
provenance. Store basis rows, kernel vectors and final reduction
certificates rather than every intermediate XOR word. The retained
algebra certificate has $O(RD+R^2)$ bits up to index/metadata factors;
the separately retained GF/gate certificates can be much larger and are
charged independently. Input/column tests, zero reductions and diagnostic
kernel tests are part of the same meter.

## 5. Conditional probability contract

The catalogue, support intervals and all clipping recipes are fixed
before drawing the probe. Choose
$$
 D=2^{\lceil\log_2\max(2,h+3R+\lambda)\rceil},
 \qquad\lambda=\texttt{error_bits}\ge1,
$$
or exit on the declared field-dimension cap. For an ideal uniform point
in the acquired binary field, every full/outside function has generating
degree less than $K/2$. Their joint functional span has rank at most
$3R$. The existing binary-span root bound therefore makes simultaneous
faithfulness fail with probability less than $2^{3R+h-D}\le2^{-\lambda}$.
The five physical interval pieces do not require a five-family span
bound: the three actual requested functions per input descriptor are
the objects whose dependencies are used. Their exact evaluations are
assembled linearly from those pieces.

The public reproducible implementation uses one `Random(probe_seed)`
draw and records its point; the ideal-uniform error theorem is a stated
sampling premise, not a theorem about a fixed finite seed list. There
is no point retry. A clearly internal fixed-point entry is available
only for independent false-fingerprint controls, retaining the same
field degree/caps and explicitly disabling the probability claim.
Point-dependent helper caps abort the operation without rerouting.

Thus `complete` means the finite exact field/algebra computation
completed. Reported actual support ranks and the skip-Gram decision
carry the simultaneous-faithfulness condition. An outside restriction
with a nonzero fingerprint is unconditionally nonzero, but this alone
does not certify the entire localization rank. General visited-prefix
use needs the already stated ideal-path coupling and charges every
catalogue, clipping, helper, coefficient and failed-attempt cost.

## 6. Result and certificate interface

Both APIs return `status` in `complete`, `resource_limit`, `invalid`,
plus `reason`, full `caps`, selected `work`, `active_operation`,
`rejected_reservation` and `certificate`. Invalid cap dictionaries can
raise before entry. Only a complete lower-layer result has the final
`values` matrix. Its certificate retains `features`, `regions`,
`gate_calls`, `pieces`, `raw_requests`, `gf_stages`, `side_field`,
`raw_value_prefix`, `assemblies` and `probe_preflight` as their stages
are acquired. Required/rounded field degree and any externally supplied
point are validated before frozen gate helper entry; the public seeded
point is generated only after its deterministic catalogue clips exist.

The filter adds `certificate.local_filter`: `geometry`, `probe`,
`columns`, `eliminations`, `localizations` and `full_only_losses`.
`columns` has `full`, `outside_A`, `outside_B` and `stacked` lists.
Each completed elimination records original inputs, the highest-pivot
basis, kernel vectors and both input-basis and original-catalogue
coefficient provenance. A capped column can remain in state `reducing`;
completed bases/values in the certificate are diagnostic prefixes, not
a complete filter answer.

The complete filter returns `sampled_full_rank` (rank of $Q$),
`full_probe_rank` (rank of $F$), both kernel dimensions,
`localizations.A/B` with outside ranks/kernel dimensions, sampled
localized ranks and original-coefficient basis candidates, and
`skip_gram_if_jointly_faithful`. `full_only_loss_detected` reports
information lost by $F$ and retained by $Q$; it does not reroute or
reject a probe. No top-level filter answer is supplied after a later
resource exit, even if both localization certificate prefixes completed.
The internal `_local_filter_at_point` entry uses the same degree/caps
and marks `mode=test_supplied`, with no probability guarantee.

## 7. Planned independent checkpoint

The next checker must compare actual clipped physical masks and
polynomials on bounded small domains, and independently compute the
true coefficient kernels/localized function ranks from literal truth
columns. It must distinguish these from sampled-algebra results at an
injected unfaithful point. Explicit controls include repeated/zero
descriptors, touching/empty intervals, clipping across residue boundaries,
point zero/one, a false-zero localization observation, a full-only
collision repaired by the stacked map and a false outside-zero
candidate. It must retain paid helper and elimination prefixes at
predeclared early/late caps.

The public boundary catalogue and any wide controls are a later
separately reviewed finite recipe. Their measured observables are full
functional rank, outside-kernel dimensions, intersection-kernel
dimensions, the two localized ranks, skip-Gram status and all paid work.
No rank or success outcome is assumed before those calls. A subsequent
stage may install the actual product-zero/promise rows and measure
certified intersection gain for the first upper-child or annular targets;
that extension is explicitly outside this first source.

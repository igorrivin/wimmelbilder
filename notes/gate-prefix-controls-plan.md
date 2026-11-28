# Unexecuted gate-prefix controls

This is a separate proposed control protocol for `gate_prefix.py` and
`check_gate_prefix.py`. No preparation, declaration, producer or reference
call has run. Source and this plan remain reviewable; execution requires
parent review followed by a written source-bound declaration. No old
experiment is rerun and no factorization claim is made.

## Fixed families and order

The small phase has **1,431 calls**: 1,406 regular, 13 invalid/API controls
and 12 active resource controls. For each $h=3,4$, form every feature
$(h,a,r)$ with odd $1\le a<2^h$ and $0\le r<2^{h-1}$, in lexicographic
$(a,r)$ order. There are 16 and 64 features. For each feature, call the
descriptor API, mask compiler and membership at **every** canonical
physical residue, including even points. These contribute 80 descriptor,
80 compiler and 1,152 membership calls.

At every point of the explicit degree-four field, evaluate all features
in consecutive batches of at most 16. This is 80 GF calls. Independently
enumerate the original masks and evaluate their polynomials over
$\mathbb F_2[X]/(X^4+X^3+X^2+X+1)$ using separate arithmetic.
For $h=3$, compare the full 16-feature Gram matrix at every odd numerator.
For $h=4$, use the fixed eight features with translations one/three and
lengths zero, one, four/seven, again at every odd numerator. These 12
Gram calls compare every entry against literal inverse-graph enumeration.
Finally call the empty Gram and empty GF batch APIs. All requests and
fully expanded cap dictionaries are written into the future declaration.

The 13 invalid cases cover low/Boolean width, negative or nonintegral
length, even/zero translation, extra feature fields, nonintegral point,
out-of-field point, negative requested degree, even numerator, mixed
Gram widths and an unknown-cap dictionary. The first twelve return
`invalid`; the last raises `ValueError` before operation entry.

The 12 resource controls set, individually, width, input-bit, payload,
total-work, feature-count or root-helper-call caps to zero (or width two),
plus one-root-helper, zero-pair, zero/one-GF-call, three-GF-request and
zero-side-payload cases. Their trigger points follow the static source:
the one-helper control retains its completed inverse; the one-GF-call
control retains the first field and prepared side point; the side-payload
control retains the first field and an entered side ledger. No cap is
chosen from an observed run. All other limits remain the full defaults.

The separate large phase has **508 calls**, fixed before outcomes. For
each width $h=2048,4096$, use translations $1,3,-1$ and lengths
$0,1,M,2M-1,2M+1,2^{2h-1}+1$, where $M=2^{h-2}$. Each of these 36 features
gets one descriptor call, one compiler call and membership at twelve
fixed translated physical points. The seed points are
$0,1,2,3,5$, the three neighbors with offsets $-2,0,2$ of each of
$\lfloor K/3\rfloor,\lfloor2K/3\rfloor$, and $K-1$.
They are translated by the supplied $a$ modulo $K$; duplicates are retained
as declared calls. This is 504 calls. For each width, also acquire the
18-feature Gram at the two actual 2048/4096-bit odd numerators $K/2+3,K-3$.
No large GF evaluation is included in this first protocol.

## Independent answers and prefix audits

Small masks are reconstructed from the defining finite orbit sum,
using ordinary integer division/modulus and independent modular inverses.
The oracle does not call the descriptor compiler to obtain truth values.
It checks the compiled four-mask/guard expression at every source point,
all supplied field values and all selected inverse-graph Gram entries.

Large expected masks use a different exact description:
$F_0=0$, $F_1=e$, $F_M=\mathbf1_G$,
$F_{2M-1}=T_{3^{-1}}e$, and period reduction for the long encoded input.
For Gram entries, zero factors vanish, two cosets have even intersection,
and a seed against a compatible coset has the odd augmentation of $e$.
Two translated seeds use one involution root set and direct membership
in the seed's middle-third/coset mask. An independent exhaustive binary
root lift (at most eight candidate lifts per precision) acquires that
set, cached by target within each case. This does not reuse the producer's
three-prefix contraction or its optimized root helper.

All root-helper inverse/root answers, completed descriptor fields,
canonical carries and masks, cached half/full lifts, pair scales and
unreduced sums are replayed. The oracle independently powers three for
each half and full lift; it does not derive them by the cached-product
formula. Within each case, exact `(base,exponent,modulus)` power results
and `(width,target)` root sets are cached, with charged key lookup and
retained storage; the cache is cleared between cases. Small Gram endpoints include sums crossing $2M$, and the wide
recipes include explicit $2M-1,2M+1$ inputs and signed translations.
Completed local-prefix memberships and XORs
are checked even on resource exits. A partial prefix never supplies a
complete matrix. Completed small GF request values are independently
recomputed; this protocol checks those values and compiler combinations,
not every internal Euclidean rational-pair/jet equation already covered
by the frozen evaluator's separate controls. Source hashes preserve that
dependency boundary.

The checker records cumulative reference operations and conservative
integer/field bit-work, with its own live reference prefix on failure.
No fixed uniform-sampling or expected-success law is inferred from these
finite deterministic cases.

## Declared limits and failure policy

Every producer call gets the complete exported `DEFAULT_CAPS`, modified
only by its named cap recipe. Audit limits are $10^8$ operations,
$10^{18}$ selected bit work and one billion reserved reference bits per
phase. Producer selected work has a separate summed $10^{18}$ phase cap.
The fixed immutable packaging helper provides integer/float/container
validation, hashes and 32 MiB raw gzip chunks. A new archive subclass
changes only its explicit per-record bound to 64 MiB; the existing
256 MiB archive, $10^{16}$ selected packaging-work and JSON-container
limits remain in force. Metadata/decoder budgets remain separate.

The output paths are a fresh `gate-prefix-*` namespace. A metadata-only
preparation precedes declaration. The large phase requires the completed,
source-bound small summary and verifies every small compressed archive
binding. Producer caps in the declared large phase are retained and the
fixed suffix continues; unexpected statuses, audit failure or outer caps
stop the phase. There are no retries, cap increases, substitutions or
rescue runs. A failed audit attempts to archive the paid result within
the original remaining archive budget. If that cannot fit, a separately
bounded failure capsule preserves the exact case, all work, outcome
status, committed-prefix counts, partial archive locations and unattempted
suffix; it explicitly marks the full acquired certificate unavailable.
Finalization failures cannot leave a successful summary claim.

These controls concern exact masks and their acquired finite Gram family.
They do not show that any saved factor-prefix tensor lies in its span.

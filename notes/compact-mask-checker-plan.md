# Independent compact-mask evaluator: checker plan

This is the independent checker and fixed-control design for
[the evaluator API](compact-mask-evaluator-plan.md). No declaration,
producer invocation or numerical result is supplied here. Static review has
fixed the producer at SHA256
`4499837b88c56a05ae4cf934c5ba721c586c7276ff58252f00d22e97a3aae694`
and its implementation note at
`5cff06928999eeb0e020196232d79e349d93303ecdc2a8246d1f14a25656edea`.
The checker, this plan, all requests and all budgets must also be bound
before any arithmetic call. The checker does not import producer arithmetic
to obtain expected answers.

## 1. Mathematical review and independent constructions

The proposed weighted Euclidean identities, quotient extraction and
restricted-mask reduction are exact. In particular, integer floor
coefficients enter the binary field through parity. They are not field
elements represented by the integer's binary digits. For denominator
order $h$, the required numerator coefficient is $a_h$, including when
it is zero. There is no requirement that $h$ be the numerator's first
nonzero order.

The perturbation argument requires both input weights of a `G` request
to be nonzero and the field dimension to be at least two. The public API
enforces these requirements. Mask points zero and one have their separate
membership and integer-count paths. Signed affine parameters can be
normalized modulo the supplied positive modulus without changing the
indicator. The source exponent shift must still be retained: a source
interval beginning after zero evaluates to zero at point zero.

The checker uses three reference constructions, none of which calls the
weighted Euclidean evaluator:

1. **Small literal polynomials.** Over small fields, represent coefficients
   as binary lists and perform schoolbook convolution and monic reduction.
   Sum the original finite definitions of $G$ and each mask over all its
   indices. This checks singular and ordinary points by the same direct
   definition, without reconstructing the producer's rational recurrence.
2. **Independent field acquisition.** Rebuild each explicit $Q$-polynomial
   by homogeneous Horner evaluation. Starting from the monic leading
   coefficient, update $h\leftarrow(X^2+1)h+f_iX^{n-i}$ for descending
   $i$. Compare every retained field-construction stage. For dimensions
   $2,4,8,16,32$, independently check irreducibility using binary polynomial
   gcds and the finite Frobenius criterion. The general irreducibility
   theorem remains the ordinary proof in
   [explicit-binary-field-polynomials.md](explicit-binary-field-polynomials.md).
3. **Wide analytic references.** Use a separately implemented bit-polynomial
   Karatsuba product, polynomial long division and extended-Euclidean
   inversion. Ordinary and parity-progression sums use binary block
   concatenation, not weighted-floor recursion. The two arithmetic
   implementations must agree on their shared small domain before they
   serve as wide references. Every reference operation is separately
   charged.

The field degree is not the field cardinality. No large field, source
domain or residue group may be enumerated. The independent reference can
fail its own declared cap; that stops the trial rather than certifying an
unchecked answer.

## 2. Proposed exact small suite

Requests are kept as separate output coordinates. Within each field
family, concatenate the following lists in the stated order and split
them into fixed batches of at most 128 requests. Each batch has one field
construction and one cumulative producer budget. Repeated requests caused
by coincident small endpoints remain recorded; they are not removed after
observing results.

* **Degree two, fundamental requests:** every $n=0,\ldots,6$,
  $m=1,\ldots,4$, $a=0,\ldots,5$, $b=0,\ldots,4$, and every ordered
  nonzero pair $(X,Y)$ in the four-element field: 7,560 requests.
* **Degree two, mask requests:** $m\in\{1,2,3,4,5,8\}$; source intervals
  $[0,0),[0,m),[1,m+2),[m+1,2m+3)$; target intervals
  $[0,0),[0,m),[0,\lceil m/2\rceil),[\lfloor m/2\rfloor,m)$;
  slopes $-m-1,0,1,2,m+1$; offsets $-1,0,m+1$; and all four field
  points: 5,760 requests. This covers zero/one points, nonunit slopes,
  negative parameters and source extent different from the modulus.
* **Degree four, fundamental requests:** all 225 ordered nonzero weight
  pairs on the fixed eight integer tuples
  $(n,m,a,b)=(0,1,0,0),(1,1,0,7),(6,2,1,0),(7,2,1,0),
  (13,5,3,2),(17,8,5,7),(23,13,8,12),(34,21,13,20)$:
  1,800 requests.
* **Degree four, mask requests:** for each $m=3,5,8,13$, use source
  $[0,2m+1)$, target $[\lfloor m/3\rfloor,m-1)$, slope $m-1$ and
  offset $-m-1$; also the four edge descriptors obtained from these by
  replacing the source by $[1,1)$. Evaluate all sixteen points:
  128 requests.
* **Degree eight:** the three tuples
  $(55,34,21,33),(89,55,34,54),(144,89,55,88)$ with weight pairs
  $(1,1),(1,2),(2,1),(2,3)$: twelve requests. These provide fixed longer
  Euclidean chains, with literal expected values still bounded by 144
  summands.

These are 15,260 requested values in 122 regular batches. Seven additional
empty-request batches use required degrees $0,1,2,3,5,9,17$, checking field
rounding and construction without a value request. There are therefore
129 proposed regular small batches, before the separate cap controls.

Each complete request must match its direct value, and every integer chain
frame must satisfy the original Euclidean identities. The checker will
inspect path labels and assert that the predeclared singular examples
actually exercise the intended fallback, according to the reviewed source's
path convention. It will check all numerator coefficients below the saved
denominator order, the nonzero coefficient at that order, and the extracted
field quotient. This transcript replay is additional to the independent
literal value check.

The small suite is fixed before execution. A missing intended branch is
reported; it does not authorize searching for a replacement request in the
same declaration.

## 3. Two actual-width analytic batches

For each modular precision $k=2048,4096$, set $M=2^k$, $H=M/2$,
$s=2^{k-2}$, and request field degree $k+128$. The constructed degrees
are respectively 4096 and 8192. Use the twelve requests below in one
cumulative batch per width, in this order. Field points are the fixed
polynomial-basis values $0,1,2,3$, not random samples.

| Request | Source / target or fundamental parameters | Point / weights |
| --- | --- | --- |
| Mask 1 | source $[0,M)$, target $[0,M/4)$, slope $H+1$, offset $0$ | $2$ |
| Mask 2 | source $[M/8,7M/8)$, target $[M/4,3M/4)$, slope $H+1$, offset $0$ | $3$ |
| Mask 3 | source $[M/16,15M/16)$, target $[M/4,3M/4+1)$, slope $-(H+1)$, offset $H+3$ | $2$ |
| Mask 4 | source $[0,M)$, target $[0,M/4+1)$, slope $3$, offset $1$ | $2$ |
| Mask 5 | source $[1,M-1)$, target $[M/8,3M/8)$, slope $3$, offset $1$ | $3$ |
| Mask 6 | source $[1,M-1)$, target $[M/4,3M/4)$, slope $H+1$, offset $1$ | $0$ |
| Mask 7 | same descriptor as Mask 6 | $1$ |
| $G$ 8 | $(n,m,a,b)=(2s,2,1,0)$ | $(1,2)$ |
| $G$ 9 | $(2s+1,2,1,0)$ | $(1,2)$ |
| $G$ 10 | $(M-2,5,3,1)$ | $(1,1)$ |
| $G$ 11 | $(M-1,5,3,1)$ | $(1,1)$ |
| $G$ 12 | $(M-1,7,4,2)$ | $(1,1)$ |

For masks with slope $\pm(H+1)$, split by the parity $p$ of the source
index. The modular image becomes $\pm x+b+Hp$. Pulling a target interval
back under either translation or reflected translation gives at most two
cyclic pieces; intersect with the source and its parity progression.
Their generating sums are acquired by geometric concatenation. This is a
constant-piece reference despite exponentially many ordinary alternating
bands in the unsplit mask. For a reflected interval, retain the integer
endpoint adjustment: $L\le t-x<U$ means $t-U+1\le x<t-L+1$.

For the slope-three requests, independently derive the at-most-three
clipped bands from $qM+L\le3x+1<qM+U$, $q=0,1,2$, then sum ordinary
geometric polynomials. Mask 6 is zero because its source excludes index
zero. Mask 7 uses the parity of the independently acquired progression
counts. Fundamental requests 8 and 9 have exact values zero and $\lambda^s$
respectively, where $\lambda$ is the polynomial-basis element encoded by
the integer `2`, not the prime-field image of that integer. This follows
by paired consecutive exponents. For the
last three requests, $G(\cdots;1,1)$ is simply the parity of $n$.

All field/reference work is paid. In particular the schoolbook producer's
8192-dimensional inversions can be expensive; these are bounded attempts,
not a promise that both batches finish. A cap preserves its field and
request prefix, omits the final batch value list, and is not rescued by
changing the degree, point, request order or budget.

## 4. Source contract, caps and failures

The API is `evaluate_batch(required_degree, requests,
caps=None)`. The coordinated request keys are `kind,n,m,a,b,X,Y` for `G`,
and `kind,L0,U0,modulus,slope,offset,L1,U1,point` for a mask. The
result schema is `compact-mask-evaluator-v1`, with field records
`required_degree,degree,modulus,polynomials`; certificate lists
`requests,chains,evaluations`; and explicit `work,caps,stage,active_request,
active_operation`. A complete result adds `values`; a resource result does
not. A `G` evaluation records its chain reference, initial weights, scalar
singular index or final pair, and, when used, the jet's $L,h$ and complete
final numerator/denominator arrays. Partial acquisition and commit boundaries
are checked against the frozen implementation. Every requested coordinate
remains distinct. The replay checks the retained integer chains, independent
field operations and complete request values; it also checks the logical
ledger bounds and state/count consistency. It does not independently
reconstruct every internal producer operation counter.

The fixed producer defaults, still awaiting an executable declaration, are:
field degree at most 8192, input integer widths
16,384, intermediate widths 65,536, 256 requests, 100,000 cumulative
Euclidean frames, jet order 8192, one million field operations, one million
series products, sixteen million live coefficients, $2\times10^9$
certificate bits, $4\times10^9$ total logical payload bits and $10^{18}$
selected bit-work units. This checker plan uses at most 128 requests per
small batch. Coefficient-count and bit-payload guards both apply before
jet allocation: a permitted order does not authorize allocating its worst
possible table. No ordinary scalar work is erased by fallback. Any changed
pre-execution proposal must be visible in the final declaration; none may
change after results.

The independent checker has $10^{18}$ selected bit-work units,
$10^9$ reference operations, $2\times10^7$ literal iterations and
$4\times10^9$ logical reservation bits per batch. Its integer-width bound
is 65,536, literal-length bound 256, field-degree bound 8192 and retained
certificate-item bound one million. The cumulative phase audit bound is
$10^{20}$ selected bit-work units. The 30-minute small-suite guard is checked
between calls, not a promise to interrupt a current arithmetic call.
Archives have a 512 MiB decoded per-batch cap and a 4 GiB phase cap;
metadata has a 16 MiB cap, with separate 4 MiB failure capsules. JSON bounds
are 65,536 integer bits, twenty million objects, depth 128, 16,384 characters
per string and $10^{18}$ packaging bit-work units. These are logical
payload and selected-operation accounts, not a claim to measure process RSS
or every host-language instruction.

There are exactly twenty separate small cap controls. Twelve set each
producer cap in turn to zero on the same four-request descriptor. The
remaining eight are fixed as follows; all unspecified caps keep their
defaults.

| Control | Fixed override and input | Required retained boundary |
| --- | --- | --- |
| Rounded field | required degree 3, empty batch, field dimension 3 | validation |
| Field prefix | required degree 9, empty batch, certificate bits 33,282 | field construction after the degree-two record |
| Chain prefix | four-request descriptor, cumulative frames 1 | incomplete chain acquisition |
| Scalar arithmetic | $G(34,21,13,20;2,3)$, field operations 1 | scalar weights |
| Jet order | $G(7,2,1,0;1,2)$, jet order 1 | jet preflight |
| Jet arena | the same request, live coefficients 1 | jet preflight |
| Jet arithmetic | the same request, series products 1 | jet weights |
| Final output | required degree 2, empty batch, bit work 4,245,508 | output materialization |

The four-request descriptor, in order, is $G(0,3,1,0;1,1)$,
$G(34,21,13,20;2,3)$, $G(7,2,1,0;1,2)$ and the mask with source
$[0,9)$, modulus 8, slope $-3$, offset $-1$, target $[1,7)$ and point 2.
Cap controls requesting degree three construct degree four when permitted.
The final-output bound is derived directly from the frozen source:
`32768 + (2+128) + 256 + 64*(2+65536+256) + (2+512) + 1024`.
It pays for all preceding empty-batch work and rejects the next 1024-unit
charge. No cap was selected by running the target and inspecting its work.
Thus the small phase has 149 calls: 129 regular batches and twenty cap
batches. The regular batches must complete; each cap batch must retain its
declared resource exit. The two wide calls are a separate later phase and
may cap without invalidating the checked retained prefix.

Hash bindings must cover the producer, checker, every arithmetic dependency,
the proof/design notes, exact request lists, budgets and reference recipes.
The checker is `code/check_compact_mask_evaluator.py`. Its declaration path
is `code/results/compact-mask-evaluator-declaration.json`; summaries and
progress files use `compact-mask-evaluator-small` or
`compact-mask-evaluator-large`, and their corresponding artifact directories
store `batch-NNNN.json.gz`. The `declare` command only constructs and binds
descriptors. The `small --execute` and `large --execute` commands require
unchanged source/specification bindings; large additionally requires the
successful small summary. No command has been invoked at the time of this
plan. Fresh artifact paths are checked before any producer call. There is
one call per declared batch and no retries. An expected producer cap
continues to the next predeclared batch; a checker or archival failure stops
the remaining list. All paid prefix work and the unattempted range remain
explicit.

The bounded JSON/hash/gzip routines are reused from the frozen
`check_cell_union_alignment_v2.py` at SHA256
`12b3e058eac9a66a7420a970c27b757b1b8933c30958febc00fcb46d8b59b458`;
its earlier mathematical oracle is not used. Finite timing floats have an
explicit fixed conversion charge. The invocation temporarily sets Python's
decimal conversion limit to 20,000 digits and restores the prior setting.
Every integer is width-checked before conversion, with a conservative
squared-width conversion charge for both serialization passes. A
serialization-only smoke check covers progress/failure metadata, a
65,536-bit integer, and rejection of nonfinite floats before declaration.
Hashing uses a bounded buffer, and metadata/artifact emission counters
retain partial progress. A failure capsule carries the small producer
status/reason/stage/active-operation descriptor, completed certificate counts,
work ledgers and existing artifact bindings without copying the full
certificate. Final singular-coverage and summary-writing failures have a
separate bounded capsule binding all completed batches through the progress
file. No producer or reference arithmetic is invoked by the smoke check.

## 5. Meaning of a pass

A pass would establish exact implementation of the stated compact-mask
and fundamental weighted-polynomial evaluations on the declared controls,
including singular points and paid fallback. It would support later
identity-testing experiments with a separately stated fixed-family sampling
law. It would not itself perform such a random test, certify a sampled zero
identity, establish reflection invariance, count a general inverse-kernel
rectangle, or factor a large integer.

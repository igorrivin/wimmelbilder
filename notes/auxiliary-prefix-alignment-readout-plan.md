# Auxiliary-partition prefix readout: source contract

This is the contract for the new pure module
[`auxiliary_prefix_alignment_readout.py`](../code/auxiliary_prefix_alignment_readout.py):

```python
readout_auxiliary_prefix(
    N, retained_cuts, target_cut, auxiliary_endpoints=(),
    excluded_labels=0, class_h=None, caps=None)
```

It subclasses the immutable retained-cut readout. All executed source,
helpers, checks and artifacts remain unchanged. This document authorizes no
producer, helper, arithmetic-reference or numerical call. Source review,
an independent checker and a fixed declaration precede any such execution.

## Inputs and promises

`N` is an actual odd integer at least 15. As in the inherited core, put
$n=\mathrm{bitlength}(N)$, $K=2^n$, $P=K/2$ and $S=\lfloor\sqrt N\rfloor$.
The global semantic premise is $N=pq$ for distinct odd primes $p<q$.
The core does not acquire that premise.

With `class_h=None`, the source domain and safe annuli are exactly the
global retained-cut geometry. With an actual integer `class_h=h`, require
$h\ge1$ and $2^h\le S$. The source domain is instead

$$
 A_h=[2^h,\min(2^{h+1}-1,S)].
$$

The count-one row in this mode needs the **additional supplied promise**
$p\in A_h$. The request records that conditional scope. No result, including
`complete` or a contradiction, certifies a false class empty. A caller
searching classes must bound and pay every attempted class, including false
ones, and may accept a factor only after directly verifying
$1<d<N$ and $d\mid N$. This pure core does not return a factor or implement
a class selector. A shape-valid class with an empty odd mask is retained;
its impossible count-one premise may produce an inherited inconsistency.

`retained_cuts` and `auxiliary_endpoints` are concrete lists or tuples,
never arbitrary iterables. Their lengths are guarded before traversal or
copying. Integers must be actual integers, not Booleans. Retained cuts and
`target_cut` lie in $[2,S+1]$ in both modes. Class mode splits only at cuts
inside its class; other validated source cuts are retained in the request
but do not enlarge that domain. An outside-class target is the all-source
or empty-source safe query. The target cut is always included among the
source refinement cuts. Duplicates and arbitrary input order are accepted
and paid before deterministic deduplication/sorting.

Auxiliary endpoints are **physical integer boundaries** in $[0,K]$.
Boundary $b$ induces the odd-index cut $\lfloor b/2\rfloor$. The validated
raw prefix, normalized physical endpoints, and normalized odd-index cuts
are retained separately; adjacent physical boundaries can induce the same
odd-index cut. Both 0 and $K$ are allowed and already present as domain
endpoints.

`excluded_labels` is the inherited nonnegative bit mask on the **new safe
source-label list**, before any auxiliary refinement. Its bit length must
not exceed that list's size $q$. Each set bit supplies an externally
certified original-valued zero premise. The core validates the shape, not
the premise's truth or provenance. Auxiliary cuts never renumber or split
these labels. Unconditioned A/B/C results and exclusion-conditioned semantic
results remain separate, as in the retained-cut contract.

## Exact geometry and unchanged query labels

In global mode refine the original dyadic annuli at the supplied source
cuts. In class mode refine the single specified dyadic class. Keep all
nonempty physical source intervals, including empty odd masks. For every
such original label $A_i=[l_i,r_i]$, acquire

$$
 B_i=[\lceil N/r_i\rceil,\lfloor N/l_i\rfloor],\qquad
 D_i=\mathbf1_{A_i}\otimes\mathbf1_{B_i}.
$$

The initial target span uses the chosen source domain's two reciprocal
endpoints. Its subdivision retains every window endpoint, including empty
windows. Before inserting auxiliary cuts the certificate retains the
complete source/window lists, $q$, and the base odd-index partition.

The final full partition includes all source/window endpoints, all auxiliary
odd-index cuts, and $0,1,P$. Explicitly including 1 preserves the public
singleton $\{1\}$ in class mode, where the source lower boundary need not
be 2. The final partition contains all gaps and outside cells. It is acquired
before the full-cell and tensor-variable caps are checked.

An auxiliary endpoint inside $A_i$ or $B_i$ changes that mask's cell-union
incidence; it does not create new original labels. The certificate exposes
both the base and final partitions, unchanged before/after auxiliary label
counts, source and target cell-union mappings, and original safe windows.
The target remains exactly

$$
 w_i=[l_i\ge\mathrm{target\_cut}],\qquad Q=\sum_i w_iD_i.
$$

Its full coefficient vector is acquired from these whole tensors, not from
an unsafe broad rectangle. Original-valued constants, point corrections and
the weighted-target cursor are inherited without alteration.

## Reused complete algebra and partial outcomes

The new subclass replaces geometry and result scope only. It reuses the
retained baseline, safe target, point correction, proof DAG, complete
endpoint catalogue, sparse components, deterministic separator, relation
and one-hot readout, and retained-semantic intersection. The inherited
baseline accepts cell-union source/window legs; it does not assume they
remain single cells. All full-cell range zeros, margins, ordinary roots and
symmetry are acquired on the **final** partition. Every singleton final cell
is a public point. All alignment graphs use that same full partition before
point projection.

Menu A is the baseline, B adds its fixed point stars, and C is complete
alignment. A/B/C retain their full local relation/value spaces and original
one-hot candidates. Additional old zero premises are applied afterward in
`retained_semantics`; its candidate mass and semantic target are conditional
on those premises. This does not claim an additional augmented linear rank.
Class mode's count-one assumption applies to all these semantic conclusions.

The schema is `auxiliary-prefix-alignment-readout-v1`. The `cut_input` prefix
has validation/normalization state, raw validated source and auxiliary lists,
their normalized lists, target and exclusion fields, mode, class and source
domain. `geometry` records source, windows, base/final partition and incidence
stages. Request scope and explicit caller obligations remain visible on
failure. A resource or invalid outcome omits top-level final answers while
retaining all already acquired certificates and completed nested children.
An all-excluded mask or impossible count-one consequences use the inherited
inconsistency statuses. Bad cap dictionaries raise before producer entry.

## Caps, work and practical width scope

All retained-core caps remain, including `max_retained_cuts=4096`.
The only new cap is `max_auxiliary_endpoints=4096`. Both lengths are guarded
before input copying. Every integer token has a width guard; comparisons
and validations charge actual admitted token widths. The class exponent is
range-checked against the input width before either power of two is formed.
Normalization, square root, endpoint divisions and all allocations are paid.

Let $d$ and $a$ be the two raw list lengths. In global mode the source-list
bound is $q=O(n+d)$; in class mode it is $q=O(1+d)$, counting only effective
refinements but still paying all raw input validation. In both modes
$E=O(q+a+1)$. Geometry storage depends on actual/source-bound list sizes and
integer widths, rather than reserving a width-squared source-list arena in
class mode. A constant-size class request therefore has constant $q,E$ at
2048/4096-bit width. This is a construction bound, not a claim that a future
numerical case has completed within its caps.

Pre-tensor reservations cover the retained input lists, source/window/target
lists, base/final cut sets and sorting scratch. Once actual $q,E$ are known,
incidence reservations and work use their product; auxiliary splits are not
charged using an obsolete source-cell bound. The inherited row and separator
costs use actual $E^2$ coordinates and original $q$. Selected counters and
reservations remain the explicit ledger of this implementation, not measured
native bit operations. Serialization and independent checking are separate
future driver costs.

This is a new interface and family declaration. It does not retrospectively
change any executed retained-cut experiment, prove a useful class/gain law,
or implement the prospective sparse moment algorithm. No work executes at
import; there is no randomness, file I/O or adaptive loop in the producer.

# Retained-cut complete-alignment readout

This is the proposed source-only contract for a **new** pure module,
`code/retained_prefix_alignment_readout.py`, with API

```python
readout_retained_prefix(
    N, retained_cuts, target_cut, excluded_labels=0, caps=None)
```

It supports one exact acquisition at a supplied public refinement of the
safe source annuli. It does not implement the rank sampler, an adaptive
driver, automatic proof transport, or a readable-cut probability law.
The [central candidate-cut policy](central-candidate-cut-policy.md)
specifies how a separately bounded caller may choose these inputs.
No arithmetic, helper, preparation, declaration or producer call is
authorized by this document. All executed dependencies remain immutable.

## 1. Inputs and the conditional premises

The ordinary input contract is an odd integer $N\ge15$. As in the frozen
first-prefix core, semantic values that use the count-one row require
the supplied premise $N=pq$ for distinct odd primes $p<q$. The core
does not factor $N$ or acquire that premise. Set

$$
n=\mathrm{bitlength}(N),\qquad K=2^n>N,
\qquad P=K/2,\qquad S=\lfloor\sqrt N\rfloor.
$$

`retained_cuts` must be a bounded concrete list or tuple of physical
integer cuts, each in $[2,S+1]$. Iterators and arbitrary iterable objects
are not accepted. Duplicates and arbitrary order are allowed; the core
retains the validated input and acquires a sorted distinct cut list.
`target_cut` is another physical integer in $[2,S+1]$ and is always
included in that refinement. The endpoint cases give the all-source
and empty-source queries; an actual central candidate cut is internal.
Integers must be actual integers, not Booleans. All token widths,
comparisons, normalization, divisions, storage and sorting are charged.

`excluded_labels` is a nonnegative integer bit mask on the **new refined
original source list**, not on full-partition cells or old source labels.
Its bit length must be at most the acquired number $q$ of source labels.
The caller is responsible for translating old certified exclusions into
these new labels using retained source boundaries. Each set bit supplies
the additional original-valued premise $\kappa_N(D_i)=0$. This source
checks the mask's shape and records those premises; it does not establish
their earlier proof or accept an unverified exclusion as unconditional
arithmetic information. The default zero mask adds no premise.

The result keeps the unconditioned menu and the exclusion-conditioned
semantic conclusions separate. In particular, it never treats an
excluded original row as a projected equation with a zero right-hand
side: its point correction may be nonzero.

## 2. Safe retained geometry and the exact target tensor

Start from the safe annuli
$[2^j,\min(2^{j+1}-1,S)]$. Split each at every distinct supplied or target
cut inside it. Retain nonempty physical integer intervals even if their
odd mask is empty. The resulting source intervals $A_i=[l_i,r_i]$ form
the deterministic original-obligation list, in increasing order. Define

$$
B_i=[\lceil N/r_i\rceil,\lfloor N/l_i\rfloor],
\qquad D_i=\mathbf1_{A_i}\otimes\mathbf1_{B_i}.
$$

As before, every source interval stays inside one safe annulus, the
original-valued counts are one-hot under the supplied semiprime premise,
and their sum is one. Empty odd masks and empty windows are retained as
zero obligations. All window cuts, including empty-window cuts, remain
in the common geometry. The original target interval is subdivided by
all those cuts; adding all source and target odd-index cuts and $0,P$
gives one **full** partition, including gaps and the outside region.

With target cut $c$, the query is explicitly

$$
w_i=[l_i\ge c],\qquad Q_c=\sum_i w_iD_i.
$$

It is a binary sum of the actual safe tensors. There is no claim that
it is an unsafe broad rectangle or that such a rectangle differs only
by known zeros. Its certificate retains the incidence vector $w$, every
original $D_i$, and the acquired full coefficient vector of this sum.
The inherited certificate name `upper` denotes this weighted safe query
in the new schema. Its `difference` is zero and `zero_rows` is empty
because its defining coefficient equality is exact.

The retained cuts are sufficient to retain earlier geometry: splitting
a source interval preserves its two outer cofactor cuts, adding at most
the two new cuts $\lceil N/(c-1)\rceil$ and $\lfloor N/c\rfloor+1$.
Rebuilding from all retained source cuts therefore does not discard an
earlier window endpoint. It does rebuild and pay for its representations;
there is no implementation claim of free persistent reuse.

## 3. Frozen algebra, new geometry, separate semantic retention

The implementation may subclass the frozen
[`Readout`](../code/prefix_alignment_readout.py), without monkeypatching
or modifying that source. Geometry and baseline construction are new.
They preserve all inherited invariants and attach their mutable prefix
before acquisition and guards. The baseline changes only the exact
weighted-safe target construction; it retains all full-cell range zeros,
original zero maps, margins, ordinary root diagonals/symmetry and the
annular promise. The point set is still all singleton cells of the
**full new partition**.

The frozen point correction, row/proof DAG, endpoint catalogue, sparse
child integration, component buckets, dual separator and menu reduction
algorithms are reused. Components are acquired on the full partition
before point projection. Menu A is the baseline; B adds the fixed point
stars; C is complete all-scale alignment on that same partition.
Their returned relation/value spaces, linear query results and ordinary
one-hot candidates use only the unconditioned declared menus.

After all three complete acquisitions, a separate `retained_semantics`
record intersects each menu's one-hot candidate set with the complement
of `excluded_labels`. It retains the removed indices and the supplied
unit-zero premise associated with each removal. For each nonempty
intersection $J'$ it computes the exact candidate odd-point mass

$$
M'=\sum_{i\in J'}
 \left(\left\lfloor\frac{r_i+1}{2}\right\rfloor
             -\left\lfloor\frac{l_i}{2}\right\rfloor\right),
$$

and returns a semantic query value precisely when $w$ is constant on
$J'$. The all-local-query semantic dimension is $q-|J'|+1$. An empty
intersection gives `inconsistent_semiprime_premise`, with the conflicting
supplied exclusions and already acquired menu retained. No parity answer
is invented on that path.

The inherited `menus[A/B/C]` fields remain **unconditioned**. The new
conditioned semantic dimension is not an augmented linear-relation rank.
Although the exact linear augmentation would be $L+E$ for the supplied
excluded-coordinate span $E$, this minimal implementation does not
perform or claim that additional linear reduction. Candidate intersection
is sufficient for the actual central-policy mass transition. It changes
neither the all-scale menu nor its acquisition trace.

The caller can intersect newly returned candidate intervals across
attempts, preserve their proofs and supply the corresponding new-label
exclusions next time. That history/proof mapping is outside this pure
call. A resource exit supplies no completed retained-semantic conclusion;
completed unconditioned certificates and any semantic prefix remain
available with their exact stages and original constants.

## 4. Bounded implementation and certificate scope

The new schema is `retained-prefix-alignment-readout-v1`. Its result binds
the frozen parent and sparse-helper source dependencies through a future
independent declaration. It exposes the input cut prefix, normalized
cuts, target incidence, original source/window geometry, supplied
exclusion mask, A/B/C certificates and separate retained-semantic prefix.
Final top-level menu/semantic results are omitted on resource or failure
outcomes, as in the parent. Bad cap dictionaries still raise before entry.

All parent caps remain. One additional named cap, `max_retained_cuts`,
defaults to 4096 and applies before input-list traversal or copying.
`max_source_cells` applies to the refined source list, not the old annuli.
Each input token also satisfies `max_input_bits`; `excluded_labels` is
checked against $q$ before tensor or helper acquisition. Input prefixes
and normalization scratch receive explicit reservations. The geometry
arena grows with both bit width and input-cut count, rather than using
the parent's width-only arena. Its full source/windows/cut prefix is
retained before `max_cells` and `max_variables` can stop acquisition.

For $d$ supplied cuts, $q=O(n+d)$ and $E=O(n+d)$; duplicate input
validation and normalization still cost at least their input size.
The no-preflight sparse graph bound and deterministic target-separation
bound of the parent continue with these actual $E,q$. New work includes
input acquisition, safe refinement, weighted target construction and
three bounded semantic intersections/mass sums. Every integer operation,
sort, tensor bit vector and temporary allocation has a charged bound;
serialization and independent verification belong to the future driver.

The new pure source performs no randomness, file I/O or numerical work
at import. It does not turn a supplied candidate exclusion into a proved
one, provide a conditional readable-cut probability, or infer an expected
factorization bound from a complete finite acquisition. Independent
literal geometry, all-unit relation/value, inherited-exclusion and capped
prefix controls require a separately reviewed, fixed protocol before any
producer or reference execution.

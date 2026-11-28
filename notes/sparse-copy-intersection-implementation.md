# Sparse copy-intersection implementation contract

`code/sparse_copy_intersection.py` is a new, initially unexecuted pure core for
the algorithm in
[Sparse exact acquisition of translated-copy intersections](sparse-copy-component-acquisition.md).
The initial preparation consists of source review and syntax compilation only.
It contains no command-line runner, numerical fixtures, declaration, field
fingerprints, interval-count preflight, or dense incidence matrix. An
independent checker and a frozen declaration must precede numerical calls.

## 1. Input and exact output

The API is

```python
acquire_copy_intersection(bits, odd_index_atoms, left_scale, right_scale,
                          caps=None)
```

Here `bits=n>=1` is itself an integer of at most 64 bits, $K=2^n$,
$P=K/2$, and each atom is a nonempty half-open
odd-index interval $[l_i,u_i)\subseteq[0,P)$. The list is ordered and
disjoint. Adjacent atoms remain distinct. The physical odd set of an atom is
$\{2j+1:l_i\le j<u_i\}$. Both supplied scales are odd integers; signed and
noncanonical inputs are accepted within the width caps, normalized modulo
$K$, and retained with their original values. The caller owns any construction
of these atoms from $N$, prefixes, annuli, or cofactor windows.

For $U_0$ the binary span of the original atom indicators, a complete result
acquires a disjoint-support basis of

$$
                         T_aU_0\cap T_bU_0.
$$

The basis is stored once in `certificate.components`. A component has
`left_atoms` and `right_atoms`, lists of original atom labels, and certifies
that the corresponding scaled unions are equal. `intersection_dimension`
is their number. No mask elements are enumerated. Empty atom input returns
the zero-dimensional intersection after the ordinary validation and scale
normalization costs; the implementation does not bypass these costs.

The schema is `sparse-copy-intersection-v1`. The statuses are `complete`,
`resource_limit`, `invalid_input`, and `error`. Only `complete` includes
`intersection_dimension` and `all_vertices_classified`. Invalid cap
dictionaries are API errors and raise `ValueError` before creating an
invocation. Input validation uses exact built-in types; it does not invoke
user-defined integer, sequence, or comparison methods.

## 2. Actual sparse comparison and component state

The normalization retains

$$
 \beta=b^{-1}a\pmod K,\qquad c=(\beta-1)/2,
 \qquad \beta^{-1}\pmod K.
$$

Two calls to the immutable
[`inverse_odd_mod_power_two`](../code/inverse_involution_parity.py)
acquire the inverse of $b$ and then of $\beta$. They are the only helper
calls. The current core never calls `carry_interval_counts`.

For the selected group, let $A$ and $B$ be its original left and right atom
unions. The comparison is the integer polynomial

$$
 F=(1-X^\beta)(1-X)B-X^c(1-X)(1-X^\beta)A(X^\beta)
      =(1-X)(1-X^\beta)\bigl(B-X^cA(X^\beta)\bigr)
       \pmod{X^P-1}.
$$

For a left interval $[l,u)$, the implementation appends exponents and signed
weights

$$
 (c+\beta l,-1),\ (c+\beta u,+1),\
 (c+\beta l+1,+1),\ (c+\beta u+1,-1).
$$

For a right interval it appends

$$
 (l,+1),\ (u,-1),\ (l+\beta,-1),\ (u+\beta,+1).
$$

All exponents are reduced modulo $P$. The source expression is the factored
formula above; in particular the second displayed factor acts on the
boundary of $A(X^\beta)$, rather than introducing an extra difference.
Each atom contributes exactly four raw terms, including terms that later
cancel. Sorting and grouping use signed **integer** coefficients. No parity
reduction is applied to this equality test.

A first nonzero grouped coefficient at $v$ produces probes at
$v,v-1,v-\beta,v-1-\beta$. If every grouped coefficient vanishes, the
integer mixed-difference theorem makes the membership difference constant,
and the single probe at zero decides equality. The probe's left index is
computed by the actual physical formula

$$
 j_A=\frac{\bigl(\beta^{-1}(2v+1)\bmod K\bigr)-1}{2}.
$$

Binary searches in the immutable atom list, followed by disjoint-set root
lookups, compute the two selected-group membership bits. A nonzero
difference supplies the actual physical crossing point
$b(2v+1)\bmod K$ and its endpoint labels. The four-point test also handles
$P=1$ and full-domain unions through the constant test.

Ordinary vertices are numbered $0,\ldots,r-1$ on the left and
$r,\ldots,2r-1$ on the right. The forced sink is $2r$. It records forced
value zero, and is not asserted to be one connected graph component.
Unforced groups are connected by their retained actual witness edges.
Exact equality seals an entire connected component of the full overlap
graph, so a later crossing witness cannot enter it.

A heap selects the smallest active group, breaking ties by its minimum
vertex. Non-OUT merging uses union by size with a deterministic tie rule.
Each group's member list is a linked list; merging concatenates two lists
in constant many writes. It never copies the larger group's members.
Lookups use union by size without path compression, so their depth is
logarithmic. The heap arena includes initial entries, every possible merge
entry, and stale entries; stale pops have their own charged counter.

## 3. Certificates and atomic resource prefixes

`certificate.input` stores the validated atom prefix and the original scale
inputs. `certificate.normalization` stores completed normalization and
inverse results. `certificate.history` stores only committed component
events. Every event includes its selected root, size and minimum label,
boundary-processing counters, the first nonzero coefficient if present,
completed membership probes, and its merge, force or seal decision.

An independent verifier can reconstruct all selected members from the
history, recompute their signed boundary terms, verify the minimum-active
choice, and check every actual edge and seal. Raw boundary arrays need not
be retained: they are deterministically reconstructed from these inputs
and events. Sealed component lists are retained once; successful history
records refer to their component ID.

`pending` retains an incomplete comparison. It can include a completed
mathematical decision whose final commit charge failed. In particular
`pending.prepared_component` retains already acquired left/right member
lists when a seal was prepared before the commit limit. On commit that
same object is transferred to `certificate.components`; the pending
reference is cleared. It is not copied.

There is no cap check between beginning a component commit and recording
its event. All required logical memory, output-list acquisition and
bookkeeping charges are checked first. `comparisons_entered`,
`comparisons_completed` and `committed_events` distinguish work started,
an equality/witness decision obtained, and a state transition committed.
Membership and helper calls likewise have entered/completed counters.
`active_operation` identifies work interrupted before its next retained
record. A cap during finalization still omits all final-answer fields,
even if all component events have already committed.

Resource prefixes are reconstructible certificates, not a promise of
resumption. An `invalid_input` result retains its admitted validation work.
An internal arithmetic/assertion/allocation `error` is a failure diagnostic,
not a valid final intersection or a promise that an unexpectedly interrupted
Python allocation completed atomically. Such errors must remain failed
outcomes in a future driver; none authorizes a retry or changed cap.

## 4. Caps and accounting

The defaults are public in `DEFAULT_CAPS`:

| Cap | Default |
|---|---:|
| word / input / intermediate bit width | 8,192 / 16,384 / 65,536 |
| atoms | 16,384 |
| comparisons / history events | 32,768 / 32,768 |
| raw terms in one comparison / total raw terms | 131,072 / 8,388,608 |
| selected atom visits | 2,097,152 |
| heap pops / membership queries | 131,072 / 131,072 |
| output components | 16,384 |
| logical payload / certificate bits | 536,870,912 / 268,435,456 |
| charged bit work | $10^{18}$ |

All overrides must be nonnegative integers of at most 64 bits under known
keys. Width guards precede modulus construction and arithmetic with a
supplied wide integer. Signed input widths use `int.bit_length()` directly,
without first allocating an absolute-value copy. Validation comparisons
charge the actual supplied endpoint widths, including inputs later rejected
as outside the domain.
The width parameter's own 64-bit encoding bound is checked before a word-cap
diagnostic can retain it; arbitrarily large cap overrides cannot enlarge
the fixed diagnostic header by placing a huge `bits` value in `requested`.

`charged_bit_work` is a conservative logical schoolbook charge, not CPU
time or an interpreter instruction count. Operation-class counters sum to
it. A rejected precharge is retained, together with `rejected`, and its
corresponding operation is not executed. Thus this counter can exceed its
limit by the final rejected charge. The separate counters for visits,
completed calls and committed events identify work actually reached.

The immutable Newton helper is prepaid at $128(n+1)^2$ per call before
entry. Its descriptive helper ledger is retained without adding it a
second time to `charged_bit_work`. The arithmetic workspace bounds its
temporaries by $4(n+1)+16$ bits; the public intermediate-width cap also
guards supplied input widths. The scope is the inspected frozen helper,
not an arbitrary implementation substituted under the same function name.
A numerical declaration must bind this source dependency.

Logical storage includes normalized input/certificate data, runtime arrays
and member links, a conservative heap capacity, arithmetic workspace,
comparison/sorting scratch, pending records and output lists. It is an
explicit bit-accounting convention, not a Python RSS estimate. Scratch
arrays are deleted before their arena is released. The final
`live_payload_bits` may still include the retained runtime arena because
the result is assembled while the invocation state exists; it does not
purport to measure only the serialized return object. Serialization,
compression, external hashing and independent checking are caller costs.

Every invocation also has an independent fixed diagnostic allowance of
32,768 logical bits and 131,072 prepaid work units. It supports the bounded
header, caps and rejection record even when an operational cap is zero.
It cannot retain atom arrays, comparison terms or output components beyond
their ordinary reservations. Total reported charged allowance is this
fixed diagnostic charge plus `charged_bit_work`; the operational work cap
applies only to the latter.

## 5. Sharper bound for this default path

For valid atoms, $r\le P$, hence the index widths and $\log(r+2)$ are
$O(n+1)$. There are at most $2r$ comparisons. Charging every selected member
at its comparison gives

$$
 \sum k\le 2r\bigl(\lfloor\log_2(2r)\rfloor+2\bigr)
       =O(r\log(r+2)).
$$

A size-$k$ comparison costs

$$
 O\bigl(k(n+1)^2+k\log(k+1)(n+1)\bigr)
$$

for exponents, integer grouping, and sorting. Since $k\le2r\le2^n$,
the sorting term is also $O(k(n+1)^2)$. Four membership probes cost
$O((n+1)^2)$ each, including binary search and disjoint-set lookup.
Heap maintenance, linked-list traversal and final member acquisition obey
the same aggregate bound. The two inverses cost $O((n+1)^2)$.

For $r\ge1$ with $O(n)$-bit supplied scales, the complete uncapped core
therefore has schoolbook bound

$$
                  O\bigl(r(n+1)^2\log(r+2)\bigr).
$$

For all $r$, include an $O((n+1)^2)$ startup term. If raw scale inputs have
larger width $b$, their actual input acquisition and the conservative
$O((b+n+1)^2)$ normalization charge are additional. Malformed inputs are
bounded by their admitted widths and selected operational caps, not this
valid-instance asymptotic formula. Logical comparison/certificate/runtime
storage is $O(r(n+\log(r+2)+1))$ bits up to the fixed metadata convention;
the source retains one comparison array at a time and $O(r)$ events.

The optional interval-count preflight in the ordinary mathematical note
is absent here. Its possible $O(r(n+1)^3)$ charge is therefore not hidden
inside this sharper bound. Pair-template caching, full joint dependency
acquisition, Gram-row elimination, target gain and factorization remain
outside this core. Exact pairwise intersection acquisition alone proves
none of those additional outcomes.

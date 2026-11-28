# Exact compact-mask evaluator: implementation and resource interface

The new, unrun [producer](../code/compact_mask_evaluator.py) implements the
approved [source design](compact-mask-evaluator-plan.md), using the ordinary
[generating-function proof](modular-mask-generating-functions.md) and
[explicit field construction](explicit-binary-field-polynomials.md).
Only syntax checks have been performed during source preparation. Numerical
controls require the separately reviewed, frozen checker and declaration.

## 1. Public inputs and exact answers

```python
evaluate_batch(required_degree, requests, caps=None)
```

The required degree is nonnegative; zero selects the same degree-two field
as a request of one or two. The actual field dimension is the least power
of two $D\ge\max(2,\text{required_degree})$. All requests share this
field and one cumulative budget. The source accepts no caller-supplied
polynomial modulus.

A `G` request has exactly `kind,n,m,a,b,X,Y`: integer $n,a,b\ge0$,
$m>0$, and nonzero polynomial-basis field elements $X,Y$. It returns

$$
                 \sum_{i<n}X^iY^{\lfloor(ai+b)/m\rfloor}.
$$

A `mask` request has exactly
`kind,L0,U0,modulus,slope,offset,L1,U1,point`. Source endpoints are
ordered and nonnegative; the modulus is positive; target endpoints obey
$0\le L_1\le U_1\le m$. The slope and offset may be negative. The
point is any field element, including zero and one. The returned value is

$$
 \sum_{x=L_0}^{U_0-1}t^x
           [L_1\le(ax+b)\bmod m<U_1].
$$

Field elements are integers in $[0,2^D)$; ordinary integer coefficients
are embedded into the prime field by parity. Reinterpreting an integer
coefficient's binary expansion as a field element would be incorrect,
and the implementation keeps these operations separate. The source domain
and modulus need not have the same extent. The recurrence also permits a
non-dyadic positive modulus, although the motivating masks are dyadic.

All input field sets and integer widths are validated before field
construction. Field-validation order is deterministic. Invalid types or
mathematical domains raise `ValueError`; an exceeded resource limit returns
the resource-result schema below. Internal arithmetic helpers are not a
second unvalidated public interface.

## 2. Acquired arithmetic

The field constructor starts with $X^2+X+1$ and uses the explicit
$Q$ transformation. Its successive completed polynomials are retained.
Multiplication uses schoolbook carryless multiplication and monic reduction.
Inversion uses binary powering to $2^D-2$, with the exponent's width checked
before its allocation. Zero numerators and unit denominators have direct
exact shortcuts. No field element or ordinary mask domain is enumerated.

Every nonempty `G` call first acquires an integer Euclidean chain. A frame
retains `n,m,a,b,q,r,a0,b0,H,kind`. The kind is geometric if the normalized
slope or maximum height is zero; otherwise it is reciprocal. The next
modulus is the positive normalized slope. Empty length has an empty chain.

The scalar path acquires transformed weights and prefactors, then evaluates
numerator/denominator pairs from the bottom upward. It performs no field
inversion at a frame. A scalar geometric base at first weight one is its
length embedded by parity. A nonbase zero denominator records its frame
and sends the same acquired chain to the series fallback; the abandoned
scalar work is retained.

The fallback uses order $L$, where $L$ is the number of acquired frames,
including the geometric denominator factor. It does **not** replace a
singular geometric series by a constant: the full rational numerator and
denominator are evaluated in the truncated series ring. It retains the
first nonzero denominator order $h$, checks that all lower numerator
coefficients vanish, and divides the numerator coefficient at $h$ by the
denominator coefficient at $h$. A zero numerator coefficient gives zero
even if all retained numerator coefficients vanish.

For a mask, empty intervals are handled first. The point-zero branch checks
membership of the original exponent zero. The point-one branch uses two
ordinary integer floor sums, computed from the acquired Euclidean chain,
then takes parity. Other points use the exact two-weighted-floor formula.
Binary block concatenation supplies the ordinary and index-weighted
geometric sums. Signed affine parameters are normalized modulo the positive
modulus before shifting the source interval.

## 3. Caps and accounting

| Cap | Default |
|---|---:|
| `max_field_dimension` | 8192 |
| `max_integer_bits` | 16384 |
| `max_intermediate_bits` | 65536 |
| `max_requests` | 256 |
| `max_frames` | 100000 |
| `max_jet_order` | 8192 |
| `max_field_operations` | 1000000 |
| `max_series_products` | 1000000 |
| `max_live_coefficients` | 16000000 |
| `max_certificate_bits` | 2000000000 |
| `max_payload_bits` | 4000000000 |
| `max_bit_work` | $10^{18}$ |

The intermediate-integer limit applies to integer parameters, temporary
integer products and exponents. Field words and polynomial arithmetic
have their separate dimension and scratch bounds. The scalar and series
paths reserve their entire conservative working arenas before allocating
frame arrays or coefficient lists. Series live-coefficient accounting
includes reserved working capacity and retained final certificate arrays;
it is not a count of nonzero coefficients.

The selected bit-work proxy charges validation, integer division/products,
field construction, every entered field operation, powering control,
truncated-product loop visits, retained certificates and final output
materialization. A field operation's conservative charge precedes its
arithmetic, and a series product's charge precedes its coefficient loops.
Zero coefficient pairs may skip field products, but their loop work remains
charged. Working arenas are released when their computation returns or
raises a resource exception. Certificate storage remains reserved.

Entered/completed field-operation and series-product counters are separate:
a bit-work cap can occur after entering an operation but before executing
it. Frame counters count only fully appended frames. The rejection record
identifies a failed reservation or work limit. These are logical accounting
conventions, not measured machine instructions, elapsed-time limits or
physical Python-memory bounds. Supplied input objects, external source
loading, independent replay, hashing and serialization remain caller costs.

The source itself does not serialize integers. A checker must separately
bound JSON conversion and its decimal-digit policy; the full API permits
integer intermediates wider than Python's ordinary default conversion guard.
No artifact work is made free by the producer's successful return.

The ordinary mathematical upper bound remains polynomial in supplied bit
lengths: $O(k^2)$ field operations for a nonsingular scalar path and
$O(k^4)$ for the conservative exact series path, plus explicit field
acquisition and final inversions. The finite defaults are not a promise
that a wide request completes within its budget or quickly in Python.

## 4. Certificate and resource results

The result schema is `compact-mask-evaluator-v1`. Every result retains
`status,reason,stage,active_request,active_operation,rejected_reservation`,
the actual caps/work ledgers, the field descriptor, and the certificate.

The field descriptor contains `required_degree,degree,modulus,polynomials`.
Each completed field-polynomial record has `degree,polynomial`; a field
construction cap retains only its completed levels and current operation.
The certificate has three shared lists:

* `requests`: validated original inputs, their states, normalization/path
  details, helper evaluation ranges and completed individual values.
* `chains`: an ID, owning evaluation ID, completed frame prefix and state.
* `evaluations`: helper IDs and parameters, current state, chain reference,
  selected path and completed value. A scalar result records its final pair
  or singular frame. A series result retains `order,denominator_order` and
  the final full truncated numerator and denominator.

The top-level `values` list exists only when the entire batch is complete.
A resource exit has no complete batch value list or identity verdict, even
if earlier individual requests completed. Partial helper records are
explicit prefixes, not zero values. No automatic retry or budget reset
occurs. The arithmetic transcript intentionally omits individual field
multiplications; independent controls must check expected values and the
retained construction using their own arithmetic implementations.

This source computes exact generating-function evaluations. Any later
randomized dependency or reflection-defect test must separately state its
fixed-family sampling law and one-sided error. Even a true identity leaves
the inverse-kernel readout's other obligations and total visited work to be
acquired and charged.

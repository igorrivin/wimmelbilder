# Exact compact-mask evaluator: source design before implementation

This is an API, accounting and control proposal. No source implementation,
experiment declaration or numerical execution is supplied here. The
ordinary proofs are in [modular-mask-generating-functions.md](modular-mask-generating-functions.md)
and [explicit-binary-field-polynomials.md](explicit-binary-field-polynomials.md).
This stage would acquire exact field evaluations of compact masks. Random
identity decisions, inverse-kernel counts and factor readouts are separate.

## 1. One field and one cumulative budget

The proposed public entry point is

```python
evaluate_batch(required_degree, requests, caps=None)
```

It chooses the least power of two $D\ge\max(2,\text{required_degree})$,
constructs the explicit $Q$-polynomial modulus once, and uses one cumulative
meter for the whole batch. Field elements are integers in $[0,2^D)$ in the
ordinary polynomial basis; $\lambda=X$ is the integer `2`. Supplied field
elements are validated before arithmetic. No arbitrary, potentially
reducible modulus is accepted through this public interface.

Two request forms suffice initially:

* `kind='G'`: nonnegative integers `n,a,b`, positive `m`, and **nonzero**
  field elements `X,Y`. This evaluates the fundamental weighted floor
  polynomial and exposes the singular-evaluation path for independent
  controls. Empty length is allowed and returns zero.
* `kind='mask'`: a source interval `[L0,U0)`, positive integer `modulus`,
  signed integer `slope,offset`, a target interval `[L1,U1)` inside the
  modulus, and any field `point`. The answer is the generating polynomial
  of the restricted modular-affine mask, with the original source index
  as exponent. Source endpoints are nonnegative. Source extent and
  modulus may differ and are both charged inputs.

The mask wrapper normalizes the signed affine parameters, handles empty
intervals first, and handles field points zero and one by membership and
the integer floor-sum identity. Other points use the two weighted-floor
evaluations in the proof. There is no ordinary-band enumeration. Disjoint
interval unions may be represented by multiple explicit requests and
combined by the caller, with every request charged; implicit intersections
of arbitrary numbers of modular conditions are outside this first API.

A complete result contains the field descriptor, the separate requested
values, acquisition/evaluation certificates and all work counters. A
resource result has no batch value list or identity verdict. It retains
the field/certificate prefix, current request and stage, rejected resource
reservation, and paid work. It is not a zero polynomial or zero count.
There is no retry or per-request reset of the batch budget.

## 2. Exact evaluation flow

First acquire the integer Euclidean chain, including quotient extractions,
normalized parameters, suffix length $H$, and the child parameters. This
determines the number $L$ of denominator factors before any jet allocation.
Use an explicit stack/list, so a long Euclidean chain does not depend on
Python's recursion limit.

The first evaluation uses field-valued numerator/denominator pairs. It
stores transformed weights and evaluates powers by binary powering. It
performs no inversion at a recursion frame. A geometric base at first
weight one is evaluated directly; a nonbase zero denominator sends the
request to the jet fallback. All abandoned scalar work remains charged.
If the scalar path completes, only its final nonzero denominator is
inverted.

The fallback restarts the acquired chain with

$$
 X=X_0(1+z),\qquad Y=Y_0(1+\lambda z)
 \pmod {z^{L+1}}.
$$

Every series uses a fixed length $L+1$. Truncated multiplication loops only
over pairs whose degrees sum to at most $L$; it does not allocate an
untruncated expanded polynomial. Quotient extraction, reciprocal steps
and the geometric base build the numerator and denominator without series
division. Find the first nonzero denominator coefficient at index $h$,
check that all earlier numerator coefficients are zero, and return
$a_h/b_h$. A zero $a_h$ is a valid zero answer, even if all retained
numerator coefficients vanish. There is no demand to find the numerator's
first nonzero coefficient.

Integer masks, field elements and truncated series have separate types or
helpers. In particular integer floor coefficients map to the prime field
by parity; their bits are not reinterpreted as a polynomial-basis field
element. The same rule applies to a geometric base's length and to the
index-weighted geometric sum.

## 3. Field arithmetic, certificates and logical costs

The constructor retains the successive $Q$-polynomials, whose total
coefficient length is $O(D)$. Construction uses shift/XOR updates. Field
multiplication is carryless multiplication followed by monic polynomial
reduction; inversion uses exponent $2^D-2$, never a field-element search.
The first implementation can use deterministic schoolbook routines with
the proved $O(D^2)$ and $O(D^3)$ bit bounds. Faster arithmetic would require
its own declared implementation and accounting, not a changed meaning of
one field operation.

Charge integer validation/reduction, binary powering, every field
operation, series coefficient allocation and scan, Euclidean frames,
retained certificates and final value materialization. Preflight a
requested allocation or multiplication from its supplied widths before
performing it. Reject an excessive required degree before constructing
`1 << D`. A signed integer's width can be inspected without first making
an uncharged absolute-value copy.

For one descriptor with $O(k)$-bit integer parameters the safe bounds are

$$
 O(D^2)+O(k^4D^2+D^3)
$$

bit work, with field construction shared across the batch, and
$O(k^2D+k^2+D)$ retained logical bits for a straightforward stack of jet
weights and integer frames. The ordinary path is cheaper, but both its
attempt and any fallback are included. Input/output storage and multiple
requests add their actual costs.

Certificates should retain the integer chain, path selection, final
scalar pair or final truncated numerator/denominator, $L,h$, and logical
counters. They need not log every multiplication. Such a certificate is
an auditable arithmetic transcript, not a claim that a separate proof
checker has certified every machine operation. The independent controls
below check exact values by different constructions.

Cap names should cover field dimension, individual integer width, request
count, cumulative Euclidean frames, jet order, live coefficient storage,
retained certificate bits, total logical payload and selected bit work.
Their numerical defaults and the exact meaning of attempted versus
completed counters must be fixed and reviewed with the source before a
numerical declaration. Diagnostic source loading, hashing, JSON conversion
and archival have separate bounded ledgers. Logical payload is not a
physical Python-memory measurement.

## 4. Proposed independent controls

The checker must not import the producer's field multiplication,
recurrence or mask evaluator to compute expected answers. Small fields can
use independent coefficient-list arithmetic. Small weighted polynomials
and masks can be summed literally over their complete finite index sets.

The bounded small suite should cover:

* Empty length; slope zero; quotient and intercept extraction; normalized
  height zero; nonunit slopes; negative affine parameters; unequal domain
  and modulus extents; and all mask points, including zero and one.
* Fundamental $G$ evaluations over all nonzero pairs of a small field on
  a fixed small integer grid, plus a few fixed longer Euclidean chains.
  Include $(X,Y)=(1,1)$ with even and odd lengths, so every denominator
  can vanish and the numerator's coefficient at order $h$ can be zero.
* Mixed singular points, particularly
  $G(2s+1,2,1,0;1,Y)=Y^s$ and
  $G(2s,2,1,0;1,Y)=0$, with $Y\ne0,1$.
* Independent $Q$ construction by homogeneous Horner evaluation:
  start with $h=1$ and update
  $h\leftarrow(X^2+1)h+f_iX^{n-i}$ for $i=n-1,\ldots,0$.
  This is distinct from the producer's sequence of powers
  $(X^2+1)^i$. Small polynomial irreducibility checks may be included as
  additional finite controls; the general irreducibility proof remains
  ordinary mathematics.
* Fixed early/late caps in field acquisition, chain construction, scalar
  arithmetic, jet allocation, jet arithmetic and output materialization.
  A cap retains its paid scalar work and must never become a value.

The actual-width proposal uses modular precision $k=2048,4096$ and field
dimension $D$ obtained from a required degree such as $k+128$. These are
wide modular arithmetic controls; no semiprime or factor readout is
claimed. There should be only a small fixed list, with full outcomes and
caps retained, not an outcome-dependent search for easy cases.

One useful nontrivial family uses $M=2^k$ and slope $c=M/2+1$. Since

$$
 cx\bmod M=
 \begin{cases}
 x,&x\text{ even},\\
 x+M/2\pmod M,&x\text{ odd},
 \end{cases}
$$

its pullbacks can have exponentially many ordinary interval bands, while
an independent expected generating value is a sum of a constant number
of parity-progressions. Those progression sums are evaluated by binary
geometric concatenation, not by the weighted Euclidean recurrence.
Nontrivial source restrictions and a target wrapping after the half shift
exercise the restricted-mask formula as well.

A second family uses the three-band preimage of a target under slope three;
its independent reference is the sum of three clipped ordinary geometric
sums. A few fundamental $G$ requests at wide integer lengths force the
singular path with the identities above. Include a short-chain
$(X,Y)=(1,1)$ request to test simultaneous denominator zeros at actual
integer width. All field construction and reference arithmetic are paid
separately. No large domain is enumerated.

The exact requests, points, seeds if any, source hashes, budgets and
expected-value constructions must appear in an immutable declaration
before producer calls. This document is only the design for that later
review. Failure or cap outcomes do not justify changing the declared
field, arithmetic, requests or budgets without a distinct recorded stage.

## 5. What completion would establish

A completed implementation would supply an exact polynomial-work evaluator
for this descriptor class, including all singular field points. That
supports later fixed-family dependency and weighted-reflection identity
tests with their proved error bounds. It would not show that the required
reflection identity holds, that arbitrarily intersected masks remain in
this class, or that the visited inverse-kernel path has polynomial expected
total work.

# Independent replay of the four-state separator quotient

The [independent checker](../code/check_shared_boundary_syndrome.py)
replays the fixed quotient used by
[shared_boundary_syndrome.py](../code/shared_boundary_syndrome.py).
It compares every moment and restriction with the frozen,
[independently certified eight-state computation](shared-boundary-moments-audit.md).
The new [audit record](../code/results/shared-boundary-syndrome-audit.json)
binds the source and result hashes. No producer module is imported and no
new full seven-bit enumeration is used.

All checks pass: seven invariant messages, one correctly pushed
exception, 76 fiber/pin cases, 116 contribution-by-contribution identities,
29 moments and 99 counts/parities.

The assignment family remains the same two acquired source14 cubic
relations. Its total is 84, not the number of genuine factor pairs.
This stage changes the message representation and its sharing; it does
not add arithmetic constraints or claim a factor readout.

## The quotient and the necessary exception

Write the three shared bits as \((u,v,w)=(x_1,x_2,x_3)\), indexed by
\(u+2v+4w\). The predetermined map is
\[
 L(u,v,w)=(u\oplus v,u\oplus w)=(r,t),
 \qquad\text{index }r+2t.
\]
Its representatives are \((0,2,4,6)\) and its fiber masks are
\((129,36,24,66)\). Each fiber consists of two complementary separator
words. The checker derives the fibers directly on the eight-word domain,
checks that they partition it, and checks their representatives.

For each side, the four private-subset messages count valid private
assignments weighted by the corresponding Boolean monomial. The checker
reconstructs all 64 local subset counts from the inherited four-bit
validity masks using ordinary finite set counting. It checks every value
on each fiber. Exactly seven messages are invariant.

The sole exception is the first factor's private-pair moment, for
\((a,d)=(x_0,x_4)\):
\[
 A_{ad}(s)=[1,1,1,1,0,1,1,1].
\]
Its exact fiber sums are
\[
 L_*A_{ad}=[2,2,1,2].
\]
The partner's empty message is invariant, with quotient values
\([3,4,3,4]\). Their dot product is 25. Sampling only representatives
and multiplying by two would instead use \([2,2,0,2]\), giving **22**.
The checker retains this discrepancy as an exact correctness control.
There is no common pointwise replacement of all eight messages by those
four representative values.

The valid repair is the fiber-sum identity
\[
 \sum_s a(s)\,\overline b(Ls)
 =\sum_z\left(\sum_{s:Ls=z}a(s)\right)\overline b(z).
\]
It uses no division or probabilistic independence. The exceptional
private-pair moment already uses both permitted observed bits, so it is
not combined with a shared-bit moment in this fixed query family.

## Every shared pin and every recovered query

For invariant messages, the multiplicity is two with no shared bit and
one with one shared bit fixed. For the all-one pair moments, the three
two-bit multiplicities are
\[
 [u=v=1]:1-r,\qquad [u=w=1]:1-t,\qquad
 [v=w=1]:1-(r\oplus t).
\]
The checker derives these multiplicities by literal counts within each
two-element fiber. It also checks the stronger statement for every
Boolean pin value on at most two of the three separator bits: 76
fiber/pin cases in total. In the two-pin case the fiber is nonempty
precisely when the requested XOR matches the indicated quotient bit.

Using these multiplicities and the exceptional pushforward, it
reconstructs all 29 moments. It derives all 99 pin queries independently
by inclusion–exclusion over the zero pins. Every result and parity is
then compared with the frozen eight-state result and its independent
audit. The new checker does not repeat that earlier 128-word audit.

The distinction from a factor count remains material: the total is 84;
the 14 unary counts range from 36 to 48; the 84 two-bit counts range
from 16 to 25. No query is empty. The 28 odd counts are parities of this
relaxation, not parities of the complete multiplication solution set.

## Cost and proof boundaries

Symmetry verification, extracting representative messages and acquiring
the exceptional fiber sums are new work. The prior local masks and
moments were also acquired at a cost that remains in the inherited
ledger. The audit checks these stages separately from four-state joins
and final query inversion. A reduction in join-state count is not by
itself a claim of lower total runtime after all acquisition and checking.

| Selected operation | Eight-state stage | Four-state stage |
|---|---:|---:|
| Moment-state visits | 232 | 116 |
| Conditional products | 154 | 110 |
| Accumulation additions | 154 | 110 |
| Fiber-multiplicity doublings | 0 | 40 |
| Query inversion additions / subtractions | 21 / 91 | 21 / 91 |

The new preprocessing inspects 64 inherited entries, checks 28 invariant
pairs, computes four exceptional fiber sums and constructs 28
multiplicity entries. The deliberately incorrect representative control
uses four additional products, doublings and additions; these are
separately recorded diagnostic work. Both production stages perform zero
new polynomial or full-domain evaluations after their inherited mask
acquisition.

The saved four-state representation uses 32 local entries with a
conservative four-bit count bound, 28 two-bit multiplicities, 29 retained
eight-bit moments and 116 optional six-bit contributions. The 99 query
records and their labels are additional output. These dimensions are
checked directly, without interpreting them as measured process memory.

All operation counters and packed-payload dimensions are interpreted as
their stated logical quantities. They do not bound Python object or
allocator overhead. Source parsing, hash binding, output records and
serialization are separate. The new validation touches only local
four-word private sets and the eight-word separator; it uses no factors
and performs no full seven-variable enumeration.

The ordinary family theorem in
[syndrome-message-sharing.md](syndrome-message-sharing.md) concerns a
supplied structural syndrome representation on an exact elimination
schedule. Its cost is controlled by the joined ranks, not merely the
outgoing message rank. For the at-most-\(h\)-pin extension, every factor
occurrence and pin must retain its provenance: standard joins consume
their active messages, and each pin is introduced once. Uncontrolled DAG
fanout duplicating factors or pins is not covered by that induction.
The theorem also does not infer private-pin responses from an accidental
scalar compression after those private variables have been eliminated.

```sh
python3 code/check_shared_boundary_syndrome.py \
  --output code/results/shared-boundary-syndrome-audit.local.json
```

The finite table acquisition, symmetry tests and saved numerical
comparison are independently checked Python arithmetic.
[SharedPushforward.lean](../formalization/Wimmelbilder/SharedPushforward.lean)
proves `shared_pushforward_contraction` and the invariant-message
fiber-cardinality corollaries over supplied finite maps and weights.
[RestrictedMoments.lean](../formalization/Wimmelbilder/RestrictedMoments.lean)
supplies the additive restriction-recovery identities. These formal
finite-sum identities do not prove the Python implementation or provide
an arithmetic small-syndrome acquisition theorem.

# Four-state contraction preserving all restricted counts

The [predetermined quotient](syndrome-message-sharing.md) is now
implemented in [shared_boundary_syndrome.py](../code/shared_boundary_syndrome.py).
Its [saved comparison](../code/results/shared-boundary-syndrome-checks.json)
and [independent replay](shared-boundary-syndrome-audit.md) preserve all
29 moments and 99 queries of the frozen eight-state computation.
No new cubic or full-domain assignment evaluation occurs in either the
new producer or this replay. Earlier acquisition and audit work remain
bound and separately charged.

## The exact quotient and its exception

For the shared bits $(u,v,w)=(x_1,x_2,x_3)$, use
\[
 L(u,v,w)=(u\oplus v,u\oplus w)=(r,t).
\]
With quotient index $r+2t$, representatives are $0,2,4,6$ in the
original separator indexing. The fibers are
$\{0,7\},\{2,5\},\{3,4\},\{1,6\}$.
This map and every query were fixed analytically before the run.

Seven of the eight conditional local subset messages are invariant
under complementing all three separator bits. They are stored on four
representatives. The remaining message, for the private product
$x_0x_4$, is
\[
 A_{04}=(1,1,1,1,0,1,1,1).
\]
It is not invariant. Its exact fiber sum is $(2,2,1,2)$, giving
\[
 M_{04}=(2,2,1,2)\cdot(3,4,3,4)=25.
\]
Sampling its representatives and multiplying by two instead would give
22. That incorrect calculation is retained as a separately charged
correctness control, not used to compute any query.

For invariant messages, no separator pin contributes multiplicity two;
one separator pin contributes one per fiber. Two separator pins contribute
one or zero according to the appropriate XOR compatibility. At the moment
stage those pins all have value one. The exceptional private-pair moment
already uses both permitted observed bits and therefore has no separator
pin. These cases cover all 29 moments. The same exact inversion identities
then recover all 99 zero/one restrictions.

[SharedPushforward](../formalization/Wimmelbilder/SharedPushforward.lean)
checks the generic fiber-sum identity and multiplicity corollaries.
[RestrictedMoments](../formalization/Wimmelbilder/RestrictedMoments.lean)
checks the query identities. The specific table acquisition, symmetries,
operation counts and source bindings are independently checked Python
arithmetic.

## Measured operation comparison

| Selected operation | Eight-state moments | Four-state continuation |
|---|---:|---:|
| Separator/quotient-plan visits | 232 | 116 |
| Conditional products | 154 | 110 |
| Conditional accumulation additions | 154 | 110 |
| Fiber-multiplicity doublings | 0 | 40 |
| Query inversion additions / subtractions | 21 / 91 | 21 / 91 |
| New cubic / full-domain evaluations | 0 / 0 | 0 / 0 |

The quotient also inspects 64 inherited local count entries, checks 28
scalar invariances, performs four exceptional fiber additions, and
constructs 28 multiplicity entries. These are additional costs. The
incorrect-representative control uses four extra products, doublings and
additions. The old moment and source-acquisition ledgers are retained;
their costs are not erased by compression. These selected counts do not
establish an elapsed-time speedup for the complete staged computation.

The 32 quotient local entries have a conservative four-bit coefficient
bound; the 28 multiplicities have a two-bit bound. There are 29 retained
moments and 99 materialized query counts, bounded by eight bits each.
The optional 116 contribution records need at most six bits each because
fiber multiplicities can double a product. Indices, provenance, parsing,
serialization and Python object memory remain additional payload/work.

The independent auditor checks all eight original local messages,
seven invariances and the exception, 76 fiber cases for every zero/one
assignment of at most two shared pins, all 116 grouped contribution
identities, and all 29 moments and 99 final counts/parities. It compares
against the earlier independently certified counts; it performs no new
128-word audit. The total remains 84, with the same relaxation support
and no new factor-readout claim.

```sh
python3 code/shared_boundary_syndrome.py --output code/results/shared-boundary-syndrome-checks.local.json
python3 code/check_shared_boundary_syndrome.py --output code/results/shared-boundary-syndrome-audit.local.json
```

This completes a second exact sharing step on the same arithmetic
boundary. The next representation question is how to preserve such
small summaries while adding genuinely new arithmetic constraints or
supporting a useful readout, with acquisition and multiplicities charged.

# Independent replay of all one- and two-bit boundary restrictions

The [independent checker](../code/check_shared_boundary_moments.py) verifies
the [moment producer](../code/shared_boundary_moments.py) and its
[saved result](../code/results/shared-boundary-moments-checks.json).
The [audit record](../code/results/shared-boundary-moments-audit.json) binds
the producer, frozen shared tensor, original preimage and earlier
independent audit by their source and artifact hashes. No producer module
is imported by the checker.

All **29 moments and 99 restricted counts** pass. The producer makes no
new cubic evaluations and performs no full seven-bit enumeration. The
separate literal enumeration described below belongs only to the audit.

## Fixed family and conditional computation

The assignment family remains exactly the two cubic relations in
[the shared-boundary demonstrator](shared-boundary-tensor.md), with 84
seven-bit assignments. The shared bits are \(s=(x_1,x_2,x_3)\), and the
private pairs are \((x_0,x_4)\) and \((x_5,x_6)\). No new arithmetic
relations, factor data or favorable restrictions are selected.

For each side and separator assignment, the previous computation saved
a four-bit mask of valid private assignments. The new producer intersects
each mask with the fixed masks \(1010_2,1100_2,1000_2\). Their population
counts give the two private first moments and their mixed moment. The
empty local moment is the existing count table.

Let
\[
 M_J=\sum_{x\text{ satisfies }A=B=0}\prod_{i\in J}x_i,
 \qquad |J|\le2.
\]
There are \(1+7+\binom72=29\) such moments, including \(Z=M_\varnothing\).
For each fixed separator assignment, a moment factors into one local
moment on each private pair, multiplied by the required shared bits.
In particular, cross-private second moments use conditional first moments
on the two sides. The separator is summed once; no unconditional
independence premise is used.

The declaration includes every subset of at most two distinct observed
bits, with every Boolean pin value: one baseline, 14 unary queries and
84 two-bit queries. For \(i\ne j\), their counts satisfy
\[
 \begin{aligned}
 C_i(1)&=M_i,& C_i(0)&=Z-M_i,\\
 C_{ij}(1,1)&=M_{ij},& C_{ij}(1,0)&=M_i-M_{ij},\\
 C_{ij}(0,1)&=M_j-M_{ij},&
 C_{ij}(0,0)&=Z+M_{ij}-M_i-M_j.
 \end{aligned}
\]
The checker verifies the complete declaration and every recovered natural
count and parity, rather than only a sample of pins.

## Independent checks and numerical scope

The checker first reads the two source-derived cubic rows from the frozen
independent preimage audit. It reconstructs all 16 local validity masks
using 64 local polynomial evaluations. It computes local moments by
ordinary finite set counts, independently of packed-mask intersections,
then checks all 64 local subset counts and all 232 saved separator
contributions.

Each of the 99 queries is also counted directly from the two conditional
sets of valid private assignments. This provides an independent check of
the inversion formulas. Finally, a separately charged **128-word literal
audit** evaluates the two cubic rows on the entire small domain and checks
all 29 moments and 99 restrictions again. It reads no factors and supplies
no table, moment or count to the producer.

The first moments, in bit order zero through six, are
\[
 (42,42,42,42,42,44,36).
\]
Unary counts range from 36 to 48; two-bit counts range from 16 to 25.
None of the 99 queries is empty, and 28 have odd counts. For example,
\(M_{\{0,4\}}=25\), giving counts \((25,17,17,25)\) for the pin
values \((0,0),(0,1),(1,0),(1,1)\). For the cross-private pair
\((0,5)\), the mixed moment is 22 and its four counts are
\((20,22,20,22)\).

These are exact counts for the **acquired two-relation relaxation**, not
for the complete proper-factor multiplier. The 28 odd answers therefore
do not invoke the earlier two-factor parity-isolation theorem. There is
no factor readout or new completeness claim in this stage.

## Acquisition, query and audit costs are separate

The producer reuses the previously paid 64 local cubic evaluations and
the earlier arithmetic preimage acquisition. Its new selected counters
are:

| Operation | Count |
|---|---:|
| Existing empty-count mask checks | 16 |
| New private-mask intersections and population counts | 48 each |
| Moment plans / variable occurrences | 29 / 49 |
| Separator-plan visits / actual shared-bit tests | 232 / 156 |
| Compatible conditional products and additions | 154 each |
| Query inversion additions / subtractions | 21 / 91 |
| New polynomial evaluations / full-domain evaluations | 0 / 0 |

The checker reconstructs these counters from the fixed loops and pin
family. Parsing, hash validation, record construction, serialization and
Python object overhead are explicitly outside these selected counters.

The 64 local subset counts require 192 packed bits at three bits each;
48 of the entries are newly constructed. The 29 global moments require
232 packed bits at eight bits each. The saved 99 query counts and optional
232 separator contributions are additional output payload, alongside their
indices and provenance. These are logical representation sizes, not
resident-memory measurements.

The independent audit additionally performs 64 local polynomial
evaluations and 256 polynomial evaluations across the 128 full words:
640 and 2,560 monomial tests respectively. Its moment/query checks and
actual pin-test counts are recorded separately. This audit work is not
silently charged to the producer or presented as its counting algorithm.

## Formal scope and reproduction

[RestrictedMoments.lean](../formalization/Wimmelbilder/RestrictedMoments.lean)
kernel-checks the additive restriction identities over an arbitrary
additive commutative monoid, including natural counts and modular counts.
The names `restricted_moment_zero`, `restricted_moment_ten`,
`restricted_moment_zero_one`, `restricted_moment_zero_zero` and
`restricted_moment_one_one` give the recovery equations without relying
on truncated subtraction. `restricted_moment_diagonal` checks
\(M_{ii}=M_i\).

Its `shared_separator_private_moment_product` proves the conditional
cross-private moment contraction over the same separator in a commutative
semiring. The pinned Lean 4.35.0 check and umbrella compilation passed with
only standard Lean axioms. The finite arithmetic table acquisition,
source linkage, implementation counters and the displayed numerical
values remain the independently checked Python computation.

```sh
python3 code/check_shared_boundary_moments.py \
  --output code/results/shared-boundary-moments-audit.local.json
```

The source family and its separator are fixed here. The result does not
assert a comparable separator, small moment-acquisition cost, or exact
arithmetic solution count for a general multiplication network.

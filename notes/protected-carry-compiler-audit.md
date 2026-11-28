# Protected factor boundaries and shared moments: independent audit

The independent audit passes. The protected compiler returns the complete
parity function of the original factor bits after summing the private state
bits. The moment reader extracts its total parity, all first moments, and,
when required, one selected row of second moments. This audit checks the
function itself before checking the moments; agreement of a single scalar
sum would not suffice.

The reproducible commands are:

```sh
python3 code/check_protected_carry_compiler.py
python3 code/check_protected_public_controls.py
```

The first command writes
`code/results/protected-carry-compiler-audit.json`; the second writes
`code/results/protected-public-controls-audit.json`. Both record their own
source hashes and the producer/reference bindings. The fixed 40-trial
producer experiment remains separate from these audit calls.

## Full boundary and chart checks

For a system in factor coordinates $a$ and private coordinates $z$, the
literal reference computes

$$
B(a)=\sum_z\prod_j [q_j(a,z)=0]\pmod 2.
$$

It enumerates the equation indicators directly, without using any producer
join, elimination, normalization, or moment formula. The returned affine
chart must be injective: every surviving factor coordinate retains its
original coordinate function. Every original factor word outside the chart
image must have parity zero. Inside the image, the XOR of the returned
affine indicators must equal the literal boundary value. The checker also
compares every restriction on at most two original factor bits, with both
values of each pinned bit.

The local suite contains 262 systems: 126 exhaustively checked carry
sources, 128 fixed-seed general witnessed systems, and eight named
regressions. Each is contracted under both source policies and both private
orders, giving 1,048 calls. The checks cover 2,864 chart assignments, 5,440
outside-image assignments, and 16,168 restrictions. The carry sources have
40,032 exhaustively checked original assignments.

The regressions distinguish a free protected bit, which must remain in the
boundary, from a free private bit, whose parity sum is zero. They also
cover zero protected width, no variables, inconsistent equations,
identified protected coordinates, and a parity constraint created only
after private summation. In particular, summing $[xz=0]$ over $z$ gives
$[x=1]$ although the original system has solutions with $x=0$.

A system with two nonlinear factors and no private coordinates checks the
final boundary join. That join performs charged term products; a zero
term-product allowance rejects it without exporting a boundary. The
remaining cap controls give 23 resource-limit exits across the sampled
step cutoffs and the other relevant caps. Seven malformed argument
controls are rejected.

Preprocessing and transported witnesses are independently reconstructed.
Tracked factor forms are reconstructed from the preprocessing equations
and successive refresh equations. Trace checks forbid repeated pivots,
private summation of a protected coordinate, or summation of an already
removed pivot. Completed refresh passes must not increase the number of
terms. The local checks include 94 refresh passes, 209 removed pivots, and
399 private eliminations.

## Moment checks

Moment truth is obtained by literal sums over the checked factor words.
The suite tests all 373 nonempty affine supports in dimensions zero through
four, including support dimensions zero, one, two, three, and four. It
adds 320 fixed-seed XOR lists with extra affine original-bit observables.
There are 1,406 controlled cases that force each possible anchor in turn,
so the second pass is tested even on planes whose own first moments vanish.

Together with the completed local boundaries, this gives 3,147 readouts,
38,407 literal moment assignments, and 4,327 independently checked points
of the small affine charts. Diagonal second moments equal first moments,
and the second-moment matrix is symmetric. The line contribution includes
its direction-product term; omitting that term would fail these tests.

Every step allowance from zero through 185 is tested on a 186-step
second-pass example. The failures occur in input validation, the first
pass, the second pass, and output charging. None exports moment values or
a candidate. Three other cap controls and seven malformed descriptor
controls also pass.

Terms of dimension greater than the requested moment degree contribute
zero to those moments. This shortcut is used only after complete boundary
acquisition. It does not establish that such terms may be discarded before
later products, which can lower the dimensions of their intersections.

## Replay of the declared public trials

All 40 declared trials were independently reconstructed from public $N$,
the source policy, and the private order. Each saved source was rebuilt;
every contraction and every requested moment readout was rerun. The audit
compares complete records, including resource statuses, traces, decisions,
descriptors, and work counters. JSON conversion of integer histogram keys
is the only representational normalization in that comparison.

All 14 completed boundary functions agree pointwise with an independent
integer-divisor reference. The 26 capped contractions export no boundary
and cause no readout. There are 40 class acquisitions in total, one per
trial. Ten independent integer boundary references use 17,888 divisions;
the audit also checks 860 source witnesses, 632 recurrence-control
assignments, 2,876 transported certificates, and 126,272 affine-image
assignments. The public traces contain 86 completed refresh passes, 331
removed pivots, and 291 private eliminations.

| Policy | Verified returns | Contraction steps | Moment steps |
| --- | ---: | ---: | ---: |
| Disjoint, ascending | 6/10 | 15,271,129 | 1,204 |
| Disjoint, descending | 6/10 | 15,636,665 | 1,204 |
| Overlap, ascending | 1/10 | 29,193,154 | 677 |
| Overlap, descending | 1/10 | 27,804,169 | 789 |

The total is 87,905,117 contraction steps and 3,874 moment steps. The 40
source builds separately record 3,879,096 source steps. These are declared
operation counters, not a complete accounting of machine execution.

The matched 40-policy subset of the previous scalar compiler also returned
14 factors. The new disjoint ascending policy completes at $N=8509$;
the overlap descending policy now reaches its cap at $N=4757$. The six
successful input values are unchanged, with the largest still 17 bits.
This is not a controlled comparison of equal per-query allowances: the
new variant shares one three-million-step allowance between a class
contraction and its moment readout, while the previous variant allowed
three million steps for each separately pinned query. Both trial budgets
are thirty million steps. The declaration records this distinction.

## Additional public branch controls

A separate audit runs exactly four requested inputs under the disjoint
ascending policy. For $N=51$, three empty length classes are skipped and
the fourth class has odd total parity; its first moment returns $3$.
For $N=15$, one empty class is skipped and the next first moment returns
$3$. The public square check returns $7$ for $N=49$. The input
$2^{33}+1$ is rejected by the input-size preflight without source
acquisition.

These controls acquire six class boundaries and six readouts, all
independently replayed and checked against integer truth. Their direct
public work is 4,980 contraction steps plus 44 moment steps. Their work is
additional to the fixed 40-trial experiment and supplies branch coverage,
not extra entries in its success count.

## Audit development and scope

`code/results/protected-carry-audit-development.json` preserves the two
auditor-only failed attempts, their full checker sources, and their work.
The first compared integer dictionary keys with JSON string keys in the
dimension histogram after the first trial's mathematical checks had
passed. The targeted-control caller initially encountered the converse
representation mismatch when passing an in-memory result to that saved-JSON
replay interface. Both were fixed by explicit JSON canonicalization.
No producer code, cap, input, order, or policy was changed.

Including the initial local runs, failed audit attempts, diagnostic
readout, final audits, and the targeted public calls with their independent
replays, the additional audit work comprises 3,277 contract calls and
8,999 moment-reader calls, plus malformed-input controls and literal
reference work. Five public factor-driver calls occurred in the targeted
audit development: the four requested inputs and the preserved extra
$N=51$ call from the serialization correction. These counts exclude the
single declared 40-trial producer run.

The evidence establishes exact protected-boundary semantics and shared
moment readout for the checked implementation and fixtures. It does not
bound acquisition size for general inputs or establish a success
probability for a randomized construction. No new large-integer
factorization claim is made by these controls.

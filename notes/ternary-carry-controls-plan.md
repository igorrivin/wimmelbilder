# Fixed controls for the scale-three correction normalizer

This is the source-only plan for
[check_ternary_carry_normalizer.py](../code/check_ternary_carry_normalizer.py).
It tests the descriptor API in the
[producer plan](ternary-carry-normalizer-plan.md), using the exact
[repeated-carry theorem](repeated-triple-carry.md). No producer or
reference-arithmetic call has been made while preparing the checker.
Syntax compilation is the only source validation performed so far.

## 1. Fixed calls and order

There are exactly 166 public normalizer calls, in two phases. The small
phase must pass completely before the large phase is entered.

| Phase and category | Calls | Fixed recipe |
|---|---:|---|
| Small regular | 120 | $h=2,\ldots,9$, then $m=0,\ldots,h+1$, then both reflection flags |
| Invalid values/API | 10 | Nine invalid value/type combinations and one unknown-cap rejection |
| Active caps | 8 | The eight guards listed below |
| Large regular | 28 | $h=2048,4096$, seven depths, then both reflection flags |

The ten invalid cases are width one, negative width, width $2^{65}$,
negative depth, Boolean width, Boolean depth, integer reflection flag,
floating-point width, string depth, and an unknown cap key. The first
nine must return `invalid_input`; the last must raise `ValueError`
before construction. The small phase has 138 calls in the displayed
category order. A raised API rejection still counts as one public call.

The seven large depths, in order, are
$$
           0,\quad1,\quad\lfloor h/4\rfloor,\quad
           \lfloor5h/8\rfloor,\quad\lfloor3h/4\rfloor,\quad
           h,\quad2^h.
$$
The final depth is supplied as a binary integer. No enormous $3^{2^h}$
or orbit of that length is constructed. These are actual 2048/4096-bit
modulus-width controls; there is no field evaluation, semiprime input,
factor lookup or factor-prefix readout.

Every effective producer cap dictionary is expanded into the declaration.
All regular calls use the frozen defaults. The malformed unknown-cap
dictionary is retained exactly as an intentional pre-construction
rejection. The declaration also contains every exact input and its
position, all source/specification hashes, the preparation binding and
the unchanged oracle/packaging budgets. There is no seeded sampling or
outcome-dependent choice of points, depths, caps or source files.
The checked immutable `RepeatedTripleCarry.lean` is bound separately as
the proof source; the evolving explanatory mathematical note is not a
frozen experiment specification.

## 2. Eight statically chosen resource cases

All cases use $h=8$, no reflection, and depth one except the encoding
case, whose depth is zero.

| Override | Expected stage | Completed power-loop / product / division counters |
|---|---|---|
| `max_width=1` | validation | 0 / 0 / 0 |
| `max_exponent_input_bits=0` | validation | 0 / 0 / 0 |
| `max_integer_bits=0` | early nilpotence | 0 / 0 / 0 |
| `max_payload_bits=0` | validation | 0 / 0 / 0 |
| `max_bit_work=0` | validation | 0 / 0 / 0 |
| `max_integer_bits=12` | power acquisition | 1 / 1 / 0 |
| `max_integer_bits=21` | affine descriptor | 1 / 2 / 1 |
| `max_integer_bits=23` | affine descriptor | 1 / 2 / 4 |

The latter three thresholds follow directly from the source's
pre-operation width bounds: the scale/modulus check needs 13 bits,
the three-argument offset check needs 22, and the final
lower/upper/modulus check needs 24. Their placement is derived from the
source before any invocation. All caps must retain paid work and the
attempted amount while omitting a complete descriptor and `zero` answer.
No cap is treated as a zero operator, and no cap position is retried.

## 3. Independent arithmetic oracles

For every small regular call, enumerate **every** odd source
$1\le x<2^h$. The reference repeatedly computes
`divmod(3*x, 2**h)` and accepts a step exactly when its quotient is odd.
It stops a path when a gate fails. Surviving outputs receive reflection
only after the last step. Compare the entire partial map, support count
and injectivity with the supplied affine descriptor. This directly
tests the actual carry operator orientation; it does not reuse the
producer's endpoint or offset formulas.

For $m<h$, a second independent arithmetic route acquires $a=3^m$ by
successive multiplication by three, unlike the producer's repeated
squaring. Set $H=2^{h-1}$ and
$$
 J=\left\lfloor\frac{H-1}{a}\right\rfloor,
 \qquad l=\left\lfloor\frac{H-J}{2}\right\rfloor,
 \qquad r=\left\lfloor\frac{H+J+1}{2}\right\rfloor.
$$
These yield the expected source interval and exact cardinality. For a
nonempty interval, an actual reference path at its first source gives
the expected affine shift. The producer's source-offset metadata is
also checked from that path after undoing reflection. It is not copied
from the producer's closed affine-offset formula.

Large calls additionally test the fixed odd-index set
$\{0,1,H/2-1,H/2,H-2,H-1\}$ and each of $l-1,l,l+1,r-1,r,r+1$
that lies in $[0,H)$. Duplicate indices are removed in sorted order.
Each selected point is checked by actual canonical div/mod iteration,
with a full declared depth below $h$ and early termination on a failed
gate. The support boundary acquisition, sorting, all paths and the
extra anchor path are charged. The small full-domain oracle also
checks the early cutoff cases by literal paths of length at most ten.

For a large depth $m\ge h$, the expected result is the proved universal
zero cutoff. It must be returned with no power-loop, product or division
work and no acquired scale or descriptor. The large checker does not
claim an exponentially long independent path verification of this
branch. Its mathematical oracle is the previously proved cutoff.

Completed per-point results are retained in the archive. During a cap
or failed assertion, the mutable reference prefix and current
power/path state are retained together with the cumulative ledger and
the acquired producer result. The checker validates descriptor equations
and declared paths, not every internal producer instruction.

## 4. Budgets, preparation and failure policy

Each phase has one cumulative reference ledger: ten million counted
operations, $10^{17}$ selected bit work and 64 million logical reserved
bits. Literal paths and reference power steps pre-charge conservative
schoolbook arithmetic; selected-point acquisition, sorting, comparisons,
metadata loading and hashes are separately paid. Summed producer work
has its own $10^{15}$ phase guard. The producer's logical payload peak
is reported as a maximum, while additive counters are summed. These
figures are logical accounting measures, not Python resident memory.

The frozen bounded JSON/archive helper
`check_root_lift_packets.py` supplies its unchanged separate packaging
caps, 32 MiB raw chunks, integer/JSON preflight, progressive locators
and separate failure-writing ledger. The normalizer and arithmetic
oracle are never called by metadata preparation. After source review,
one preparation command will perform two bounded JSON round trips,
reject three nonfinite floats and retain one byte-cap example. A
separate declaration command then binds every exact call and source.
Neither command authorizes arithmetic execution by itself.

All output paths must be fresh. The large phase verifies the successful
small summary, its declaration binding and every compressed archive
chunk hash before its first producer call. A source mismatch, unexpected
answer, reference cap, packaging failure or phase-work guard stops the
remaining calls. The failure capsule uses its own bounded packaging
ledger; it retains the acquired outcome, audit state, committed/partial
archive locators and unattempted suffix. A partial final summary is
explicitly identified. No unbounded fallback dump, automatic retry or
cap increase is allowed.

The summary's pre-write packaging snapshot excludes its final write;
the printed closing ledger includes it. Preparation, declaration and
later read-only integrity scans remain separate from producer and
reference timings. All outcomes will be reported, including failed or
unattempted cases if any. These controls do not test a recursive
cross-width correction compiler or a complete factor-prefix algorithm.

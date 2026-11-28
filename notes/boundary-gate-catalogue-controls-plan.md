# Independent controls for the public boundary catalogue

This is a source-only finite control plan. No preparation, declaration or
producer/reference arithmetic has run for it. It tests the exact API in
[boundary-gate-catalogue-implementation.md](boundary-gate-catalogue-implementation.md),
not support localization, tensor gain, factoring success or a probability
law. The catalogue producer, independent checker, helper bytes and this
plan must be frozen in a separate reviewed declaration before calls.

## The fixed 46 small and four wide calls

The small phase consists of:

* 30 default-cap calls for every odd N from 5 through 63, inclusive;
* four invalid inputs N=3, N=6, boolean True and string "35";
* two constructor rejections: an unknown cap key, and max_features=-1;
* eight N=35 calls, setting each of the eight default cap keys to zero
  independently, with all other caps at their published defaults;
* two late N=35 caps: max_log_steps=1 and max_features=4.

The late digit cap retains one completed base-nine digit and no completed
logarithm. The late feature cap retains all four distinct baselines and
one completed logarithm, then stops before emitting a new pool descriptor.
Those expectations follow from the source preflights and the public
N=35 first pool; no trial chooses a threshold.

The wide phase has exactly four default-cap calls, in order: h=2048 then
4096, and at each width N=K/2+3 then K-3, where K=2^h. These are actual
h-bit odd inputs, without a semiprime promise. A wide resource exit is a
retained continuing diagnostic outcome; unexpected invalid/internal
status, audit failure or packaging failure stops the remaining cases.
No retry, rescue call or post-outcome cap increase is permitted.

## Independent mathematical checks

For small h≤6, enumerate every odd canonical c in [1,K) and retain
exactly those satisfying c(a-2)<K≤ca and cS<2K. Compare this literal
set with the proposed complete pool, including the empty-child case.
Enumerate the finite powers of three modulo 2K to independently recover
each claimed subgroup logarithm.

For every distinct emitted small descriptor, compute its literal mask
by repeated inverse-three action on the original guarded carry seed.
Check the derived coefficient XOR against the guarded carry at **every**
odd point, including points outside the parent. Check its t_S translate
by direct modular substitution. The known common child pattern is checked
only for the original source candidates; the translated tier receives
no such asserted pattern.

At wide widths, count the bounded pool using independently acquired
integer endpoints, then verify all three inequalities for every entered
scale, first/last completeness and exact count. There is no wide scale
or group enumeration. For each retained logarithm state after j committed
digits, independently compute 9^e and 9^(2^j) modulo 2K, verify
0≤e<2^j and agreement with its target modulo 2^(j+3). These statements
certify the retained low-bit prefix; the known order of nine gives its
uniqueness. Verify each completed exponent by a separate 3^λ power.
Modular powers and inverses, including their input widths, are charged.

Wide derived maps receive a global elementary-function certificate, not
just a few point tests. A signature is an XOR of a modulo-eight guard,
canonical carry functions and their constant phases. Reduce a lifted
odd carry c modulo 2K, remove its K-phase as a guarded constant, identify
ε_(K-c)=ε_c, and use ε_1=0. A descriptor contributes its independently
computed two lifted carries. The unshifted expected map is the guarded
ε_c. For translation t and d=t^-1 mod2K, its expected signature is the
translated guard times (ε_(cd)+ε_d), from exact carry composition.
Equality of these signatures is sufficient for equality of the whole
functions; the checker makes no claim that this is a complete dependence
test for arbitrary carries.

Replay also checks stable exact-triple deduplication, every raw proposal,
the partially filled translation-index map, original coefficient bit
vectors, transported vectors, log counters and no-answer cap prefixes.
All supplied features remain explicit and no independent-function rank
is inferred from distinct triples.

## Budgets and preservation

All producer caps are expanded per case. The source defaults remain
8192 word bits,16384 supplied integer bits,13 pool scales,64 raw and
64 distinct descriptors,131072 logarithm digits,64 million logical
payload bits and 10^18 selected bit work. Zero/late controls only lower
the named cap. No field, filter, root-readout or Gram routine is called.

The proposed phase audit ceiling is 10 million reference operations,
10 million literal iterations,10^18 selected bit work and256 million
logical reference bits. Phase time is checked at operation boundaries
against1800 seconds; it is not an operating-system interruption of an
active call. Each call has the declared producer/audit work guards.
The phase producer-work sum has a separate10^20 ceiling. Independent
reference caches are charged and retained per case, then released.
The driver separately reserves 4096(h+128)+2^20 logical bits for each
case's audit lists, temporary signatures, deduplication dictionaries and
small group tables; h is the supplied integer width (one for nonintegers).
That arena stays live through result archival. Exact-key modular-power,
literal-mask and carry-signature caches have additional reservations and
are cleared after each archived outcome. The peak reference ledger covers
the simultaneous arena and caches. The producer's retained certificate,
loaded declaration/summary and bounded JSON writer remain separate layers;
these logical limits do not promise a Python process RSS bound.

Fresh boundary-gate-catalogue preparation, declaration, small and wide
destinations are required. The bounded immutable JSON helper supplies
32 MiB raw chunks,256 MiB total raw archive bytes,8 MiB metadata,
10^16 packaging selected work and a separate10^14 failure ledger. This
driver uses a16 MiB record limit. Input and summary decoding has a
separate8 MiB byte cap. Full source/configuration bindings, every outcome,
all attempted work, partial archive locators and unattempted labels are
retained. A full acquired result is archived before moving to the next
case; an archive cap is not bypassed with an unbounded fallback dump.

The wide phase requires a successful prescribed small phase and matching
compressed archive bindings. A protocol all-passed flag includes the
permitted resource outcomes and must not be reported as universal
catalogue completion. Metadata preparation and declaration receive their
own approval before either numerical phase is authorized.

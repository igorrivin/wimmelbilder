# Exact boundary-anchor alignment: implementation and declared controls

The new [compiler](../code/boundary_collision_alignment.py) acquires **all**
odd unit scales carrying one supplied interval-union mask onto another.
It works for even as well as odd cardinalities. For proper nonempty masks,
one target boundary restricts the search to at most twice the total number
of normalized interval pieces. Empty or full equal masks return all units
as one compact set. No mask points or unit domain are enumerated by the
compiler.

Both declared control phases passed, once each. The large controls use
modular widths 2048 and 4096; they are not factorization-input experiments.
There is no $N$ argument, factor search, root readout, or inverse-rectangle
evaluation in this compiler.

## 1. The implemented anchor construction

Write $P=2^{k-1}$ and let index $j$ denote the odd residue $2j+1$ modulo
$2^k$. A scale $c=2u+1$ acts by
$j\mapsto(2u+1)j+u\pmod P$. The supplied masks are normalized by sorting
and merging overlapping or touching intervals. Empty intervals disappear;
out-of-domain endpoints are rejected. Input acquisition is charged before
width-sized arithmetic or temporary arrays.

For equal-cardinality masks use the integer sparse boundaries
$D_A=(1-X)A$ and $D_B=(1-X)B$ in
$\mathbb Z[X]/(X^P-1)$. The exact criterion from
[boundary-collision-alignment.md](boundary-collision-alignment.md) is

$$
 F_u=(1-X^{2u+1})D_B-X^u(1-X)D_A(X^{2u+1})=0.
$$

Canonical boundary coefficients are $+1$ and $-1$. For a proper nonempty
target choose the first positive boundary $+X^b$ in increasing endpoint
order. Its integer coefficient can vanish only if a negative term has the
same exponent. A negative unshifted target boundary cannot coincide with
it. A negative shifted target boundary gives $2u\equiv b-q-1\pmod P$,
with at most two solutions. Each negative source-boundary term has odd
slope and gives one solution. Thus at most $2(r_A+r_B)$ candidates are
emitted, including duplicates. The $P=2$ all-or-empty slope-two case has
at most two parameters; $P=1$ has only empty or full masks.

The compiler deduplicates those candidates by sorting. For each one it
evaluates the complete sparse $F_u$, sorts exponent residues, and sums
**integer signed weights** in each equal-exponent group. It accepts exactly
when every group sum is zero. It does not assume pairwise positive/negative
matching, and it never replaces integer cancellation by parity arithmetic.
The anchor argument makes this a complete search, including an exact empty
answer. The earlier unexecuted trie draft was superseded before declaration;
no trie controls or hidden unit enumeration were run.

The result retains normalized masks, sparse boundaries and terms, every
anchored collision decision, candidate residues, and a small grouped-sum
summary for every candidate. It streams one candidate's sorted terms at
a time. It does not retain a full exponent-group transcript per candidate.
A resource return preserves the committed prefix and work ledger but omits
the solution set, count and representative.

Proper-mask accepted leaves are singleton low-bit balls in increasing
numerical scale order. The empty/full case uses one depth-zero ball. The
same representation gives exact count, membership, rank and unrank.
Access validates types, depths and canonical ordering before shifts and
charges its scans and arithmetic. It operates on a supplied completed pool;
it does not reacquire the alignment problem. No sampling implementation is
claimed, although exact uniform rank sampling can use this acquired pool
without a density penalty.

## 2. Costs and fixed resource policy

Let $R$ be the number of supplied intervals and $r=r_A+r_B$ the number after
normalization. There are at most $4r$ signed terms and $2r$ raw candidates.
Canonical sorting costs $O(R\log(R+2)k)$ bit work. Collision acquisition and
candidate verification have the conservative schoolbook bound

$$
 \widetilde O\bigl((R+1)(k+1)+(r+1)^2(k+1)^2\bigr),
 \qquad \widetilde O\bigl((R+r+1)(k+1)\bigr)
$$

for bit work and live stored bits, respectively, with ordinary index
factors included in the soft bound. The inverse bound uses the classical
quadratic bit bound for Euclid on $O(k)$-bit words; the implementation calls
the exact integer inverse and charges a conservative quadratic proxy.
Deterministic sorting supplies the comparison bound; no constant-time
hash-table assumption is used by the compiler. Count and access costs are
polynomial in the returned descriptor size. The all-unit count can be
exponential in $k$ while its descriptor and count have $O(k)$ bits.

The fixed defaults allow width 8192, 4096 supplied intervals, 16,384 terms
and anchored events, 32,768 raw candidates and output leaves,
268,435,456 logical payload bits, and $10^{13}$ selected bit-work units.
Caps precede candidate materialization and temporary allocations; they do
not conceal an unbounded all-pairs search. The payload ledger accounts for
input normalization, permanent certificate records and width-sized or
term-list scratch. It is not a physical Python memory measurement.

The independent checker has separate fixed limits: $10^{16}$ floor-counter
bit-work units per large case, 256,000,000 raw artifact bytes and
128,000,000 summary bytes. Artifact encoding has a streamed preflight and
a second streamed emission. All capped producer prefixes and access-cap
results are retained. Any unexpected failed control stops the phase and
saves the partial outcomes; no retry is performed. None occurred.

## 3. Small independent controls

The [declaration](../code/results/boundary-collision-alignment-declaration.json)
and [checker](../code/check_boundary_collision_alignment.py) were frozen
before execution. The
[small summary](../code/results/boundary-collision-alignment-small.json)
contains 65,974 compiler calls:

| Family | Calls |
|---|---:|
| Every mask pair for $P=1,2,4,8$, testing every unit scale | 65,812 |
| Named union, normalization, stabilizer and negative cases | 10 |
| Fixed-seed interval unions through width eight | 128 |
| Declared compiler cap controls | 23 |
| Acquired reference pool for access controls | 1 |

The checker evaluates the original affine permutation on literal small
sets, independently of the boundary argument. It checks 530,732 unit maps
and 2,280,430 point images. It also replays 110,356 collision events using
a generic gcd congruence solver and 906,468 signed terms using an
independent coefficient dictionary.

All 65,951 non-cap calls complete. Two cap controls also complete, and 21
return resource limits with no answer, giving 65,953 completed pools in
total. The two completing cap settings are one allowed output leaf and
100,000 bit-work units on the fixed control. Every committed certificate
prefix is checked.

There are 535,222 normal rank, unrank and membership calls. Eight additional
access cap calls return no rank or scale; eight malformed-pool calls reject
negative or huge depths, unsorted singleton leaves, and duplicate leaves
before unsafe shifts. The compiler and access methods use the same frozen
sources throughout.

The compiler work ledger sums to 825,871,678 selected bit-work units, with
32,480 peak logical payload bits over these calls. Access adds 51,016,638
selected units. The recorded phase interval is 16.812 seconds; individual
compiler intervals total 3.114 seconds and independent replay/access
intervals 5.556 seconds. The remaining recorded interval includes result
hashing and gzip artifact generation. This phase clock starts after CLI
declaration checks and stops before final artifact binding and summary
serialization, so it is not presented as complete end-to-end command time.
The summary is 38,735,865 bytes. The selected full transcripts contain
238,377 raw bytes, compressed to 18,922 bytes. All exhaustive cases retain
their deterministic input recipe, result hash, status and work summary.

## 4. All twenty large modular-width controls

At each $k\in\{2048,4096\}$ put $P=2^{k-1}$, $M=2^k$, and
$L=P/4+1$. The positive family is the full interval preimage

$$
 A=\{j:3j+1\bmod P\in[0,L)\},\qquad B=[0,L),
$$

acquired by the three ordinary integer bands, not by visiting its points.
The negative-scale family takes the preimage under $3j+1$ of $[P-L,P)$,
so the aligning physical scale is $-3\pmod M$. These are supplied public
mask constructions, with no factor information or outcome-based selection.

All ten recipes below were run at **both** widths, giving twenty completed
compiler calls and no caps:

| Recipe | Complete exact scale set | Candidates evaluated at each width |
|---|---|---:|
| Three-band preimage, odd target length $L$ | $\{3\}$ | 6 |
| Three-band preimage of $[0,P/2)$ | $\{3,P-3\}$ | 6 |
| Negative-three preimage, odd target length $L$ | $\{M-3\}$ | 6 |
| Equal half masks $[0,P/2)$ | $\{1,P-1\}$ | 2 |
| Equal full masks | Every odd scale: $2^{k-1}$ scales | 0 |
| Equal empty masks | Every odd scale: $2^{k-1}$ scales | 0 |
| $A=[2,P)$, $B=[1,2)\cup[3,P)$ | Empty | 2 |
| Equal masks $[1,P-1)$ | $\{1,M-1\}$ | 2 |
| Unequal cardinalities $[0,P/4)$ and $[0,L)$ | Empty | 0 |
| Reordered touching full-mask pieces | Every odd scale: $2^{k-1}$ scales | 0 |

The known complete sets have independent structural justifications.
Odd-cardinality alignment is unique by unit-group exponentiation, and the
displayed preimage gives its scale. The half-mask cases use the complete
single-interval classification: its stabilizer is $\{1,P-1\}$. For the
equal-cardinality negative, complementing the masks would require a scale
carrying $\{1,3\}$ onto $\{1,5\}$. The only candidates from the image of
one are 1 and 5, and both fail at these widths. The complementary sign
mask has missing set $\{1,-1\}$, with stabilizer precisely $\{1,-1\}$.
Empty/full and unequal-cardinality answers are immediate.

In addition to those known-set checks and complete boundary-candidate
replay, the checker verifies every one of the 48 proper-mask candidates
using the frozen Euclidean modular-progression counter. It computes the
image intersection cardinality and tests equality with the original mask
cardinality. Signed multipliers and negative offsets are used where
appropriate. This is independent of sparse-boundary cancellation. It does
not enumerate all large scales. The large domains are never materialized.

All accepted proper scales receive rank/unrank roundtrips; each all-unit
pool checks ranks zero, middle and last. There are 68 large access calls.
The compiler's twenty ledgers total 41,650,781,624 selected bit-work units,
with a maximum logical payload of 830,784 bits. Independent floor checks
add 29,368,025,592 units, and access adds 7,212,210 units. Actual producer
intervals total 0.014856 seconds and replay/access intervals 0.052903
seconds. The recorded phase interval is 0.111308 seconds with the same
clock exclusions described above; the process-execution tool measured
0.334 seconds for the whole large command. These observations are not
runtime bounds or factoring rates.

The [large summary](../code/results/boundary-collision-alignment-large.json)
is 20,201 bytes. The full twenty-case artifact has 520,498 raw JSONL bytes,
compressed to 41,956 bytes. Both streamed encoding passes, input/result
hashing, floor work and access work have separate retained ledgers. The
full-mask answers $2^{2047}$ and $2^{4095}$ are counts of accepted scales,
not objects that were enumerated.

## 5. Bindings and remaining arithmetic scope

| Artifact | SHA-256 |
|---|---|
| Compiler | `04c643141f16b31ac8bc7aa8143d19f802b5961e39238c796dac3b857417039f` |
| Checker | `452dc65de2f672d659824a29cfe40a7d8a0a5405010009e9c874a500c5af325b` |
| Declaration | `61a93171d8696a4a1cd0f3155bcbdd629fba796ed3a3ceebbfa7523eb9e39d35` |
| Small summary | `b7b832f72255ebbbdd1e22962ec30227fc40f297a913546887168e46d171270d` |
| Large summary | `2e970ffdef3e78eefa99527e7988b405ccfbf165f32b3a9375d315ee2f6b53f9` |

The declaration also binds the unchanged floor-sum helper. Every result
binds its declaration and source bytes. The executed commands were, once
each after declaration and review:

```sh
python3 code/check_boundary_collision_alignment.py small --execute
python3 code/check_boundary_collision_alignment.py large --execute
```

For reproduction, use a disposable checkout retaining the declaration and
all source bindings, with only this stage's generated result destinations
absent. The commands refuse existing destinations. Do not overwrite the
frozen research records.

This completes exact acquisition of all scales aligning two *supplied*
interval unions. It removes an alignment-search assumption for those
masks, including even-cardinality cases. It does not guarantee that the
unresolved factor-prefix residuals admit such alignment, that useful
aligned submasks can be found with sufficient total coverage, or that
contracting the remaining expression has polynomial expected work. Those
questions remain distinct from the exact algorithm and controls here.

# Exact symbolic profiles for all dyadic origins

There is a polynomial-time acquisition theorem for the geometric score of
the translated dyadic decomposition. It applies to two supplied intervals
and the fixed four affine unit symmetries. It acquires the score for every
even translation without enumerating those translations. It does not assert
that any origin has a polynomially bounded residual score.

The implementation is [dyadic_origin_profile.py](../code/dyadic_origin_profile.py).
Its cells are exact integer affine formulas, obtained by symbolic endpoint
operations and exact comparison crossings. No inverse values, numerical
origin scores, interpolation, root solver, or residual counter are used by
the compiler.

## 1. The score being acquired

Fix ordinary intervals $I,J\subset[0,2^m)$ and an odd numerator $N$.
Choose an even origin $v=2w$ and conjugate inversion by translation:

$$
 f_v(x)=N(x+v)^{-1}-v\pmod{2^m}.
$$

Translate both masks by $-v$. Use the half-turn decomposition, with only
empty and full masks stopping a branch. In particular, disable the earlier
matched-mask ancestor shortcuts. The recurrence's half-turn root term is
still retained. Every emitted residual rectangle is translated back by
$+v$ at its own modulus and split into ordinary intervals if it wraps.
Each resulting ordinary rectangle is scored separately.

At modulus $2^k$, let $L$ be the earlier chart leaf bound. For each of the
four scales $u\in\{1,-1,1+2^{k-1},-1-2^{k-1}\}$, let

$$
 D_u=\#\bigl((I'\cap\text{odd})\mathbin{\triangle}
                      u^{-1}(J'\cap\text{odd})\bigr).
$$

The rectangle contributes

$$
 c(I',J')=1+\min(L,D_1,D_{-1},D_{1+2^{k-1}},D_{-1-2^{k-1}}).
$$

The added one accounts for a residual query even when its boundary size
is zero. These scales act on the original inverse coordinates after
translation back. Negation is not assumed to commute with the translated
involution. Width one has no residual split and contributes no level score.

Writing $r=k-1$, the acquired profile has the form

$$
 \boxed{\Lambda(w)=\sum_{r=1}^{m-1}h_r(w\bmod2^r).}
$$

Each $h_r$ is a nonnegative, integer-valued, piecewise-affine function on
$0\le w<2^r$. The representation stores cells
`{lo, hi, slope, intercept}` with
$h_r(w)=\text{slope}\,w+\text{intercept}$ for integer
$\text{lo}\le w<\text{hi}$.

The score bounds a particular menu of certified residual evaluators after
polynomial setup factors are included. It is not their measured running
time or their exact capped completion event. Root work and decomposition
setup remain separately bounded polynomial work.

## 2. Why a level depends only on low origin bits

Use odd-residue indices: physical unit $2j+1$ has index $j$. The original
circle has size $Q=2^{m-1}$; a level-$r$ block has size $q=2^r$.
An ordinary input interval becomes one cyclic interval after translation
by $-w$, with at most two boundary points.

A block is partial in both masks exactly when it contains a boundary of
each mask in its interior. There are at most two such blocks at a given
level. A partial descendant cannot be hidden by an empty or full ancestor:
an empty ancestor has empty descendants, and a full side of an ancestor
remains full on all its descendant blocks. Thus every block partial in
both masks is visited by this policy. This statement would fail with
additional matched-mask ancestor stopping rules.

Changing $w$ by a multiple of $q$ rotates the global blocks by an integer
number of blocks. Their local mask geometry is unchanged. Translating the
resulting residuals back at that level also uses only $w\bmod q$.
Consequently the sum of that level's residual scores depends only on
$w\bmod q$, proving the displayed additive form.

## 3. A constant number of affine cells at each level

Fix $r$ and restrict the parameter to $0\le w<q$. For a fixed original
endpoint $a$, its shifted block index is

$$
 \left\lfloor\frac{a-w}{q}\right\rfloor
$$

up to the cyclic block index. It changes at most once on this parameter
range. Whether the endpoint lies exactly on a cut is handled separately
by the exact equality event. Candidate partial blocks are acquired from
the two source endpoints; intersections with the target mask determine
which candidates are partial on both sides. There is no scan over all
$Q/q$ blocks.

On a cell with fixed block identities, local endpoints are affine in $w$
with slope $-1$ or zero. Clipping at zero, the half-block, and the block
end; sorting endpoints; and taking XOR interval masks introduce only
comparisons between affine expressions. There are a constant number of
endpoints at a node, and at most two nodes per level. Each comparison has
at most one crossing on an existing cell.

Translating a residual back adds $w$ to its local endpoints. Its endpoint
slopes become zero or one. A wrap at the local modulus adds only a
constant number of further cuts. On odd indices the four scales act as
$j\mapsto\pm j+c$ modulo $q$. Their images therefore remain unions of
at most two ordinary intervals, again with affine endpoints on cells.

Lengths and intersection lengths are acquired by differences, minima,
maxima, and finite sums. The four boundary sizes and the chart bound are
therefore piecewise affine. Taking their minimum introduces only affine
equality crossings. All coefficients are integers because odd-index
coordinates remove parity rounding from the moving endpoints. The
original physical endpoints are divided by two once, before translation.

This is a fixed finite composition of constant-size interval operations,
independent of $m$ and $r$. It yields an absolute constant bound on the
number of cells per level; that bound need not be a small practical
constant. The claim concerns precisely this four-scale catalogue. An
arbitrary odd multiplier can produce many wraps and is not covered by
this constant-cell argument.

## 4. The symbolic acquisition algorithm

The compiler represents every endpoint or score by an affine expression
$aw+b$ on a supplied integer parameter interval $[l,h)$.

For a strict comparison $aw+b<0$, affine monotonicity shows that the
comparison is constant if its two endpoint extrema have the same truth
value. If it changes, the exact integer cut is

$$
 \left\lceil-b/a\right\rceil\quad(a>0),\qquad
 \left\lfloor b/(-a)\right\rfloor+1\quad(a<0).
$$

The compiler splits at this cut and executes the symbolic program again
on the two subintervals. These endpoint extrema certify a known affine
expression; they are not samples used to infer or fit a score.

A floor division of $aw+b$ by a positive constant is handled similarly.
If its endpoint quotients coincide, the quotient is that constant
throughout the interval. Otherwise, split where the first quotient changes.
For the quotient at the left endpoint $t$, the next cut is

$$
 \left\lceil\frac{d(t+1)-b}{a}\right\rceil\quad(a>0),\qquad
 \left\lfloor\frac{b-dt}{-a}\right\rfloor+1\quad(a<0).
$$

All quotient operations here are endpoint wraps or block indices. Their
slopes are bounded by an absolute constant, and their moduli are at least
the level's parameter span or a fixed fraction of it. Thus they introduce
only a constant number of quotient regions; the algorithm does not
create one region per origin.

On a terminal symbolic cell every branch and quotient has been certified
constant. The returned affine score is consequently valid for every
integer in that cell by induction through the program. Exact splits
preserve coverage without overlap; adjacent cells with identical affine
coefficients are merged. No approximate arithmetic is used.

There are $O(m)$ final cells overall, each with $O(m)$-bit data. A
conservative elementary bit-work bound is $O(m^3)$, allowing quadratic
cost for every fixed-size integer operation at each level; descriptor
storage is $O(m^2)$ bits. This is an acquisition theorem for the score
functions. The separate problem of counting or finding seeds with
$\Lambda(w)$ below a supplied budget must still charge its own work.
Existence of a sufficiently cheap seed for arbitrary factor queries is
not a consequence of this theorem.

## 5. API, caps, and accounting

`acquire_level(bits, incoming, target, r)` returns one complete cell list
or a resource exit. `acquire_profile(bits, incoming, target)` returns
`levels[r-1]`, suitable for the low-prefix cost pool, together with all
per-level records. Physical intervals are half open.

Caps apply **separately to each level**. They are not a single shared
profile budget. A complete $(m-1)$-level profile can therefore consume up
to $(m-1)$ times a per-level execution, cell, or symbolic-operation cap.
The saved controls sum every level's actual work counters. This reset
policy is explicit and does not justify reporting one level's cap as the
whole-profile cost.

Resource exits contain no complete `cells` field; any acquired cells and
pending intervals are diagnostic partial results. Work records count
symbolic executions, exact parameter splits, raw and merged cells,
comparisons, divisions, affine operations, and a selected bit-work proxy.
The proxy is not a CPU timer or a physical-memory limit. Its zero
`numerical_origin_evaluations` counter means that the compiler never calls
the ordinary per-origin decomposition; it still performs the algebraic
endpoint-bound calculations described above.

The [declared checker](../code/check_dyadic_origin_profile.py) compares
all origins of each small declared interval pair against the separately
implemented and literal-parity-checked
[translated reference](../code/translated_inverse_reference.py). Those
reference calls belong to verification work, not to symbolic acquisition.
The declaration also specifies complete 2048-/4096-bit input-derived
profiles as a separate phase. No conclusion about their outcome is made
before that phase completes.

## 6. An all-origin obstruction for this particular score

There is a useful sharp limitation on the current four-scale score.
Suppose the odd masks satisfy $I\subset J\subset[0,M/4)$, where
$M=2^m$. Let $a=\#I$ and $b=\#(J\setminus I)$, and assume

$$
 a\le 2^{\lceil m/2\rceil-1}.
$$

For every even translation, the top-level score obeys

$$
 \boxed{h_{m-1}(w)\ge\min(a,b).}
$$

To prove it, fold the translated masks modulo $H=M/2$. Folding is
injective on $J$: no two points of a set contained in the first quarter
differ by $H$. Therefore the root node has $A\subset B$ and
$D=A\mathbin{\triangle}B=B\setminus A$. After translation back, its
source pieces select one of $x,x+H$ for each $x\in I$, while its target
pieces select one of $y,y+H$ for each $y\in J\setminus I$. Their total
masses remain $a$ and $b$.

No two distinct odd points in the first quarter belong to the same orbit
under negation and the half-turn. Hence the four affine images give zero
overlap for every source/target piece pair. If the piece sizes are
$a_i,b_j$, every boundary score is $a_i+b_j$, while the assumed chart cap
gives $L=\min(a_i,b_j)$. The decomposition emits the full Cartesian
list of these pieces. Thus

$$
 h_{m-1}(w)\ge\sum_{i,j}\min(a_i,b_j)\ge\min(a,b).
$$

For the last inequality, if $b\ge a$, then for every $i$,
$\sum_j\min(a_i,b_j)\ge a_i$; sum over $i$. The other case is
symmetric. When both masses are positive, the additional per-rectangle
setup contribution also gives $h_{m-1}(w)\ge\min(a,b)+1$.

The public initial factor boxes in the declared large controls satisfy
these hypotheses at their padded modulus. Here $a$ is of order
$\sqrt N$, and $b$ is much larger. Consequently a polynomial budget in
$\log N$ cannot admit an origin under this particular geometric proxy
for the full input family. A more effective search over rare origins
cannot remove this obstruction because it holds for every origin.

This lower bound concerns the acquired additive proxy and its four-scale
menu. It does not lower-bound actual chart completion, joint evaluation
of residual tensors, stronger scales, or arbitrary factorization
algorithms. The constructive next requirement is an evaluator or score
that accounts for additional joint residual structure.

## 7. Completed declared controls

The first declared small pass completed without a source correction or
restart. It acquired 2,310 profiles comprising 4,575 levels: all interval
pairs at widths two and three, then twelve fixed-seed pairs per width
four through eight. All 11,526 independently acquired per-origin reference
results agree, giving 34,986 level comparisons. The largest observed
small profile level has 42 cells. All fifteen declared cap controls exit
without a complete cell table.

Small profile acquisition used 17,599 symbolic executions and 5,446,807
symbolic operations. Cap controls add 32 executions and 8,439 operations;
these are retained separately in the complete cap records. The reference
origin calls are verification work and are not hidden in the compiler's
zero-origin-evaluation counter.

The two separately declared large controls also completed once without
retuning or restarting. They use the original public initial factor
intervals, with padded modulus width $m=n+\lceil n/2\rceil$.

| Input bits | Modulus bits | Levels | Cells | Maximum cells per level | Symbolic operations | Acquisition seconds |
|---:|---:|---:|---:|---:|---:|---:|
| 2048 | 3072 | 3071 | 21,510 | 13 | 23,971,380 | 43.716 |
| 4096 | 6144 | 6143 | 43,014 | 13 | 47,934,801 | 105.858 |

The acquisition timers include the symbolic compilation phase, excluding
final JSON serialization and compression. No large per-origin reference,
root solver, inverse evaluator, residual counter, admission-pool evaluator,
or factor readout was called. The entire profiles are retained in the
compressed record, not reconstructed from a few test origins.

The original generic aggregate sums every per-level work field. In
particular its aggregate `max_integer_bits` is a **sum of per-level
maxima**, not a global peak. The read-only audit labels that sum explicitly
and supplies the true peaks: 3,073 and 6,145 bits. All individual level
records retain their correctly labeled maxima. Per-input aggregate
executions are 70,631 and 141,283; their sum is 211,914.

A separate read-only audit checks coverage, nonnegativity, cell merging,
all ledger equalities, source bindings, and the all-origin obstruction
certificate. It finds that the exact minimum of each saved top-level
profile is **$a+1$**, attaining the bound including setup. The respective
source masses $a$ have 1,023 and 2,047 bits. This calculation reads the
acquired affine cells; it does not enumerate origins or rerun the producer.
It certifies an empty admission set for every budget below that top-level
minimum. It does not independently rederive every large symbolic formula;
that semantic claim rests on the acquisition proof, source review, and the
separate all-origin small checks.

The full large JSON has 325,963,411 bytes and is retained losslessly as
32,419,322 bytes of deterministic gzip. Both hashes are recorded. File
compression is additional packaging work and is excluded from the stated
acquisition timings.

Artifacts:

- [Declaration](../code/results/dyadic-origin-profile-declaration.json).
- [Small controls and cap records](../code/results/dyadic-origin-profile-small.json).
- [Large summary](../code/results/dyadic-origin-profile-large-summary.json) and [complete compressed profiles](../code/results/dyadic-origin-profile-large.json.gz).
- [Read-only certificate auditor](../code/audit_dyadic_origin_profiles.py) and [audit result](../code/results/dyadic-origin-profile-audit.json).

```sh
python3 code/check_dyadic_origin_profile.py small
python3 code/check_dyadic_origin_profile.py large
python3 code/audit_dyadic_origin_profiles.py
```

The acquisition and obstruction arguments above are ordinary mathematical
proofs. This note does not claim a Lean verification of the Python compiler.

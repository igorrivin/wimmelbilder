# Exact pools under costs of low-bit prefixes

An exponentially rare set of words can still have a compact, exactly acquired count and rank map. This note proves that conclusion for supplied nonnegative piecewise-affine costs on nested low-bit prefixes. The implementation is [prefix_cost_pool.py](../code/prefix_cost_pool.py). It counts, ranks, and unranks the admitted words without enumerating their ambient cube. Its bound is polynomial in the numerical budget, not in the budget's bit length.

The cost tables are inputs. Acquiring an arithmetic cost profile, showing that its admitted pool is nonempty, and connecting its score to a useful exact computation are separate obligations. The [dyadic-origin profile](dyadic-origin-profiles.md) is one separately acquired input format; this generic pool does not assert that its score admits a cheap origin on a factor query.

## 1. Supplied costs and exact recurrence

Fix a word width $m\ge0$ and an integer budget $K\ge0$. At each level $1\le k\le m$, supply a total nonnegative integer function $h_k$ on $[0,2^k)$ as a sorted partition into half-open integer intervals. On a piece its formula is $h_k(x)=a x+b$, with integer coefficients. Also supply an optional hard mask $A_k$, a disjoint union of half-open intervals in that domain. Omitting a mask means the full domain.

The admitted pool is

$$
 \mathcal V_K=\left\{v\in[0,2^m):
 v\bmod2^k\in A_k\ \text{for every }k,\quad
 \sum_{k=1}^m h_k(v\bmod2^k)\le K\right\}.
$$

All interval endpoints and coefficients are exact integers. Negative slopes are allowed, but the function must be nonnegative on every integer in its piece. Checking the two integer endpoint values certifies that condition for an affine formula.

First intersect the ordered cost pieces with the ordered hard-mask pieces. Their common refinement has at most the sum of the two piece counts. Acquire the intervals of each cost level $0\le t\le K$: a constant piece either contributes its whole interval or nothing; a nonconstant affine piece contributes at most the singleton integer solution of $a x+b=t$. Costs above $K$ can be omitted because all other costs are nonnegative. This preparation does not visit every word in a piece. It tests the $K+1$ numerical cost values.

Let $F_k(x,b)$ count the admitted low-$k$ words below $x$, with the first $k$ costs totaling at most $b$. Here $0\le x\le2^k$ and $0\le b\le K$. At level zero,

$$
 F_0(0,b)=0,\qquad F_0(1,b)=1.
$$

Put $H=2^{k-1}$. Every previous admissibility condition and previous cost depends only on the residue modulo $H$. Consequently its two-copy prefix count is

$$
 P_k(y,b)=\left\lfloor\frac yH\right\rfloor F_{k-1}(H,b)
                  +F_{k-1}(y\bmod H,b),\qquad 0\le y\le2H.
$$

For every acquired constant-cost interval $[l,r)$ at level $k$, write its cost as $t$. Disjointness and the remaining budget give

$$
 \boxed{F_k(x,b)=
 \sum_{\substack{[l,r)\text{ acquired at level }k\\t\le b}}
 \left(P_k(\min(x,r),b-t)-P_k(\min(x,l),b-t)\right).}
$$

The guard $t\le b$ is essential. Each difference counts a nested interval of the previous admissible set; it is not an independence approximation. The endpoints $y=H$ and $y=2H$ contribute one and two complete copies respectively. Induction on $k$ proves the recurrence and the final answer $|\mathcal V_K|=F_m(2^m,K)$.

[PrefixBudgetRecurrence.lean](../formalization/Wimmelbilder/PrefixBudgetRecurrence.lean) checks the finite cost-level partition, supplied disjoint-piece count, clipped interval difference, and two-copy lift. In particular, `interval_piece_budget_recurrence` permits a supplied masked pool. The low-bit instantiation, iteration, data acquisition, and Python implementation are ordinary proofs and checked code, not a kernel-verified implementation; the [formalization note](prefix-budget-formalization.md) states that boundary precisely.

## 2. Why the endpoint state space stays polynomial

Let $c\ge1$ bound the combined cost/mask piece count at a level. The acquired constant-cost intervals number $O(c(K+1))$ per level. Across all levels there are $O(cm(K+1))$ endpoint origins.

Every recursive endpoint is either zero, a full domain endpoint, or a supplied endpoint reduced modulo a lower power of two. To see this, clipping chooses one of its two input endpoints; taking a residue simply truncates that chosen endpoint. Repeating the operation creates no new endpoint type. A separately requested prefix $x$ contributes its own chain of truncations.

There are therefore $O(cm^2(K+1))$ level/endpoint pairs and, after allowing all remaining budgets, at most

$$
 O\bigl(cm^2(K+1)^2\bigr)
$$

distinct states $(k,x,b)$ needed for the initial count and any endpoint requests used by unranking. Each state scans $O(c(K+1))$ acquired intervals and makes at most three lower-level requests per interval after combining equal full-copy terms. A count has at most $m+1$ bits. With $B=m+\lceil\log_2(K+1)\rceil+1$, a conservative bound for the numerical recurrence is

$$
 O\bigl(c^2m^2(K+1)^3 B\bigr)
$$

bit work, up to deterministic dictionary/index factors. The cached numeric payload is $O(cm^2(K+1)^2 B)$ bits, plus the input, acquired intervals, and index metadata. For $m=0$ the single empty word is handled directly; the displayed asymptotics concern $m\ge1$.

Preparation is also charged. If coefficient and endpoint bit lengths are at most $L$, testing and solving the $K+1$ levels on each intersected affine piece takes polynomial work; the elementary bound $O(cm(K+1)(L+m+\log(K+1)+1)^2)$ is sufficient. The cost-table acquisition that produced those supplied coefficients is not included in this bound.

A general prefix or rank request can introduce one new endpoint origin, hence at most $O(m(K+1))$ additional potential states. For $q$ such queries this additional contribution is linear in $q$. Unranking only intersects and truncates already supplied interval endpoints, so it remains within the endpoint closure above. The lazy implementation need not have cached every such endpoint after its initial total count: cancellation of equal remainders can make a total count skip requests later needed by unranking. Those later acquisitions are charged.

Without costs, if each $A_k$ is a union of at most $c$ intervals, the budget coordinate disappears. The same proof gives $O(cm^2)$ states, $O(c^2m^3)$ bit work up to index factors, and $O(cm^3)$ cached bit storage. The number of admitted words and the number of connected components of their set may still be exponential.

The Python implementation uses exact tuple-key dictionaries and charges a logical key-bit proxy for every lookup and insertion. This is not a worst-case guarantee against Python hash collisions. A deterministic comparison map or exact trie realizes the state-count bound with the corresponding comparison/index factors; that realization is not silently attributed to the current dictionary implementation.

## 3. Rank, unrank, and rare pools

For an admitted word $v$, its zero-based rank in increasing integer order is $F_m(v,K)$. The implementation first verifies membership and cost; an excluded word returns `member=False` rather than a rank.

To unrank, maintain a current level, a clipped interval, a remaining budget, and a rank. Scan the acquired constant-cost intervals in increasing order, intersect them with the current interval, and split each intersection into its lower and upper $H$-sheets. The mass of a sheet interval $[a,z)$ is the exact difference

$$
 F_{k-1}(z,b-t)-F_{k-1}(a,b-t).
$$

Subtract complete earlier masses until the rank lies in one block. Record that sheet's high bit, reduce the interval modulo $H$, subtract its cost, and descend. These blocks are disjoint and ordered. At level zero there is one word and residual rank zero. This proves that rank and unrank are inverse bijections between $\mathcal V_K$ and $\{0,\ldots,|\mathcal V_K|-1\}$.

With the required endpoint states already acquired, the scan uses $O(cm(K+1))$ interval operations per unrank, on at most $O(m+\log(K+1))$-bit data. The current lazy implementation additionally pays for any missing recurrence states. It uses an explicit stack for the recurrence, so a 4096-bit word does not require 4096 Python recursive calls.

An exact uniform rank followed by unrank gives an exact uniform admitted word. With unbiased random bits, ordinary rejection from the next power of two uses fewer than two proposals in expectation when the pool is nonempty; a finite proposal cap must return inconclusive. The module implements count/rank/unrank, not a random-bit source or a capped random sampler. Finding the first admitted word needs no randomness: unrank zero suffices.

This avoids rejection from the full $2^m$-word cube. For example, the words of popcount at most two number $1+m+\binom m2$, although their ambient density is exponentially small. Counting and unranking that pool does not require an inverse-polynomial density assumption.

More generally, after an exact nonnegative score has been acquired in this format, doubling a budget finds an admitted word in polynomial work whenever some word has polynomial score and the widths, piece counts, and coefficient lengths are polynomially bounded. This uses polynomial dependence on numerical $K$. If the acquired score is only an upper bound on a different cost, the existence premise must concern that acquired upper bound. A word with small actual running time need not have a small conservative score.

In particular, generic rare-pool acquisition does not overcome an all-origin lower bound on the current arithmetic score. For the nested first-quarter factor boxes, the [top-level obstruction](dyadic-origin-profiles.md#6-an-all-origin-obstruction-for-this-particular-score) makes the present independent-residual score large for every origin. There is then no small-budget pool to find. A more informative joint residual cost representation would be a different arithmetic acquisition task.

## 4. API and resource semantics

Construct `PrefixCostPool(levels, budget, allowed=None, caps=None)`. The level at index `k-1` is a total sorted list of dictionaries with exactly `lo`, `hi`, `slope`, and `intercept`. A hard-mask entry is `None` or a sorted disjoint list of nonempty interval pairs; an empty list forbids that entire level.

The methods are `count()`, `count_below(x)`, `rank(word)`, and `unrank(rank)`. They share one acquired table, cache, and cumulative budget. Input preparation is lazy and occurs on the first call. Invalid inputs raise `ValueError`; a resource exit returns a JSON-safe record with its reason, stage, active recurrence state, and accumulated counters. It returns no count, rank, or word for the interrupted operation. The pool remains capped on later calls.

The frozen defaults are:

| Resource | Cap |
|---|---:|
| Word bits | 4096 |
| Supplied integer bits | 8192 |
| Numerical budget | 64 |
| Supplied cost/mask pieces | 32,768 |
| Acquired level intervals | 262,144 |
| Started recurrence states | 250,000 |
| Logical payload bits | 268,435,456 |
| Selected work units | 2,000,000,000 |

Counters include input reading/validation, piece refinement and cost-level tests, arithmetic operand-bit charges, cache-key work, transitions, rank/unrank scanning, and word assembly. The state and interval limits are checked before insertion. Major multiplication and division operations are charged before execution. Some scalar/index work is grouped into explicit charges; this is a selected-work model, not an instruction-level cost proof. A charge crossing the work limit can be visible in the failed record.

Payload reservations account for internal copied piece data, acquired interval and cache data, and temporary recurrence frames. Caller-created input containers and Python allocator/object overhead are outside that payload proxy. The checker records large input-builder payload and time separately. The payload cap is not a measured physical-memory limit. Interrupted stack frames are released; acquired and conservatively reserved cache payload remains charged.

## 5. Declared checks and actual word widths

The [declaration](../code/results/prefix-cost-pool-declaration.json) was written before the first producer call. One complete pass of [check_prefix_cost_pool.py](../code/check_prefix_cost_pool.py) produced the [frozen results](../code/results/prefix-cost-pool-checks.json); there was no cap increase or repeated producer pass.

The small grid covers popcount costs at widths zero through eight, with and without hard bit masks, and seeded arbitrary piecewise-affine costs at widths one through seven. The latter include negative slopes, empty masks, multiple hard intervals, and budgets zero through four. Independent literal evaluation checked 620 pools, 24,386 words, 25,006 prefix-count endpoints, and all 669 accepted rank/unrank pairs. There are also 360 cap/threshold controls, including a cap during unranking after a completed count, and four malformed-input controls. Successful controls must give the exact result; capped operations must omit the interrupted answer and remain capped.

The large controls use actual 2048- and 4096-bit **seed-word domains**, with one cost for each set bit. They do not use a semiprime, factor fixture, or arithmetic-origin profile. Each count was checked against the independent binomial formula, and ranks zero, middle, and last were checked against a separate binomial unranking algorithm. Singleton pools have only one distinct test rank, giving fourteen large rank/unrank witnesses in total.

| Seed bits $m$ | Budget | Exact count | States after count | Count seconds | Final cumulative work proxy |
|---:|---:|---:|---:|---:|---:|
| 2048 | 0 | 1 | 2,048 | 0.0485 | 136,832,066 |
| 2048 | 1 | 2,049 | 4,095 | 0.0787 | 297,052,630 |
| 2048 | 2 | 2,098,177 | 6,141 | 0.1038 | 354,825,524 |
| 4096 | 0 | 1 | 4,096 | 0.0946 | 546,314,310 |
| 4096 | 1 | 4,097 | 8,191 | 0.1610 | 1,185,583,601 |
| 4096 | 2 | 8,390,657 | 12,285 | 0.2193 | 1,417,223,492 |

The timing column measures initial pool counting, with input-builder time separately recorded. The final work column also includes the later rank/unrank calls. These can acquire further states: the final 4096-bit, budget-two pool has 15,913 cached states, 97,248,940 logical retained payload bits, and 147,069,430 peak logical payload bits. These are representation counters, not RAM measurements. All large counts reached stack depth $m$ without language recursion. The entire declared check pass took approximately 1.75 seconds in this environment; this is not an asymptotic performance theorem.

Reproduce into new records without overwriting the frozen ones:

```sh
python3 code/check_prefix_cost_pool.py \
  --declaration code/results/prefix-cost-pool-declaration.local.json \
  --output code/results/prefix-cost-pool-checks.local.json
```

The result binds the exact producer and checker source hashes and the declaration hash. The frozen producer hash is `3f2468b909f9e78b0fb03f215c3b9705d013a625e864c74a054509731f6c2e5d`; the checker hash is `093b4538096bee9eb56f6e8c5252be8c18f242e046fecffe7e9bff21acac5605`.

The earlier [fixed-selector mask counter](carry-mask-composition.md) handles an interval with fixed digit pins after its arithmetic reductions. The present module handles a supplied sum of costs and hard masks across all nested low-prefix widths. Neither result by itself supplies a useful arithmetic profile or a general factoring rate.

## 6. Small end-to-end origin composition

A separate [composition checker](../code/check_origin_profile_pools.py) connects the acquired symbolic profiles to this pool and then to exact inverse parity. Its [declaration](../code/results/origin-profile-pool-declaration.json) fixes widths $m=4,6,8$, four interval recipes, and budgets $0,1,4,16,64$, for twelve profiles and sixty pools. With $M=2^m$, the recipes are:

| Shape | Source interval | Target interval |
|---|---|---|
| Nested | $[2,M/8)$ | $[1,M/4)$ |
| Near | $[M/4,3M/4)$ | $[M/4+2,3M/4+2)$ |
| Skew | $[1,\lfloor M/3\rfloor)$ | $[M/2+1,\lfloor5M/6\rfloor)$ |
| Halves | $[0,M/2)$ | $[M/2,M)$ |

Each symbolic profile is acquired once. Independently, the numeric translated reference evaluates every even origin, at most 128 per shape, retaining its level scores and work. This enumeration is verification work; the symbolic compiler and pool do not enumerate origins. For every budget, the pool count is compared with the literal list of reference-admitted origins. The first, middle, and last ranks, when present, are unranked and ranked back with their exact scores checked.

Every selected origin also receives a full parity evaluation at the declared odd numerator $N=M-3$. The checker retains the exact translated decomposition, all fixed-root obligations, and every residual evaluator result. It chooses the backend of smallest certified parameter, with the declared tie order: chart, identity boundary, negative boundary, half-turn boundary, negative-half-turn boundary. Its final parity is compared with literal inversion on the original source interval. This certifies the small composition; it is not a factor search or a large admission test.

The [completed record](../code/results/origin-profile-pool-checks.json) has 672 independent origin references, 4,320 level equalities, 162 selected rank roundtrips and parity evaluations, and six empty pools. The selected parity evaluations used 356 root calls, 83 chart calls, and 49 boundary calls; the independent original-rectangle comparisons used 240 literal inversions. Every comparison passes. The sixty pool sessions use 1,712,563 cumulative selected-work units; their twelve symbolic profiles use 258,697 symbolic operations. These are different counters, not quantities to add as elapsed time.

| Modulus bits | Shape | Counts at budgets $0,1,4,16,64$ |
|---:|---|---|
| 4 | Nested | 8, 8, 8, 8, 8 |
| 4 | Near | 4, 4, 8, 8, 8 |
| 4 | Skew | 6, 6, 8, 8, 8 |
| 4 | Halves | 8, 8, 8, 8, 8 |
| 6 | Nested | 0, 0, 0, 26, 32 |
| 6 | Near | 4, 4, 8, 32, 32 |
| 6 | Skew | 14, 14, 14, 32, 32 |
| 6 | Halves | 32, 32, 32, 32, 32 |
| 8 | Nested | 0, 0, 0, 10, 128 |
| 8 | Near | 4, 4, 8, 80, 128 |
| 8 | Skew | 46, 46, 46, 54, 128 |
| 8 | Halves | 128, 128, 128, 128, 128 |

The width-four nested source contains no odd word. A score-zero origin means the decomposition requires no scored residual work; root obligations and setup still exist where applicable. Neither score zero nor nonempty admission is a factor claim.

Six additional controls check profile caps, pool acquisition caps, and an unrank cap after a completed count. The interrupted stage returns no complete profile, count, or word. Each pool's count and rank operations share one cumulative budget. Profile caps reset per level, and residual-backend caps reset per call; all returned ledgers are retained. There is no claim of one shared cap over the entire verification grid.

This composition grid executed twice. The first declared execution passed all numerical loops but failed while packaging its final JSON: a relative CLI path was passed to a binding routine expecting an absolute path. No numerical source or cap changed. The [initial declaration](../code/results/origin-profile-pool-initial-declaration.json) and [failure history, including the initial checker source](../code/results/origin-profile-pool-run-history.json), are retained. The repair resolves the path before hashing; the identical declared grid was then repeated successfully. The final record and its approximately 0.60-second timer cover the second execution. The first execution's detailed in-memory ledgers were lost at serialization, so they are not misrepresented as retained measurements; its repeated calls and work are additional to that record. The separate generic pool checks in §5 did complete in one pass.

```sh
python3 code/check_origin_profile_pools.py \
  --declaration code/results/origin-profile-pool-declaration.local.json \
  --output code/results/origin-profile-pool-checks.local.json
```

The composition declaration binds all producer dependencies and the prior-execution history. The frozen checker hash is `9f2e21815ec4be72719ecd7e4fb101b2de69e3e69ac12dc1228884d08203877b`. No large profile was passed to the pool: the separate exact top-profile certificates already exclude polynomial-budget admission for the declared initial factor boxes under this score.

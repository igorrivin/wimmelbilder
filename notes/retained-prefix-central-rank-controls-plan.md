# Retained-cut readout and exact central-rank controls

This is a **source-only design candidate**, not an execution declaration.
The checker, exact metadata/archive limits, source bindings and commands
must pass review before preparation, declaration or arithmetic calls.
No prior experiment is rerun or changed by this plan.

The producer is the new
[retained-cut core](../code/retained_prefix_alignment_readout.py), under its
[contract](retained-prefix-alignment-readout-plan.md). Its supplied
`excluded_labels` are trusted original-valued zero premises. The driver
must derive every such premise from the retained, previously checked
candidate intervals; it must not use the control factors to construct
the input, choose a rank, filter a candidate or route a history.

## 1. A finite test of actual histories

Use exactly these six distinct-odd-semiprime controls:

| $N$ | Control-only prime factors | $n$ | $S=\lfloor\sqrt N\rfloor$ | Full odd-source mass |
|---:|---|---:|---:|---:|
| 589 | 19, 31 | 10 | 24 | 11 |
| 667 | 23, 29 | 10 | 25 | 12 |
| 703 | 19, 37 | 10 | 26 | 12 |
| 713 | 23, 31 | 10 | 26 | 12 |
| 851 | 23, 37 | 10 | 29 | 14 |
| 899 | 29, 31 | 10 | 29 | 14 |

All inputs are retained, including any that finish at their first
acquisition. The independent checker validates the small factor/prime
metadata; the producer receives only public input geometry and caps.

Fix the public terminal threshold

$$
                    B(n)=\max(4,\lfloor n/2\rfloor)=5.
$$

Begin each input with the full odd integers in $[2,S]$, no exclusions,
and the single initial core call with `retained_cuts=[]`, `target_cut=2`.
This acquires the whole local relation family before selecting a central
rank. The initial target is the all-source safe sum, not a replacement
for the subsequent central-cut queries.

After every completed checked call, use its **C** retained candidate
intervals as the next policy state. If their mass $M$ is at most $B(n)$,
enumerate those candidates in increasing order, paying for each public
divisor test, and stop that branch at the first verified proper divisor.
The test records its attempted prefix. A nonempty sound set contains the
smaller prime; failure to find a divisor after exhausting a terminal set
is an audit failure, not a successful terminal branch. The factors in the
table are never used by this enumeration.

If $M>B(n)$, enumerate **every** central rank

$$
 j\in\{\lceil M/3\rceil,\ldots,\lfloor2M/3\rfloor\},
 \qquad c=d_j+1,
$$

where $d_j$ is the one-based $j$th retained odd candidate. Each rank is a
separate child of the same fixed parent state. Children do not change
their siblings' candidate sets or geometry. This gives the exact finite
conditional distribution of a uniform central-rank draw; it is not a
selection of favorable seeds or an empirical frequency estimate.

For all six inputs enumerate this first central-rank level. For **N=899
only**, also enumerate every central rank at every nonterminal first-level
child. Stop that tree after its second rank level. Every other unfinished
branch and every unfinished second-level branch is labelled a horizon
stop, not threshold completion or factorization success.

The initial full masses bound the total first-level calls by
$4+5+5+5+5+5=29$. Each of at most five N=899 first children has at most
five central ranks, so second-level calls are at most 25. Including the
six initial calls gives **at most 60 main producer invocations**. The exact
call count is determined by the declared terminal rule and saved outcomes;
there are no replacement inputs or additional depths. All source windows
stay genuine cofactor-tightened rectangles for the given $N$.

## 2. Retention, caps and complete-history measurements

Every trial retains its proposed physical cut in its own branch, including
an unreadable or capped trial. On a completed call, the next interval set
is the actual checked C candidate set intersected with the parent's
retained set. A producer resource result supplies no completed semantic
update: retain the old sound candidate set unchanged and charge the call.
No complete ideal-oracle output is used to repair or route a capped trial.
Unexpected invalid inputs, inconsistent premises, internal errors or
reference/packaging failures stop the protocol with all acquired evidence.

The caller acquires interval masses and cumulative masses by endpoint
arithmetic, and un-ranks the requested integer without scanning the
physical domain. It constructs the new safe source refinement publicly,
then maps the old excluded interval union to a bit mask on that **new**
source-label list. Every new label must lie wholly inside or outside the
old candidate union. This mapping, sorting, rank lookup and retained-state
storage are paid policy work. Literal domain enumeration is reserved for
the independent small checker.

There is no cross-call producer cache in this first protocol. Repeated
canonical geometry is rebuilt and charged; a repeated cut is recorded as
such. Reusing already acquired branch metadata does not make a new core
call free. Any independent-oracle cache must have its key, construction,
lookup and retained storage specified before declaration.

At each fixed history retain the entire table of rank, actual cut,
whether it was an old requested cut or an existing source boundary,
whether it splits the odd mask of its current source interval, child status, new cuts/cell counts, old
and new candidate mass, A/B/C conditioned masses, and all paid ledgers.
Record separately:

* $R$: the actual completed C acquisition makes the cut predicate constant
  on its retained candidates;
* $G$: the actual accepted mass satisfies $3M'\le2M$;
* threshold entry and a separately verified divisor, when reached.

Every readable central cut must satisfy $G$, but $G$ can hold without
readability. A capped acquisition has neither accepted event and has
$M'=M$. A small terminal mass need not imply the one-third contraction
event; it is a separate outcome. Retain each history's exact rational
averages of cost, mass ratio, $R$ and $G$, with integer numerators and
denominators. For the N=899 tree, multiply the actual reciprocal rank-set
sizes along each path to obtain exact depth-two probabilities. Do not
multiply marginal means of cost and mass or assume independence between
the successive histories.

This protocol follows the persistent-cut policy. The $G$ flags also describe
which first-step outcomes a different accepted-state policy would retain,
but they are not an execution of that policy or a bound on its unvisited
future states. The exhaustive tables establish exact probabilities at the
visited fixed histories; they supply no uniform positive lower bound over
unvisited histories or general inputs.

## 3. Independent full-menu and refinement oracle

For each small acquired geometry, independently enumerate the physical odd
domain at modulus $2^{10}$, all 512 odd scales, the literal bipartite
component graph, and the component diagonal/polar basis. Work in the full
ordered cell-pair coordinates. Menu B uses explicit full point-star rows;
the producer's projected basis is checked through its exact corrections.
Enumerate all $2^q$ local coefficient combinations and compare the whole
relation/value space, not just individual obligations or the requested cut.
The forest/cycle baseline criterion remains an independent comparison.

The target is checked as the actual coefficient sum

$$
                 Q_c=\sum_{i:l_i\ge c}D_i.
$$

It is not replaced by a broad modular rectangle. Replay the partial
safe-target XOR using its cursor, each original zero map, every inherited
proof/graph/root prefix, and every separator hit, miss, bin and selected
constant. The new conditioned semantic record is checked independently
from the complete original-valued relation table and supplied exclusion
mask. An empty conditioned candidate set is an inconsistent premise and
never produces a parity answer.

For each genuine parent-to-child branch, independently verify retained
source and cofactor boundaries, the mapping of old safe obligations to
children modulo the new certified zeros, and the physical candidate
intersection. When the parent supplied a complete C acquisition of this
same menu, the child's **unconditioned** complete C candidates must already
lie in the old union: old full rows and aligned masks embed in the refined
partition, and old valued local relations pull back to the children.
The explicit prior filter remains a checked guard; it must not hide a
failure of that monotonicity assertion.

Check point cleaning as well. A source interval with a single odd integer
is a full-partition public point. A false such divisor cannot survive the
complete point baseline. If the actual smaller prime occupies such a
cell, the complete original one-hot relation family must reduce the
candidate set to that point. Attribute this to the point baseline, not to
alignment or to random central sampling.

## 4. Sixteen fixed API and cap controls

All these controls use $N=899$ and precede the main tree. They are not
routed into adaptive histories.

| Family | Inputs / override | Required outcome |
|---|---|---|
| Full endpoint with duplicate cuts | cuts `[16,10,16,2,30]`, target `2`, exclusions `0` | complete, safe query value 1 |
| Empty endpoint with duplicate cuts | same cuts, target `30`, exclusions `0` | complete, safe query value 0 |
| Redundant certified original zero | cuts `[14]`, target `14`, exclusions `1` | complete; label `[2,3]` is already zero |
| All labels excluded | cuts `[14]`, target `14`, exclusions `31` | `inconsistent_semiprime_premise`, complete unconditioned certificate retained |
| Wrong cut-container type | cuts `{}`, target `14` | `invalid_input` |
| Boolean cut | cuts `[True]`, target `14` | `invalid_input` |
| Below-domain cut | cuts `[1]`, target `14` | `invalid_input` |
| Above-domain target | cuts `[]`, target `31` | `invalid_input` |
| Negative exclusion mask | cuts `[14]`, target `14`, exclusions `-1` | `invalid_input` |
| Mask wider than the five new labels | cuts `[14]`, target `14`, exclusions `32` | `invalid_input`, full source prefix before windows |
| Negative extra cap | `max_retained_cuts=-1` | constructor `ValueError` |
| Oversized extra cap | `max_retained_cuts=1<<65` | constructor `ValueError` |
| No retained-input slots | cuts `[14]`, target `14`, `max_retained_cuts=0` | exact named resource cap |
| No variables | cuts `[]`, target `14`, `max_variables=0` | complete geometry prefix, exact named cap |
| One source cell | cuts `[3,10]`, target `14`, `max_source_cells=1` | exact named cap after the first empty-odd source interval |
| One source row | cuts `[14]`, target `14`, `max_rows=1` | exact named cap after the annular promise |

Unspecified exclusions are zero. These are sixteen controls plus at most
sixty main calls, hence **at most 76 producer entries**, including two
constructor rejections. A fixed parent entry/validation allowance covers
every entry, including the two calls that precede the source meter.

## 5. Bounded protocol and commands

The main geometry has at most two nontrivial retained rank cuts in addition
to endpoint 2, so at most six source labels and at most 27 full cells under
the conservative $E\le4q+3$ bound. The finite controls also fit the proposed
public geometry caps: `max_retained_cuts=16`, `max_source_cells=8`,
`max_cells=32`, `max_variables=1024`, `max_raw_candidates=4096`,
`max_scales=512`, and `max_sparse_calls=512`. All other caps are inherited
unchanged from the bound retained producer: word width 8,192 bits, input
width 16,384 bits, intermediate width 65,536 bits, 262,144 primitive calls,
one million rows, two million proof nodes, ten million elimination steps,
32,768 separator events, 100 million bin updates, one billion certificate
bits, two billion logical payload bits and $10^{18}$ selected bit work
per invocation. Each control changes only its listed cap. No cap can
be changed after observing a result. A main resource exit is retained as
an incomplete attempted update, never counted as a successful oracle call.

The new [checker](../code/check_retained_prefix_alignment.py) uses separate
cumulative ledgers for the independent arithmetic oracle, caller policy,
structural sharding, input loading and JSON/archive packaging. Each of the
first four has $10^9$ charged operations, $10^{20}$ selected bit work and
four billion logical payload bits. A 64-million-bit policy arena is reserved
before persistent state construction; an independent 64-million-bit summary
arena retains checked tables after case scratch is released. Each literal
oracle reserves its 32-million-bit scratch before graph/row construction,
and row banks and nested sparse replay pay additional live reservations.
Logical payload bounds are accounting proxies, not process RSS limits.

Every producer entry, including constructor rejection, has a prepaid
1,048,576-bit-work parent allowance. Its separate summary counter is a
subset of policy work and is not added twice. The whole phase producer
ceiling is $10^{20}$ selected bit work including diagnostic allowances;
nested primitive/child work already included by the producer is not added
again. The checked outcomes retain separate per-case producer, reference,
transition, sharding and packaging work. Exact conditional averages use
these additive ledgers, while rank-set construction is reported as shared
paid history setup. The actual protocol pays for every enumerated child;
a probability-weighted trajectory table does not erase that work.

Each case has its own fresh archive directory and manifest, using the
immutable structural framing schema `prefix-alignment-shard-v2`. This is
framing reuse, not a rerun of the older experiment. Individual JSON records
are at most 2 MiB; structural slices target 128 KiB; raw chunks are 32 MiB;
each case archive is at most 256 MiB. The new preflight additionally caps
whole-phase raw archives at 2 GiB before emitting the next record. Each
case uses the inherited $10^{16}$ packaging-work and 20-million JSON-object
limits; the whole phase allows $10^{18}$ packaging work and 500 million
JSON objects. Metadata and loaded documents have an 8 MiB bound. The
7,200-second phase guard is checked between bounded stages, not an
interrupting timeout inside a producer invocation.

An acquired producer object is structurally archived before reference work.
Failure preserves the committed archive, an incomplete chunk locator when
needed, acquired-result emergency shards, exact pending branch/rank records
and all paid ledgers. Emergency archival has its own $10^{14}$ selected
packaging-work allowance and inherited 256 MiB archive bound. The final
bounded failure capsule has a **different** $10^{14}$ allowance and an
8 MiB metadata bound, so exhaustion of emergency work does not consume its
emission budget. Filesystem failures can still prevent writing; returned
locators and closing-ledger diagnostics expose that failure instead of
claiming guaranteed retention. Final summary serialization and its hash
are excluded from the summary's own snapshot and phase time; the CLI's
closing ledger retains the additional work.

Preparation performs one structural metadata round trip (explicitly
requiring a slice record), three nonfinite-number rejections and two
integer/byte-cap rejections. It calls no producer, helper or arithmetic
oracle. The declaration binds the exact adaptive rule, factor metadata,
fixed controls, depth/call counts, nine source files, two plans, preparation
and every budget. It uses JSON-native factor lists and requires its actual
bounded encoded/decoded object to equal the in-memory declaration before
writing, preserving the earlier version 2 metadata repair.

Preparation, declaration, the sixteen controls, and the main history tree
are separate gated stages. Every destination is fresh; every producer
outcome is retained before independent replay. A failed reference or
packaging stage preserves the acquired case and pending suffix or branch
list. Pending lists explicitly include the active item; the capsule's
`call_entered`, case index, stage and completed-check count distinguish that
item from the genuinely unattempted remainder. They are not labelled as
all unattempted after an entry has occurred. The protocol has no retries, changed budgets, replacement
inputs, later depths or post-outcome rescue calls.

The four commands, each authorized separately after reviewing the prior
stage, are:

```sh
python3 code/check_retained_prefix_alignment.py prepare
python3 code/check_retained_prefix_alignment.py declare
python3 code/check_retained_prefix_alignment.py controls
python3 code/check_retained_prefix_alignment.py main
```

All outputs use fresh `code/results/retained-prefix-central-rank-*` paths.
`main` requires the matching successful sixteen-control summary, no
control failure capsule, and matching archived chunk bindings. The exact
source/plan bytes are frozen before preparation; no invocation is currently
authorized by this source-only plan.

This proposed checkpoint has **no new wide call**. Earlier genuine
2048/4096-bit geometry caps remain exactly their original scope; they do
not validate the adaptive policy, readable-rank distribution or full-menu
acquisition at those widths. The present ten-bit physical enumeration is
an explicitly small independent oracle, not substitute wide geometry.

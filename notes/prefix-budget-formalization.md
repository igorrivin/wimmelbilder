# Exact finite prefix-budget recurrence

[PrefixBudgetRecurrence](../formalization/Wimmelbilder/PrefixBudgetRecurrence.lean)
checks the finite-count identities behind a pool of seeds satisfying a
sum of nonnegative local costs. It takes the cost functions and their
interval pieces as supplied data. It does not assert a bound on the work
needed to acquire those pieces or evaluate all recursive requests.

## Cost levels and supplied pieces

For a finite pool $V$, prior cost $C:V\to\mathbb N$, increment
$h:V\to\mathbb N$, and budget $b$, `finite_budget_cost_partition` proves

$$
 \#\{v\in V:C(v)+h(v)\le b\}
 =\sum_{t=0}^{b}\#\{v\in V:h(v)=t,\ C(v)\le b-t\}.
$$

The outer restriction $t\le b$ matters: natural subtraction truncates,
so using $b-t$ without this restriction would incorrectly retain some
zero-prior-cost assignments when $t>b$.

`finite_piece_budget_partition` instead starts with supplied pairwise
disjoint finite blocks covering $V$, each with a supplied constant
increment. It counts a block at budget $b-t$ when $t\le b$, and gives
zero otherwise. Blocks may contain many seeds; their full cardinality
is retained. The finite pool can itself include a supplied hard mask.

Write $P(y)=\#\{v<y:\mathcal P(v)\}$ for an arbitrary decidable
predicate. `clipped_interval_prefix_count` proves, for $l\le r$,

$$
 \#\{v\in[l,r):v<x,\mathcal P(v)\}
                  =P(\min(x,r))-P(\min(x,l)).
$$

The subtracted prefixes are nested; no signed-count convention is used.
`interval_piece_budget_recurrence` combines this with the disjoint-piece
theorem. Its hypotheses explicitly supply interval coverage, pairwise
disjointness, and the constant increment on each interval. Its conclusion
is the exact sum of the clipped prefix differences at the remaining
budgets. A masked domain is allowed by supplying that domain as the pool
covered by the clipped interval pieces.

## The two-copy lift

For $H>0$ and $0\le y\le2H$, `two_copy_prefix_lift` proves

$$
 \#\{v<y:\mathcal P(v\bmod H)\}
 =\left\lfloor\frac yH\right\rfloor P(H)+P(y\bmod H).
$$

The theorem includes $y=0,H,2H$. In particular, $y=2H$ contributes two
complete copies, not one. The supporting first- and second-copy lemmas
identify the actual finite ranges; there is no independence assumption.
The predicate can include arbitrary previously supplied admissibility
conditions as well as a prior budget test.

## Instantiation for low-bit prefix costs

For ordinary nonnegative cost functions $h_j$ on $j$-bit residues, let

$$
 C_k(v)=\sum_{j=1}^{k}h_j(v\bmod2^j),\qquad
 F_k(x,b)=\#\{0\le v<x:C_k(v)\le b\},\qquad x\le2^k.
$$

At level $k\ge1$, put $H=2^{k-1}$. The ordinary low-bit identity is
$C_k(v)=C_{k-1}(v\bmod H)+h_k(v)$ for $v<2^k$. Applying the checked
two-copy theorem to the prior budget predicate gives

$$
 P_k(y,b)=\left\lfloor\frac yH\right\rfloor F_{k-1}(H,b)
                       +F_{k-1}(y\bmod H,b).
$$

If supplied disjoint intervals $[l,r)$ partition each level set
$E_{k,t}=\{v<2^k:h_k(v)=t\}$, the checked one-step piece theorem and
cost-level partition yield the exact recurrence

$$
 F_k(x,b)=\sum_{t=0}^{b}\sum_{[l,r)\in E_{k,t}}
 \bigl(P_k(\min(x,r),b-t)-P_k(\min(x,l),b-t)\bigr).
$$

Here the inner notation denotes the supplied interval pieces, not every
subinterval of a level set. The formal module checks the generic finite
partition, clipped-prefix, and two-copy interfaces. The displayed
low-bit cost definition and their iteration across all levels are this
ordinary instantiation, not a separately formalized Python algorithm.

The recurrence alone does not bound the number of distinct endpoint and
budget requests, prove that a desired pool is nonempty, certify a random
sampler, or find a factor. Endpoint provenance, memoization, resource
caps, rank/unrank acquisition, and any success law require their own
analysis and checks.

## Verification scope

The module and its registered umbrella passed the pinned cached Lean
checker. The only printed axioms are `propext`, `Classical.choice`, and
`Quot.sound`. No custom axioms, `sorry`, `native_decide`, numerical
experiment, or new dependency build are used.

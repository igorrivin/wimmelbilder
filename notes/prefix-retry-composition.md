# Expected cost of locally retried exact prefix queries

Rare expensive presentations are compatible with an expected polynomial
algorithm. The useful condition is a bound on **complete charged cost at
each reached history**, for each fixed input. It need not be a bound on
every seed, nor a requirement that one seed makes every adaptive query
cheap. This note states the exact composition argument and the arithmetic
premise that is still missing.

## 1. One query, with all failed attempts charged

Fix a public input $N$ and a reached query descriptor. An attempt uses
fresh public randomness and returns either the exact requested count
(or exact parity) or an explicit inconclusive result. Its nonnegative
cost $W$ includes constructing its representation, failed reductions,
verification, cap handling and cleanup. A small final representation does
not remove its acquisition cost.

Let $\mathcal H_j$ be the full history immediately before the $j$th
attempt, conditional on that attempt being reached. Suppose uniformly
over those histories that

$$
 \mathbb E[W_j\mid\mathcal H_j]\le B,
 \qquad
 \Pr(\text{certified completion at attempt }j\mid\mathcal H_j)
       \ge\eta>0.
$$

The history includes the fixed input, the query, earlier failed seeds,
retained reusable data, and the actual retry policy. The probability is
over the next attempt's random choices. Reusing the same deterministic
seed and unchanged state is not a fresh retry law.

Write $R_j$ for the event that attempt $j$ is reached. Repeated conditional
expectation gives

$$
 \Pr(R_j)\le(1-\eta)^{j-1},
 \qquad
 \mathbb E[\mathbf 1_{R_j}W_j]\le B\Pr(R_j).
$$

For every finite cutoff $k$ the expected cost of the first $k$ possible
attempts is at most

$$
 B\sum_{j=0}^{k-1}(1-\eta)^j\le B/\eta.
$$

Monotone convergence yields the same bound for the full retry loop.
Also $\Pr(R_j)\to0$, so completion occurs almost surely. No independence
between the cost and success of an individual attempt is used. Expensive
attempts may be precisely the successful ones. Nor must retry attempts
be identically distributed: the conditional bounds may hold for an
adaptive policy.

The more direct ratio condition is also useful. If the conditional mean
cost $\mu_j$ and conditional completion probability $s_j$ obey
$\mu_j\le K s_j$ for $K\ge0$, then

$$
 \sum_j\mathbb E[\mathbf1_{R_j}W_j]
 \le K\sum_j\Pr(\text{first completion is at }j)\le K.
$$

Almost-sure completion must still be established separately for this
version; the ratio inequality alone does not rule out an infinite
sequence of inconclusive zero-cost attempts. A uniform positive lower
bound on $s_j$ supplies the required termination condition.
For ordinary computational costs there is a useful refinement: if every
entered attempt costs at least one unit and $0<K<\infty$, then
$\mu_j\ge1$ and $\mu_j\le Ks_j$ imply $s_j\ge1/K$. In that setting the
uniform ratio bound itself supplies almost-sure termination. The separate
caveat above is needed for general nonnegative cost models that permit
zero-cost attempts.

## 2. Adaptive query composition for one fixed input

Suppose the exact self-reduction uses at most $q=q(n)$ queries, where
$n$ is the input bit length. Each next descriptor may depend on all
earlier exact answers and any public algorithmic randomness. At the
start of every reached query, assume the preceding local-retry hypotheses
hold for every later local history, with uniform bounds $B(n),\eta(n)$.
Then conditional expected query cost is at most $B(n)/\eta(n)$, and the
tower rule gives

$$
 \boxed{\mathbb E[\text{total query work for this fixed }N]
           \le q(n)\,B(n)/\eta(n).}
$$

Source preparation done once outside the loops and final divisor checking
are added separately. Preparation repeated by an attempt belongs in its
cost. Reusable data can reduce the cost, but its construction is charged
when first acquired.

The queries need not have equal sizes or independent costs. If their
positions have deterministic bounds $B_i,\eta_i$, the conclusion is
$\sum_{i\le q}B_i/\eta_i$. More generally, one may prove a polynomial
bound for the sum of the conditional per-query cost bounds along the
actual adaptive path. This is an input-by-input statement; no averaging
over a distribution of semiprimes appears.

There is a sharper point for the present deterministic lower-half
bisection. For a fixed $N$, successful exact answers uniquely determine
the visited intervals $I_1(N),I_2(N),\ldots$, independently of the seeds
used to acquire those answers. It suffices to bound the sum of the local
mean-cost/completion ratios on this one $O(n)$-query chain. No condition
on all exponentially many unvisited prefixes is needed. If local attempt
laws are stationary for a supplied query, this sufficient quantity is

$$
             \sum_{j\text{ visited}}
                 \frac{\mu_{N,I_j(N)}}{s_{N,I_j(N)}}.
$$

For history-dependent local retries, replace each ratio by a valid bound
over the local retry histories actually reachable at that query. The
uniform $B/\eta$ hypothesis above is convenient but stronger than this
path-specific requirement.

If the algorithm also randomizes the next query or its ordering, a
finite query-history tree gives the corresponding bound

$$
        \sum_{v}\Pr(\text{reach }v)\,K_v,
$$

where $K_v$ bounds the conditional completed-query cost at that reached
history, for example $\mu_v/s_v$ under the appropriate local retry law.
These are actual reach probabilities, not a uniform distribution over
prefixes. A low average cost on prefixes the algorithm almost never
visits says little about this expression.

The [inverse-interval reduction](inverse-interval-parity-path.md) and
[proper-prefix reduction](prefix-parity-reduction.md) give applicable
exact query interfaces under their stated semiprime promises. Once an
exact-query procedure with these uniform conditional bounds is acquired,
local retries preserve the reduction. A rare cap is not an incorrect
parity answer and cannot be used to choose the next prefix.

If instead one restarts the *entire* self-reduction whenever any query
caps, its success event requires every required query to complete within
that trial. Even a per-query lower bound $\eta$ supplies only a possible
$\eta^q$ lower bound by that direct argument. Local retries avoid this
unnecessary simultaneous-success requirement. Another valid route is to
prove a polynomial full-trial mean-cost/success ratio directly; the two
routes are alternatives, not cumulative obligations.

## 3. Truncation does not require cost-success independence

Consider an uncapped exact-or-inconclusive attempt with mean cost at most
$\mu$ and certified completion probability at least $s>0$. For a work
cutoff $D>0$, the probability of certified completion before the cutoff is
at least

$$
 s-\Pr(W>D)\ge s-\mu/D.
$$

For $\mu>0$, $D=2\mu/s$ retains completion probability at least $s/2$ whenever
the work cutoff can be enforced with the stated charged overhead. This
is the finite-weight Markov mechanism already isolated in
[CostTruncation](../formalization/Wimmelbilder/CostTruncation.lean), with
the corresponding probabilistic interpretation here an ordinary proof.
It applies to the same success event and allows arbitrary correlation
between $W$ and completion.
If $\mu=0$, nonnegativity gives $W=0$ almost surely; the positive-cutoff
argument is unnecessary.

An actual implementation must cap expensive expansion before allocating
uncontrolled tables, or bound and charge any final operation that can
cross the cap. A logical operation counter alone does not establish a
physical-memory ceiling. Likewise, a known mean bound for a representation
that has not been publicly acquired is not an attempt-cost bound.

## 4. Which representation quantity must be averaged?

For an acquired affine XOR list, write $T$ for its number of terms and
$\Phi=\sum_i2^{R-r_i}$ for its rank-profile potential. Some established
readout bounds charge a multiple of $(T+1)\Phi$, with additional polynomial
factors in the variable/bit width. The relevant expectation is therefore

$$
                 \mathbb E[(T+1)\Phi],
$$

plus acquisition and other charged work. It is not generally
$(\mathbb E T+1)\mathbb E\Phi$. For example, let $T=\Phi=L$ with
probability $1/L$ and $T=\Phi=1$ otherwise. Both separate means are
less than two, but $\mathbb E[(T+1)\Phi]$ grows linearly with $L$.
Rare coincident spikes matter.

A bounded retry implementation can cap a sufficient **joint** complexity
quantity before the corresponding expansion, then seek a lower bound on
the probability of exact completion under that cap. Separate size caps
are another possible sufficient rule. Neither rule acquires its own
completion-probability theorem. In particular, a large $\Phi$ is not
intrinsic expensive work: the
[comparator-prefix family](carry-prefix-amalgamation.md) has a different
compact count/sampling representation despite an exponentially large
minimum affine-list profile. Bounds must follow the representation and
public algorithm actually used.

The [balanced-tree mean-size argument](random-balanced-cut-path.md) is
another route: a conditional recurrence and polynomial cost for each
bounded-size node allow Markov caps for a complete tree. Random cuts must
be averaged before those cuts and child acquisitions are exposed.
Conditioning on already acquired children makes a deterministic parent
merge deterministic; it cannot then be justified by averaging over the
earlier cut again.

## 5. Consequence for the current inverse-chart family

The [new inverse-chart counter](inverse-affine-charts.md) has a certified
exact completion interface and preserves all paid cap work. It is
deterministic. Repeating the same capped call has completion probability
zero or one, so the retry theorem by itself changes none of its bounds.
Its demonstrated exponential full-tree case is a limitation of that
chart policy; it is not evidence that every alternative random chart
aggregation must be expensive.

A sharper constructive route is now precise: supply a public randomized
aggregation, decomposition, or normalization policy, and prove for each
fixed $N$ and every reached exact prefix query that its complete attempt
has polynomial conditional mean work and inverse-polynomial certified
completion probability. Proving the ratio directly is sufficient too,
with termination. The policy may have rare expensive seeds and need not
make every queried interval cheap under a single seed.

What is still absent is that arithmetic acquisition/progress law. Finite
successful controls establish neither the uniform conditional bound nor
a distribution-free success rate. Conversely, finite capped controls do
not disprove such a law for a better public policy. This composition
theorem explains exactly how a future law would yield expected polynomial
factoring, while continuing to require exact returned answers.

## 6. Checked finite algebra and ordinary stochastic interpretation

[RetryCostComposition](../formalization/Wimmelbilder/RetryCostComposition.lean)
checks supplied finite rational Bellman equations.
`finite_retry_self_loop` retains the actual success-weighted continuation
sum; `finite_retry_constant_continuation` gives $\mu/s+V$.
`finite_sequential_retry_identity` telescopes a supplied finite sequence,
and `finite_sequential_retry_bound` gives $qB/\eta$ under its explicit
pointwise hypotheses. `finite_weighted_retry_ratio_le` handles supplied
nonnegative finite history weights.

These are algebraic checks, not a formalization of infinite retries,
conditional expectation, fresh randomness, or an arithmetic query-cost
law. The [scope note](retry-cost-formalization.md) records that boundary;
the reached-history and almost-sure-termination arguments in this note
remain ordinary mathematical proofs.

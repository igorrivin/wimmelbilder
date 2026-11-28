# Fixed-input expected work for the lazy readable Gram family

The [carry-orbit family](carry-orbit-prefix-contraction.md) supplies a
deterministic polynomial bound for each requested pair value. This makes
the following sufficient law concrete: bound the expected number of
pair values actually acquired, and separately bound all other paid work.
Large correlated profiles are allowed. No numerical observation or
catalogue-success law is asserted here.

## The paid quantities

Fix $N$, its working width $h$, and the actual public acquisition policy.
Use immutable normalized descriptor keys, including every parameter
needed to identify the function and the modulus. An exact cached pair
value is reusable across queries and failed attempts whenever those keys
and $N$ agree.

For any finite execution prefix, let $P$ be the number of completed
pair entries first acquired into a retained cache, and let $A$ be all
other paid bit work. The latter includes source/input acquisition,
failed pair computations, every cache lookup and hit, coefficient
incidences, helper evaluations, sampled-coordinate processing, row
reductions, provenance, outputs, caps and failure records. Costs already
paid are not erased when an attempt fails.

The actual root readout gives a uniform polynomial $B(h)$ for a new
normalized pair, for example the stated conservative schoolbook
$O(h^3)$ arithmetic bound. With the non-pair charges included in $A$,
the execution has
$$
                           C\le A+B(h)P.
$$
This is a work bound, not an identification of time with a final rank.
If a cache is discarded and the same semantic pair is recomputed, either
charge that recomputation to $A$ or give it a new cache-generation key
in $P$. Global distinct semantic pairs do not pay for repeated acquisition.

For a finite seed law, exact double counting gives
$$
 \mathbb E P=\sum_e\Pr(e\text{ is acquired})
            =\sum_{j\ge0}\Pr(P>j).
$$
The sums may be restricted to a finite key universe or a finite execution
horizon. They do not require independence between entries, requests or
the feature family. Consequently
$$
 \boxed{\mathbb E A\le a,\quad\mathbb E P\le p
        \quad\Longrightarrow\quad
        \mathbb E C\le a+B(h)p.}
$$
A key universe used in this analytical identity need not be enumerated
by the algorithm. The actual lazy algorithm visits only requested keys.
Similarly, no bound on the number of unvisited prefix branches is needed.

For an explicit degree target, let $n$ be the input length and $h\le n$.
If the **whole-path** quantities, including retries, satisfy
$\mathbb E A_N=O(n^a)$ and $\mathbb E P_N=O(n^b)$, the cubic pair
bound gives
$$
                       \mathbb E C_N=O(n^{\max(a,b+3)}).
$$
There is no additional query-count multiplier: those queries were
already included in the two whole-path ledgers.

## Tail laws that allow large profiles

One useful sufficient pair-count law is, for every integer $j\ge0$,
$$
           \Pr(P\ge2^j)\le a_0\,2^{-(1+\varepsilon)j},
           \qquad a_0\ge0,\quad\varepsilon>0.
$$
Split the ordinary tail sum into blocks
$2^j\le n<2^{j+1}$. Each contains $2^j$ terms bounded by
$\Pr(P\ge2^j)$, so
$$
                         \mathbb E P
                \le\frac{a_0}{1-2^{-\varepsilon}}.
$$
Exponential-size outcomes can therefore coexist with a polynomial mean.
For polynomial $a_0$ and reciprocal-polynomial $\varepsilon$, this bound
is polynomial. The same argument may instead be applied directly to the
full charged score $S=A+B(h)P$. This is useful when acquisition or
elimination work is nonlinear in representation counts.

The law must concern the actual visited policy for this fixed $N$.
An average over unrelated masks, endpoints or inputs is not substituted
for it. Its proof can use correlations; no multiplication of marginal
means appears in the sufficient criterion.

## Adaptive queries and retries

Suppose at most $q$ certified query stages are reached. At every reached
attempt history $H$ of stage $i$, assume
$$
 \mathbb E[\Delta A+B(h)\Delta P\mid H]\le\mu_i,\qquad
 \Pr(\text{exact stage completion}\mid H)\ge\eta_i>0.
$$
Each full attempt is included in these charges, including failed
proposals and any prefix retained from an earlier attempt. The exact
pair cache may persist; $\Delta P$ then counts only its new entries.
The same history can determine both cost and success. There is no
within-attempt independence premise.

The reached-attempt tail argument in
[prefix retry composition](prefix-retry-composition.md) gives
$$
                  \mathbb E C_{\rm queries}
                      \le\sum_{i=1}^{q}\frac{\mu_i}{\eta_i}.
$$
Initialization and final verification either belong to $A$ or are added
explicitly. For uniform polynomial $\mu$ and reciprocal-polynomial
$\eta$, the bound is $q\mu/\eta$. More precise reached-history ratio
bounds can use the corresponding reach-weighted sums; the finite
Bellman algebra is already checked in
[RetryCostComposition](retry-cost-formalization.md).

For deterministic exact bisection on a fixed $N$, only its actual
certified branch path needs the stage bounds. If the policy randomizes
which query is asked, use its actual reached histories. If function
coordinates come from a shared random fingerprint, its simultaneous
faithfulness/coupling premise is still needed for the stated exact
completion probability. The direct pair-value primitive itself is exact.

## A weaker successful-only alternative

Let $G$ be exact successful completion of one ideal attempt and
$s=\Pr(G)\ge\sigma>0$. It suffices to have a public bound
$$
                         \mathbb E[S\mid G]\le m,
                \qquad S=A+B(h)P,
$$
without any profile-moment assumption on failed seeds. For a positive
cutoff $b\ge2m$,
$$
 \Pr(G\text{ and }S\le b)\ge s/2.
$$
This is the existing success-weighted truncation theorem, applied to
the **whole paid score**, not just a final output size.

A real implementation must agree with the ideal successful execution
until its guard and bound work on every outcome by a public $Q(h,b)$.
All processing, child work and preparation must be covered by that
all-outcome guard, including unsuccessful ideal paths that might not
terminate. The event $G$ is not a supplied cheap classifier and is not
sampled conditionally.

Fresh independent restarts of this capped policy then have expected
cost at most $2Q(h,b)/\sigma$, by the existing retry argument. The same
conclusion follows with suitable uniform conditional bounds at every
restart history. This preserves rare inexpensive successes without
requiring all failed profiles to have small moments. It does not supply
the arithmetic lower bound $\sigma$ or the successful mean $m$.

For another explicit degree target, let $G_0$ be ideal structural
completion, with probability $\rho\ge n^{-a}$. Suppose
$\mathbb E[Z\mid G_0]\le n^b$ for the chosen joint capped score,
and $\Pr(F\mid G_0)\ge1/2$ for the faithfulness event $F$. Set
$B=\lceil4n^b\rceil$. A union bound gives
$$
 \Pr(G_0\cap F\cap\{Z\le B\})
 \ge \rho-\rho/2-\rho/4=\rho/4.
$$
If the all-outcome implementation satisfies $Q(n,B)=O(n^cB^d)$,
the resulting expected work is
$$
                         O(n^{a+c+bd})
$$
without a stronger score-moment assumption conditioned on faithful
success. A cutoff $\lceil2n^b\rceil$ also works if the faithfulness
probability is at least one half for each retained structural path,
and hence conditional on $G_0\cap\{Z\le B\}$. It again retains at
least $\rho/4$. Neither version assumes independence or multiplies
two arbitrary correlated half-events.

## Infinite horizons and exact scope

For an unbounded policy, apply the nonnegative-work identities to every
finite horizon. Uniform bounds on the horizon means pass to the total
charged work by monotone convergence. Almost-sure successful completion
requires the stated progress/retry premise; it is not inferred from
finite algebra alone. Every operation occurrence, including unsuccessful
ones, must be charged.

[LazyGramExpectation](lazy-gram-expectation-formalization.md) checks the
finite distinct-key/tail identities and the supplied-work mean bound.
The infinite-limit, conditional-history and operational-coupling uses
above remain ordinary probability arguments, composing the existing
cap and retry results. The missing algorithmic input is now a law for
the actual catalogue proposals and outside-target representations,
as described in the [critical-path note](gate-prefix-critical-path.md).
The direct contraction theorem already prices the readable family.

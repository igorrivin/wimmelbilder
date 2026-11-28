# Finite conditional paid-potential accounting

The new source is
[`ConditionalPotentialCost.lean`](../formalization/Wimmelbilder/ConditionalPotentialCost.lean).
It checks eight finite rational statements. The substantive addition is the
passage from inequalities on actual history fibers to the total paid cost;
it does not assume the final expected-cost inequality.

## 1. Actual history fibers

Fix a finite path pool $\Omega$, rational path weights $w_\omega$, and a
history label $h_t(\omega)$ at each finite stage. The source constructs

$$
 \Omega_{t,h}=\{\omega\in\Omega:h_t(\omega)=h\}.
$$

Its partition theorem sums over the actual image of $h_t$ and proves that
every path contributes exactly once. The function `finiteHistoryCost`
uses the existing `finiteWeightedCost` on this filtered finite set.

For actual stage costs $C_t$, potential values $V_t$, and separately
charged overhead $b_t$, the local premise is

$$
 \sum_{\omega\in\Omega_{t,h}}w_\omega C_t(\omega)
 \le A\left(
   \sum_{\omega\in\Omega_{t,h}}w_\omega V_t(\omega)
   -\sum_{\omega\in\Omega_{t,h}}w_\omega V_{t+1}(\omega)
 \right)
 +\sum_{\omega\in\Omega_{t,h}}w_\omega b_t(\omega).
$$

For a positive-mass history, this is the conditional-mean inequality after
multiplication by that history's probability mass. Zero-mass histories
need no division. The formal proof uses the multiplied inequality itself;
it does not construct a conditional expectation or a filtration. The
finite sum identity works for any supplied label map, so the arithmetic
application must identify those labels with its complete reached history.

`finite_history_cost_step` derives the unconditional stage inequality by
summing these actual fibers. No independence is required between cost,
progress, overhead, or any part of the path. There is no pointwise cost
bound or pointwise monotonicity assumption on $V$.

## 2. Finite-horizon total cost

`finite_history_cost_telescope` proves, from those local premises at all
$t<T$,

$$
 \sum_{\omega\in\Omega}w_\omega\sum_{t<T}C_t(\omega)
 +A\sum_{\omega\in\Omega}w_\omega V_T(\omega)
 \le A\sum_{\omega\in\Omega}w_\omega V_0(\omega)
 +\sum_{\omega\in\Omega}w_\omega\sum_{t<T}b_t(\omega).
$$

The source first aggregates the fibers, then telescopes the actual
successive potential differences. The total-cost corollary removes the
terminal term when $w_\omega\ge0$, $A\ge0$, and $V_T(\omega)\ge0$.
Weights need not be normalized.

Every acquired field, graph, row, coefficient, certificate and candidate
representation, every failed or capped attempt, and all maintenance must
be included in $C_t$ or the explicitly bounded overhead. A bound on only
successful-update cost does not meet this premise. Rare expensive
histories are allowed when their actual conditional paid cost satisfies
the displayed law. The theorem supplies no arithmetic law ensuring that.

This differs from the existing
[`ExpectedDimensionCredit`](expected-dimension-credit-formalization.md):
that module begins with global weighted debit/credit balances. Here the
weighted global inequality is derived from a concrete partition into
history fibers. The existing finite weighted stage-sum identity is reused,
rather than reproving its finite Fubini algebra.

## 3. Actual stopping and active counts

For a supplied path termination time $\tau(\omega)$, the source defines

$$
 C_t^\tau(\omega)=
 \begin{cases}C_t(\omega)&t<\tau(\omega),\\0&\text{otherwise}.
 \end{cases}
$$

The stopped-potential application uses exactly
$V_{\min(t,\tau(\omega))}(\omega)$. Thus an artificial decrease after
termination cannot pay for earlier work. Overhead is stopped in the same
way. The source proves the actual active-index identity

$$
 \sum_{t<T}[t<\tau(\omega)]=\min(T,\tau(\omega)).
$$

If each active attempt costs at least one, it derives

$$
 \sum_\omega w_\omega\min(T,\tau(\omega))
 \le \sum_\omega w_\omega\sum_{t<T}C_t^\tau(\omega)
 \le A\sum_\omega w_\omega V_0(\omega)
       +\sum_\omega w_\omega\sum_{t<T}b_t^\tau(\omega).
$$

For $T>0$, the final theorem applies the existing finite threshold-mass
bound to the actual active count. If its weighted mean is at most $B$,
then

$$
 \sum_{\omega:T<\tau(\omega)}w_\omega\le B/T.
$$

The finite-time tail needs no independent samples. It is not an infinite
execution theorem: the formal $\tau$ is a supplied natural-valued path
function. Uniform horizon bounds, monotone convergence, almost-sure
termination for an actual potentially infinite process, and the condition
that a policy keeps trying until genuine termination remain ordinary
probability arguments.

## 4. Application boundary

The source does not establish a logarithmic potential, a candidate-mass
drift law, a complete-menu success probability, or a factoring bound.
It does not change any experiment or justify retries of a frozen protocol.
The proposed log-mass application must prove its local paid-drop law on
all reached histories, retain the true factor, charge growth and failures,
and separately account for terminal divisor verification. Any incorrect
sampled-history or field failure requires the separately proved coupling
or verification argument; it is not erased by this cost theorem.

The existing
[`CappedMeanDrift`](capped-mean-drift-formalization.md) supplies the reused
finite threshold estimate and a separate actual-oracle coupling result.
The new module does not alter that result's fresh-query/randomness scope.

## 5. Check record

The pinned target check and then the unchanged registered umbrella passed
in session `10901` with exit code 0. All eight declarations report only
`propext`, `Classical.choice`, and `Quot.sound`. There were no warnings,
no fresh dependency builds, and no numerical observations. Registry and
umbrella registration remain root-owned.

Root then registered module 183 and checked the integrated umbrella in
session `20648`, exit 0, with `MODULES=()`. This used the checked target
artifact rather than rebuilding every source. Independent proof and scope
review passed before registration.

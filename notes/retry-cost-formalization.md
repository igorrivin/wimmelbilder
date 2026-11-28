# Finite algebra for retry-cost composition

[RetryCostComposition](../formalization/Wimmelbilder/RetryCostComposition.lean)
adds exact finite rational identities behind local retries of certified
queries. It does not formalize an infinite stochastic execution or prove
that a proposed query procedure has a finite expectation. Those
interpretations and the adaptive-history premises are stated in
[prefix-retry-composition](prefix-retry-composition.md).

## 1. What the earlier modules already prove

[RestartBound](../formalization/Wimmelbilder/RestartBound.lean) bounds the
finite independent failure expression (1−p)^k. It does not include work
costs. [CostTruncation](../formalization/Wimmelbilder/CostTruncation.lean)
proves finite weighted Markov/truncation inequalities and explicitly
separates them from restart cost. The new module imports and reuses its
weighted-cost and success-mass definitions.

## 2. Removing one retry loop exactly

Let Ω be a supplied finite pool of outcomes, w their rational weights,
C their costs, A the certified-success predicate, and V their successful
continuation values. Define

$$
 m=\sum_\omega w_\omega,\qquad
 s=\sum_{A(\omega)}w_\omega,\qquad
 f=\sum_{\neg A(\omega)}w_\omega,
$$

$$
 \mu=\sum_\omega w_\omega C_\omega,
 \qquad J=\sum_{A(\omega)}w_\omega V_\omega.
$$

The module proves m=s+f and the exact decomposition of the continuation
sum. Given s>0 and the finite Bellman equation

$$
 mT=\mu+\sum_\omega w_\omega
              \begin{cases}V_\omega,&A(\omega),\\T,&\neg A(\omega),\end{cases}
$$

`finite_retry_self_loop` proves

$$
                              T=\frac{\mu+J}{s}.
$$

The retry continuation is the same T for every unsuccessful outcome.
Successful continuations may differ and retain their actual weights.
They cannot be replaced by an unweighted average. In particular, if all
successful continuations equal V, then

$$
                              T=\frac\mu s+V.
$$

`finite_retry_constant_continuation` checks this specialization. If
weights are nonnegative and every successful continuation is at most D,
`finite_retry_continuation_bound` gives T≤μ/s+D. No independence between
cost and success is used anywhere in these finite identities.

The algebra permits unnormalized weights. If m>0 and the weights have a
probability interpretation after normalization, the mean attempt cost
is μ/m and its completion probability is s/m, whose ratio is μ/s.
Scaling the weights does not change the solved value. Nonnegativity and
normalization have to hold for a probability interpretation; the exact
algebraic identity itself needs only the displayed equation and s>0.

## 3. Sequential and weighted composition

`finite_sequential_retry_identity` handles a supplied finite sequence
with q stages, positive s_i, terminal value T_q=0, and equations

$$
              T_i=\mu_i+(1-s_i)T_i+s_iT_{i+1},\qquad i<q.
$$

Eliminating each loop and telescoping gives exactly

$$
                              T_0=\sum_{i<q}\frac{\mu_i}{s_i}.
$$

For 0≤μ_i≤B and s_i≥η>0, `finite_sequential_retry_bound` proves

$$
                              T_0\le q B/\eta.
$$

The module also proves the same ratio-sum bound on an arbitrary supplied
finite index set. `finite_weighted_retry_ratio_le` allows nonnegative
finite history weights p_h and gives

$$
 \sum_h p_h\frac{\mu_h}{s_h}
                    \le\left(\sum_h p_h\right)B/\eta
$$

under the corresponding pointwise bounds. It does not acquire those
history weights, assert that they are uniform over prefixes, or identify
them with a stochastic process. It is a finite averaging step once the
weights and bounds are supplied.

## 4. Boundary of the formal claim

For stationary fresh attempts, the usual probabilistic argument can
justify the Bellman equation and the cost-to-completion ratio. For
adaptive attempts, one instead needs conditional bounds at every reached
local retry history; the ordinary proof uses reached-attempt events,
conditional expectation, and almost-sure completion. Uniform conditional
mean work at most B and completion probability at least η>0 give the
per-query B/η bound and compose over at most q exact queries.

A mere ratio bound needs a separate termination premise. A cap is an
inconclusive result, not an approximate parity answer. All failed work,
repeated acquisition, cap handling, and cleanup belong in the attempt
cost. Input-averaged cost or an average over unvisited prefixes cannot
replace the reached-history conditions. The new finite equations do not
prove any of those algorithmic or measure-theoretic premises.

The module is registered and checked with the pinned cached environment
and umbrella. Printed axiom dependencies are at most `propext`,
`Classical.choice`, and `Quot.sound`. It contains no custom axioms,
`sorry`, or `native_decide`; no numerical experiment or dependency build
is part of this stage.

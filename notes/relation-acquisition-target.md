# Polynomiality before practicality

The current priority is a uniform expected bit-complexity theorem. Benchmark tuning is secondary until an inverse-polynomial success bound has been established.

The twelve large order-source streams measure the work of individual attempts. Their failures do not refute probabilistic polynomial factorization. Nor does polynomial work per attempt establish polynomial expected time to obtain a factor. The exact small success bounds for those particular recipes explain why simply repeating them is insufficient on the measured inputs.

## The certificates exist for every sample

The new Lean theorem is:

```lean
theorem bounded_positive_relation_exists {G : Type*} [LeftCancelMonoid G]
    [Fintype G] (u : G) (n : ℕ) (hcard : Fintype.card G < 2 ^ n) :
    ∃ M : ℕ, 0 < M ∧ M < 2 ^ n ∧ u ^ M = 1
```

Its proof takes `M = orderOf u` and applies the finite-group cardinality bound. It proves existence, not efficient computation of `orderOf`. For the units of a semiprime below `2^n`, every sample therefore has a positive relation requiring at most `n` bits to represent. A certificate is not rare merely because the current source fails to find it.

This separates three different assertions:

1. A small certificate exists: proved for every sample.
2. A proposed certificate can be checked cheaply: modular powering takes polynomial bit work when its exponent has polynomially many bits.
3. A public procedure finds a certificate often enough and cheaply enough: unresolved.

Enumerating every integer with at most `n` bits does not prove the third assertion. Neither does an existence proof that uses an element order which the procedure has not computed.

## The algorithmic quantifiers

The desired acquisition theorem concerns a single procedure and fixed polynomial bounds, uniformly over **every** distinct odd semiprime `N` of bit length `n`.

For a fresh uniform unit `u` and the procedure's internal randomness, it must return either failure or a positive, verified `M` satisfying `u^M = 1`. There must be fixed constants bounding:

- work per attempt by a polynomial in `n`;
- output length by a polynomial in `n`;
- acceptance probability below by an inverse polynomial in `n`.

The accepted-batch reduction also permits a history-dependent procedure if the acceptance lower bound holds conditional on every old history. A stateless procedure with independent fresh attempts is sufficient; the stronger adaptive formulation is not a necessary extra burden.

Expected-polynomial attempt cost is also permitted: with known mean
bound $M$ and acceptance lower bound $\rho$, clocking a fresh attempt at
$\max(1,\lceil2M/\rho\rceil)$ loses at most half the guaranteed
acceptance mass. The [checked finite cost-truncation inequality and
restart analysis](expected-weighted-search.md) justify passing to the
bounded interface. Rare costly random runs are allowed; all their work
contributes to the expectation. Adaptive clocking must retain a specified
state-update rule and the promised conditional laws.

The [explicit reduction](polynomial-reduction.md) proves the expected polynomial bit bound, using [completion](sprint-relations.md) and [accepted batches](sprint-sources.md). It also proves the converse reduction on the promised semiprime search problem, so this acquisition premise is computationally substantial. The positive exponent requirement prevents the vacuous certificate `M = 0`.

This is the current Socratic fork: a new construction must justify **recoverability**, not just certificate existence or verification. Fixed source catalogs, feedback, and algebraic norm certificates are candidate mechanisms; none currently supplies the required general acquisition theorem.

## Publication discipline

Each significant stage is committed and pushed after its checks. A stage records its new theorem or experiment, exact hypotheses, validation, and remaining proof obligation. Conditional reductions remain labeled conditional. Large numerical experiments will resume when there is a new acquisition mechanism or a quantitative prediction to test.

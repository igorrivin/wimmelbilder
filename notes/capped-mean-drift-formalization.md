# Finite mean drift and a capped coupled pass

[CappedMeanDrift.lean](../formalization/Wimmelbilder/CappedMeanDrift.lean)
checks the finite weighted algebra connecting mean mass decay to a capped
pass's success probability. It reuses
[RetryCostComposition](../formalization/Wimmelbilder/RetryCostComposition.lean)
for the existing weighted sums and success/failure split, and
[SharedProbePrefixCoupling](../formalization/Wimmelbilder/SharedProbePrefixCoupling.lean)
for actual deterministic oracle runs and their first disagreement.

The application is the persistent policy in Sections 8–9 of the
[sparse moment note](sparse-moment-alignment-compression.md). This module
does not establish that policy's arithmetic drift premise.

## Checked finite deduction

Let a finite pool have rational weights $w_\omega\ge0$. Write
$\langle X\rangle=\sum_\omega w_\omega X(\omega)$ and let the mass of an
event be the sum of its weights. The first three statements derive event
monotonicity, the two-event union bound and the finite union bound from
the actual event predicates. Neither normalization nor independence is
needed.

For an actual family of functions $X_t$ and $a\ge0$, the next statement
iterates the supplied inequalities only for $t<T$:

$$
 \langle X_{t+1}\rangle\le a\langle X_t\rangle
 \quad\Longrightarrow\quad
 \langle X_T\rangle\le a^T\langle X_0\rangle.
$$

The threshold theorem proves, for $B>0$, $X_T\ge0$, and
$X_T(\omega)\ge B$ on the terminal failure event $F$,

$$
 \mathrm{mass}(F)\le\frac{\langle X_T\rangle}{B}
 \le\frac{a^T\langle X_0\rangle}{B}.
$$

The intended $X_t$ is killed candidate mass: it is zero after successful
termination and otherwise is the actual candidate mass. The module does
not define a stopping time or assume that mass decrease follows from
retaining a cut. It checks the implication from the supplied weighted
drift and threshold properties.

For each pool element, the source defines actual exact and sampled runs
with the same initial state, question map and transition map. A failed
sampled final state whose exact final state succeeds must differ from the
exact run. The imported first-disagreement theorem produces a preceding
query at a state shared by those runs where their oracle answers differ.
Consequently the sampled failure event is covered by ideal terminal
failure and the union of the actual exact-path discrepancy predicates.
This cover is derived from the run definitions, rather than supplied as
a final success hypothesis.

If every one of the $T$ discrepancy events has mass at most $\varepsilon$,
the combined theorem gives

$$
 \mathrm{mass}(\text{sampled failure})
 \le \frac{a^T\langle X_0\rangle}{B}+T\varepsilon.
$$

The final statement uses normalized total weight. An ideal tail budget
at most $1/4$ and a total discrepancy budget at most $1/4$ imply sampled
success mass at least $1/2$, via the existing exact success/failure split.
There are nine reported theorems in total.

## Scope and application obligations

The weights describe one finite joint pool, so the results permit arbitrary
correlation among costs, cuts and errors. Deriving its aggregated drift
and error inequalities from actual history-conditional probability laws
remains an ordinary probability argument. Fresh per-invocation randomness
is represented by including the invocation index or complete semantic
history in the query returned by `ask`, with a fixed whole random tape
$\omega$. Repeating the same bare query would otherwise reuse the same
oracle answer. Each matrix and its prior history must be fixed before its
indexed fresh sketch draw in order to derive the stated ideal-path error
mass from the ordinary conditional rank-loss estimate. The module does
not construct that randomized algorithm. Any additional resource-abort
discrepancy needs its own error allowance or a separate guard; it is not
automatically included in the rank-loss probability. The actual query
predicates, coupling and loss budget must therefore be identified in the
application. The finite theorem itself requires no independence.

In the ordinary application take $a=1-\delta$. The conversion
$(1-\delta)^T\le e^{-\delta T}$, the ceiling choice
$T=\lceil(n+2)/\delta\rceil$, the initial bound $M_0\le2^n$ and the
threshold $B\ge1$ are outside this rational finite module. They supply
the quarter-tail budget. Sparse moment rank preservation supplies the
per-step error budget; no finite-field polynomial estimate is checked
here. Exact-menu state identification, retained-partition growth,
semiprime correctness, final divisor verification, and all work bounds
remain in the ordinary construction.

The geometric trial-cap schedule for unknown $\delta$, its infinite
survival-weighted cost series, Las Vegas field construction, and stopping
time expectations are also ordinary. Existing retry identities apply to
supplied finite Bellman equations; they do not by themselves construct
an infinite retry process. This module makes no numerical or running-time
claim and does not modify any experiment or executed source.

## Validation

The target and then-current registered umbrella passed together in session
35215, exit 0, using the pinned Lean 4.35.0 binary, existing package cache
and derivative overlay. All nine reported declarations use only the
standard axioms `propext`, `Classical.choice` and `Quot.sound`; there were
no warnings. The invocation used
`check_cached.MODULES=('CappedMeanDrift',)` and performed no fresh
dependency build. No registry or umbrella source was edited, and no
producer, arithmetic-reference or numerical experiment was called.
Independent source and scope review also passed.

Root subsequently registered both new modules and checked the integrated
180-import umbrella in session 56416, exit 0. This integration check reused
the separately checked source objects; it did not recompile all 180 sources
or execute numerical observations.

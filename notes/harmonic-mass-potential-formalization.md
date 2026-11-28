# A checked rational potential for actual candidate mass

[`HarmonicMassPotential.lean`](../formalization/Wimmelbilder/HarmonicMassPotential.lean)
connects the finite conditional cost theorem to actual nested positive
integer masses. It defines the finite rational harmonic sum directly:

$$
 H_M=\sum_{i=0}^{M-1}\frac1{i+1},\qquad V(M)=H_M-1.
$$

The definition agrees with the usual rational harmonic number. The small
Mathlib harmonic-definition module is absent from the pinned cache, so this
source uses existing finite-sum imports rather than building new dependencies.
The potential is an analysis device. The algorithm is not required to compute
this sum, whose number of terms can be exponential in the input bit width.

## 1. Actual integer-mass inequalities

The source proves the exact tail identity

$$
 H_{m+k}=H_m+\sum_{i<k}\frac1{m+i+1},
$$

and derives monotonicity from the nonnegative summands. For $M>0$ and
$0\le m\le M$, every removed summand is at least $1/M$, giving

$$
 \frac{M-m}{M}\le V(M)-V(m)=H_M-H_m.
$$

In particular, a last update from $M>1$ to mass one retains its full
fractional-loss debit. There is no floor-log rounding or threshold truncation.
Nonnegativity of $V$ is asserted only for $M\ge1$; the more general drop
identity does not claim that $V(0)$ is nonnegative.

The doubling proof bounds each of the $m$ new summands by $1/m$ for $m>0$
and treats $m=0$ separately. It obtains

$$
 H_{2m}\le H_m+1,\qquad H_{2^n}\le n+1.
$$

Thus, for actual integer mass $1\le M\le2^n$,

$$
                  0\le V(M)\le n,\qquad V(1)=0.
$$

Subtracting the unit baseline removes the otherwise unnecessary additive
one in the initial potential bound.

## 2. History fibers and full paid work

Use the actual finite path pool, weights, and history fibers of
[`ConditionalPotentialCost`](conditional-potential-cost-formalization.md).
At every finite stage require $1\le M_{t+1}(\omega)\le M_t(\omega)$.
`finite_history_fractional_loss_le_harmonic_drop` multiplies the pointwise
integer-mass inequality by the actual nonnegative path weight and sums it
on each history fiber. It preserves the quantity

$$
 \sum_{\omega\in\Omega_{t,h}}w_\omega
       \frac{M_t(\omega)-M_{t+1}(\omega)}{M_t(\omega)}.
$$

It does not replace this average of ratios by a ratio of mean masses.
For a genuine complete history, the present mass is known at that history;
the finite proof does not need that extra measurability premise.

Suppose the full conditional paid law, with history masses multiplied
through, is

$$
 \sum_{\omega\in\Omega_{t,h}}w_\omega C_t(\omega)
 \le A\sum_{\omega\in\Omega_{t,h}}w_\omega
       \frac{M_t(\omega)-M_{t+1}(\omega)}{M_t(\omega)}
       +\sum_{\omega\in\Omega_{t,h}}w_\omega b_t(\omega),
 \qquad A\ge0.
$$

For $M_0(\omega)\le2^n$, `finite_history_mass_cost_bound` derives

$$
 \sum_\omega w_\omega\sum_{t<T}C_t(\omega)
 \le A n\sum_\omega w_\omega
       +\sum_\omega w_\omega\sum_{t<T}b_t(\omega).
$$

The proof first derives the harmonic-potential inequality in each actual
history fiber, invokes the earlier checked conditional-to-total telescope,
and then bounds the actual initial potential. It does not take the final
total-cost bound, an arbitrary-potential domination, or a logarithm lemma
as a hypothesis. Normalized path weights give $An$ plus the full weighted
overhead. All costs remain correlated with the actual progress on the same
paths; no independence is assumed.

For a stopped policy, keep mass fixed after stopping and set later costs
and overhead to zero. The same finite bound then applies. The checked
active-count and finite tail statements in the preceding module may also
be used when every active trial costs at least one.

## 3. Scope

The source contains eight main reported theorems and two elementary
zero/one base identities. It proves finite rational algebra and inequalities
for supplied natural masses and actual history-label fibers. It does not
prove that any alignment menu removes candidates at the required rate,
that a particular sampled state is sound, or that the candidate set retains
the true factor. These are arithmetic/application obligations.

The ordinary logarithmic theorem remains a valid sharper constant bound
$A n\log2$ under its stated real-valued hypotheses. The rational result
has the same asymptotic dependence and permits the integer-mass-to-paid-cost
step itself to be checked without real analysis. Neither result grants an
unpaid harmonic-sum computation, free failed trials, a free restart, or a
free final enumeration. Infinite-horizon expectation and almost-sure
termination require the ordinary limiting argument and a continuing valid
policy; no infinite probability process is defined here.

## 4. Validation

The pinned target and unchanged registered umbrella passed in session
`35181` with exit code 0. All eight main declarations reported only
`propext`, `Classical.choice`, and `Quot.sound`, with no warnings and no
fresh dependency builds. The earlier target attempt found two proof-script
elaboration issues, both repaired before this successful check. No numerical
observations were executed. Root owns registration; no registry or frozen
experiment files are changed by this module.

Root registered this as module 184 and checked the integrated umbrella in
session `42757`, exit 0, with `MODULES=()`. Both independent source/scope
reviews passed. The integration used the checked target artifact and did
not recompile every module or execute numerical observations.

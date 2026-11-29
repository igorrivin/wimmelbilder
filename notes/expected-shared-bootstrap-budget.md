# An expected-work budget for shared recursive states

Repeated exponent transformations are treated in
[the uniform bootstrap note](uniform-exponent-bootstrap.md). The criterion
here instead charges the actual adaptive execution, including retries and
shared tensor states. It is sufficient for a total-work bound; it does not
assert that the current arithmetic construction satisfies the criterion.

## 1. The conditional budget

Fix the input and its ambient bit length $n$. An algorithm maintains a
finite queue of unresolved states. Assign every possible state σ a
deterministic weight $v_n(\sigma)\ge1$, and let $P(n)\ge1$ be a fixed
work multiplier. At each processing step the algorithm selects one state
using the preceding history, removes it, and schedules a finite multiset
$\mathcal C$ of new unresolved states. A failed attempt which must be
retried schedules the original state again. An unfinished parent
continuation is also a state; deleting its remaining work is not allowed.

Let $W$ be all bit work charged at that step. It includes construction,
queries, failed draws, cache operations, copying, verification and
scheduling. Charge at least one operation whenever a state is processed.
Assume each processing step finishes almost surely, and the following
inequality holds conditional on every reached pre-step history
$\mathcal H$, with selected state σ:

$$
 \mathbb E\left[
       \frac{W}{P(n)}+\sum_{\tau\in\mathcal C}v_n(\tau)
       \,\middle|\,\mathcal H\right]
       \le v_n(\sigma).
$$

The multiset retains multiplicities unless a concrete sharing mechanism
actually removes the duplicate work. All weights and conditional bounds
must refer to the states of that mechanism, rather than to a smaller
abstract expression whose evaluation has not been acquired.

Let $V_0<\infty$ be a deterministic bound on the sum of initial weights.
Then

$$
                    \mathbb E W_{\rm total}\le P(n)V_0.
$$

To prove this, let $Q_j$ be the sum of unresolved weights after $j$
processing steps, and $S_j=P(n)^{-1}\sum_{i<j}W_i$. After the queue
empties, extend the process by zero-work steps. Removing the selected
state and adding the actual scheduled states gives

$$
 \mathbb E[S_{j+1}+Q_{j+1}\mid\mathcal H_j]
       \le S_j+Q_j.
$$

Induction on finite $j$, followed by dropping the nonnegative $Q_j$,
gives $\mathbb E\sum_{i<j}W_i\le P(n)V_0$. Monotone convergence gives
the displayed total bound. Since every processed state costs at least
one operation, infinitely many processing steps have probability zero.
Together with the almost-sure completion of each step, this also proves
almost-sure termination. No independence between work, child states or
success is used. Initial construction must either be charged to an initial
state or added separately to the final bound.

## 2. Checking the budget through child weights and retries

A convenient sufficient pair of inequalities is

$$
 \mathbb E\left[\sum_{\tau\in\mathcal C}v_n(\tau)
                    \mid\mathcal H\right]
       \le(1-\delta)v_n(\sigma),\qquad
 \mathbb E[W\mid\mathcal H]\le P(n)\delta v_n(\sigma).
$$

Here $0\le\delta\le1$ may depend on the reached history; it need not
be a fixed contraction factor. Both inequalities must use that same
history and that same $\delta$.

For example, suppose one attempt succeeds with conditional probability
$p$, a failure requeues σ, and success schedules a child multiset
$\mathcal D$. Then the child-weight inequality is exactly implied by

$$
 \mathbb E\left[\mathbf1_{\rm success}
             \sum_{\tau\in\mathcal D}v_n(\tau)
                   \mid\mathcal H\right]
        \le(p-\delta)v_n(\sigma).
$$

This prices failure using its actual conditional probability, without
multiplying separately estimated unconditional cost and success means.
Other work or children created on failed attempts must also be included.

If $v_n(\sigma)=m(\sigma)^C$ for a fixed $C$, the initial active sizes
are polynomial in $n$, there are polynomially many initial states, and
$P(n)$ is polynomial, the conclusion is polynomial total expected work.
For positive sizes at most $n$ initially, polynomially many initial states
and polynomial $P(n)$, weights $m^{C g(m)}$ with nondecreasing $g\ge1$
instead give $n^{C g(n)+O(1)}$ work, provided the same conditional
budget is established. An initial size bound $n^\kappa$ instead gives
$n^{\kappa C g(n^\kappa)+O(1)}$. The weights specify what must be proved; they
do not themselves establish the required arithmetic child distribution.

## 3. What sharing has to preserve

With memoization, $\mathcal C$ may count only states actually scheduled
for a new computation. Every request, including cache hits, remains
charged in $W$. The public key must specify the full remaining problem,
including the field, parent condition, boundary data and any relevant
conditioning. Simultaneous requests need a mechanism preventing duplicate
execution if the proof counts them only once.

Sharing an exact deterministic table entry is different from reusing a
random sample. Two calls requiring fresh independent conditional samples
cannot both be replaced by one stored sample just because their marginal
distributions agree. The shared execution must preserve the joint law
needed for correctness and the private-root comparison. These are
separate obligations: the budget proves work and termination, not a
factor-producing success law.

The [current shape-call occupancy proof](shape-call-cache-occupancy.md)
also limits a particular proposed shortcut. Under its charged
subexponential cache and attempt bounds, a fresh shape operand repeats
an old cached operand with total probability $N^{-1/2+o(1)}$.
Consequently ordinary operand memoization does not acquire a large
reduction of that source's call count. This estimate does not exclude
shared arithmetic across different operands or a new joint sampler.

## 4. Relation to the acquired arithmetic

The [reviewed recursive epoch](recursive-factorization-bootstrap.md)
has actual smaller auxiliary integers, conditional call bounds and a
uniform retry analysis. Its currently charged parent acquisition and
call-count estimates remain on the one-third scale. The retained
[fixed-field algebraic-value search](algebraic-value-acquisition-scale.md)
is one explicit reason that improving a local subroutine does not by
itself establish a cheaper complete parent budget.

The newer [supported exponent source](adaptive-supported-exponent-source.md)
acquires a concrete integral exponent direction and compatible public
square images. That construction contains no recursive call with a
smaller active parameter. Its polynomial local work therefore does not
supply a recursive instance of the inequality above; the compatible
field/signature acquisition and its source law remain separate.

To use a tensor construction for a further bootstrap, one must give its
actual states and scheduling rule, prove the conditional budget with all
entry access and retries charged, and prove the resulting output law.
Polynomial $P(n)V_0$ would then give polynomial expected work on each
fixed input. No such complete tensor budget is claimed here.

There is also a direct source criterion which does not use recursion.
If every complete trial has conditional mean work at most $n^{O(1)}$,
its conditional probability of yielding a usable model is at least
$n^{-g(n)}$, and the verified readout needs polynomially many such models
with polynomial additional work, then geometric-tail summation gives
$n^{g(n)+O(1)}$ expected total work. These bounds must hold uniformly over
the reached histories, including failures and earlier readout attempts.
The current fixed-size supported families acquire paid trials; they do
not yet supply this useful-model probability. Even if that probability
were proved, this would be a direct acquisition bound, not an operator
which recursively transforms every previously available factorer.

The checked [BootstrapCostFloor scope](bootstrap-cost-floor-formalization.md)
covers natural-number finite maxima, call multiplicities and strong
induction for supplied shrinking-size recurrences. The adaptive queue,
conditional expectations, monotone-convergence argument and application
to sharing in this note are ordinary mathematics, not claims of that
Lean module. No new numerical run or formalization is used.

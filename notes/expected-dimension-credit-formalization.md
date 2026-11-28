# Finite mean acquisition credit and total cost

[ExpectedDimensionCredit.lean](../formalization/Wimmelbilder/ExpectedDimensionCredit.lean)
checks an averaged sufficient criterion that allows individual dimension
profiles to be large. It composes the actual natural-number trace in
[KernelDimensionDescent](kernel-dimension-descent-formalization.md) with
finite weighted sums and a separately supplied total-cost inequality.
It does not establish the criterion for a factoring family or construct
an infinite random execution.

## 1. Exact accounting on each seed

Fix a finite seed pool $\Omega$ with rational weights $w_\omega\ge0$.
Write
$$
        \langle Z\rangle=\sum_{\omega\in\Omega}w_\omega Z_\omega.
$$
Normalization is unnecessary for the algebra. If the weights sum to
one, these are finite expectations; otherwise the budgets below are
already weighted allowances, not unweighted per-seed constants.

Each seed supplies a finite natural-number trace, with its own permitted
horizon $n_\omega$, satisfying
$$
            d_{t+1}+r_t=d_t+a_t.
$$
The definitions in Lean are the actual sums
$$
 I=\sum_{t<n_\omega}(2d_ta_t+a_t^2),\qquad
 D=\sum_{t<n_\omega}(2r_td_{t+1}+r_t^2),\qquad
 V=d_{n_\omega}^2.
$$
The checked square telescope gives
$$
                    D+V=d_0^2+I.
$$
The new module casts that natural-number identity to the rationals and
checks its weighted sum exactly:
$$
          \langle D\rangle+\langle V\rangle
            =\langle d_0^2\rangle+\langle I\rangle.
$$
There is no independence premise among dimensions, acquisitions, ranks,
costs or outputs on a seed. The zero horizon and zero rank drops are valid.

## 2. Mean credit absorption

Suppose the actual weighted acquisition credit satisfies
$$
                  \langle I\rangle\le\theta\langle D\rangle+B,
                  \qquad\theta<1.
$$
Since $\langle V\rangle\ge0$, the exact balance implies
$$
       (1-\theta)\langle D\rangle\le\langle d_0^2\rangle+B,
       \qquad
       \langle D\rangle\le
                 \frac{\langle d_0^2\rangle+B}{1-\theta}.
$$
The second inequality is checked with the strict positive denominator
derived from $\theta<1$. A pointwise bound $I_\omega\le\theta D_\omega+B$
is not required. The condition retains the mixed moments
$\langle d_ta_t\rangle$ and $\langle r_td_{t+1}\rangle$; it does not
replace them with products of marginal means.

For a supplied total work $C$ and $A\ge0$, assume separately
$$
                     \langle C\rangle\le A\langle D\rangle+C_0.
$$
The checked conclusion is
$$
          \boxed{\displaystyle
          \langle C\rangle\le
               A\frac{\langle d_0^2\rangle+B}{1-\theta}+C_0.}
$$
The coefficient $A$ and allowance $C_0$ must pay the actual implementation:
descriptor acquisition, scale images, sampled-coordinate evaluation,
root and coefficient certificates, output-vector operations, failed
attempts, repeated reductions, bookkeeping and final readout. Work not
dominated by $D$ remains in $C_0$. The dimension identity alone supplies
none of this runtime domination, and it does not ensure that any requested
prefix becomes readable or that a completed factor is returned.

A polynomial bound follows conditionally when $A$, $\langle d_0^2\rangle$,
$B$, $C_0$ and $(1-\theta)^{-1}$ have suitable polynomial bounds. This
allows rare large traces while keeping their full weighted contributions.
Establishing these arithmetic and cost premises remains separate work.

## 3. Stagewise means and arbitrary finite horizons

The module also checks a rational potential formulation. At every stage
of a chosen finite horizon $n$, each seed supplies
$$
             D_{\omega,t}+V_{\omega,t+1}
                       =V_{\omega,t}+I_{\omega,t}.
$$
Only the terminal potential is required to be nonnegative for the final
bound. If
$$
       \langle I_t\rangle\le\theta\langle D_t\rangle+B_t
                    \quad(0\le t<n),
$$
then finite sum interchange gives
$$
       \left\langle\sum_{t<n}I_t\right\rangle
       \le\theta\left\langle\sum_{t<n}D_t\right\rangle
                    +\sum_{t<n}B_t.
$$
With a supplied cost bound against the total debit, Lean proves
$$
       \langle C\rangle\le
         A\frac{\langle V_0\rangle+\sum_{t<n}B_t}{1-\theta}+C_0.
$$
This is valid for each supplied finite horizon, including zero. To apply
it to an adaptive execution, the finite seed description must include
the relevant random choices, and stopped stages may be represented by
zero credit/debit and unchanged potential. Constructing that execution,
deriving stagewise means from conditional histories, obtaining bounds
uniform in the horizon, and passing to an infinite stopping time are
ordinary additional arguments, not formalized assertions here.

## 4. Exact formal scope

The ten declarations check the natural debit/credit balance, generic and
trace-specific weighted balances, strict credit absorption, generic and
trace-specific cost conclusions, finite weighted sum interchange,
stagewise credit addition, a rational potential telescope, and the finite
horizon cost conclusion.

No sampled rank is assumed to certify a true functional dimension. The
interpretation of $a_t$ as newly acquired independent features, the
legality of a kernel descent, preservation of every prefix output and the
cost of acquiring all representations stay with their separate proofs.
This module neither proves a new arithmetic mean law nor reruns any
numerical producer or reference.

The target and registered 140-module umbrella passed in session 72311.
All ten declarations report only standard Lean axioms. The check used
the pinned existing dependencies without a fresh dependency build.

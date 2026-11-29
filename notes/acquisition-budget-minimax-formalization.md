# Exact acquisition-budget minimax: finite formalization

The checked source is
[AcquisitionBudgetMinimax.lean](../formalization/Wimmelbilder/AcquisitionBudgetMinimax.lean).
It proves the exact scalar minimum from a supplied positive fixed point.
The [ordinary acquisition-budget proof](acquisition-budget-balance.md)
separately establishes that fixed point for the logarithmic loss and
connects the scalar terms to the retained source accounting.

Work over a field $K$ with a compatible linear order. The source defines
the actual expression

$$
 \mathcal B(A,\lambda,\phi;d,b)
   =\max\{b,\ d\lambda,\ \phi(A/(db))\}.
$$

There are two exported theorems.

1. `acquisition_budget_lower_bound` assumes $A,\lambda,t>0$,
   that $\phi$ is monotone on the positive arguments, and the equation
   $\phi(A\lambda/t^2)=t$. It proves
   $t\le\mathcal B(A,\lambda,\phi;d,b)$ for every $d,b>0$.
   A smaller budget would imply $b<t$ and $d\lambda<t$.
   The proof derives $(db)\lambda<t^2$, then
   $A\lambda/t^2<A/(db)$, with both denominators positive.
   Monotonicity and the supplied equation contradict the proposed
   smaller loss. No budget lower bound is a premise.
2. `acquisition_budget_attained` proves that $d=t/\lambda$ is positive
   and $\mathcal B(A,\lambda,\phi;t/\lambda,t)=t$. Its premises are
   only $\lambda,t>0$ and the same fixed-point equation: positivity
   of $A$ and monotonicity are unnecessary for this literal identity.
   The actual quotient is rewritten to $A\lambda/t^2$, so all three
   budget terms equal $t$.

Together these theorems give an attained minimum on the positive
parameter pairs. No abstract infimum calculation or desired minimizer
is supplied as a hypothesis. The actual positivity and equality for
the proposed parameter pair are derived.

The application takes $A=cn$, $\lambda=\log n$ and
$\phi(u)=u\log(2+u)$. Existence and uniqueness of its positive fixed
point, monotonicity of that logarithmic loss, its asymptotic value,
rounding of source parameters, and every acquisition or expected-cost
claim remain ordinary mathematics. This module proves no algorithmic
lower bound and does not formalize the external analytic construction.

## Validation

The source uses only existing cached imports and pinned Lean 4.35.0.
The first targeted check, session `50054`, failed because the final
contradiction referred to an unavailable lemma name. Replacing that
line by the derived strict inequality $t<t$ changed no statement or
mathematical premise. The failed check is retained separately from the
successful validation record below.

Revised cached session `83157` exited zero on this target and the
unchanged 301-module umbrella. It printed exactly these two reports:

```
SemiprimeDiscussion.acquisition_budget_lower_bound
  [propext, Classical.choice, Quot.sound]
SemiprimeDiscussion.acquisition_budget_attained
  [propext, Classical.choice, Quot.sound]
```

The successful log has no warnings or admissions. The source contains
no custom axiom or `native_decide` call. No dependency was built or
downloaded, and no numerical observation was executed. Only this new
target and the unchanged umbrella were checked; the registry was not
edited for this validation.

After registration, cached session `22618` checked only the
updated 302-module umbrella and exited zero. The unchanged target
was not recompiled.

Source SHA-256:

`96e8db82feecf08414b2573d62fc4b94c856928bb3a9356eed0f6bf47032387f`.

Initial failed log:
`/private/tmp/wimmelbilder-acquisition-budget-minimax-check.log`.

Initial log SHA-256:

`99757736878dbfacb29c782cb4e22a777729187abe6be7b2672ed789d687c8fe`.

Successful log:
`/private/tmp/wimmelbilder-acquisition-budget-minimax-final-check.log`.

Successful log SHA-256:

`9e8d65d6751dd3eb2d36d5db4ecab4893c13a76a41215d0c2759bba9822e9922`.

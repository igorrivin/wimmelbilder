# Checked caps from successful-seed profile moments

[`SuccessWeightedProfileCap.lean`](../formalization/Wimmelbilder/SuccessWeightedProfileCap.lean)
strengthens the finite cap interface by using only the profile moment
on successful seeds. It imports the existing finite retry algebra and
does not modify the earlier all-seed theorem.

For a finite pool with weights $w_\omega\ge0$, a supplied success
predicate $G$, and profile $S$, define

$$
 s=\sum_\omega\mathbf1_Gw_\omega,\quad
 s_B=\sum_\omega\mathbf1_{G\wedge S\le B}w_\omega,\quad
 M_+=\sum_\omega\mathbf1_Gw_\omega S_\omega.
$$

The module reuses `finiteSuccessfulContinuation` for $M_+$; this is
the same finite weighted sum, with the profile supplied as its value.
The profile must be nonnegative on successful pool elements only.
Failed-seed values do not enter any of these three expressions.

`success_profile_truncation_product` proves $B(s-s_B)\le M_+$.
`success_profile_truncation_lower` gives $s-M/B\le s_B$ when
$B>0$ and $M_+\le M$. These do not require normalized seed weights.

`success_profile_conditional_half` takes the division-free conditional
mean premise $M_+\le Ps$ and $B\ge2P$, with $B>0$, and proves
$s\le2s_B$. No positive-success hypothesis is needed for that finite
inequality. When $s>0$, its probabilistic interpretation is that the
successful conditional mean is at most $P$.

`success_profile_capped_bellman_bound` separately supplies normalized
weights, a positive lower bound $\sigma\le s$, and actual capped work
$0\le C_\omega\le Q$ on **every** pool outcome. Given the finite
Bellman equation

$$
 T=\sum_\omega w_\omega C_\omega+(1-s_B)T,
$$

it proves $T\le2Q/\sigma$. It does not replace all-outcome work by
successful work; failed attempts are fully charged in the numerator.
Cost and success need not be independent.

The module does not construct a success-conditioned sampler or an
advance success classifier. It does not formalize an ideal execution,
possible divergence on failed seeds, guards or memory preflights,
coupling of good seeds, stochastic termination, or an arithmetic bound
on $P$ or $\sigma$. Those are explicit ordinary obligations in
[the fixed-input shared-work note](success-weighted-shared-work.md).
In particular, bounded real attempts are needed even when failed ideal
executions have no finite profile moment.

The pinned cached target and registered umbrella passed on the first
attempt with exit zero. All four printed axiom lists contain exactly
`propext`, `Classical.choice`, and `Quot.sound`; there are no custom
axioms, `sorry`, or `native_decide` declarations. No dependency build
or numerical observation was performed. This is the 123rd registered
proof module.

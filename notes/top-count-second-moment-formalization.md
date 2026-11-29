# Actual finite Boolean-count moments: checked scope

[`TopCountSecondMoment.lean`](../formalization/Wimmelbilder/TopCountSecondMoment.lean)
checks the finite count calculation used in
[the smaller top-field pool proof](top-pool-second-moment.md).
It constructs the count from its actual Boolean point indicators; no
count second-moment or variance inequality is supplied as a premise.

Let the field-slot outcome type $\Omega$ and point-label type $P$ be
finite. For Boolean data $X(\omega,p)$ and weights $w_\omega$, the
source defines

$$
 Z_\omega=\sum_{p\in P}[X(\omega,p)],\qquad
 a_p=\sum_\omega w_\omega[X(\omega,p)],\qquad
 \mu=\sum_\omega w_\omega Z_\omega,
$$

$$
 b_{p,q}=\sum_\omega
      w_\omega[X(\omega,p)][X(\omega,q)],\qquad
 M_2=\sum_\omega w_\omega Z_\omega^2.
$$

The eight reported statements are:

1. `top_boolean_idempotent`: the actual zero-or-one value of a Boolean
   has square equal to itself.
2. `top_count_mean_expansion`: $\mu=\sum_p a_p$, by finite sum exchange.
3. `top_count_second_moment_expansion`:
   $M_2=\sum_p\sum_q b_{p,q}$. Every ordered pair is retained.
4. `top_count_second_moment_diagonal`:

   $$
   M_2=\mu+\sum_{p\ne q}b_{p,q}.
   $$

   The diagonal equality is derived from Boolean idempotence.
5. `top_count_variance_identity`: if $\sum_\omega w_\omega=1$, then

   $$
   \sum_\omega w_\omega(Z_\omega-\mu)^2=M_2-\mu^2.
   $$

6. `top_count_second_moment_le`: for $w_\omega\ge0$, $k\ge0$ and the
   actual off-diagonal estimates $b_{p,q}\le k a_p a_q$ for $p\ne q$,

   $$
   M_2\le\mu+k\mu^2.
   $$

   Nonnegativity of each actual $a_p$ is proved from the input weights.
   The diagonal terms added to bound the off-diagonal product sum are
   therefore nonnegative. Normalization of $w$ is not needed here.
7. `top_count_variance_le`: with the preceding hypotheses and normalized
   weights, the centered second moment is at most
   $\mu+(k-1)\mu^2$.
8. `top_count_deviation_mass_le`: for those same hypotheses and
   $\epsilon\ge0$, the actual finite deviation mass obeys

   $$
   \epsilon^2\sum_{\omega:\,|Z_\omega-\mu|\ge\epsilon}w_\omega
       \le\mu+(k-1)\mu^2.
   $$

   The source derives this by comparing the weighted squares at every
   outcome, without division by a possibly zero threshold.

The algebraic identities hold over an arbitrary commutative ring,
including signed weights. The inequalities use a linearly ordered
field, so real or rational finite probability laws are special cases.
Empty types and repeated point-coordinate labels are allowed. Repeated
labels are still distinct occurrences in the count and in its ordered
pair sum; no injection or independence assumption is inserted.

The arithmetic off-diagonal estimates are explicit hypotheses of the
inequality theorem. Their derivation from the raw coefficient law,
the smooth-value progression estimates, and the top-parent ranges is
ordinary mathematics in the linked note. So are independence between
different sampled field slots, averaging over top labels, rejected-field
losses, large-mean asymptotics, and the choice and acquisition of the
smaller pool. Neither the complete factoring algorithm nor its bit cost
is formalized by this finite calculation. The source does not import or
replay the external multilevel proof.

Validation: cached target plus the unchanged registered 248-module
umbrella, session `89141`, exited zero. All eight axiom reports use only
subsets of `propext`, `Classical.choice`, and `Quot.sound`; there were no
warnings. The durable log is
`/private/tmp/wimmelbilder-top-count-second-moment-check.log`.
The check used pinned Lean 4.35.0 with existing package and
derivative-overlay artifacts, setting `check_cached.MODULES` only to
`('TopCountSecondMoment',)`. No numerical observation or fresh dependency
build was performed. The source SHA-256 is
`58c2f1fc55c1e0c7f34cff4d909f289629e3259926d6f7dd0a8ad8978eca8ebe`.

The subsequent integration check imported this exact source in the
registered 249-module umbrella. Session `44844` exited zero; the log is
`/private/tmp/wimmelbilder-top-count-second-moment-umbrella-check.log`.
Only the changed umbrella was rerun, using the already checked module
artifacts. No numerical observation or fresh dependency build ran.

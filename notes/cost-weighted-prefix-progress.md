# Expected prefix work paid by actual progress

For a fixed promised input, small profiles can average out without a uniform
profile bound. The relevant average is over the **reached, stopped execution**,
with paid cost compared to potential decrease on that same history. Separate
averages of size, progress, or success do not give this comparison.

This note gives an ordinary sufficient theorem, an exact occupation identity,
and an unknown-cost restart schedule. It supplies no new arithmetic gain law,
implementation, or numerical observation. The policy may use retained source
cuts, auxiliary full-partition refinements, or sound conditional-class filters;
its actual rows, query values and factor verification must already be sound.

## 1. A stopped conditional cost theorem

Fix $N=pq$, with distinct odd primes $p<q$, and let $n$ be its bit length.
Let $\mathcal H_t$ be the complete history before stage $t$, including retained
partitions, filters, proofs, caches, failed attempts and random choices already
made. Let $\tau$ be the time of a verified factor or a sound candidate set small
enough for the separately charged terminal divisor tests. After $\tau$, freeze
the state and set every stage cost to zero.

Let $C_t\ge0$ be the full incremental bit work, and let $V_t\ge0$ be an adapted
potential, frozen after stopping. Include sampling, field and row acquisition,
all failed/capped work, coordinate/proof transport, cache access, cleanup and
required output retention in $C_t$. Assume finite-horizon integrability of
the quantities below. Write

$$
 \mu_t=\mathbb E[C_t\mid\mathcal H_t],\qquad
 d_t=V_t-\mathbb E[V_{t+1}\mid\mathcal H_t].
$$

Suppose, on every reached history, for a fixed $A=A(n)\ge0$ and a nonnegative
history-measurable allowance $b_t$,

$$
 \mu_t\le A d_t+b_t,\qquad
 \mathbb E\sum_{t\ge0}b_t\le B_N<\infty.
$$

Then for every finite $T$,

$$
 \mathbb E\sum_{t<T}C_t+A\mathbb E V_T
 \le A\mathbb E V_0+\mathbb E\sum_{t<T}b_t.
$$

This follows by taking conditional expectations and telescoping actual
successive potentials. Nonnegative terminal potential and monotone convergence
give

$$
 \mathbb E\sum_{t<\tau}C_t\le A\mathbb E V_0+B_N.
$$

No independence between a stage's cost and its progress, between successive
profiles, or between prefix queries is used. Potential may rise on individual
outcomes. If $C_t\ge1$ whenever $t<\tau$, the same bound applies to
$\mathbb E\tau$ and implies almost-sure stopping. Without a positive active
cost, finite total work alone does not prove termination. Initial preparation
and terminal enumeration/verification are added if not already in the ledger.

The allowance is a **whole-path** budget. A constant allowance per attempt
would require a separate bound on the number of attempts; it cannot be summed
for free. In particular, the exact sufficient excess condition is

$$
 \mathbb E\sum_{t<\tau}(\mu_t-A d_t)_+\le B_N.
$$

This permits exceptional histories with poor cost/progress ratios when their
total reached excess is controlled. It can also pay finite preprocessing or
zero-progress acquisition before a useful stage. Alternatively, a larger
nonnegative potential may explicitly account for that preparation.

## 2. Candidate mass and a concrete profile hypothesis

Suppose sound filters are nested and contain $p$. Their masses satisfy
$1\le M_{t+1}\le M_t\le2^n$. Take $V_t=\log M_t$, also on the terminal
state, and define the actual conditional fractional progress

$$
 \Delta_t=\mathbb E\!\left[\frac{M_t-M_{t+1}}{M_t}
                              \middle|\mathcal H_t\right].
$$

The pointwise inequality $-\log(1-x)\ge x$ gives $d_t\ge\Delta_t$.
Consequently

$$
 \mu_t\le A(n)\Delta_t+b_t
 \quad\Longrightarrow\quad
 \mathbb E[\text{acquisition work}]
       \le A(n)n\log2+B_N.
$$

There is no requirement that a query become readable or that one attempt
remove a fixed fraction of candidates. Taking $\mu_t\le Q(n)$ and
$\Delta_t\ge\delta(n)$ recovers $A=Q/\delta$, but is stronger than needed.
Using $\log M$, rather than truncating $\log(M/B)$ at zero, preserves the
displayed drop inequality even on the final step across the threshold.

For example, the prospective shared-moment method has a paid profile envelope
whose main term is

$$
 F_n(E)=E^3(n+1)^2+E^4+E^{2\theta},\qquad 2<\theta<5/2.
$$

Actual address lengths, field construction, query incidences, representation
and certificate work must fit its stated soft factors or be added. A useful
arithmetic hypothesis is that the **conditional expected full envelope** at
the next acquired profile is at most $A(n)\Delta_t+b_t$. This is a joint
profile/progress law on reached histories. It does not follow from a bound
on $\mathbb E[E]$, nor from marginal bounds on $E$ and $\Delta$ separately.
Other acquired engines can use their own complete work envelope in its place.

Preserving many prefixes creates one stopped process and one potential
budget. Paid shared tables need not be reacquired for every query, but each
new table, lookup, index, coefficient use and proof remapping remains in the
ledger. One does not sum a worst-case cost over all unvisited prefixes, or
multiply an already whole-path cost by the number of visited queries again.

## 3. The exact average that allows rare expensive histories

Assume now that $V_t$ is pathwise nonincreasing, as for nested candidate mass,
so $d_t\ge0$. On $d_t>0$ define $R_t=\mu_t/d_t$. Introduce the progress-weighted
occupation measure on histories by

$$
 \nu(A)=\mathbb E\sum_{t<\tau}d_t
                     [\,(t,\mathcal H_t)\in A\,].
$$

Its mass is at most $\mathbb E V_0$. Tonelli's theorem gives the exact identity

$$
 \mathbb E\sum_{t<\tau}C_t
   =Z_N+\int R\,d\nu,\qquad
 Z_N=\mathbb E\sum_{t<\tau}\mu_t[d_t=0].
$$

Thus it suffices to bound the progress-weighted mean ratio, plus the explicit
zero-drift work. A uniform bound on $R$ is unnecessary. For a concrete tail
criterion, if $R_0>0$, $c\ge0$, $\varepsilon>0$ satisfy, for every $j\ge0$,

$$
 \nu\{R\ge2^jR_0\}
      \le c\,\mathbb E V_0\,2^{-(1+\varepsilon)j},
$$

then dyadic bins give

$$
 \mathbb E\sum_{t<\tau}C_t
 \le Z_N+R_0\mathbb E V_0
       \left(1+\frac{2c}{1-2^{-\varepsilon}}\right).
$$

This explicitly permits unbounded cost/progress ratios. Its tail law is about
the actual reached execution, not an independently resampled collection of
profiles. Establishing this law, or the excess bound in Section 1, is an
arithmetic task rather than a consequence of the identity itself.

For a finite uniform proposal pool at a fixed history, let proposal $j$ have
conditional full mean cost $c_j$ and mean potential drop $d_j$. The local
ratio is exactly $\sum_j c_j/\sum_j d_j$ when the denominator is positive.
This retains expensive successes and unsuccessful costs in the same sum.
When success means one unit of potential drop, it reduces to
$\sum_j c_j/|G|$ for deterministic useful proposals $G$.

For the sound disjoint-class filters of manuscript Section 175, write
$M=\sum_hM_h$. If class $h$ is selected with probability $\pi_h$, has full
mean cost $\mu_h$, and conditional fractional shrinkage $\delta_h$, the
sufficient mass-debit comparison is exactly

$$
 \sum_h\pi_h\mu_h
 \le A\sum_{h:M_h>0}\pi_h\frac{M_h}{M}\delta_h+b_t.
$$

Every attempted false class is paid. Its filter must remain sound under the
implication that the true factor lies there; generic inconsistent status is
not a verified empty-class certificate. The selection law and both sides of
this inequality depend on the actual current class filters.

## 4. Why separate averages can fail

Consider an abstract sound two-candidate process with unit cost per attempt.
At initialization choose a latent hard type with probability $2^{-n}$ and
an easy type otherwise. The easy type terminates after one attempt. The
hard type independently terminates at each attempt with probability
$2^{-2n}$; until then its two-candidate set is unchanged. All states have
the same constant-size representation. The initial mean fractional progress
is close to $1/2$, but

$$
 \mathbb E[\text{total work}]
     =(1-2^{-n})+2^{-n}2^{2n}>2^n.
$$

Survival concentrates the reached histories on the hard type. The initial
average progress cannot be reused at later histories. The theorem above
correctly exposes the large cost/debit ratio there. This is a counterexample
to an averaging inference, not a model or lower bound for factorization.

Even a one-stage mean profile does not control nonlinear acquisition work:
a profile of size $2^n$ with probability $2^{-n}$ and size one otherwise
has bounded mean size but exponential mean square. The moment or cost
envelope actually used by the algorithm must be averaged.

For the current arithmetic route the missing statement is a bound on actual
valued-row-induced candidate loss relative to its full acquisition cost,
uniformly over reached fixed-$N$ histories or in the occupation sense above.
Small conditional-class geometry makes acquisition cheaper; preserved
partitions allow sharing. Neither alone proves this loss. The explicit
[baseline-only obstruction](baseline-mean-mass-progress.md) and the
[median packet restriction](median-three-packet-obstruction.md) identify
subfamilies where those particular rows are insufficient, without ruling
out complete alignment or other compact acquired packets.

## 5. Unknown expected work and verified restart caps

Suppose the resulting actual, always-sound policy reaches a verified factor
with total random work $T_N$ of finite mean $A_N\ge1$. This mean need not be
known to the algorithm. Assume a hard work cap can execute a genuine prefix
of this policy and stop at cost at most its budget; all setup, random draws,
verification and cap/output overhead are included. At budget $2^j$, run at
most two fresh attempts, stopping on a verified factor, then double the
budget if both fail.

Let $B_*$ be the first such budget at least $2A_N$, so $B_*<4A_N$.
Markov's inequality gives success probability at least $1/2$ at each reached
attempt with budget at least $B_*$. Fresh resets imply that reaching the
$k$th later level has probability at most $4^{-k}$. Earlier work is less
than $2B_*$, and expected work from $B_*$ onward is at most

$$
 \sum_{k\ge0}4^{-k}\,2(2^kB_*)=4B_*.
$$

Total expected work is therefore less than $24A_N$ for the displayed budgets
$1,2,4,\ldots$. A fixed multiplicative cap-simulation overhead changes only
this constant. If a charged setup/retention allowance requires a starting
budget $B_0$, doubling from there instead gives $O(A_N+B_0)$; the displayed
$24A_N$ bound still holds when $B_0\le2A_N$. One may, for example, round a
mandatory deterministic setup lower bound to the next power of two. An
arbitrarily large supplied starting budget cannot be absorbed for free.
This work-cap schedule tolerates rare expensive profiles directly and needs
no supplied drift rate or polynomial degree.

The cap premise is substantive. A proxy counter or a cap checked only after
an unbounded atomic operation is not this mechanism. Frozen numerical
protocols are not restarted by this argument. Nor can an ideal exact-policy
bound be silently substituted for an actual sampled policy's $A_N$: one must
prove actual-history cost/progress or pay a valid coupling/verification loss,
as in [the capped shared-moment construction](sparse-moment-alignment-compression.md).

## 6. Checked finite core and remaining scope

[`ConditionalPotentialCost.lean`](../formalization/Wimmelbilder/ConditionalPotentialCost.lean)
checks actual finite history fibers, their partition identity, conditional
weighted cost aggregation, the terminal-potential telescope, and the stopped
active-count and tail deductions. Its
[scope note](conditional-potential-cost-formalization.md) separates these eight
finite rational statements from filtrations, infinite stopping, logarithms,
occupation measures and restart schedules. No arithmetic progress hypothesis,
profile-tail bound or full implementation is supplied by that formalization.

The subsequent
[`HarmonicMassPotential.lean`](../formalization/Wimmelbilder/HarmonicMassPotential.lean)
checks the actual rational alternative $V(M)=\sum_{k=1}^M1/k-1$.
It proves $0\le V(M)\le n$ for $1\le M\le2^n$ and
$V(M)-V(m)\ge(M-m)/M$. Applying the finite history theorem therefore
gives $A(n)n$ plus overhead directly from positive nested integer masses
and their fractional-loss law. Its
[scope note](harmonic-mass-potential-formalization.md) records the checked
target and integration. The potential is used only in the proof; no
harmonic-sum computation is required of the algorithm.

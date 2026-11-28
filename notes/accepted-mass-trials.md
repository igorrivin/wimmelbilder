# Accepting only certified constant-factor candidate reductions

There is a useful alternative to retaining every attempted central cut.
Keep only refinements that certify a constant-factor reduction of the
actual candidate odd-point mass. Every failed trial is paid and discarded.
Then the number of retained refinements is $O(n)$ for **every** trial,
irrespective of how many retries occur. Under a reached-state mean-cost
bound and useful-acceptance probability, this gives the conditional bound
$\widetilde O(n^7/\rho)$ rather than the persistent-policy bound
$\widetilde O((n/\rho)^7)$.

This is an ordinary algorithmic and probabilistic argument, not a new
arithmetic acceptance theorem. It uses the existing
[retry composition](prefix-retry-composition.md). It changes the policy
in [central candidate cuts](central-candidate-cut-policy.md): information
from insufficiently useful trials is deliberately lost. No numerical
execution or change to a frozen source is asserted here.

## 1. A canonical accepted state and a disposable trial

Fix one promised input $N=pq$ with distinct odd primes $p<q$, let
$n=\mathrm{bitlength}(N)$ and $S=\lfloor\sqrt N\rfloor$. An accepted
state consists of the public input, retained source cuts, a sound
candidate set $C\subseteq[2,S]$ of odd integers containing $p$, and
the certificates supporting its exclusions. The source partition
refines the safe annuli; $C$ is a union of its source odd masks. Write
$M=|C|$ and fix an enumeration threshold $B(n)\ge4$.

If $M\le B(n)$, enumerate the retained candidate integers and directly
test divisibility. Otherwise make one fresh central-cut trial:

1. Draw a central candidate rank by the exact bounded rank sampler and
   set $c=d_j+1$, as in the central-cut policy. The optional
   [new-cut gap sampler](central-candidate-cut-boundaries.md) is a
   separately specified choice of trial law. Its acceptance probability
   must be analyzed for that law.
2. Build a temporary refinement containing the accepted cuts and $c$.
   Transport the accepted exclusions to its new original source labels,
   paying for the mapping and verification. Acquire the declared complete
   valued menu and its original-valued one-hot candidate set. Intersect
   with the old exclusions, obtaining a certified $C'\subseteq C$ with
   $p\in C'$ and exact mass $M'=|C'|$, or return inconclusive.
3. Accept the new state only if a verified proper factor was found or
   the actual certificate proves $3M'\le2M$. Otherwise discard the
   temporary cut, tensor coordinates and proof state and retry from the
   identical accepted state. Charge the entire unsuccessful trial.

An accepted proper-factor answer ends the process. Any other accepted
transition retains the temporary refinement, $C'$ and the certificates
needed to justify it. An inconclusive result or an insufficient mass
reduction changes no accepted candidate set or geometry. Sampling an
old boundary is permitted under the unfiltered sampler; it may be an
unsuccessful trial. A raw-draw cap, acquisition cap or verification
failure is not treated as useful acceptance.

The query inside a trial is always the weighted sum of safe obligations
$\sum_i[A_i\subseteq[c,S]]D_i$. It is not an unproved broad-rectangle
replacement. Complete original-valued relation acquisition precedes
the one-hot intersection, and a supplied exclusion remains a certified
original-value zero, not an arbitrary projected zero right-hand side.

Let $R$ be the event that this completed, validated cut query is constant
on the trial's surviving candidate labels. Central balance implies

$$
R\ \Longrightarrow\ M'\le\lfloor2M/3\rfloor.
$$

Thus the useful acceptance event $G$ contains $R$. Its probability
$s=\Pr(G)$ is at least the readable-cut probability for **this same
trial law and accepted state**. Some unreadable queries may nevertheless
be accepted because other certified relations remove enough mass.
This inclusion does not transfer a probability from the different
persistent-refinement policy or from a different rank sampler.

## 2. Retained geometry is bounded independently of retry count

Let $M_0$ be the initial sound candidate mass. If $M_0\le B$, no
acquisition trial is needed. Otherwise define

$$
J=\left\lceil\log_{3/2}(M_0/B)\right\rceil.
$$

After $j$ accepted nonterminal reductions the mass is at most
$(2/3)^jM_0$. Therefore there can be at most $J$ accepted reductions
before reaching the enumeration threshold. This bound is pathwise,
not an expectation. Since $M_0\le S<2^n$, one has $J=O(n)$.

An accepted trial adds at most one source cut and two cofactor cuts.
Refining a safe annulus preserves the old outer window cuts, including
those from empty windows. A candidate filter and singleton cleanup
remove labels without adding boundaries. Consequently the accepted
state has $O(n+j)$ original source labels and full common cells after
$j$ acceptances. The next disposable one-cut trial has

$$
                         E,q=O(n+J+1)=O(n).
$$

This holds even on a path with an arbitrarily large number of rejected
trials. The original point set and all tensor coordinates are rebuilt
from the **temporary full partition** for that trial. They are not
obtained by deleting a failed cut from a certificate that still uses it.

The bound concerns geometric coordinates. It does not make all failed
logs, acquired caches, archived certificates or retry counters constant
size. If those are retained, their construction, storage, lookup and
addressing are paid separately within the full trial cost. The policy
may stream a failed log and then free its working state, but cannot
reuse discarded numerical information for free. An implementation
that keeps a cache affecting later trials must include it in the
actual history and prove its own cost/progress bounds.

## 3. One accepted transition costs its full mean divided by acceptance

First suppose that, conditional on an accepted state $z$, fresh trials
have a stationary law and reset to $z$ on rejection. Let $W\ge0$ be
the **complete** cost of one trial, including sampling, source/coordinate
acquisition, exclusions, all failed elimination, verification, logging,
cleanup and retaining an accepted result. Assume

$$
\mu_z=\mathbb E[W\mid z]<\infty,
\qquad s_z=\Pr(G\mid z)>0.
$$

The expected cost up to the next accepted transition is exactly

$$
                              \mu_z/s_z.
$$

For example, the event that attempt $i$ is reached is determined by
earlier attempts, and has probability $(1-s_z)^{i-1}$. Its mean paid
cost is $(1-s_z)^{i-1}\mu_z$. Sum these nonnegative quantities.
Almost-sure acceptance follows from the geometric tail. No independence
between a trial's cost and its own acceptance is used; useful outcomes
may be exactly the expensive ones. The continuation state after success
has its actual success-conditioned law, not an unweighted average over
candidate states.

Stationarity is unnecessary for the uniform-bound corollary. Let
$\mathcal H$ be the full history before any reached trial, including
the accepted state and paid failed-trial records. Suppose uniformly over
these histories that

$$
\mathbb E[W\mid\mathcal H]\le C(n),
\qquad \Pr(G\mid\mathcal H)\ge\rho(n)>0.
$$

Then the reached-attempt probability at a fixed accepted stage is at
most $(1-\rho)^{i-1}$, its expected full cost is at most
$C(n)(1-\rho)^{i-1}$, and that stage costs at most $C(n)/\rho(n)$
in expectation. It ends almost surely. Independence between stages,
between costs and success, and between acquired profiles is not required.

The sharper sufficient condition is a uniform reached-history ratio
$\mathbb E[W\mid\mathcal H]\le K(n)\Pr(G\mid\mathcal H)$.
Summing over the disjoint first-acceptance events bounds a stage by
$K(n)$. Almost-sure acceptance is still a separate premise unless, for
example, every entered trial costs at least one unit and $K(n)$ is
finite: then the ratio itself forces an acceptance probability at least
$1/K(n)$. This is the same existing retry theorem, now applied to
certified mass reduction instead of a prescribed parity answer.

## 4. Total fixed-input work

The next accepted state may depend on all successful trial outcomes.
Nevertheless every path has at most $J$ accepted reductions, and the
conditional stage bound applies at every reached state. The tower rule
and nonnegative summation give

$$
\mathbb E[C_{\mathrm{total}}\mid N]
 \le C_{\mathrm{initial}}(N)
       + J\,C(n)/\rho(n)
       + O(B(n)\,\mathrm{poly}(n)).
$$

If initial preparation is random, replace its displayed cost by its
own paid expectation. The final term enumerates the exact retained
odd intervals and tests candidates; an earlier factor answer only
reduces this bound. A more precise stationary-state expression is the
expectation, along the actual accepted path, of
$\sum_{z\ \mathrm{visited}}\mu_z/s_z$, plus preparation and final
enumeration. A product of separately averaged costs and reciprocal
acceptances is not substituted for this expression.

For the complete-alignment rebuild, the supplied finite geometry bound
$E,q=O(n)$ gives the ordinary deterministic arithmetic bound
$\widetilde O(n^6)$ per full acquisition, including its sparse graph
stage and target separation. If the whole trial, including policy,
proof transport and other overhead above, has conditional mean
$C(n)=\widetilde O(n^6)$ under its actual guards, then

$$
\boxed{\mathbb E[C_{\mathrm{total}}\mid N]
 =\widetilde O(n^7/\rho(n))
   + C_{\mathrm{initial}}(N)
   +O(B(n)\,\mathrm{poly}(n)).}
$$

The logarithmic factors include the explicitly charged index/address
operations of the chosen representation. Merely bounding the temporary
partition does not establish the same bound for a logging or cache
strategy whose overhead grows with retry history; such overhead must
satisfy the stated conditional cost premise or be added with its actual
expectation. A polynomial enumeration threshold and inverse-polynomial
$\rho$ would give expected polynomial total work for this fixed $N$.
Neither an input average nor an independent-profile hypothesis appears.

## 5. Comparison and scope

The persistent policy keeps every proposed cut, so its trial geometry
can grow with the **number of attempts**. Its proved conditional
moment bound charges that growth and yields
$\widetilde O((n/\rho)^7)$ under the corresponding assumptions.
The present policy keeps only useful reductions, so geometry grows
with the **number of acceptances**, bounded by $J=O(n)$ pathwise.
Its retry penalty is consequently linear in $1/\rho$ under its own
mean-cost and acceptance laws.

Discarding a failed refinement can lose relations or coordinate
interactions that a persistent policy would use later. There is no
claim that its acceptance probability is as large as that of a policy
which keeps that information. An arithmetic law must cover the actual
accepted states and actual retries of this new policy. Repeating an
unchanged deterministic failed cut gives no positive acceptance law.
Nor does the existence of many new central ranks establish that their
temporary menus remove sufficient candidate mass.

The result is a positive sufficient law with smaller geometric cost
under retries, not a proof of that missing arithmetic law. The
retained-cut source is an acquisition primitive; it does not implement
this accept/discard loop or its randomness. Existing
[RetryCostComposition](retry-cost-formalization.md) checks the finite
rational Bellman and weighted-ratio algebra. Fresh stochastic trials,
conditional histories, almost-sure termination, mass logarithms and
the public arithmetic cost/progress assumptions remain ordinary here.

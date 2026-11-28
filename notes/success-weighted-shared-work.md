# Successful profiles, shared DAG work, and cost-aware drift

Averaging can control growing tensor representations for each fixed
input. The useful statement need not bound every seed, every possible
prefix, or even the profile on unsuccessful ideal executions. What must
be specified is a public random policy, an exact completion event, the
actual acquisition ledger, and how a bounded implementation preserves
the good executions. This note strengthens the existing visited-profile
criterion and separates two ways to establish expected work.

No numerical result or new arithmetic success law is asserted. In
particular, none of the deterministic catalogue or matrix procedures
creates a random law merely by being called repeatedly.

## 1. What is already proved, and what is stronger here

[VisitedProfileCap](visited-profile-cap-formalization.md) checks the
finite implication from a supplied **all-seed** first moment of
$S=\sum_{v\text{ visited}}(1+\Phi_v)$ to a cumulative cap event.
The [ordinary expected-work argument](expected-visited-contraction.md)
then adds bounded node acquisition, exact coupling and retries. It
already allows visitation and profiles to depend on the same seed.
The [retry theorem](prefix-retry-composition.md) already allows arbitrary
cost-success correlation and adaptive reached histories.

The new refinement is a moment on successful seeds only. It can ignore
arbitrarily large or divergent unsuccessful ideal executions, while
still charging every unsuccessful **bounded attempt**. The distinction
is between the mathematical ideal execution and the public capped
algorithm; it does not grant access to a sampler conditioned on success.

## 2. The success-weighted cap theorem for fixed N

Fix $N$ and an exact-or-inconclusive ideal random construction. Let $G$
be its event of finite, verified completion, with probability $s>0$.
On $G$, let $S\ge0$ be the complete visited-size ledger, including
preparation, requests, proof construction and final readout as required
by the representation. Put

$$
 M_+=\mathbb E[\mathbf1_G S].
$$

This expression only needs $S$ on $G$; extending it by zero elsewhere
is harmless for this expectation. For every $B>0$,

$$
 \Pr(G\cap\{S\le B\})\ge s-M_+/B.
$$

Indeed $B\Pr(G\cap\{S>B\})\le M_+$. If
$\mathbb E[S\mid G]\le P(n)$, equivalently $M_+\le sP(n)$, then
any $B\ge2P(n)$ retains at least $s/2$ successful mass. There is no
moment premise on failing seeds and no need to inflate this cap by
$1/s$. More generally, $B\ge\lambda P(n)$ retains at least
$(1-1/\lambda)s$ for every $\lambda>1$.

To turn that inequality into an algorithm, supply a public bounded
implementation with these properties:

1. It simulates the same seed choices and returns only verified exact
   answers or an explicit inconclusive result.
2. Every successful ideal execution with $S\le B$ survives its guards.
3. **Every** bounded attempt, including failures and aborted acquisitions,
   costs at most a computable $Q(n,B)$ bit operations and obeys its
   declared storage cap.

For example, take sizes at least one per charged operation, so a good
run has at most $B$ operations. If every operation on a good path with
ledger at most $B$ has work at most a supplied polynomial $g(n,B)$,
public per-operation work guards and a total occurrence guard can give
$Q=O((B+1)g)$, including preparation, cleanup and readout. The guards
must be implemented before uncontrolled allocations or searches. A
small output alone does not establish the required good-path work
bound. Failed ideal executions may diverge inside one operation; a
real time/work guard must still abort that bounded attempt.

The algorithm never tests $G$ in advance. It runs ordinary unconditional
seeds and observes only verified completion or its public guards. If a
computable lower bound $\sigma(n)\le s$ is inverse polynomial, fresh
attempts have expected total work at most

$$
                         \frac{2Q(n,B)}{\sigma(n)}.
$$

No within-attempt independence is used. The exact expression is mean
capped-attempt work divided by capped completion probability. The same
bound holds for history-dependent attempts if the successful conditional
profile bound, guard coupling, work bound and completion lower bound
hold uniformly at every reached attempt history. For at most $q(n)$
adaptive exact prefix queries, the tower rule gives
$2q(n)Q(n,B)/\sigma(n)$ under those uniform bounds. More economical
reach-weighted local bounds may be summed instead, as in the existing
retry note.

The finite rational core is in
[`SuccessWeightedProfileCap.lean`](../formalization/Wimmelbilder/SuccessWeightedProfileCap.lean).
Its hypotheses use $M_+\le P\cdot s$ rather than a formal conditional
expectation. Stochastic executions, guards, almost-sure retry completion
and arithmetic bounds remain ordinary obligations. The
[formalization scope note](success-weighted-profile-cap-formalization.md)
records the checked statements and successful target/umbrella check.

## 3. A precise shared-DAG ledger

Memoization reduces acquisition work only when a completed exact object
is actually reused. Give each semantic object a canonical key that
includes every relevant modulus, mask, boundary chart and coefficient
context. Let $D(\omega)$ be the distinct objects successfully acquired
and retained under seed $\omega$, and let $R(\omega)$ index all request,
lookup, coefficient-update and cache-management occurrences. Failed or
discarded construction attempts remain separate charged occurrences;
they cannot be charged once merely because they tried the same key.

For a valid memoized execution its work decomposes as

$$
 C(\omega)\le C_{\rm prep}(\omega)+C_{\rm read}(\omega)
       +\sum_{v\in D(\omega)}A_v(\omega)
       +\sum_{e\in R(\omega)}L_e(\omega),
$$

where $A_v$ pays acquisition, validation and storage, and $L_e$ pays
each actual use or update. This is a program ledger premise, not an
identity inferred from a drawing of a DAG. Reuse must preserve all
requested output coordinates and algebraic multiplicities.

Taking expectation gives the exact first-discovery decomposition

$$
 \mathbb E\sum_{v\in D}A_v
 =\sum_v\Pr(v\in D)\,\mathbb E[A_v\mid v\in D],
$$

and the analogous occurrence formula for requests. No independence
between discovery, size, fan-out or future queries is required. This
can be much smaller than charging an unfolded expression tree, but it
does not discard fan-out work. Exponentially many zero-cost abstract
edges are not available in a real acquisition algorithm.

For the success-weighted cap route, one may use the successful ledger

$$
 S=\sum_{v\in D}(1+\mathrm{size}(v))
       +\sum_{e\in R}(1+\mathrm{payload}(e)),
$$

with all occurrences, failed construction and auxiliary tasks included
in one of the two sums. Here `size` includes the descriptor and needed
certificates; payload includes output-vector/index data actually
processed. If each bounded-input primitive is polynomial in this
acquired size, $S\le B$ controls its input sizes and the number of
operations. Construction of the canonical keys and cache lookups is
part of that primitive cost. There is no requirement to enumerate the
ambient set of all possible keys.

Nonlinear processing explains why this ledger is used with caps rather
than blindly averaged. For example, $X=L$ with probability $1/L$ and
$X=1$ otherwise has $\mathbb E X<2$ but
$\mathbb E X^8\ge L^7$. An $O(E^8)$ matrix procedure therefore cannot
be averaged by inserting $\mathbb E E$ into its work bound. Either
average its actual nonlinear charge, or use the successful-size cap
and the public bounded-work coupling. Correlated products such as
$R d^2$ require their joint charge in the direct-work route.

## 4. Adaptive amortization can pay actual work directly

A second sufficient theorem avoids converting a size cap into work.
Let $\mathcal F_t$ be the history immediately before an actual update.
Let $C_t\ge0$ be its **complete** charged work, and let $V_t\ge0$ be
an adapted potential. Stop with $C_t=0$ after verified completion.
Suppose for every reached history

$$
 \mathbb E[C_t+V_{t+1}\mid\mathcal F_t]
                      \le V_t+\mathbb E[J_t\mid\mathcal F_t],
$$

where $J_t\ge0$ is an explicitly charged credit injection. Assume the
finite-horizon conditional quantities are integrable, $V_0$ is supplied,
and $\mathbb E\sum_tJ_t\le J$.
Telescoping through any finite horizon and dropping the nonnegative
final potential gives

$$
 \mathbb E\sum_{t<T}C_t\le\mathbb E V_0+J.
$$

Monotone convergence gives the same bound for total work. If every
entered nonterminal update costs at least one unit, this also implies
almost-sure termination and expected update count at most
$\mathbb E V_0+J$. Zero potential must correspond to a verified exact
readout, or terminal readout work must be included separately. This
argument allows correlation between work, progress and discovered
objects. A one-time credit for each newly acquired cache object is a
possible amortization design, but its total expected credit must itself
be bounded; calling it a credit does not make acquisition free.

This is stronger than an update-count drift theorem when costs vary:
the inequality pays for failed proposals, expensive reductions and
reused-object bookkeeping at the moment they occur. It also allows
occasional increases of the potential.

## 5. A cost-weighted logarithmic drift corollary

Let an exact policy have a score $W_t$ taking values in
$\{0\}\cup[1,\infty)$, with zero absorbing. Define

$$
 \psi(0)=0,\qquad \psi(w)=1+\ln w\quad(w\ge1).
$$

For every $x\ge1$ and allowed $y\ge0$,

$$
                 \psi(x)-\psi(y)\ge\frac{x-y}{x}.
$$

For $y>0$ this is $\ln(y/x)\le y/x-1$; for $y=0$ it is
$1+\ln x\ge1$. Suppose a supplied $\kappa>0$ satisfies, at every
nonterminal history,

$$
 \frac{W_t-\mathbb E[W_{t+1}\mid\mathcal F_t]}{W_t}
       \ge \frac{\mathbb E[C_t\mid\mathcal F_t]}{\kappa}.
$$

Then the preceding pointwise inequality gives

$$
 \mathbb E[C_t+\kappa\psi(W_{t+1})\mid\mathcal F_t]
                         \le\kappa\psi(W_t).
$$

The amortized theorem with no injections yields

$$
 \mathbb E[C_{\rm total}]\le\kappa(1+\ln W_0)
$$

for deterministic $W_0\ge1$, with the usual separate preparation and
terminal costs if they are not in $C_t$. Thus a compact score as large
as $2^{\mathrm{poly}(n)}$ is compatible with polynomial expected
actual work when $\kappa$ is polynomial and the score/progress bound is
publicly justified. A uniform worst-case polynomial cost per update is
not needed for this version; the displayed conditional inequality pays
the actual mean cost. All finite-horizon integrability and exact
termination/readout premises above remain in force.

This is an ordinary sufficient theorem, not an established drift law
for the current arithmetic tensors. The existing overlap identities,
shared catalogue and weighted root shortcuts provide exact updates that
could enter such a policy. They do not by themselves establish the
cost-weighted inequality or the successful-profile moment.

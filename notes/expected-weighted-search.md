# Expected polynomial work for randomized weighted searches

Polynomial **expected** bit complexity is the target. An individual
random run may be expensive. The expectation includes generating
weights, preparing tables, reading collisions, verifying outputs and
all failed attempts.

Fix a promised semiprime $N$ and put $n=\operatorname{bitlength}N$.
For one fresh trial, let $C\ge0$ be its bit cost, $A$ the event that it
returns a checked factor, $\mu_N=\mathbb E[C]$, and
$s_N=\Pr(A)>0$. A failed or truncated trial is not a false answer.

## 1. Restart work, including cost-success correlation

For independent copies $(C_i,A_i)$, stop at the first successful trial.
Then
\[
 \boxed{\mathbb E[T_N]=\mu_N/s_N.}                         \tag{1}
\]
The contribution of trial $i$ is
$C_i\mathbf1_{A_1^c\cap\cdots\cap A_{i-1}^c}$. Nonnegative summation
and independence of the fresh trial from the past give
$\mathbb E[T_N]=\sum_{i\ge1}\mu_N(1-s_N)^{i-1}=\mu_N/s_N$.
There is no assumption that $C_i$ and $A_i$ are independent: success
may occur preferentially on expensive trials.

Thus $\mu_N\le n^a$ and $s_N\ge n^{-b}$ give expected work at most
$n^{a+b}$. More generally, a proved polynomial bound on their ratio
suffices. This is the target for a random weight or block sampler;
deterministic enumeration of every weight is not required.

An adaptive procedure also has expected work at most $M/\rho$ if,
conditional on each actual unfinished history, its next trial has
expected cost at most $M$ and checked-factor probability at least
$\rho>0$. Reaching trial $i$ has probability at most
$(1-\rho)^{i-1}$, and the same sum proves the bound. These conditional
bounds are sufficient, not necessary: an amortized progress theorem
can also establish expected polynomial work.

## 2. Rare expensive runs and input quantifiers

The usual uniform expected-time claim is
\[
 \forall N\text{ in the promise},\qquad
 \mathbb E_{\text{algorithm's random choices}}[T_N]
      \le P(\operatorname{bitlength}N)
\]
for one algorithm and one fixed polynomial $P$. Rare expensive random
runs for each fixed input are allowed. An event of probability
$\epsilon$ and conditional mean cost $H$ contributes $\epsilon H$.
For example, probability $2^{-n}$ at cost $2^n$ contributes one,
whereas the same probability at cost $2^{2n}$ contributes $2^n$.

Rare difficult **inputs** under a specified distribution give a
different, average-input theorem. That could be useful, but would not
establish the preceding guarantee for every promised semiprime.
No distribution over prime pairs is assumed in (1).

Markov's inequality quantifies the tail: if $\mathbb E[T_N]\le n^c$,
then $\Pr(T_N>n^{c+k})\le n^{-k}$ for $k>0$. This concerns random
runs, not the exclusion of a fixed list of inputs.

## 3. Bounded trials retain an expected-time solution

Suppose a fresh trial has known bounds $\mu_N\le M$ and
$s_N\ge\rho>0$. Cap it at
$B=\max(1,\lceil2M/\rho\rceil)$. Let
$s_{N,B}=\Pr(A\text{ and }C\le B)$. Without any independence between
cost and success,
\[
 s_{N,B}\ge s_N-\Pr(C>B)
          \ge s_N-\mu_N/B\ge\rho/2.                      \tag{2}
\]
The cap may remove successful expensive trials; (2) already charges
that loss. Independent capped retries retain polynomial expected work
when $M$ and $1/\rho$ are polynomial. In the abstract charged-cost
model, a capped trial costs at most $C$, giving total restart expectation
at most $2M/\rho$. Clock bookkeeping is included in the bit-cost bound;
its polynomial overhead does not change the conclusion.

The finite weighted inequality behind (2) is checked in
[CostTruncation.lean](../formalization/Wimmelbilder/CostTruncation.lean).
The stochastic-process interpretation and machine bit-cost conclusion
are ordinary proofs, not assertions of that module.

A complete factor algorithm with known expected bound $P(n)>0$ can
likewise be stopped after $2P(n)$ steps with success at least one half.
Searching for a bounded-cost trial with sufficient success probability
therefore does not impose a fundamentally stronger requirement than
uniform expected polynomial time.

For adaptive implementations, the truncation and state-update rule must
be specified, and the conditional bounds must cover resulting histories.
Truncation can change the distribution of accepted certificates; an
ensuing readout must retain its extraction hypotheses rather than assume
that the accepted sample stays uniform.

## 4. The weighted-search theorem still needed

For a public randomized source of weights or implicitly represented
weight blocks, analyze the **same** complete trial in both quantities:
\[
 \mu_N=\mathbb E[\text{generation and complete readout bit work}],
 \qquad s_N=\Pr[\text{a verified factor is returned}].
\]
Prove $\mu_N/s_N\le(\log N)^{O(1)}$ uniformly, or establish a suitable
adaptive progress bound. Costly exceptional weight choices are allowed
when their probability-weighted contribution is controlled. One failed
weight, seed or finite test does not refute this target. Existence of
useful weights alone also does not establish their sampling probability
or evaluation cost.

The fifth-root catalogue gives a deterministic coverage-and-cost bound.
The expected-time target permits a different distribution, variable
trial work, early exits and restarts. A general weighted-source theorem
of this kind remains unproved.

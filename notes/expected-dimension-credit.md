# Expected work from correlated dimension acquisition and descent

Fix the public integer $N$. Every expectation below is over the algorithm's
own random choices on this same input, including the choices that determine
which prefixes are visited. No distribution on semiprimes is used.

The user's averaging proposal permits two different sufficient arguments:
truncate a joint size and restart, or charge actual work against an expected
decrease. The second can use the exact dimension balance already available
for the shared half-turn descent.

## 1. Averaging size and averaging work

For an affine XOR list, the earlier profile is
$\Phi=\sum_i2^{R-r_i}$, with $T\le\Phi$ and $2^\Delta\le\Phi$.
The supplied hull algorithm costs, up to polynomial and logarithmic factors,
$(T+1)\Phi$. Therefore a first moment of $\Phi$ alone does not bound its
uncapped expected work. For example, a random variable equal to $2^n$ with
probability $2^{-n}$ and to one otherwise has mean less than two, but its
second moment is at least $2^n$.

This does not prevent a first-moment argument for a *capped* algorithm.
Let $G$ denote ideal verified completion with probability $s>0$, and let
$S$ pay for the whole visited construction. If
$\mathbb E[S\mid G]\le P$, a cap $B\ge2P$ retains successful mass at
least $s/2$. A public guard preserving those paths, with all-outcome work
$Q(n,B)$, then gives expected restart work at most $2Q(n,B)/s$ before
any separately budgeted evaluation error. The one-probe composition in
manuscript Section 128 includes that error and yields $4Q(n,B)/s$.

The cap must be implementable while acquiring the representation. One
cannot first spend unbounded work finding it and then declare it too large.
Use the joint visited ledger: for example $e_Td_T^2$ counts persistent
coefficient positions, but does not include repeated elimination, failed
proposals or readout. Products of marginal expectations do not replace
this joint accounting.

A trial may abandon an expensive prefix family and restart. Its spent
work and the resulting loss of success probability both remain charged.
Averaging costs does not replace the exact prefix parity by an average
of different tensors: the successful coupled paths must retain the
required output, with any allowed evaluation error separately budgeted.

## 2. Exact dimension credits

At stage $t$, let $d_t$ be the retained dimension, $a_t$ the newly acquired
independent directions and $r_t$ the directions removed. Assume the actual
trace obeys
$$
                     d_{t+1}+r_t=d_t+a_t.
$$
Define nonnegative acquisition and removal credits
$$
 I_t=2d_ta_t+a_t^2,\qquad
 D_t=2r_td_{t+1}+r_t^2.
$$
Then, path by path,
$$
 d_{t+1}^2-d_t^2=I_t-D_t,
 \qquad
 \sum_{t<H}D_t+d_H^2=d_0^2+\sum_{t<H}I_t.
$$
This exact natural-number identity is already Lean-checked in
`KernelDimensionDescent`. It permits increases at individual stages and
arbitrary correlations between successive stages.

## 3. An expected-work criterion

Let $C_t\ge0$ be the full charged work of a stage. Freeze the trace after
termination, with subsequent credits and costs zero. Suppose, for every
finite horizon $H$, all displayed expectations, including
$\mathbb E[d_0^2]$, are finite and satisfy
$$
 \mathbb E\!\left[\sum_{t<H}I_t\right]
 \le\theta\,\mathbb E\!\left[\sum_{t<H}D_t\right]+B,
 \qquad 0\le\theta<1,
$$
$$
 \mathbb E\!\left[\sum_{t<H}C_t\right]
 \le A\,\mathbb E\!\left[\sum_{t<H}D_t\right]+C_0,
 \qquad A\ge0.
$$
The constants are uniform in $H$. Taking expectations of the exact
balance and discarding the nonnegative terminal square gives
$$
 (1-\theta)\,\mathbb E\!\left[\sum_{t<H}D_t\right]
 \le\mathbb E[d_0^2]+B.
$$
Consequently
$$
 \boxed{\quad
 \mathbb E\!\left[\sum_{t\ge0}C_t\right]
 \le \frac{A(\mathbb E[d_0^2]+B)}{1-\theta}+C_0.
 \quad}
$$
The passage to the infinite nonnegative cost sum is monotone convergence.
If every active stage costs at least one, the same finite bound implies
almost-sure termination and bounds its expected number of stages.

A useful way to prove the premises is through the actual history
$\mathcal F_t$:
$$
 \mathbb E[I_t\mid\mathcal F_t]
 \le\theta\,\mathbb E[D_t\mid\mathcal F_t]+b_t,
 \qquad
 \mathbb E[C_t\mid\mathcal F_t]
 \le A\,\mathbb E[D_t\mid\mathcal F_t]+c_t,
$$
with nonnegative allowances satisfying
$\mathbb E\sum_t b_t\le B$ and $\mathbb E\sum_t c_t\le C_0$.
Taking expectations and summing proves the finite-horizon premises.
Fresh independence of the resulting profiles is unnecessary. Random
choices must follow the specified conditional laws.

Polynomial $A,B,C_0,\mathbb E[d_0^2]$ and inverse-polynomial
$1-\theta$ give polynomial expected work for this trace. If its terminal
result is only a sometimes successful factor trial, verified success
probability $s>0$ gives the further factor $1/s$ for fresh complete
restarts with the same trial law.
Initial acquisition and final verification must be included in the costs
or in the allowance $C_0$.

## 4. The arithmetic question this leaves

The criterion does not assume a bound on every seed's largest profile,
nor require $a_t\le r_t$ at every stage. It does require a law for the
actual acquired carry images and their shared coordinates. In particular,
$D_t$ pays for at most the work explicitly charged to it: a dimension drop
does not automatically pay for a search, field evaluation or row reduction.
Stages with no removal need a separate allowance or an averaged charge.

For the current construction, the concrete next target is to produce a
public update whose carry-image acquisition satisfies the first inequality
and whose complete implementation satisfies the second. Complete and
clipped root packets already have bounded local readout; repeated
two-section carries and coefficient acquisition determine these credits.
The single-carry lattice construction gives another local operation whose
cost can be charged. Neither local identity by itself supplies this
fixed-input expectation law.

If an implementation instead pays $n^{c(d+1)}$ for a correction of
lattice dimension $d$, the relevant moment is that cost, not $\mathbb E[d]$.
For example, for $n\ge2$ and fixed $c,\epsilon>0$, the reached-history law
$$
 \Pr(d\ge r\mid\mathcal F_t)
 \le B(n)n^{-(c+\epsilon)r}\quad(r\ge1)
$$
implies
$$
 \mathbb E[n^{cd}\mid\mathcal F_t]
 \le 1+\frac{B(n)n^{-\epsilon}}{1-n^{-\epsilon}}.
$$
Indeed bound each positive-dimensional term by
$n^{cr}\Pr(d\ge r\mid\mathcal F_t)$ and sum the geometric series.
With polynomial expected visited-stage count this controls the summed
cost by the tower rule, without independent dimensions. This is a
sufficient tail law for the stated cost model, not an established law
for our carry acquisition or a lower bound on other representations.

The finite weighted criterion and its actual natural trace specialization
are checked in `ExpectedDimensionCredit`; see its
[formal scope](expected-dimension-credit-formalization.md). Conditional
expectation, monotone convergence and the arithmetic sampler remain
ordinary proof obligations.

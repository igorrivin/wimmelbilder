# One-hot candidate mass: sampling and paid reduction

The exact one-hot consequence supplies a candidate set that contains the
actual smaller prime on every correctly acquired promised input. This
gives two concrete alternatives to requiring a prescribed upper-prefix
query to become readable: sample from the retained integer set, or pay
for reducing its integer mass until direct enumeration is cheap.

Both are sufficient arithmetic criteria for each fixed input. No new
random policy, useful-mass law, experiment, or factorization result is
asserted here. The probability and amortization arguments specialize the
existing retry and paid-progress results; they do not require another
generic Lean module.

## 1. The actual candidate integers and their exact mass

Fix $N=pq$ for distinct odd primes $p<q$, let
$n=\mathrm{bitlength}(N)$ and $S=\lfloor\sqrt N\rfloor$. The original
source cells $A_i=[l_i,r_i]$ are disjoint and partition $[2,S]$.
Their cofactor-tightened, nonwrapping divisor counts are one-hot.
For acquired original-valued relations $(\lambda_r,b_r)$, put

$$
 J=\{i:\forall r,\ \lambda_r(i)=b_r\},\qquad
 C=\bigcup_{i\in J}(A_i\cap(2\mathbb Z+1)).
$$

The [one-hot criterion](onehot-prefix-semantic-readout.md) gives $p\in C$.
Since $p$ is the only divisor of $N$ in $[2,S]$, exactly one member of
$C$ passes a direct divisor test. Surviving candidates other than $p$
are not thereby possible factorizations. The guarantee uses the promised
input, correct acquired relation values, and every scalar correction
needed to restore the **original** counts.

The candidate indicator itself is a shared-index Boolean contraction:

$$
                 j_i=\prod_r[\lambda_r(i)=b_r].
$$

For $q$ cells and $r$ supplied valued basis rows, it takes $O(qr)$
binary/index operations to acquire these indicators. Pooling compatible
relation families intersects their masks on the **same** original cell
index, retaining acquired masks and their proofs rather than duplicating
the cell family. This computes admissible local labels. It does not
compute a separate number of true factors in each surviving cell; the
mass below is the size of the candidate support, with one actual factor
known to lie somewhere in it. Shared contraction reduces acquisition
work without adding arithmetic information by itself.

The relevant size is the number of distinct odd integers, not the number
of surviving cells:

$$
 m_i=\left\lfloor\frac{r_i+1}{2}\right\rfloor
       -\left\lfloor\frac{l_i}{2}\right\rfloor,
 \qquad M=|C|=\sum_{i\in J}m_i\ge1.
$$

Empty odd masks contribute zero. Each retained interval is nonempty as
an integer interval; any explicitly empty interval contributes zero by
definition instead of using a negative endpoint difference. The initial
full-source mass is $M_0=\lfloor(S-1)/2\rfloor$. Counts and cumulative
counts have $O(n)$ bits even when their values are exponential in $n$.
The candidate-cell count $|J|$, relation dimension, and semantic readable
dimension do not bound $M$ by a polynomial.

Order the surviving nonempty cells by their source endpoints. Acquire
the cumulative sums $s_0=0$, $s_{j+1}=s_j+m_{i_j}$. For an integer rank
$0\le u<M$, find the unique block with $s_j\le u<s_{j+1}$ and return

$$
 d=\bigl(l_{i_j}+[l_{i_j}\text{ is even}]\bigr)+2(u-s_j).
$$

This is a bijection from the ranks to the distinct candidates: intervals
are disjoint, and the displayed arithmetic progression enumerates every
odd integer of its interval exactly once. There is no auxiliary-witness
multiplicity. Acquiring the masses and cumulative sums costs
$O((|J|+1)n)$ elementary bit work after the interval list is available;
sorting or deduplication, if required by a different representation,
is additional paid work. One unranking uses
$O(n\log(|J|+2))$ bit work with binary search, or a charged linear scan.
A direct remainder test $N\bmod d$ costs $O(n^2)$ with schoolbook
arithmetic. All representation, relation and proof acquisition remains
separate from these small readout costs.

## 2. Fresh capped acquisition followed by one candidate

Consider a fixed public attempt law for this fixed $N$. A completed
acquisition produces a sound candidate interval list and its mass, or
returns an explicit failure or resource outcome. A completed list is
followed by one conditionally uniform rank and a direct divisor check.
Let $H$ be the event that this attempt actually reaches that uniform
candidate check under the declared guards. The meaning of $H$ includes
the required conditional uniformity: given the acquired representation
and $H$, every one of its $M$ candidates is selected with probability
$1/M$. A cap that selectively drops expensive candidate identities does
not satisfy this condition.

For example, reserve bounded unranking and divisor-check work before
drawing the rank. For $M>1$, draw $b=\lceil\log_2 M\rceil$ fair bits and
accept the resulting integer when it is below $M$. A fixed integer cap
$T\ge1$ of raw draws succeeds with probability

$$
 a_T(M)=1-\left(1-\frac{M}{2^b}\right)^T.
$$

Conditional on acceptance before that cap, the accepted rank is exactly
uniform: every rank has the same geometric sum of probabilities of being
the first accepted word. Thus $H$ may include this bounded sampler's
acceptance event. For $M=1$, take rank zero deterministically and define
$a_T(1)=1$. An
uncapped version has fewer than two raw draws in expectation, but that
fact alone does not turn it into a bounded attempt.

Let $H_0$ denote successful candidate acquisition before the draw.
The exact success probability is then, equivalently,

$$
 s_N=\mathbb E\left[\frac{\mathbf1_H}{M}\right]
     =\mathbb E\left[\frac{\mathbf1_{H_0}a_T(M)}{M}\right]
$$

for this capped rejection sampler. Extend $M$ arbitrarily to a positive
value outside $H_0$; the indicators remove that extension. The first
formula also applies to any other guarded sampler satisfying the stated
conditional uniformity. Exactly one candidate passes the public divisor
test, so this is an equality, not an inferred coverage probability.

Let $C_{\rm attempt}$ include **all** work of the attempt: input and
catalogue acquisition, failed helpers, roots, coefficients, proof
construction, retained-state management, cap handling, every raw random
word, unranking and divisor verification when reached, and cleanup.
Write $\mu_N=\mathbb E[C_{\rm attempt}]$. If fresh stationary attempts
have $0<s_N$ and finite $\mu_N$, repeating until a verified divisor has
expected paid work

$$
                         \frac{\mu_N}{s_N}.
$$

This is the [existing retry composition](prefix-retry-composition.md).
The within-attempt cost and success can be arbitrarily correlated. A
fresh attempt's law is independent of the earlier attempts; if retained
state or policy changes that law, use the reached-history conditional
bounds from the same theorem instead of this stationary ratio. An
unresolved cap is never an accepted factor or a free attempt.

For fixed $N$, a fixed source partition and the same **complete** valued
menu, $J$ and $M$ are deterministic. Random pivot order, scale-scan order
or a different basis of the same complete relation space cannot change
them. In that case $s_N=\Pr(H)/M$; there is no reciprocal-mass improvement
from reordering the computation. A nontrivial reciprocal-mass average
requires an explicit public law that genuinely varies the acquired
candidate sets, for example different sound menus/partitions or declared
stages of partial acquisition. All work for that variation is charged.
The current complete alignment engine supplies no general random
useful-mass law by itself.

There is no requirement that $\mathbb E[M]$ be polynomial. The success
term is the capped reciprocal-mass average above. For example, a bound

$$
 \Pr(H\text{ and }M\le B(n))\ge\rho(n)>0
 \quad\Longrightarrow\quad s_N\ge\rho(n)/B(n)
$$

suffices with an appropriate bound on $\mu_N$. Rare large completed
candidate sets, and capped failures with no candidate set, need not obey
a small mean mass. Their acquisition and failure costs still contribute
to $\mu_N$. If every attempt has a public cost cap $Q(n)$, the displayed
event gives expected work at most $Q(n)B(n)/\rho(n)$. Proving the useful
event and all-outcome work bound for an actual policy remains the open
arithmetic task; a finite seed list does not establish them.

These equalities concern exact sound candidate representations. If an
additional fingerprint procedure has an unobserved soundness event,
its successful sound part supplies a lower bound of this form, not
automatically an equality for all completed attempts. Its error and
ideal-path coupling must be accounted for separately. Final direct
divisor verification remains necessary.

## 3. Nested candidate unions and a finite mass budget

A second policy retains its certified candidate integers across updates.
Let $C_t$ be the current candidate union and $M_t=|C_t|$. Every valid
update preserves the actual smaller prime and only removes integers:

$$
                  p\in C_{t+1}\subseteq C_t,
                  \qquad 1\le M_{t+1}\le M_t.
$$

Here $C_t$ denotes a set; work is denoted $W_t$ below to avoid confusing
it with that set. Splitting a retained source cell into its children
preserves its union exactly and gives **zero mass gain** until further
valid information excludes actual integers. Replacing a cell label by
several smaller labels is not progress in this measure. Maintaining
old valued rows and the corresponding source refinements is part of
the validity and cost obligation.

Fix a public integer threshold $B(n)\ge1$. Stop acquisition at the first
time $\tau$ with $M_\tau\le B(n)$. For an active update define

$$
                   g_t=1-\frac{M_{t+1}}{M_t}.
$$

After stopping, set $g_t=W_t=0$. For every finite stopped path,
$1-x\le-\ln x$ for $x>0$ gives

$$
 \sum_{t<T\wedge\tau}g_t
 \le\sum_{t<T\wedge\tau}\ln\frac{M_t}{M_{t+1}}
 =\ln\frac{M_0}{M_{T\wedge\tau}}
 \le\ln M_0=O(n).
$$

The potential is actual candidate mass; there is no factor-membership
oracle in its computation. The candidates are explicit disjoint odd
intervals and their masses use the endpoint formula in Section 1.

## 4. A conditional paid-mass law gives threshold completion

Let $\mathcal H_t$ be the complete history before a reached active
update. Suppose the policy continues with a valid transition at every
such history and satisfies

$$
 \mathbb E[W_t\mid\mathcal H_t]
     \le A(n)\,\mathbb E[g_t\mid\mathcal H_t],
 \qquad W_t\ge1,
$$

with finite conditional expectations and a finite nonnegative $A(n)$.
The cost $W_t$ contains the whole attempted update, including every
failed proposal or cap, growth of the retained representation, repeated
reductions, root and field work, coefficient/proof operations, and
candidate-list maintenance. An inconclusive attempt can keep
$C_{t+1}=C_t$, so its gain is zero while its cost remains charged.
The inequality is a conditional average over all next outcomes, not a
bound only on successful mass-reducing updates.

Extend stopped quantities by zero. Taking conditional expectations,
summing through any finite horizon and using the pathwise budget proves

$$
 \mathbb E\sum_{t<T\wedge\tau}W_t
       \le A(n)\,\mathbb E\sum_{t<T\wedge\tau}g_t
       \le A(n)\ln M_0.
$$

Monotone convergence gives the same bound for total acquisition work.
Because each active attempt costs at least one, an infinite sequence of
active attempts would have infinite total work. It therefore has
probability zero. Under the stated perpetual valid-transition policy,
the process reaches $M\le B(n)$ almost surely. A policy that stops with
an unresolved result, or silently drops an invalid state, does not meet
that conclusion. A restart that enlarges the candidate integer union
also violates the nested-set hypothesis; its mass increase needs a
separate potential-credit argument.

At the threshold, enumerate the at most $B(n)$ distinct candidates and
test divisibility. Exactly one succeeds. Maintain a canonical list of
nonempty disjoint odd runs, with its construction or compaction charged
to acquisition. Such a list has at most $M$ runs; final enumeration and
schoolbook divisor checks cost $O(B(n)\,\mathrm{poly}(n))$ bit work.
If a different implementation leaves a larger list of empty or stale
labels, scanning or compacting it must be paid separately before using
this bound. Initial preparation not included in the updates is likewise
added separately. Write $C_{\rm initial}$ for that actual paid work,
which may be random. The resulting sufficient bound is

$$
 \mathbb E[C_{\rm initial}]+A(n)\ln M_0+
                   O(B(n)\,\mathrm{poly}(n)).
$$

This can finish without ever reading a predetermined binary prefix:
the retained candidates may lie in several distant intervals. It still
requires an arithmetic theorem that the actual menu/refinement policy
achieves the conditional **paid mass removal** law. A positive gain in
matrix rank, a drop in $|J|$, cheap rejected proposals, or a split of a
large interval alone does not establish that law.

## 5. Shared interval filters have additive endpoint size

Sound candidate filters need not use the same source partition. Put all
their odd intervals in the common integer coordinate $u=(d-1)/2$.
The intersection of two unions has boundary points only among the
boundary points of the two inputs. Thus their common refinement has at
most the sum of their endpoint counts, with the two common domain
boundaries counted once. It does not require a product of the numbers
of cell labels. An ordinary two-pointer merge of sorted disjoint runs
constructs the exact intersection in linear input/output comparisons;
with $O(n)$-bit endpoints this costs $O((e_1+e_2)n)$ bit work, plus
the charged input and retained certificates.

If both filters contain $p$, their intersection contains $p$. Across
$t$ retained filters, the endpoint count is at most the initial count
plus the sum of their added endpoint counts. For example, a pathwise
bound of $L(n)$ new endpoints per attempt gives
$e_t\le e_0+tL(n)$. Empty intersections on a promised input indicate
invalid premises or an incorrect filter, not a valid mass-zero success.
This endpoint sharing concerns the **integer candidate filters**. It
does not automatically bound every feature space, scale graph or proof
object used to acquire them; those objects still need their own work
bounds.

[IntervalFilterAmalgamation](interval-filter-amalgamation-formalization.md)
now checks the actual Boolean conjunction, retained-point preservation,
adjacent-boundary inclusion and additive cardinality bound. Its finite
domain defines the masks and boundaries mathematically; compact interval
sweeps and their costs remain ordinary algorithms.

There is a stronger tail conclusion under a multiplicative mass law.
Suppose that for every reached history with $M_t>B(n)$,

$$
 \mathbb E[M_{t+1}\mid\mathcal H_t]
                  \le(1-\delta)M_t,\qquad 0<\delta<1.
$$

This expectation includes failed proposals that leave $M$ unchanged.
As before, the scheme continues with valid transitions until the
threshold; the actual smaller prime remains in every candidate union.
No independence between filters or histories is assumed.

The stopped mass itself does not tend to zero, so use the killed process
$X_t=M_t\mathbf1_{\{\tau>t\}}$. On an active history,
$X_{t+1}\le M_{t+1}$; on an inactive history both killed masses are zero.
Consequently

$$
 \mathbb E[X_{t+1}\mid\mathcal H_t]\le(1-\delta)X_t,
 \qquad \mathbb E X_t\le M_0(1-\delta)^t.
$$

Since $X_t>B(n)$ whenever $\tau>t$,

$$
 \Pr(\tau>t)\le
 \min\left\{1,\frac{M_0}{B(n)}(1-\delta)^t\right\}
 \le\min\left\{1,\frac{M_0}{B(n)}e^{-\delta t}\right\}.
$$

This already proves almost-sure threshold completion. More usefully,
it controls every fixed moment of the number of updates. If $M_0>B(n)$,
put

$$
 t_0=\left\lceil\frac{\ln(M_0/B(n))}{\delta}\right\rceil,
 \qquad Y=(\tau-t_0)_+.
$$

For real $u\ge0$, integer-time tails give
$\Pr(Y>u)\le e^\delta e^{-\delta u}\le e e^{-\delta u}$.
The tail-integral identity therefore yields, for each fixed integer
$k\ge1$,

$$
 \mathbb E[Y^k]\le e\,k!\,\delta^{-k},\qquad
 \mathbb E[(\tau+1)^k]
 \le2^{k-1}\left((t_0+1)^k+e\,k!\,\delta^{-k}\right).
$$

If $M_0\le B(n)$, acquisition stops at once. Otherwise the bounds are
$O_k(((1+\ln(M_0/B(n)))/\delta)^k)$. Since $\ln M_0=O(n)$,
every fixed moment is polynomial when $\delta^{-1}$ is polynomial.
These are actual-history conclusions from the conditional mass law;
a marginal average over unvisited partitions would not suffice.

This matters when sharing only bounds growing maintenance costs. If all
paid update work, including failed attempts, has conditional mean at most
$P(n)(t+1)^d$ at the $t$th active history, for a fixed nonnegative integer
$d$, then

$$
 \mathbb E\sum_{t<\tau}W_t
 \le P(n)\sum_{t\ge0}(t+1)^d\Pr(\tau>t)
 \le P(n)\,\mathbb E[(\tau+1)^{d+1}].
$$

The moment bound pays for the growing shared state. A bound on
$\mathbb E\tau$ alone would not justify replacing a nonlinear cost
by its value at that mean. The polynomial work premise includes filter
acquisition, not just their cheap endpoint intersection; the tail theorem
does not control arbitrary unpriced internal representation growth.

For a concrete conditional alignment corollary, suppose each update
actually acquires the exact geometry and full readout described in
[the dual-guided compiler](dual-guided-alignment-readout.md), and adds
only $O(1)$ retained cuts. Then $E_t,q_t=O(n+t)$, and its charged
rebuild envelope is

$$
 \widetilde O\bigl(E_t^3(n+1)^2+E_t^6+q_tE_t^4\bigr)
                 =\widetilde O((n+t)^6).
$$

The sum through $\tau$ is $\widetilde O((n+\tau)^7)$, so the
exponential tail and its fixed moments give
$\widetilde O((n/\delta)^7)$ expected rebuild work. The tail also
controls any fixed logarithmic factors suppressed here: after scaling
the excess stopping time by $\delta$, its exponential tail has finite
polynomial-logarithmic moments. If instead each attempt adds $O(n)$
cuts, the direct bound $E_t,q_t=O(n(t+1))$ gives the weaker
$\widetilde O(n^{13}\delta^{-7})$ expected work. Add expected initial
work, any separately charged policy operations, and the final
$O(B(n)\,\mathrm{poly}(n))$ divisor enumeration.

These last bounds require that the stage really realizes the stated
partition/row counts and complete readout cost, with guards and failed
work included. They do not assert that the current engine is a nested
random refinement policy. In particular the actual arithmetic
$\delta$ law, or another law controlling cost per removed mass, has
not been proved.

## 6. Relation to the checked and ordinary results

[OneHotPrefixReadout](onehot-prefix-readout-formalization.md) checks the
actual finite one-hot observations, candidate signatures, constant-query
criterion and idempotent semantic closure on an unchanged local family.
It does not prove a bound on candidate integer mass or a sampler law.
The explicit interval unranking, accepted-cardinality ratio and
capped-uniformity argument here are ordinary proofs, not new checked
claims about a random sampler.

The [retry-cost scope](retry-cost-formalization.md) records the finite
rational Bellman identities that underlie Section 2; stationary or
adaptive stochastic executions remain ordinary. Sections 3–4 are a
candidate-mass application of the existing
[cost-weighted logarithmic drift](success-weighted-shared-work.md)
and [conditional paid progress](prefix-amalgamation-joint-progress.md),
not a new general drift theorem. The finite algebra in
[ExpectedDimensionCredit](expected-dimension-credit-formalization.md)
does not by itself formalize the conditional expectations, logarithms,
stopping time or infinite-limit argument used here.

Both corollaries separate the actual candidate integer geometry from the
acquired tensor/Gram representation. Rare expensive profiles can be
allowed only through the stated all-outcome cost averages or enforceable
caps. Neither criterion follows merely from the existence of a compact
certificate or from averaging its final rank.

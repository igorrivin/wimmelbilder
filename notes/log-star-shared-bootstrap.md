# A log-star budget for shared recursive work

There is an exact sufficient recurrence for the target
$n^{O(\log^* n)}$. It is a specialization of the
[conditional shared-work budget](expected-shared-bootstrap-budget.md),
with the original input bit length held fixed. It does not supply a
new arithmetic reduction or a new factoring bound.

## 1. The depth, including integer rounding

Fix the original input and its bit length $n\ge2$. Every unresolved
state has an integer active parameter $a\ge2$. States with $a\le2$
are terminal; otherwise require every scheduled child to have

$$
                    2\le a'\le\lceil\log_2 a\rceil.
$$

Define $h(2)=0$ and, for $a>2$,

$$
                  h(a)=1+h(\lceil\log_2 a\rceil).
$$

This is well-defined since $\lceil\log_2 a\rceil<a$ for integer
$a>2$. Its exact thresholds are

$$
 T_0=2,\qquad T_{j+1}=2^{T_j},\qquad
                         h(a)\le j\ \Longleftrightarrow\ a\le T_j.
$$

Indeed $\lceil\log_2 a\rceil\le T_j$ is equivalent to
$a\le2^{T_j}$. Thus the rounding does not accumulate extra levels.
With the usual base-two iterated logarithm stopped at one,
$h(a)=\log_2^*a-1$ for $a\ge2$. In particular an initial bound
$a\le n^\kappa$, for fixed $\kappa$, gives
$h(a)\le\log_2^*n+O_\kappa(1)$.

## 2. The complete conditional cost bound

Let $C\ge1$ be a fixed constant and put $B=n^C$. Suppose every
processing step satisfies, conditional on the full reached history
$\mathcal H$,

$$
 \mathbb E[W\mid\mathcal H]\le B,
 \qquad
 \mathbb E[\#\mathcal C\mid\mathcal H]\le B.
$$

Here $W\ge1$ charges all bit work, and $\mathcal C$ is the actual
multiset of newly scheduled unresolved states. Every member obeys
the displayed active-parameter reduction. Terminal states schedule
no children. Each processing step finishes almost surely.
The constant $C$ is uniform over levels, states and histories.

Assign the deterministic weight

$$
                      v(a)=\sum_{j=0}^{h(a)}B^j.
$$

For a nonterminal state all child weights are at most
$\sum_{j=0}^{h(a)-1}B^j$, so

$$
 \mathbb E\left[\frac WB+\sum_{\tau\in\mathcal C}v(a_\tau)
                   \,\middle|\,\mathcal H\right]
 \le1+B\sum_{j=0}^{h(a)-1}B^j=v(a).
$$

The terminal case is $\mathbb E[W/B\mid\mathcal H]\le1=v(2)$.
This is precisely the existing queue-budget inequality. Finite-prefix
conditional telescoping, followed by monotone convergence, therefore
gives, from one initial state of height $h_0$,

$$
 \mathbb E W_{\rm total}
       \le B\sum_{j=0}^{h_0}B^j
       \le2B^{h_0+1}
       =2n^{C(h_0+1)}.
$$

Polynomially many initial states and polynomial initialization cost
add only a constant to the effective exponent. With initial active
parameters polynomial in $n$, the result is
$n^{O(\log^*n)}$ expected total bit work on this fixed input.
Since each processed state costs at least one operation, the finite
expectation also proves almost-sure termination.

No independence between local work, child count or child states is
required. The history-conditional hypotheses supply exactly what the
proof uses. They are not consequences of separate unconditional means.

## 3. What must actually shrink, and what must be paid

The active parameter may shrink while every modular operation still
uses the original $n$-bit modulus. That is why the cost and branching
bound here remains $n^C$ at every level. The result is a sufficient
upper bound, not a lower bound asserting that such a process needs
log-star many powers of $n$.

If the *whole child input bit length* instead shrinks to
$\lceil\log_2 n\rceil$, and the same algorithm's local work and call
count are polynomial in each node's own bit length, the stronger
recurrence

$$
 T(n)\le n^C+n^C
            \max_{2\le m\le\lceil\log_2n\rceil}T(m)
$$

closes polynomially. For all sufficiently large $n$ its children
have at most $\sqrt n$ bits, so the proved
[square-bit-length criterion](uniform-exponent-bootstrap.md#2-a-concrete-recurrence-which-closes-polynomially)
applies after absorbing finitely many base cases. This conclusion
requires the uniform recurrence in the child's own bit length;
merely renaming a smaller active parameter does not give it.

Retries and unfinished continuations cannot disappear from the queue.
A same-size retry violates the child-size premise unless the whole
retry procedure has already been absorbed into the uniform conditional
local-work and child-count bounds. With shared tables, only duplicate
computations eliminated by the actual sharing mechanism may be omitted
from the child multiset; every lookup, copy and synchronization still
contributes to $W$.

Correctness and the output law are additional obligations. In particular,
reusing one random sample for several requests does not preserve fresh
conditional samples merely because their marginal distributions agree.
The actual sharing rule must retain the joint law needed by the final
private-root comparison.

## 4. The arithmetic target still missing

The [reviewed recursive factorization epoch](recursive-factorization-bootstrap.md)
has constant-factor reductions of auxiliary bit lengths, with a charged
parent acquisition cost on the one-third scale. It does not satisfy
the new logarithmic active-parameter premise with polynomial local
work and polynomial expected branching. The supported exponent and
completion selectors are paid nonrecursive operations; they currently
supply no such shrinking call.

There is a second sufficient route to the same target which needs no
recursion. If complete trials have history-conditional expected cost
$n^{O(1)}$, and the conditional probability of a usable model is at
least $n^{-C\log^*n}$, the existing polynomial model readout yields
$n^{O(\log^*n)}$ expected total work. Both bounds must include failed
proposals and remain uniform after previous failures. This is the
direct-source criterion already proved in the shared-budget note,
specialized to the requested rate. The present selectors have no
proved uniform usable-model lower bound of this strength; empty
families cannot be assigned a positive rate.

Neither an acquired $n^{O(\log n)}$ factoring bound nor the stronger
log-star bound is established by these recurrence criteria. The
[complete-algorithm table](complexity-for-blake.md) retains the
reviewed one-third-scale bound. All arguments in this note are ordinary
mathematics. No new Lean theorem, numerical experiment, arithmetic
constructor or unconditional factoring improvement is asserted.

## 5. The newer dense source makes the direct trial explicit

The [growing block constructor](growing-block-square-source.md)
now supplies arbitrarily many independent private-root directions
and one dense exponent direction in polynomial expected work.
For $s=2k$ with $k$ polynomial in $n$, this source stage remains
polynomial; there is no requirement that $k$ itself be log-star.
The [dense-block completion trial](growing-block-critical-path.md)
also has polynomial mean cost for a polynomial numerical exponent
cap. It processes a complete finite list of reducible candidates
and the acquired nonnegative interval.

Its actual useful probability $\rho_N$ is the next arithmetic
quantity to bound. More generally than the log-star example, any
proved uniform $\rho_N\ge n^{-g(n)}$ gives
$n^{g(n)+O(1)}$ expected total work with the one-helper readout.
One should choose $g$ from a proved cost-and-rate estimate, not
substitute a desired function for that estimate. In particular,
the constructor's at-least-one-half batch acceptance concerns
only its gcd gates and does not prove a useful completion rate.

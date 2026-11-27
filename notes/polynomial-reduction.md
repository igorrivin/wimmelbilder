# An explicit expected-polynomial reduction from accepted relations

**Conditional theorem.** A public procedure that returns verified,
polynomial-bit positive relations for fresh uniform units with a
uniformly inverse-polynomial acquisition probability suffices for a
Las Vegas, expected-polynomial-time factor algorithm on semiprimes.
The procedure may select its successful elements adversarially and
adapt to previous outcomes. The required acquisition probability is
conditional on every old history; it is not an estimate from observed
successes.

This note proves the probability and bit-cost statements precisely.
It does not construct the acquisition procedure, assert novelty, or
claim an unconditional polynomial-time factor algorithm.

## 1. Input, promise and acquisition interface

First consider a promised input $N=pq$ for distinct odd primes $p,q$,
and put $n=\operatorname{bitlength}N\ge4$. Neither prime is given to
the algorithm. Even and square semiprimes can be handled first by
division by two and an exact integer square-root test; these take
polynomial bit work.

The acquisition procedure receives public $N$, a fresh uniform unit
$u\in(\mathbb Z/N\mathbb Z)^*$, and any bounded encoded state used
by its algorithm. This is one uniform procedure: its initial state is
constructed from $N$ and public parameters in at most $P(n)$ bit work,
its retained state has at most $P(n)$ bits, and it receives no
factor-dependent advice. Enlarging the fixed polynomial $P$ to include
initialization and state size is harmless. Each attempt:

1. takes at most $P(n)$ bit operations, including its state update;
2. returns failure or a claimed integer $M$;
3. is accepted only after checking $M>0$,
   $\operatorname{bitlength}M\le L$, and $u^M\equiv1\pmod N$.

Oversized, zero, negative or invalid outputs are rejected. The output
length check can stop after $L+1$ bits. The theorem assumes that the
probability of **verified acceptance**, over the fresh unit and internal
coins, is at least a supplied rational lower bound $\rho\in(0,1]$, at
every old history at which an attempt is made.

The actual probability may be larger, may vary with the history, and
may be unknown. The algorithm uses $\rho$, not that actual probability.
The lower bound is a proved interface promise, not something inferred
by removing failed runs or resource aborts from the sample space.

For the complexity conclusion, assume fixed constants $c,k,d$ such that

$$
 L\le n^c,\qquad P(n)=O(n^k),\qquad \rho\ge n^{-d}.         \tag{1}
$$

The supplied rational must also have polynomial encoding length. A
particularly simple choice is the known bound $\rho=n^{-d}$, whose
encoding has $O(\log n)$ bits for fixed $d$. A better known constant
bound may be used instead. Mere existence of some unspecified acceptance
rate is not an executable choice of the cutoff below. Complexity-class
existence statements may hardwire valid fixed constants; a black-box
implementation needs a usable bound.

“History” is a conditioning variable, not a requirement to retain an
ever-growing transcript. The reduction stores only its current lcm,
the accepted count and public parameters. Any state retained by the
acquirer must satisfy the stated work and size bounds.

## 2. The public algorithm

Set

$$
 B=\left\lceil\frac2\rho\right\rceil,\qquad
 t=\lceil\log_2(4n)\rceil,\qquad C=(B!)^n.                  \tag{2}
$$

Construct $C$ using ordinary integer arithmetic; no factorization of
$N$ or of any returned relation is required. One block is:

1. Start $R=1$. Obtain $t$ verified accepted relations from fresh units.
   After each acceptance, set $R\leftarrow\operatorname{lcm}(R,M)$,
   computing the lcm by a gcd and exact division.
2. Form the positive exponent $K=RC$.
3. Draw a fresh independent uniform unit $v$. Compute
   $g=\gcd(v^K-1,N)$. Return $g$ if it is proper. If $g=1$, the block
   misses. If $g=N$, apply the known-annihilator halving readout below.
4. If no factor was returned, begin another block with $R=1$ and fresh
   randomness. The acquirer may keep bounded state provided its
   conditional probability and work promises remain valid.

Uniform units are generated publicly: sample uniformly from
$1,\ldots,N-1$, compute its gcd with $N$, and accept gcd one.
A proper raw gcd is already a factor and terminates the algorithm.
For analysis one may instead reject such nonunits; retaining those
factors only improves the stopping time and success event.

The halving readout writes $K=2^s h$ with $h$ odd, computes $x=v^h$,
and squares until the first global value one. If $x=1$ initially, it
misses. Otherwise, at the first square $x^2=1$, it computes the **single**
gcd $\gcd(x-1,N)$ and returns it if proper. It performs at most $s$
squarings, not a gcd at every square. Its precondition is established by
the public check $v^K=1\pmod N$. A block whose $K$ is not a group
annihilator remains sound: every returned factor is checked, and a miss
simply triggers another block.

## 3. Selection-safe coverage of large primary components

For analysis only, let $a=p-1$ and $b=q-1$. In a cyclic coordinate of
size $a$, write a uniform element as a fixed generator raised to a
uniform exponent $z\pmod a$. For a prime $r\mid a$, its order contains
the full $r^{v_r(a)}$ part unless $r\mid z$. Thus deficiency has
probability exactly $1/r$, including when $r$ occurs to a high power.

Any accepted relation satisfies $a\mid zM$. Consequently, if
$r\nmid z$, its output $M$ contains the entire required
$r^{v_r(a)}$. It follows that, at every old history,

$$
 \Pr\bigl(r^{v_r(a)}\nmid M\mid\text{this attempt accepted}\bigr)
 \le\frac{1/r}{\Pr(\text{acceptance}\mid\text{history})}
 \le\frac1{\rho r}.                                      \tag{3}
$$

No independence between acceptance and deficiency is used. The same
argument applies to the coordinate of size $b$.

The bound also applies to the **next** accepted relation after a random
waiting period. For each possible attempt index, conditioned on its
preceding history,

$$
 \Pr(\text{accepted and deficient}\mid\text{history})
 \le \frac1{\rho r}
            \Pr(\text{accepted}\mid\text{history}).        \tag{4}
$$

Weight (4) by the probability of reaching that attempt and sum. An
acceptance eventually occurs almost surely, since the probability of
waiting more than $j$ attempts is at most $(1-\rho)^j$. Equation (3)
therefore survives the random waiting time. In particular, it remains
valid after conditioning on all previous accepted relations and failures.

For $r>B$, the bound in (3) is at most $1/2$. Lcm accumulation never
loses an acquired primary component. Iterating these conditional bounds
shows that any specified required large primary component remains absent
from $R$ after $t$ acceptances with probability at most $2^{-t}$.
There are fewer than $2n$ prime occurrences across $a$ and $b$, because
$a,b<2^n$. Hence

$$
 \Pr(\text{some required large primary component is absent})
                    \le2n\,2^{-t}\le\tfrac12.              \tag{5}
$$

Every prime $r\le B$ dividing $a$ or $b$ has valuation less than or
equal to $n$. The public factor $(B!)^n$ supplies at least that
valuation. Thus, with probability at least $1/2$,

$$
                       a\mid K\quad\hbox{and}\quad b\mid K.\tag{6}
$$

This is a statement about all accepted histories, not a claim that an
accepted element is uniform inside a kernel. The stronger count
$(p-1)(q-1)<N<2^n$ could replace $2n$ by $n$ in (5), but the
conservative constant is sufficient.

## 4. Fresh halving and repeated blocks

Condition on any particular output $K$ satisfying (6). Let
$\alpha=v_2(p-1)$ and $\beta=v_2(q-1)$, both at least one. The
2-depth of a uniform local unit has probabilities

$$
 \Pr(T=0)=2^{-\alpha},\qquad
 \Pr(T=j)=2^{j-1-\alpha}\quad(1\le j\le\alpha),
$$

and analogously at $q$. The two CRT coordinates of the fresh $v$ are
independent. With $m=\min(\alpha,\beta)$ their equal-depth probability is

$$
 \Pr(T_p=T_q)=\frac{4^m+2}{3\,2^{\alpha+\beta}}\le\tfrac12.\tag{7}
$$

When the depths differ, the first global square root of one is one at
some components and minus one at others, so its gcd yields a proper
factor. Thus halving succeeds with probability at least $1/2$ for
**every** group annihilator $K$. Freshness of $v$ is essential here;
reusing the acquisition element would require another argument.

Equations (5)–(7) give block success at least $1/4$, conditional on the
old history at the start of that block. Raw-gcd and nonglobal endpoint
factors can only add successes. Therefore

$$
 \Pr(\text{reach block }j)\le(3/4)^{j-1},\qquad
 \mathbb E[\text{blocks}]\le4.                             \tag{8}
$$

The algorithm terminates almost surely and returns only checked proper
divisors. This is a Las Vegas statement on the promised input class.
It requires neither independence of the accepted outputs nor
independence of a block's cost from its success.

## 5. Elementary bit-cost accounting

Use a bit-operation model with schoolbook multiplication and long
division. An $h$-bit multiplication or division costs $O(h^2)$;
a conservative Euclidean gcd bound is $O(h^3)$, using $O(h)$ divisions.
Modular multiplication of $n$-bit residues costs $O(n^2)$, so binary
modular powering with an $h$-bit exponent costs $O(hn^2)$.

Let $w$ be the encoding length of the supplied rational $\rho$, put
$b=\lceil\log_2(B+1)\rceil$, and use the deterministic length bound

$$
                         H=tL+nBb+2.                       \tag{9}
$$

The following bounds hold uniformly conditional on the history at the
start of a block.

| Operation | Safe bit-work bound |
|---|---:|
| Compute public cutoff from the supplied rational | $O(w^2)$ |
| Generate one exact uniform unit | Expected $O(n^3)$ |
| Run and verify one acquisition attempt | $P(n)+O(Ln^2+n^3)$ in expected work, including unit generation |
| Obtain $t$ acceptances | At most $t/\rho$ attempts in expectation |
| Accumulate their lcm | $O(t(tL)^3)=O(t^4L^3)$ |
| Construct $(B!)^n$ by explicit integer products | $O((nBb)^2)$ |
| Form $K$ | $O(H^2)$ |
| Fresh endpoint and halving powers/squares | $O(Hn^2)$ |
| Raw, endpoint and final square-root gcds | $O(n^3)$ |

For unit generation, $n$ fair bits produce a number in $1,\ldots,N-1$
with probability at least one half; rejection gives the exact uniform
law. For distinct odd primes,

$$
 \frac{\varphi(N)}{N-1}\ge
       (1-1/3)(1-1/5)=8/15>1/2.
$$

Consequently fewer than four such $n$-bit proposals are needed in
expectation for one unit in the virtual rejection implementation.
These internal sampling rejections are distinct from acquisition
failures, and production can keep their proper gcds as early factors.

For the lcm calculation, $R$ always has at most $tL$ bits because it
divides the product of the accepted $M$ values. Gcds, exact divisions
and the subsequent products are all included. For the factorial,
its prefix products have at most $Bb$ bits. Multiplying by the next
$b$-bit integer costs the product of those lengths. Forming $B!$ takes
$O(B^2b^2)$ work; multiplying by this value $n$ times takes
$O(n^2B^2b^2)$. This deliberately elementary construction is already
polynomial in the **numerical** cutoff. No unit-cost factorial is used.

The resulting uniformly bounded expected block cost is

$$
 W=O\left(
 w^2+\frac t\rho\bigl(P(n)+Ln^2+n^3\bigr)
 +t^4L^3+(nBb)^2+H^2+Hn^2+n^3
 \right).                                                 \tag{10}
$$

The factorial can be constructed once and reused, but charging it in
each block is a valid upper bound. The reduction need not store rejected
samples or a growing transcript. Unit rejection has a geometric tail;
the per-attempt work promise includes the acquirer's own bookkeeping.

To pass from block cost to total cost, condition on the event of reaching
each block **before** running it. Its conditional expected cost is at
most $W$. Hence

$$
 \mathbb E[\text{total bit work}]
 \le W\sum_{j\ge1}\Pr(\text{reach block }j)\le4W.           \tag{11}
$$

This is a direct conditional-expectation calculation, not an application
of Wald's identity that assumes independent costs and successes.

## 6. An explicit polynomial

For the known lower bound $\rho=n^{-d}$, with fixed $c,k\ge1$ and
$d\ge0$, we have $B\le3n^d$, $t=O(\log n)$, and
$b=O_d(\log n)$. The same upper bounds hold if a better supplied
$\rho\ge n^{-d}$ is used. Substitution into (10) gives

$$
 O\left(
 (n^{d+k}+n^{d+c+2}+n^{d+3})\log n
 +n^{3c}(\log n)^4+n^{2d+2}(\log n)^2+w^2
 \right).                                                 \tag{12}
$$

For $\rho=n^{-d}$, $w=O_d(\log n)$ and one explicit loose monomial
bound is $O(n^K)$, where

$$
 K=\max\{d+k+1,\ d+c+3,\ d+4,\ 3c+4,\ 2d+4\}.          \tag{13}
$$

If a supplied rational instead has $w\le n^s$ bits, add $2s$ to the
set in (13). Constants depend only on the fixed promised exponents and
the constant in $P$, not on the hidden prime factors.

The more informative bound is (10) or (12), rather than the deliberately
loose replacement of logarithms by powers of $n$. If the usable bound
$\rho$ is constant and $L=O(n)$, then $B$ is constant and $H=O(n\log n)$.
The arithmetic overhead in this proof is $O(n^3(\log n)^4)$, plus
$O(P(n)\log n)$ acquisition work. Choosing only the weaker bound
$\rho=n^{-1}$ would still be polynomial but would not retain that
constant-cutoff cost estimate.

## 7. What is equivalent, and what remains open

For the promised semiprime search problem, the acquisition premise is
equivalent, under randomized expected-polynomial reductions, to the
existence of an expected-polynomial-time factor algorithm:

- The forward implication is the algorithm and analysis above.
- Conversely, suppose a Las Vegas factor algorithm has expected cost at
  most a known polynomial $T(n)$ on every promised input. Reset it with
  fresh coins and stop it after $2T(n)$ steps. Markov's inequality gives
  probability at least one half of obtaining a checked proper factor.
  Under the semiprime promise, it yields $p,q$. Return
  $M=(p-1)(q-1)$, which is positive, has at most $n$ bits, and
  annihilates every unit. The bounded attempt, including verification,
  costs $O(T(n)+n^3)$. Its success is independent of the particular
  fresh unit and satisfies the conditional interface with $\rho=1/2$.

Thus the missing acquisition assumption is computationally substantial.
Short verifiable relations exist for every unit—Euler's exponent is
one witness—but this does not supply a procedure that recovers one in
polynomial work with the required probability. The reduction identifies
a sufficient interface; it is not a way to assume that interface for
free.

This is an equivalence for a promised search problem, not a claim about
Karp reductions between decision languages, arbitrary-composite
recognition, or a new unconditional complexity classification.
No novelty claim is made.

## Formal and computational status

[SmallPrimeCompletion.lean](../formalization/Wimmelbilder/SmallPrimeCompletion.lean)
checks the deterministic completion bridge, including its positive
relation and large-primary multiplicity hypotheses.
[PrimeDeficiencyProbability.lean](../formalization/Wimmelbilder/PrimeDeficiencyProbability.lean)
checks exact cyclic deficiency counts, union bounds and
selection-safe subtraction.
[AcceptedBatch.lean](../formalization/Wimmelbilder/AcceptedBatch.lean)
checks the conditional acceptance inequalities, finite history-weighted
survival, geometric tail and union-bound algebra. Connecting these to
the complete random-waiting protocol, the fresh halving law, the
expected-bit-work theorem (10)–(13), and the promised-search equivalence
remains an ordinary mathematical proof in this note. No formal machine
cost model or complete algorithm verification is claimed.

The earlier [finite completion checks](sprint-sources.md#5-reproducible-finite-checks)
include high primary powers and history-dependent adverse selection.
No new large numerical experiment is used to justify this theorem.

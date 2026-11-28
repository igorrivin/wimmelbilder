# Factoring from a public list of boundary binomial coefficients

An alternating binomial prefix has an exact boundary contraction. For a
distinct odd semiprime, a public list of logarithmically many boundaries
contains one whose contracted value is the larger prime itself modulo
$N$. This removes both the search for the unknown smaller prime and the
need to acquire an entire coefficient prefix. The unresolved task is to
acquire a single large-index binomial coefficient modulo $N$ at polynomial
cost. No such cost bound or numerical experiment is asserted here.

Throughout, $N=pq$ with distinct odd primes $p<q$, and
$n=\lceil\log_2(N+1)\rceil$. All scalar contractions below take place in
$R=\mathbb Z/N\mathbb Z$.

## 1. The prefix contracts to one boundary

For $0\le B<N$, define

$$
 A_N(B)=\sum_{k=1}^{B}(-1)^{k-1}\binom Nk\pmod N.
$$

Pascal's identity gives the integer identity

$$
 \sum_{k=0}^{B}(-1)^k\binom Nk
   =(-1)^B\binom{N-1}{B},
 \qquad
 A_N(B)=1-(-1)^B\binom{N-1}{B}\pmod N.
$$

Indeed, substitute
$\binom Nk=\binom{N-1}{k}+\binom{N-1}{k-1}$ into the sum.
The terms of indices $0,\ldots,B-1$ cancel, leaving the displayed
boundary term. The formula also holds for $B=0$.

Thus the contraction does not require listing, testing or certifying
$B$ coefficients. The remaining scalar is

$$
                      C_N(B)=[T^B](1+T)^{N-1}\pmod N.
$$

The integer telescope is already present as
`Int.alternating_sum_range_choose_eq_choose` in the cached
`Mathlib.Data.Nat.Choose.Sum`. This note's factor-selection and acquisition
conclusions are ordinary arguments; that identity alone is not a
compressed coefficient algorithm.

## 2. An exact separating band

For $0<k<\min(2p,q)$ with $k\ne p$,

$$
                              \binom Nk=0\pmod N.
$$

To see this without a full binomial expansion, use
$k\binom Nk=N\binom{N-1}{k-1}$. Neither prime divides $k$ in
the stated range, so both divide $\binom Nk$.

At the one exceptional index,

$$
             \binom Np=q\binom{N-1}{p-1}=q\pmod N.
$$

The integer equality follows by cancelling $p$ from the same identity.
Modulo $p$, the second factor is

$$
 \binom{N-1}{p-1}
   =\prod_{j=1}^{p-1}\frac{N-j}{j}
   =(-1)^{p-1}=1.
$$

All denominators here are nonzero in $\mathbb F_p$; this is a proof of
the residue, not a proposed algorithm using the unknown prime. The
difference between $\binom Np$ and $q$ is therefore divisible by both
$p$ and $q$.

Since $p$ is odd, its alternating sign is positive. Consequently

$$
 p\le B<\min(2p,q)
 \quad\Longrightarrow\quad
 A_N(B)=q\pmod N,
 \qquad
 C_N(B)=(-1)^B(1-q)\pmod N.
$$

The canonical residue of $A_N(B)$ is exactly $q$, so its gcd with $N$
is a verified proper factor. Below $p$, the same scalar is zero.
No monotonicity assertion is made beyond the separating band: later
terms may cancel. In particular, binary search on scalar zero is not
justified by this result.

[SemiprimeThinBinomialBand.lean](../formalization/Wimmelbilder/SemiprimeThinBinomialBand.lean)
derives the actual coefficient $q$ modulo $N$, all off-index zeros in the
thin band, the whole finite defect jet $q[k=p]$, and its contraction
against any supplied finite weight. Its
[scope note](semiprime-thin-binomial-band-formalization.md) records seven
checked statements. Locating the hidden index, the public cutoff
argument below and a fast compressed readout are not attributed to that
module.

## 3. A public list always reaches the band

Compute $S=\lfloor\sqrt N\rfloor$. Distinctness gives
$p\le S<q$. Starting with $1$, repeatedly double until the first power
at least $S$, and use the cutoffs

$$
                 B_j=\min(2^j,S).
$$

This is a public list of at most $n$ entries. Let $2^{j_*}$ be the first
power of two at least $p$. Then

$$
        p\le\min(2^{j_*},S)<2p,
        \qquad \min(2^{j_*},S)<q.
$$

That cutoff appears in the list, even when its power of two is clipped
to $S$. It lies in the separating band.

For each listed cutoff, acquire $C_N(B_j)$, form
$a_j=1-(-1)^{B_j}C_N(B_j)\pmod N$, and compute
$d_j=\gcd(a_j,N)$. Return a $d_j$ with $1<d_j<N$, verified by division.
At least one is $q$ under exact acquisition. In fact every listed cutoff
is below $q$, so every summand of its alternating prefix is divisible
by $q$. Each exact $d_j$ is therefore either $q$ or $N$.

The deterministic reduction makes $O(n)$ scalar queries with $O(n)$-bit
public parameters, together with polynomial integer-square-root, modular
arithmetic, gcd and final-verification work. If the cost of the $j$-th
acquired scalar is $T_N(B_j)$, its total cost is bounded by

$$
                       \sum_j T_N(B_j)+\mathrm{poly}(n).
$$

This is an actual factor reduction with a guaranteed successful cutoff,
not a conjectured probability of choosing the right boundary.

There is also a fair-pool alternative to paying the sum of all completion
costs. Run the $m=O(n)$ public cutoff computations by round-robin
dovetailing, using a public resumable bit-level implementation. Charge
initialization, scheduling, state access, pause/resume and verification;
a large arithmetic operation is not one free scheduling step. With that
overhead included in the charged execution slices, a job completing in
$T$ slices finishes after at most $mT$ pool slices. Each completed residue
gets its proper-gcd check, and there are at most $m$ such checks. Thus one
fixed guaranteed-band job of cost $T$ suffices for
$O(nT+\mathrm{poly}(n))$ total work, even if other jobs never finish.
Any additional simulation overhead in a chosen machine model must be
included in this ledger, rather than assumed constant.

The same pathwise bound gives $O(n\mathbb E T+\mathrm{poly}(n))$ for a
randomized guaranteed-band job that returns an exact scalar with finite
mean completion cost. No independence between jobs' costs is needed.
The proof may select the hidden successful cutoff; the public scheduler
runs every listed job and never needs to know which one it is. Hence a
uniform scalar procedure proved fast and correct only under the promise
$p\le B<\min(2p,q)$ would already suffice. Outside that promise it may
fail or run indefinitely. A completed job may submit only a canonical
residue in $[0,N)$, encoded in at most $n$ bits; oversized or malformed
outputs are rejected within that job's preemptible charged slices.
This keeps the at-most-$m$ gcd checks polynomial and prevents an
off-promise output from blocking the scheduler. Any returned purported
factor is accepted only after proper divisibility verification. Shared
caches are optional and must be charged if used.

## 4. The remaining tensor task and its ring

Repeated squaring gives $(1+T)^{N-1}$ a circuit with $O(n)$ multiplication
gates. Equivalently, if $J_Be_i=e_{i+1}$ and $J_Be_B=0$, then

$$
             C_N(B)=e_B^{\mathsf T}(I+J_B)^{N-1}e_0\pmod N.
$$

This is an exact coefficient or tensor-network boundary condition. The
explicit shift has dimension $B+1$, which may be exponential in $n$.
The short power circuit and the Pascal cancellation do not by themselves
give a polynomial contraction of that boundary condition. A useful next
theorem must acquire this scalar from shared binary-index or carry states
while paying for intermediate states, scalar readout and failures. It
need not recover the entire polynomial or prove a small representation
for every coefficient simultaneously.

The [shared-query interface](binomial-shared-query-interface.md) makes
the required reuse precise. Writing $F_e(k)=\binom ek\pmod N$,
squaring pulls a boundary query back to
$\sum_{i+j=B}F_e(i)F_e(j)$. The two occurrences share a descriptor
but retain distinct linked indices. The addition constraint has a
two-state carry tensor; contracting the attached coefficient functions
is the remaining work. A useful closure must acquire these actual
restricted queries, or return a verified factor, with a bound on their
total cost.

The required arithmetic is modulo the odd integer $N$. The earlier
characteristic-two pairing and root readouts cannot be reused without a
new identity: in this ring a symmetric off-diagonal pair contributes
$2ab$, rather than zero. Acquiring only a residue modulo a power of two
does not supply the residue needed for $\gcd(a_j,N)$.

The factorial expression
$C_N(B)=\prod_{j=1}^{B}(N-j)/B!$ is an integer identity. Once $B\ge p$,
its denominator is not invertible modulo $N$, so modular division is not
an acquired contraction. Computing $B!\pmod N$ in the separating band
would itself expose $p$ by a gcd. Neither exponential-length product is
provided for free. The earlier
[nilpotent threshold](nilpotent-frobenius-separator-thresholds.md)
explains the first separating degree; it is not a runtime lower bound
for this compressed scalar.

The separate [public-cutoff density theorem](binomial-public-cutoff-density.md)
now gives an exact randomized alternative to the whole list. Choose
$B=S$ with probability $1/4$ and choose uniformly from $1,\ldots,S$
otherwise. Exact acquisition yields a proper gcd with probability at
least $1/4$ for every fixed $N$. Thus a whole-trial mean cost $\mu_N$
gives expected factoring cost at most $4\mu_N$ by fresh retries. The
mean includes the endpoint's quarter mass, the uniform-cutoff average,
all internal failures and sampling/readout/verification costs. Its
polynomial bound remains open; useful-cutoff probability is proved.

An approximate or aborting contraction requires a separate useful-output
guarantee. More generally, if a fully paid fresh pass has mean cost at
most $\mu_N$ and returns a verified proper factor with probability at
least $\rho_N>0$, retries cost at most $\mu_N/\rho_N$ in expectation.
Cost and success within a pass may be correlated. Correct acquisition at
a successful cutoff suffices; no simultaneous faithfulness of all
coefficient tensors is needed. The arithmetic cutoff law alone does not
supply accuracy or successful-return probability for such a procedure.

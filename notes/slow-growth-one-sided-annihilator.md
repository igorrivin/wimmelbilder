# A one-prime acquisition target at a slowly growing exponent

The [full two-Sylow extension](full-two-sylow-annihilator-capture.md)
now captures local smooth point orders of either parity under a new
exact-fiber curve source. Its [streamed implementation](full-two-sylow-probe-cache.md)
retains both point states, processes each odd prime power once, and
supplies every terminal half-scalar from the cache. The original source
and proof below remain valid. The new source has its own raw capture
probability; no comparison of the two smooth-order probabilities is
assumed.

Write $n=\mathrm{bitlength}(N)$, where $N=pq$ has distinct odd
prime factors. The target here is expected work

$$
                         n^{O(g(n))},
$$

with, for example, $g(n)=1+\log_2^*n$. Neither polynomial work
per attempt nor inverse-polynomial admission is required. The two
costs may trade against each other. This note reduces the elliptic
branch to **one-prime annihilation**, gives an executable trial, and
identifies its exact remaining rate. It proves no new complete
factoring bound.

The core argument is smaller still. Take a fresh saved unit $h$
whose conditional distribution, given its public square $R$, is
uniform on all four roots. Let a procedure using only public data
and independent public coins propose a residue $d$.
Compute

$$
                         c=\gcd(d^2-R,N).
$$

A proper $c$ factors immediately. If $c=N$, compare $h$ with
$d$, which succeeds with probability $1/2$. If $c=1$, discard
the proposal. Therefore a root modulo **either** prime is enough, and
complete mean proposal-and-verification work $\mu$, including
the final saved-root comparison, with capture probability $\pi$ costs
at most $2\mu/\pi$, apart from preprocessing. No elliptic curve is
required by this core. The construction below is one concrete way to
generate a factor or such a proposal from an odd annihilator.

## 1. The complete trial uses a single unrestricted square

Preprocess even inputs and perfect squares; trial division through
eleven is harmless. For the remaining semiprime:

1. Draw $h$ uniformly from $\{1,\ldots,N-1\}$. A nonunit
   gives a proper factor by $\gcd(h,N)$. Otherwise retain $h$
   privately and expose only $R=h^2\pmod N$.
2. Draw public $A$ uniformly modulo $N$, compute

   $$
   B=R^{-1}-R^2-AR,\qquad
   E_A:y^2=x^3+Ax^2+Bx,\qquad P=(R,1).
   $$

   Test $\gcd(B(A^2-4B),N)$. Return a proper factor; reject
   the trial on a full gcd; continue on a unit gcd.
3. Run a specified public procedure $\mathcal G$ which returns
   a factor, failure, or a positive odd integer $m$. It may
   depend on $N,R,A$ and public coins, and adapt to previous
   public calculations. It must not use the current saved $h$.
4. Compute $[m]P$ using the gcd-tested composite-modulus scalar
   algorithm in [the odd-annihilator reader](odd-annihilator-square-certificate.md#3-exact-scalar-multiplication-without-a-hidden-inverse).
   Return any proper factor. If the output is affine, reject this
   trial. If it is $O$, acquire

   $$
   Q=[(m+1)/2]P=(u,v),\qquad
   d=(u^2-B)/(2v)\pmod N,
   $$

   using the same gcd tests. Verify $d^2=R$, and test
   $\gcd(h-d,N)$.
5. After any unsuccessful trial, discard its private root and use
   a fresh complete trial.

All drawn coefficients, failed generators, inverses, scalar operations,
and discarded trials are charged. There is no prime-coordinate,
number-field, interpolation, signature, or unit-lattice acquisition in
this trial. Those remain alternative methods of obtaining a certificate.

Conditional on every public choice in a reached trial before the
final saved-root comparison, the saved root is uniform on the four
roots of $R$. Indeed all four original unit
preimages have equal proposal mass, and every subsequent decision uses
only their common square. Publicly choosing $m$ adaptively preserves
this symmetry. Reusing a private root after its comparison is excluded.

## 2. One local annihilation is sufficient

Define events $H_p,H_q$ on the *raw complete trial*. An event
$H_\ell$ holds when the global nonsingularity gate passes, the
public generator returns an odd $m$, and

$$
                         [m]P=O\quad\text{in }E_A(\mathbb F_\ell).
$$

Set the events false on generator failure or a terminal factor exit
**before the generator returns $m$**. A factor exit during the subsequent
scalar verification remains included in the mathematically defined events.
Let

$$
                    \pi_N=\Pr(H_p\cup H_q).
$$

On $H_p\mathbin\triangle H_q$, the gcd-tested scalar computation
returns a proper factor. On its no-factor branch it represents a point
either affine at both primes or $O$ at both. Thus it cannot finish
with the mismatched local identities required by this event. The
addition-case gcd tests detect the mismatch before that could happen.

On $H_p\cap H_q$, either the computation already factors, or the
verified odd-annihilator reader acquires a public square root $d$
of the original $R$. Conditional on its complete public transcript,
the saved-root comparison then factors with probability exactly
$1/2$.

Consequently, writing $s_N$ for the raw trial success probability,

$$
\begin{aligned}
s_N
&\ge \Pr(H_p\mathbin\triangle H_q)
             +\tfrac12\Pr(H_p\cap H_q)\\
&\ge \tfrac12\Pr(H_p\cup H_q)
 =\tfrac12\pi_N.
\end{aligned}
$$

This requires **no independence** between the two local events. In
particular it permits an adaptively chosen global $m$. Earlier
factor exits only increase success.

The target can therefore be a favorable order law at just one prime,
including the smaller factor. Constant joint odd-order eligibility is
available from [the character calculation](odd-order-curve-frequency.md),
but it is not a required gate and does not supply $\pi_N$.

## 3. The exact relaxed budget

Let $\mu_N$ be the mean cost of one complete trial, including its
public generator and every possible reader branch. Fresh trials give

$$
                       \mathbb E T_N\le P(n)+\frac{2\mu_N}{\pi_N}
$$

whenever $\pi_N>0$, for polynomial preprocessing work $P(n)$.
Dependence of trial duration on its success is
allowed: the event of reaching a fresh trial depends only on preceding
trials. A history-adaptive implementation instead needs the same
uniform conditional cost and success bounds at every reached trial.

For a slowly growing function $g\ge1$, it suffices to prove

$$
             \log\mu_N+\log(1/\pi_N)
                         =O(g(n)\log n)
$$

uniformly for every fixed semiprime. Equivalently,
$\mu_N\le n^{a(n)+O(1)}$ and $\pi_N\ge n^{-b(n)}$ suffice
when $a(n)+b(n)=O(g(n))$. The generator's scalar may have
$n^{O(g(n))}$ **bits**; its numerical value need not be small.
Scalar verification is polynomial in that written bit length.

For example, paying $n^{C g(n)}$ per trial and admitting only
$n^{-D g(n)}$ of the raw trials still costs
$n^{(C+D)g(n)+O(1)}$. Requiring either exponent to be constant
would unnecessarily strengthen this target.

## 4. A concrete schedule and the theorem it still needs

For an integer cutoff $L\ge3$, construct

$$
 M_{L,N}=\prod_{\substack{r\le L\\r\ \mathrm{odd\ prime}}}
                      r^{\lfloor\log_r N\rfloor}.
$$

The exponents and product are acquired by sieving and repeated integer
multiplication. An elementary bound gives
$\mathrm{bitlength}(M_{L,N})=O(nL)$; hence the complete
construction and scalar computation have work polynomial in $n,L$.
Taking $L=n^{O(g(n))}$ is allowed by the relaxed budget.

Every odd local point order below $N$ whose prime factors are at
most $L$ divides this acquired scalar. In fact the order bound
below $N$ needs no Hasse estimate: rational two-torsion makes the
group order even, the elementary affine-point count gives
$\#E_A(\mathbb F_\ell)\le2\ell$, and its odd part is at most
$\ell<N$.

Thus a sufficient rate theorem for this actual schedule is

$$
 \Pr\!\left(
 \begin{array}{l}
 \text{the global nonsingularity gate passes, and at least one}\\
 \text{of the two local point orders is odd and }L\text{-smooth}
 \end{array}\right)
                         \ge n^{-O(g(n))}.
$$

This is a **one-prime** smooth-order event, not a conjunction. It is
not proved by the constant odd-order frequency. No smooth-order
distribution is substituted for the actual prescribed-point curve
law. The displayed schedule is executable; its required rate is the
remaining unproved arithmetic claim.

## 5. What to keep out of the next proof

For this branch the next positive result must specify public
operations that produce $m$, and prove their complete
cost-to-$\pi_N$ ratio under the actual source. A different
generator may avoid smoothness entirely. General field readers,
extra private seeds, admissible bit length, and constant eligibility
do not by themselves produce such a generator.

Likewise the existing conditional log-star queue lemma needs an actual
shrinking arithmetic call. Renaming an active parameter does not
provide one. We retain these alternatives only when they supply a
concrete acquisition operation with a proved paid rate.

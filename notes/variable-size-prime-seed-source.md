# A parameterized prime-interval seed source

The [full-size prime source](full-size-prime-seed-source.md) extends
to an arbitrary integer interval scale $1\le H\le N$. Put

$$
 n=\mathrm{bitlength}(N),\qquad D=\lceil N/H\rceil.
$$

For a distinct-odd-prime semiprime $N$ and any $k\ge1$, the
complete source-or-factor cost is polynomial in $(n,k,D)$. On its
source branch it acquires distinct known unit primes

$$
                 v,u_1,\ldots,u_k\in(H/2,H]
$$

and private roots $h_i^2=u_i/v\pmod N$ with the product of their
full conditional four-element fibers. This is the same largest-class
construction with its interval loss and nonunit prime exclusions
charged explicitly. It is not the shorter-vector recognition law
of the [lattice source](many-shared-prime-seeds.md).

For a fixed positive integer $C$, choosing $H=\lfloor N/n^C\rfloor$
gives polynomial acquisition work and a guaranteed
$C\log_2 n+O(1)$ reduction in coordinate bit length. This is a
logarithmic reduction, not a fixed-fraction descent or a useful
field-relation theorem.

## 1. Integer parameters and every failed-guard cost

Let $N=pq$ for distinct odd primes, unknown to the algorithm.
Supply integers $k\ge1$ and $1\le H\le N$ and compute
$D=\lceil N/H\rceil$ by integer division. Retain the guards

$$
                         H\ge2^{200},\qquad
                         H\ge64n(k+1).
$$

If the first guard fails, then $N\le DH<2^{200}D$.
Complete trial division therefore uses fewer than
$2^{100}\sqrt D$ candidate divisors. If the second guard fails,

$$
                       N\le DH<64Dn(k+1),
                       \qquad \sqrt N<8\sqrt{Dn(k+1)}.
$$

In either case a proper factor is acquired in polynomial bit work
in $(n,k,D)$, with an absolute constant in the first case. Each
division is on $O(n)$-bit integers. This handles all inputs in
the stated parameter domain, not only an eventual large-input
range. A polynomial bound in the numerical parameter $D$ need
not be polynomial in $n$ when $H$ is much smaller than $N$.

In the guarded range define, only for counting,

$$
 \mathcal P_H=\{\ell\text{ prime}:H/2<\ell\le H,
                                     \ \gcd(\ell,N)=1\},
 \qquad S=|\mathcal P_H|.
$$

Unlike the full-size case, the interval may contain a prime
divisor of $N$. At most two primes are excluded by this unit
condition. The [Rosser--Schoenfeld bounds, Theorem 1 and Corollary 1](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf)
give $\pi(H)-\pi(H/2)>H/(4\log H)$ under $H\ge2^{200}$.
Removing at most two primes leaves

$$
                     S\ge\frac{H}{8\log H}
                       \ge\frac{H}{8n}\ge8(k+1).
$$

Here $\log H\le\log N<n$. The displayed interval estimate and
its explicit large-range constants are the same ones already
used in the [prime-coordinate source](prime-coordinate-private-source.md).
The sampler never enumerates $\mathcal P_H$.

## 2. Exact capped sampling in the smaller interval

First describe a reference implementation that rejects nonunit
prime candidates rather than returning their discovered factors.
This makes the batch probability and output law literal. The
factor-exit implementation is treated in Section 4.

Each epoch acquires a uniform $v\in\mathcal P_H$ by rejection
sampling integers from
$\{\lfloor H/2\rfloor+1,\ldots,H\}$. Test primality exactly;
for a prime candidate also compute its gcd with $N$, accepting
only gcd one. There are $\lceil H/2\rceil\le H$ proposal
integers. Thus each raw draw succeeds with probability at least
$1/(8n)$, and denominator acquisition has at most $8n$ draws
in expectation. Conditional on acceptance the denominator is
exactly uniform over the unit primes, even when the interval
contains one or both factors of $N$.

Set the integer cap

$$
              \ell_k=\mathrm{bitlength}(2k),\qquad
              L=32Dn\ell_k.
$$

At row $i=1,\ldots,k$, draw at most $L$ independent private
values $h$ uniformly from $\{1,\ldots,N-1\}$. Compute
$u=vh^2\bmod N$ as its least nonnegative residue. Accept exactly
when $H/2<u\le H$, $u$ is prime, $\gcd(u,N)=1$, and $u$
differs from $v$ and all earlier accepted row coordinates.
Keep the successful $h$ private and publish $u$. A row timeout
discards the entire epoch; restart the denominator and every row
with fresh randomness. Return only a complete batch.

A nonunit $h$ cannot give a unit $u$. In this interval it might
give a prime divisor of $N$, so the unit check on a prime $u$
must not be omitted. In the reference implementation this is a
rejection. No composite candidate is factored. Uniform bounded
integer draws use exact rejection sampling with their mean
padding cost included.

## 3. The interval loss is exactly paid by the cap

The unit group modulo $N$ has four square classes. A largest
class contains at least $S/4$ primes from $\mathcal P_H$.
The uniform denominator lies in that class with probability
at least $1/4$. The algorithm does not test this property.

Fix such a denominator and any reached row history. At row $i$
there are at least

$$
                         S/4-i\ge S/4-k\ge S/8
$$

eligible primes in its class. Each has exactly four private
preimages among the $N-1$ possible proposals. The success
probability at this reached row is consequently at least

$$
 \frac{4(S/8)}{N-1}
    \ge\frac{H}{16n(N-1)}
    \ge\frac{H}{16Nn}
    \ge\frac1{16Dn}.
$$

The last comparison is in the indicated direction because
$D\ge N/H$. It is the only additional interval-density loss.
The chosen cap implies

$$
 \Pr(\text{row timeout}\mid v\text{ good, reached history})
 \le\left(1-\frac1{16Dn}\right)^L
 \le e^{-2\ell_k}<2^{-\ell_k}<\frac1{2k}.
$$

A conditional union bound gives complete-row probability at
least $1/2$ for every good denominator. Every fresh reference
epoch therefore returns an actual batch with probability at
least $1/8$. Bad denominators are controlled by the same finite
caps. No distribution estimate for primes in individual square
classes was required.

## 4. Complete expected work and factor exits

Let $P(n)$ be a fixed polynomial paying exact primality tests,
gcds, modular multiplication and squaring, and the mean work of
uniform integer sampling on all the displayed ranges. A naive
list of earlier labels adds at most $O(kn)$ bit operations per
row proposal. The unconditional mean work of an epoch is

$$
 O\left(nP(n)+kDn\log(2k)\bigl(P(n)+kn\bigr)\right).
$$

This pays every failed denominator draw and all possible row
proposals, including epochs that time out. All accepted coordinates
and modular arithmetic inputs have at most $n$ bits. No primorial,
factor base or list of interval primes is built.

Fresh reference epochs have success probability at least $1/8$.
Their complete expected work is therefore bounded by an absolute
constant times this expression. The proof sums the unconditional
mean cost of each fresh epoch over the probability that earlier
epochs failed; it assumes no independence of cost and outcome
inside an epoch. Together with Section 1 this is polynomial
source-or-factor work in $(n,k,D)$ for the full stated domain.

An implementation may return any proper gcd found during prime
unit tests, or add gcd tests on other proposals. Couple it to
the reference procedure with the same random choices. Such an
exit only stops the work earlier, apart from the polynomial cost
of any additional gcd tests. The terminal guarantee is then
batch-or-factor, not the same pure-batch lower bound. This
distinction matters for intervals containing a factor or for
inputs with a small prime factor. Every returned batch still
has the exact private-fiber law below.

## 5. The conditioned law is preserved

For fixed unit-prime $v$, let $S_v$ be its class population in
$\mathcal P_H$. At each reached row, all remaining eligible
primes have exactly four preimages of equal proposal mass.
Under the reference cap the returned public prime is uniform
over those $S_v-i$ primes. The completion probability depends
only on this count, not on the identities of earlier labels.

Conditional on this denominator and complete reference-epoch
success, the row coordinates are uniform ordered distinct
samples from its prime class with $v$ removed. The denominator's
law after epoch completion is weighted by its completion
probability; it is generally not uniform. The public image
coordinates are not asserted independent.

For the private law, fix the entire public transcript of a
returned batch. Replacing an accepted $h_i$ by any of the four
roots of its same $u_i/v$ changes no public value, cap position,
unit check or later decision. Each replacement has the same
original proposal probability. Independent replacements in all
rows give all $4^k$ choices with equal mass. Thus the private
roots remain independent and uniform on their complete fibers,
also after any later public-only selection. Private roots and
their sampling bits are not part of the public transcript.

The same replacement argument applies to returned batches of
the optional factor-exit implementation: all accepted roots
are units, and changing among their roots does not create or
remove an earlier exit. No independent-uniform public image
law is inferred from this conditional private statement.

## 6. Polynomial cost with a logarithmic bit reduction

Fix a positive integer $C$. If $N<2n^C$, trial division has at
most $\sqrt2\,n^{C/2}$ candidate divisors and is polynomial
in $n$. Otherwise choose

$$
                         H=\left\lfloor\frac{N}{n^C}\right\rfloor.
$$

Then the actual integer bounds are

$$
           \frac{N}{2n^C}\le H\le\frac{N}{n^C},
           \qquad 1\le H\le N,\qquad D\le2n^C.
$$

The parameterized theorem therefore gives polynomial expected
source-or-factor work in $(n,k)$ for this fixed $C$. For every
fixed polynomially bounded $k=k(n)$ the two interval guards
hold eventually, so the reference constructor then returns
actual batches in polynomial expected work in $n$.

Let $m$ be the bit length of any returned prime coordinate.
The upper endpoint and $N<2^n$ give

$$
                  m\le n-\lfloor C\log_2 n\rfloor.
$$

For the other direction, the strict lower endpoint gives

$$
       u>H/2\ge N/(4n^C)\ge2^{n-3-C\log_2 n},
       \qquad m>n-3-C\log_2 n.
$$

Consequently every coordinate satisfies the explicit tradeoff

$$
            \lfloor C\log_2 n\rfloor
                      \le n-m<C\log_2 n+3.
$$

This is a genuine controlled logarithmic reduction in bit length.
Its ratio to $n$ tends to zero; it is not a fixed-fraction
reduction. A recursive algorithm must still pay its branching,
all further source work and useful-relation acquisition. No
recursive cost theorem transfers automatically from this source.

For smaller $H$, this particular construction pays its displayed
$D=\lceil N/H\rceil$ factor. That is not a lower bound on other
samplers: the existing lattice sources have different size-cost
tradeoffs. The present result neither acquires a common field
nor proves a useful relation rate or a complete factoring bound.
All counting, probability and cost arguments here are ordinary;
no new Lean theorem or numerical experiment is asserted.

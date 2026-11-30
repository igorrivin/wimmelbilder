# Polynomially acquired seed batches with full-size prime coordinates

For a distinct-odd-prime semiprime $N$ and any requested $k\ge1$,
there is a source-or-factor algorithm with expected bit work
polynomial in $n=\mathrm{bitlength}(N)$ and $k$. On its source
branch it returns distinct known primes

$$
                    v,u_1,\ldots,u_k\in(N/2,N)
$$

and private saved roots with the literal incidence

$$
                         h_i^2=u_i/v\pmod N.
$$

Conditional on the full public transcript, the roots retain the
product of their $k$ complete four-element fibers. No coordinate
factorization, lattice reduction, square-root oracle, or quadratic
character test is used by the algorithm.

The price is the coordinate size: these primes have $n-1$ or $n$
bits. This improves the standalone batch-acquisition cost, but does
not supply the shorter parents of the
[lattice source](many-shared-prime-seeds.md), useful field relations,
or a recursive factoring bound.

## 1. Finite guards and polynomially charged fallback

Assume $N=pq$ with distinct odd primes. The algorithm does not know
$p,q$. Set $n=\mathrm{bitlength}(N)$ and require

$$
                     N\ge2^{200},\qquad
                     N\ge64n(k+1).
$$

If $N<2^{200}$, complete trial division is a charged fixed finite
fallback. If the second guard fails, trial division uses at most

$$
                       \sqrt N<8\sqrt{n(k+1)}
$$

candidate divisors, with polynomial bit work per division. It
therefore returns a factor in polynomial work in $(n,k)$. Thus
the complete source-or-factor claim applies to every $k\ge1$;
it does not silently require an eventual guard when too many
distinct coordinates were requested. For any fixed polynomial
choice $k=k(n)$, both guards eventually hold and the source branch
itself has polynomial expected work in $n$.

In the guarded range let

$$
             \mathcal P=\{\ell\text{ prime}:N/2<\ell<N\},
             \qquad S=|\mathcal P|.
$$

Every such prime is automatically a unit modulo $N$. Indeed each
prime divisor of this odd composite is at most $N/3<N/2$.
The set $\mathcal P$ is used only in the proof and is never listed.

The [Rosser--Schoenfeld bounds, Theorem 1 and Corollary 1](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf),
with the same explicit dyadic estimate used by the
[one-seed prime-coordinate proof](prime-coordinate-private-source.md),
give

$$
                  S>\frac{N}{4\log N}
                    \ge\frac{N}{8n}\ge8(k+1).
$$

Here $N$ is composite, so the strict upper endpoint removes no
prime; $\log N<n$. We use the weaker middle bound for all
remaining constants.

## 2. The exact algorithm with a finite cap at every row

An epoch first acquires a uniform prime $v\in\mathcal P$.
Draw an integer uniformly from the $(N-1)/2$ integers in
$(N/2,N)$ and run an exact polynomial-time primality test.
Reject composite candidates and repeat. Each prime has the same
proposal probability, so the returned prime is exactly uniform.
The prime-density lower bound gives success probability at least
$1/(4n)$ per draw and at most $4n$ draws in expectation.
No factoring of a rejected integer occurs.

Put

$$
               \ell_k=\mathrm{bitlength}(2k),\qquad
               L=32n\ell_k.
$$

For $i=1,\ldots,k$, make at most $L$ fresh private proposals
$h\in\{1,\ldots,N-1\}$, each exactly uniform. Compute the
least nonnegative residue $u=vh^2\bmod N$. Accept this row
precisely when $u\in(N/2,N)$ is prime and differs from $v$
and all previously accepted $u_j$. Save its $h$ privately and
publish $u$. If all $L$ proposals fail, discard the entire epoch,
including its denominator and previous rows, and restart with
fresh randomness. Return the batch only after all $k$ rows pass.

For this version do not stop at a gcd of a private proposal.
Nonunit proposals are harmless rejections: if $h$ is a nonunit,
then so is $vh^2$, which cannot be a prime in $(N/2,N)$.
Thus every accepted root is a unit without a private gcd gate.
This convention gives a literal batch-completion probability,
not merely a probability of a batch or an earlier factor.
Uniform integer sampling may use the usual exact padded rejection;
its expected random-bit cost is paid.

## 3. A good denominator exists with constant probability

Partition the primes in $\mathcal P$ into their four square
classes modulo $N$. A largest class has at least $S/4$ primes,
and the uniform denominator belongs to that class with probability
at least $1/4$. Call every denominator in this class good.
The class is only a counting device: the algorithm neither knows
the factors of $N$ nor tests membership in that class.

Fix a good $v$ and a reached row $i$, including all earlier
accepted public coordinates. There are at least

$$
                         S/4-i\ge S/4-k\ge S/8
$$

eligible new primes $u$ in the same square class as $v$.
Every such $u$ has exactly four private preimages satisfying
$vh^2=u\pmod N$, and these preimage sets are disjoint.
Each fresh proposal therefore has success probability at least

$$
                 \frac{4(S/8)}{N-1}
                       \ge\frac1{16n}.
$$

This holds conditionally at every reached row. The cap gives

$$
 \Pr(\text{row timeout}\mid v\text{ good, reached history})
   \le\left(1-\frac1{16n}\right)^L
   \le e^{-2\ell_k}<2^{-\ell_k}<\frac1{2k}.
$$

The last inequalities use $2^{\ell_k}>2k$. A conditional union
bound over the at most $k$ reached rows shows that all rows
complete with probability at least $1/2$ for every good $v$.
Consequently each whole epoch returns an actual batch with
probability at least

$$
                              \frac14\cdot\frac12=\frac18.
$$

Bad denominators cannot cause an unpriced wait: every row has
the same finite proposal cap. No prime-residue equidistribution
assumption was used, only the largest of four classes.

## 4. Complete bit cost and optional factor exits

Let $P(n)$ be a fixed polynomial bounding exact primality testing,
modular squaring and multiplication, and the mean bit work of a
uniform $n$-bit-range draw. Comparing with all previously accepted
labels costs at most $O(kn)$ additional bit operations per row
proposal, even with an unsophisticated list implementation.
An epoch therefore has unconditional mean work

$$
 O\left(nP(n)+kn\log(2k)\bigl(P(n)+kn\bigr)\right).
$$

The first term pays every rejected denominator candidate. The
second pays all $kL$ possible private proposals, including those
in epochs that time out. All integers manipulated have $O(n)$
bits, apart from ordinary loop counters and the $k$-entry output.
There is no base of all interval primes to build or scan.

Fresh epochs have success probability at least $1/8$, so the
same displayed polynomial, multiplied by an absolute constant,
bounds the mean work to obtain a batch. No independence between
one epoch's work and its outcome is assumed: each fresh epoch's
unconditional mean work is multiplied by the probability that
the preceding epochs failed. The fallback in Section 1 completes
the polynomial source-or-factor bound for all $(n,k)$.

One may additionally compute gcds on private or public rejected
proposals and return a proper factor immediately. Coupling this
variant with the version above shows that its time to a batch or
factor is no larger, up to the polynomial gcd cost. For that
variant the $1/8$ statement is a batch-or-factor bound. In
particular, for inputs with a small prime divisor it would be
incorrect to retain the same pure-batch bound after preempting
rows by factor exits.

## 5. The public output law and all private fibers

For a fixed prime denominator $v$, let $S_v$ be the number of
primes in its square class within $\mathcal P$. At reached row
$i$, all eligible new primes have exactly four equally likely
private preimages. Thus, conditional on that row returning a
prime under its cap, its public coordinate is uniform over the
$S_v-i$ eligible primes. The row completion probability depends
only on this count, not on which earlier primes were accepted.

Consequently, conditional on a fixed $v$ and completion of the
whole epoch, the coordinates $(u_1,\ldots,u_k)$ are uniform
ordered distinct samples from the square class of $v$ with $v$
removed. They are not independent public labels. The returned
denominator law is also generally biased: its original uniform
law is weighted by the actual epoch-completion probability.
No uniform denominator or independent public-image law is
claimed after completion.

The private law is stronger and exact. Fix the entire public
transcript of a completed batch, including the denominator,
accepted coordinates and any publicly retained rejection history.
Replacing an accepted $h_i$ by any other root of the same
$u_i/v$ changes no public value or decision, including its
position within the cap. Each replacement has the same original
proposal mass. Independent replacements in all rows give all
$4^k$ possibilities with equal conditional mass. Therefore the
saved roots are independent and uniform on their complete four
element fibers. The private random bits and roots themselves
are not included in the public transcript.

Further public-only processing preserves this product-fiber law.
It need not preserve the public image distribution or supply a
useful relation. The source gives known prime coordinates and
full saved seeds; it does not give global units, a common number
field, a nonzero square parity, or an inverse-polynomial useful
field-admission rate.

## 6. The size tradeoff

For $k=O(\log^*n)$, and indeed for any polynomially bounded $k$,
the new source work is polynomial in $n$. This is stronger than
the standalone $n^{O(\log^*n)}$ lattice-batch cost because it
allows essentially full-size coordinates. Every returned prime
has bit length $n-1$ or $n$, so this procedure cannot be inserted
as a shorter-parent descent step without a new recursive analysis.

The [growing lattice source](many-shared-prime-seeds.md) retains
its separate smaller-coordinate guarantee. Neither construction
alone supplies useful field relations, and no complete factoring
bound is changed by the present source theorem. The argument is
ordinary mathematics; no new Lean probability or complexity claim
is made here.

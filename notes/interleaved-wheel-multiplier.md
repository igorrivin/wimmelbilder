# A dense finite family of short interleaved multipliers

For every supplied public batch from the
[interleaved source](interleaved-gcd-repair-source.md), a small-prime
wheel acquires a complete finite family of successful multipliers.
At least five eighths of its candidates have all cross edges pairwise
coprime. Uniform rejection therefore uses at most eight fifths of a
complete edge test in expectation. Enumerating the family instead
gives deterministic acquisition and its exact uniform sampler.

If $L$ is the bit length of the normalized slope-difference
product, every returned multiplier has

$$
                  O\!\left(n+\frac{L}{\log(L+1)}\right)
$$

bits. The prime sieve costs polynomial work in numerical
$O(L/\log(L+1))$. No factorization of the slope-difference product,
uniformity modulo that product, or useful field-admission rate is
assumed. This is an improvement in actual multiplier acquisition and
height; it does not turn a short multiplier into an admitted field.

## 1. Fixed public data and active small primes

Let $N=pq$ be a product of distinct odd primes, and let $k\ge2$.
Use an accepted conic batch, its actual short ruler, and the retained
cross-image unit gates from the
[repaired source](interleaved-gcd-repair-source.md). An optional
[prime filter](interleaved-prime-support-budget.md) is allowed:

$$
 w_i=Qw_i',\qquad \gcd(Q,N)=1,\qquad
 h_{ij}=w_j-w_i=Qh_{ij}',\quad i\ne j.
$$

Here $Q=1$ recovers the original source. The ordered nonzero
normalized slopes are distinct integers. Put

$$
 \mathcal H'=\{h_{ij}':i\ne j\},\qquad
 \Delta_0=\prod_{\{h',g'\}\subset\mathcal H'}|h'-g'|,
 \qquad L=\mathrm{bitlength}(\Delta_0).
$$

The product uses unordered pairs of distinct slopes. It is positive,
and the actual ruler gives $L=O(k^4(n+\log k))$, independently
of the bit length of $Q$. For every allowed multiplier
$a\equiv1\pmod N$, the actual edges

$$
                             E_h=ah+1
$$

are units modulo $N$. They are also one modulo $Q$. The source
spacing makes them nonzero integers. We call a multiplier successful
when $\gcd(E_h,E_g)=1$ for every pair of distinct off-diagonal
edges.

For a prime $\ell$, define the actual collision count

$$
 \nu_\ell=
 \#\{c\in\mathbb Z/\ell\mathbb Z:
       c\ne0,\ \#\{h:h\equiv c\pmod\ell\}\ge2\}.
$$

The [local collision identity](interleaved-prime-support-budget.md#2-the-exact-local-forbidden-residue-condition)
has two elementary consequences. If $\ell\mid a$, no edge
vanishes modulo $\ell$. Otherwise a pair of edges vanishes
exactly when their common slope is $-a^{-1}$, so there are
precisely $\nu_\ell$ forbidden multiplier classes. In particular,
$\nu_\ell=0$ excludes this prime for every multiplier. It also
excludes every higher power of that prime.

Choose an integer cutoff $B\ge1$. Enumerate the primes at most
$B$, testing their gcds with $N$ first. A nontrivial gcd gives
a proper factor and ends this trial. Otherwise compute the slope
histograms and set

$$
                   C_0=\prod_{\substack{\ell\le B\\
                               \ell\ {\rm prime},\ \nu_\ell>0}}\ell.
$$

Each included prime divides $\Delta_0$. Indeed it does not
divide $Q$, since all scaled slopes are zero at primes dividing
$Q$, and a repeated slope then gives a normalized difference
divisible by that prime. Thus

$$
             C_0\mid\Delta_0,\qquad \gcd(C_0,NQ)=1.
$$

Only one copy of an active prime is needed: making $a$ divisible
by that prime makes every edge one modulo it and removes all its
prime-power collision levels.

## 2. The actual finite multiplier family

Acquire the least positive inverse $z$ of $C_0$ modulo $N$,
and choose an integer $H\ge0$. For $0\le t\le H$, define

$$
                  a_t=C_0(z+Nt),\qquad 1\le z<N.
$$

Every candidate is positive, is one modulo $N$, and satisfies

$$
                            a_t<C_0N(H+1).
$$

Let $\mathcal G\subseteq\{0,\ldots,H\}$ be the set of indices
whose actual edges pass every pair-gcd test. Membership is acquired
by integer arithmetic. All candidates use the same $C_0$;
a failed test does not enlarge it.

Every prime at most $B$ is harmless: either it divides $C_0$
or its collision count is zero. Primes dividing $N$ are harmless
by the retained source gates, and primes dividing $Q$ are
harmless because every edge is one modulo $Q$.

Consider a remaining prime $\ell>B$. Since $C_0N$ is a unit
modulo $\ell$, each forbidden multiplier class pulls back to
one residue class of $t$. Uniform $t$ in the actual finite
interval therefore satisfies

$$
 \Pr(\ell\text{ divides some pair gcd})
       \le\frac{\nu_\ell}{\ell}
                         +\frac{\nu_\ell}{H+1}.
$$

This is a bound for the genuine interval sampler. It does not
replace the interval by a uniform residue modulo an unknown
conductor or assume independence between different primes.

A repeated unit slope class contains an unordered colliding pair.
Consequently the same exact weighted budget used in the support
note gives

$$
 \sum_{\ell>B}\nu_\ell\log_2\ell
                         \le\log_2\Delta_0\le L.
$$

Set $j=\lfloor\log_2(B+1)\rfloor$, so $j\ge1$. A union
bound over the finite prime support of $\Delta_0$ now gives

$$
 \boxed{\quad
 1-\frac{|\mathcal G|}{H+1}
 \le\frac{L}{(B+1)j}+\frac{L}{(H+1)j}.
 \quad}
$$

The proof uses exact logarithmic weights in the collision budget.
The integer $j$ is only a lower bound for the weights of the
remaining primes; there is no ceiling-weight replacement in that
budget.

## 3. A uniform constant-density choice

If $\Delta_0=1$, every edge gcd is already one: any such gcd
is coprime to $Q$ and divides a normalized slope difference.
The multiplier $a=1$ suffices. Otherwise $L\ge2$. Put

$$
 b=\lfloor\log_2L\rfloor,\qquad
 B=\left\lceil\frac{8L}{b}\right\rceil,\qquad H=8L.
$$

Here $b\ge1$. The elementary inequality

$$
                         b\le8\,2^{\lfloor b/2\rfloor}
$$

holds for every positive integer $b$, as seen by checking
$b=1,2$ and increasing $b$ by two. Since $L\ge2^b$,
it implies

$$
 B+1>\frac{8\,2^b}{b}
       \ge2^{\lceil b/2\rceil},\qquad
 j=\lfloor\log_2(B+1)\rfloor\ge\lceil b/2\rceil.
$$

It follows that

$$
 \frac{L}{(B+1)j}\le\frac14,\qquad
 \frac{L}{(H+1)j}<\frac18.
$$

Thus the actual successful set is nonempty and obeys

$$
                        |\mathcal G|\ge\frac58(H+1).
$$

Draw independent uniform $t\in\{0,\ldots,H\}$ until it
belongs to $\mathcal G$. Each draw includes every edge-gcd
test, and its failure leaves $C_0$ unchanged. The expected
number of complete tests is at most $8/5$.

The returned $t$ is exactly uniform on $\mathcal G$.
For any $t_0\in\mathcal G$, summing over the possible number
of preceding failures gives probability $1/|\mathcal G|$.
This is a known terminal law on an actual finite set; it is not
a uniform law for the terminal multiplier of adaptive gcd repair.

Alternatively, enumerate all $H+1=8L+1$ indices, compute the
whole set $\mathcal G$, and either take its first element or
sample uniformly from the acquired list. This gives deterministic
multiplier acquisition and exact count and unranking, with polynomial
work in the expanded public input.

## 4. Height and full source cost

The elementary binomial/dyadic estimate for a prime product gives

$$
                 \log_2C_0\le4B,\qquad \log_2C_0\le L.
$$

For completeness, the primes in $(u,2u]$ divide
$\binom{2u}{u}\le4^u$. Covering $[2,B]$ by dyadic
intervals bounds its total logarithmic prime weight by $4B$.
No prime-number theorem is used.

The chosen $B$ is $O(L/\log(L+1))$, including the finite
small-$L$ range after adjustment of an absolute constant.
Therefore every returned multiplier, not merely its expectation,
has bit length

$$
 \mathrm{bitlength}(a)
 =O\!\left(n+\frac{L}{\log(L+1)}+\log(L+1)\right)
 =O\!\left(n+\frac{L}{\log(L+1)}\right).
$$

Prime enumeration, the actual residue histograms, construction of
$C_0$, modular inversion and all gcd tests have polynomial bit
cost in numerical $B$, $L$, and the supplied data. The fast
sampler has a constant expected number of complete tests. Drawing
one uniform bounded integer has polynomial expected bit cost in
$\log(H+1)$. The deterministic list alternative also charges
the numerical $H+1=8L+1$ candidates.

Successful edge coprimality is exactly what the already acquired
interleaved CRT and integral block certificate need. The source
coefficients after that CRT have bit length

$$
 O\!\left(k^2\left(
       n+\log Q+\frac{L}{\log(L+1)}+\log k\right)\right).
$$

This follows from $w_k<16NQk^3$, the displayed multiplier
bound, and the $O(k^2)$ edge factors in the CRT modulus.
The corresponding integral interpolation certificate is acquired
with polynomial bit cost as in the existing source. The entire
operation is polynomial in $n,k$ and the charged bit length
of $Q$; if $Q$ is built through a supplied prime cutoff,
its numerical sieve cost is charged as well.

Using the full prime product through $B$ instead of $C_0$
also proves the same density and $4B$ height bounds, without
computing the active-prime histograms. The active-prime version is
pointwise no larger and retains $C_0\mid\Delta_0$. No
accumulated repair divisor or expected-pass union factor is needed
in either version.

## 5. A sharper acquired tail and the preserved private law

There is an optional finite refinement. Divide every known prime
power with prime at most $B$ out of $\Delta_0$, and call
the remaining integer $\Delta_{>B}$. This requires only
trial division by the already enumerated small primes, not
factorization of the remaining integer. Put

$$
 L_B=
 \begin{cases}
 0,&\Delta_{>B}=1,\\
 \mathrm{bitlength}(\Delta_{>B}),&\Delta_{>B}>1.
 \end{cases}
$$

The weighted tail is at most $\log_2\Delta_{>B}\le L_B$.
Thus both occurrences of $L$ in Section 2's failure
certificate can be replaced by the acquired $L_B$. Any
supplied $B,H$ for which that rational certificate is less
than one gives a successful finite family and an exact rejection
mean bounded by the reciprocal slack. The constant-density
choices in Section 3 always work without this refinement.

All sieving, inverses, multiplier candidates, gcd tests, CRT
choices and interpolation use only public images and public coins.
Conditioning on the entire public output therefore preserves
every independent private root in the source's full conditional
fiber. The wheel supplies no new private roots when the same
batch is reused.

For a fixed batch on which the prime checks do not already return
a factor, the sampler succeeds almost surely and does not reject
the batch. Consequently its multiplier rejection does not reweight
such batches. If an averaged source theorem needs one common
unconditional retained-batch law, it can first trial divide through
a deterministic upper bound on all the cutoffs used; factor exits
are charged separately.

The theorem does not establish that any particular completion,
coefficient square product, or generated-unit relation is useful
with a positive uniform rate. In particular shortening the
multiplier does not undo the separate geometric restrictions on
natural complementary labels. What is acquired here is a dense,
fully testable public multiplier family, its exact terminal law,
and its deterministic output-height bound.

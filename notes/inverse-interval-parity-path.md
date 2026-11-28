# The remaining inverse-interval count

The new mask families identify a precise remaining operation. Fix
M=2^m and an odd public N. On odd residues a define

$$
                   \iota_N(a)=(Na^{-1})\bmod M,
$$

using the representative in [0,M). Pointwise inversion uses the
Euclidean algorithm and requires no factoring of M. The count of interest
is

$$
 K(N,M;I,J)=\#\{a\in I:a\text{ odd},\ \iota_N(a)\in J\}.
$$

Here I,J are supplied ordinary integer intervals, not independently
sampled residues. We seek parity as a sufficient readout; the full
integer count would be stronger. This note gives a reduction and an
exact interface, not a new evaluator for K.

## 1. No wrap identifies the arithmetic boundary

Suppose N<M, I⊆[1,A), J⊆[1,B), and AB≤M. For a∈I and b∈J,
ab<AB≤M, so

$$
              ab\equiv N\pmod M\quad\Longleftrightarrow\quad ab=N.
$$

For odd a, b=ι_N(a) is the unique residue solving the congruence.
Consequently K counts exactly those ordinary factor pairs in the box.
The [Lean no-wrap lemma](../formalization/Wimmelbilder/FixedSelectorFiber.lean)
checks modular equality versus natural product equality under the two
explicit bounds. The supplied-unit inverse-image equivalence is checked
in [GuardedPermutationMasks](../formalization/Wimmelbilder/GuardedPermutationMasks.lean).
Acquiring a representative inverse, interval membership and the count
are distinct steps; the count is not included in those formal identities.

## 2. Prefix parity would recover a semiprime factor

Let N=pq with distinct odd primes p<q, and n=bitlength(N). Take

$$
 A=2^{\lceil n/2\rceil},\qquad B=2^n,\qquad M=AB,
 \qquad I_0=[2,\lfloor\sqrt N\rfloor+1),\quad J=[2,N).
$$

All hypotheses above hold. The only a in I_0 with ι_N(a) in J is p.
Indeed ab=N and 2≤a≤sqrt(N) excludes both trivial divisors and q.
Thus K(N,M;I_0,J)=1. Bisect I_0, query the count parity on one child,
and retain that child if its parity is one, otherwise its sibling.
Every reached interval contains exactly one eligible a. After O(n)
queries the interval is the singleton {p}; ordinary division verifies it.
Each modulus/query descriptor has O(n) bits.

Therefore a uniform exact inverse-interval parity evaluator with
polynomial full acquisition cost would give polynomial semiprime
factorization. Uniform conditional polynomial expected query cost gives
the corresponding expected-time implication. No input average or
independence between adaptive queries is needed for that expectation
sum. The actual evaluator, including its representation construction,
is the remaining premise.

Conversely, after factoring a promised N, every nonwrapping box count is
obtained by testing the four divisors 1,p,q,N and their cofactor bounds.
Hence the promised nonwrapping inverse-interval problem and semiprime
factorization are polynomially interreducible. This is a useful target
identification, not a lower bound against solving that target.

## 3. What the acquired mask operations do cover

- With a supplied a, interval intersection under an **affine** modular
  permutation is countable by Euclidean floor sums. Its multiplier and
  modulus are fixed during the sum.
- With free incoming state, the selector-prefix pool sums over unknown
  a by a difference of two floor sums. Initial state zero is absent from
  that count.
- With initial state zero and a fixed low selector prefix, the unknown
  a lie in one arithmetic progression. Earlier carries are affine in
  its parameter, so their specified interval/low-prefix masks and factor
  bit pins can be acquired and counted without listing the progression.

Imposing C=0 while leaving a selector interval unfixed produces the
inverse-interval count itself: ab≡v modulo 2^r with both a and b
restricted. The affine floor-sum routine cannot be applied with the
variable-dependent multiplier a^{-1} treated as a constant. Likewise,
fixing every selector prefix separately may create exponentially many
fibers; polynomial cost per fiber does not bound their total acquisition.

The next proof target is a shared representation of the inverse-interval
count that composes these acquired fibers without enumerating them, or
a public random construction whose total cost/success or progress law
is polynomial. Its two interval boundaries and all factor bits must
remain coupled. This is the arithmetic operation that the current
tensor/mask route must evaluate, rather than a generic small-width
assumption detached from the multiplication boundary.

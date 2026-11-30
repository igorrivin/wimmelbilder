# Two private seeds in one short cluster of three primes

For every distinct-odd-prime semiprime $N$, there is a source-or-factor
algorithm with complete expected work polynomial in
$n=\mathrm{bitlength}(N)$. Its source branch returns three distinct
known primes

$$
                  v,u_1,u_2\in(N/2,N),
                  \qquad 0\lt u_i-v\le128n^2,
$$

and private roots

$$
                       h_i^2=u_i/v\pmod N.
$$

Conditional on the complete public transcript, the saved pair is
uniform on all $4^2=16$ root choices. The source uses a rational
conic parameter, modular inversion, exact primality tests and
polynomially bounded trial division. It uses no factorization of
a prime coordinate, quadratic-character test or modular square-root
oracle.

There is a second version with

$$
 0\lt u_i-v\le512n^2,\qquad
                         v\equiv u_1\equiv u_2\pmod8.
$$

Both versions have raw source probability at least
$1/(49152n^3)$ per complete proposal after the preprocessing below.
All three pair differences have $O(\log(n+1))$ bits. Their FULL
prime-factor records are acquired in polynomial work.

This is an actual source and determinant-factorization theorem.
It supplies no global units, common number field, nonzero square
kernel, ideal-class admission rate or improved overall factoring
bound.

## 1. Guards and the two public offset sets

Assume $N=pq$ for distinct odd primes; their values are unknown to
the algorithm. Even inputs, primes and prime squares may first be
handled by exact arithmetic and primality testing.

If $N\lt 2^{200}$, complete trial division is a charged fixed finite
fallback. Otherwise select one of the following two modes:

| Mode | $H$ | Allowed public offsets $\mathcal D$ | Number $m$ |
| --- | --- | --- | --- |
| unrestricted cluster | $128n^2$ | $\{1,\ldots,H\}$ | $H$ |
| same residue modulo eight | $512n^2$ | $\{8,16,\ldots,H\}$ | $H/8$ |

Trial divide $N$ through
$\min(H,\lfloor\sqrt N\rfloor)$. A divisor found is a proper
factor and ends the algorithm. This preprocessing is polynomial
in $n$ because $H$ is polynomial in $n$.

On its continuing branch,

$$
                     p,q>H,\qquad N>H^2>2H.
                                                               \qquad(1)
$$

Indeed, if $H\ge\sqrt N$, trial division would already have
found the smaller factor. Every nonzero integer of absolute value
at most $H$ is therefore a unit modulo $N$.
In particular, distinct offsets in $\mathcal D$ have

$$
       \Delta_1,\Delta_2,\Delta_1-\Delta_2\in(\mathbb Z/N)^\times.
                                                               \qquad(2)
$$

There is no assumption about prime tuples in intervals of length
$H$ near every starting point. Only the global prime count in
$(N/2,N)$ will be used.

## 2. The complete proposal

Choose an ordered pair of distinct offsets
$\Delta_1,\Delta_2\in\mathcal D$, uniformly among the $m(m-1)$
possibilities. Choose a fresh PRIVATE parameter
$t\in\mathbb Z/N$ uniformly. The offsets are public; $t$ and
the intermediate residues below are not published.

Compute

$$
 \begin{split}
 D_t&=\Delta_1t^2-\Delta_2,\\
 A_t&=\Delta_1t^2-2\Delta_1t+\Delta_2,\\
 B_t&=-\Delta_1t^2+2\Delta_2t-\Delta_2.
 \end{split}                                                   \qquad(3)
$$

Test $\gcd(D_t,N)$. If it is one, acquire the inverse by extended
Euclid. A proper nontrivial gcd is a factor exit. A whole-modulus
gcd rejects this proposal. On the unit branch put

$$
                         h_1=A_t/D_t,\qquad h_2=B_t/D_t.
                                                               \qquad(4)
$$

Next test $\gcd(h_1^2-1,N)$. A proper nontrivial gcd is again a
factor exit; a whole-modulus gcd rejects. Otherwise compute the
least nonnegative residue

$$
                     v=[\Delta_1/(h_1^2-1)]_N,
$$

and form the INTEGER candidates

$$
                            u_i=v+\Delta_i.
                                                               \qquad(5)
$$

Accept precisely when $v,u_1,u_2$ are primes in $(N/2,N)$.
Otherwise reject the complete proposal and start with fresh
offsets and a fresh private parameter. The positive distinct
offsets already ensure that the accepted primes are distinct
and $v$ is their minimum.

On acceptance, publish only the prime coordinates, offsets and
square images $R_i=u_i/v\bmod N$; save $h_1,h_2$ privately.
Deterministic public processing of this output preserves the
private-fiber law proved below.
The parameter $t$, the residues $D_t,A_t,B_t$, the roots and
other private arithmetic data remain private.

Every proposal has finite polynomial work. In particular, there
is no unbounded wait at a selected denominator or offset pair.
Uniform bounded-integer sampling may use exact padded rejection;
its expected random-bit cost is included.

## 3. The conic identity and its exact inverse

The following is an integer polynomial identity:

$$
 \Delta_1B_t^2-\Delta_2A_t^2
                        =(\Delta_1-\Delta_2)D_t^2.
                                                               \qquad(6)
$$

Thus the actual roots in (4) satisfy

$$
               \Delta_1h_2^2-\Delta_2h_1^2
                                      =\Delta_1-\Delta_2.
                                                               \qquad(7)
$$

It follows that
$\Delta_1(h_2^2-1)=\Delta_2(h_1^2-1)$. On the continuing
branch of the second gcd gate, equations (5)--(7) give

$$
                       vh_i^2=v+\Delta_i=u_i\pmod N.
                                                               \qquad(8)
$$

An accepted $v$ is a unit, as is every prime in $(N/2,N)$:
each prime divisor of this odd composite $N$ is at most
$N/3\lt N/2$. Hence each accepted $h_i$ is a unit.

For the reverse direction, fix any eligible public prime tuple:
$v,u_1,u_2\in(N/2,N)$ are distinct,
$\Delta_i=u_i-v$ belong to $\mathcal D$, and both $u_i/v$
are square units modulo $N$. Choose ANY of their sixteen roots
$h_1,h_2$. Then (7) holds and

$$
 h_i^2-1=\Delta_i/v,\qquad
                    h_2^2-h_1^2=(\Delta_2-\Delta_1)/v.
                                                               \qquad(9)
$$

Every right side is a unit by (1)--(2). A product is a unit in
a commutative ring only when each factor is a unit. Therefore
all $h_i\pm1$ and $h_2\pm h_1$ are units. The inverse chart
parameter is consequently well-defined:

$$
                         t=(h_2-1)/(h_1-1).
                                                               \qquad(10)
$$

For this parameter, direct substitution in (3) gives

$$
                D_t=
        \frac{2v(h_2-1)(h_2-h_1)}{h_1-1}.              \qquad(11)
$$

It is a unit for EVERY root choice. The conic relation and the
line equation $h_2-1=t(h_1-1)$ give

$$
        D_t(h_1-1)=2(\Delta_2-\Delta_1t).
$$

This reconstructs $h_1=A_t/D_t$ and then $h_2=B_t/D_t$.
Conversely (3)--(4), whenever the two sampler gates pass, satisfy

$$
                    h_2-1=t(h_1-1),
$$

and $h_1-1$ is a unit because $h_1^2-1$ is one. Thus
(10) recovers the original parameter.

There is an exact bijection between the sixteen private root
choices over an eligible public tuple and its sixteen accepted
parameter preimages. None is lost at a chart denominator or a
gcd gate. The proof works directly over $\mathbb Z/N$ by unit
identities; it does not choose or know the two CRT factors.

## 4. Enough prime triples in short bins

Let $\mathcal P$ be the primes in $(N/2,N)$, used only in the
proof. The same explicit dyadic estimate as in the
[full-size prime source](full-size-prime-seed-source.md), from
[Rosser--Schoenfeld, Theorem 1 and Corollary 1](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf),
gives, under $N\ge2^{200}$,

$$
                     |\mathcal P|>\frac{N}{8n}.        \qquad(12)
$$

The sampler neither lists these primes nor tests the hidden CRT
characters. In unrestricted mode partition them into their four
quadratic-character classes modulo $N$. In same-mod-eight mode
refine those four classes by the four possible odd residues
modulo eight, giving sixteen cells. A largest cell $\mathcal A$
therefore has cardinality $M$ with

$$
 \begin{array}{c|c}
 \text{mode}&\text{bound on }M\\ \hline
 \text{unrestricted}&M\ge N/(32n)\\
 \text{same modulo eight}&M\ge N/(128n).
 \end{array}                                                   \qquad(13)
$$

Every quotient of two primes in $\mathcal A$ is a square unit
modulo $N$. In the refined mode their differences are also
multiples of eight.

Partition the integer interval $(N/2,N)$ into $q$ consecutive
bins of at most $H$ consecutive integers each. By (1),
$q\le N/H$. Let $a_j$ count the primes of $\mathcal A$ in
the $j$th bin. In either mode the chosen $H$ gives

$$
                         M\ge4q.
$$

Put $b_j=\max(a_j-2,0)$. Then

$$
                 \sum_jb_j\ge M-2q\ge M/2.
$$

The number $T$ of ordered triples within these bins, with $v$
their minimum and $u_1,u_2$ the two ordered remaining primes, is

$$
 T=\sum_j2\binom{a_j}{3}
   =\frac13\sum_ja_j(a_j-1)(a_j-2)
       \ge\frac13\sum_jb_j^3
       \ge\frac{M^3}{24q^2}.                          \qquad(14)
$$

The final step is the finite power-mean inequality
$q^2\sum b_j^3\ge(\sum b_j)^3$. This counts distinct triples,
so no diagonal-removal estimate or unproved prime-tuple law is
being used.

All counted coordinates differ by less than $H$. With the
minimum designated $v$, both positive offsets belong to the
sampler's allowed set and are distinct. Thus all counted
triples are eligible in the sense of Section 3.

For unrestricted mode, (13)--(14) imply

$$
                     T\ge
                    \frac{NH^2}{24\cdot32^3n^3}.
                                                               \qquad(15)
$$

For same-mod-eight mode they imply

$$
                     T\ge
                    \frac{NH^2}{24\cdot128^3n^3}.
                                                               \qquad(16)
$$

Only the largest unknown cell is used for these lower bounds.
The algorithm accepts eligible triples from every cell.

## 5. Exact raw probability and complete work

There are exactly $Nm(m-1)$ equally weighted
$(t,\Delta_1,\Delta_2)$ proposals. Each counted prime triple
has exactly sixteen accepted preimages by Section 3. Distinct
public triples have disjoint preimage sets. The actual raw
source probability is therefore at least

$$
                            \frac{16T}{Nm(m-1)}.
                                                               \qquad(17)
$$

In unrestricted mode, $m=H$ and the denominator is at most
$NH^2$. Equation (15) gives

$$
 \Pr(\text{source proposal})
       \ge\frac{16}{24\cdot32^3n^3}
                         =\frac1{49152n^3}.            \qquad(18)
$$

In same-mod-eight mode, $m=H/8$ and the denominator is at most
$NH^2/64$. Equation (16) gives the SAME explicit bound:

$$
 \Pr(\text{source proposal})
       \ge\frac{16\cdot64}{24\cdot128^3n^3}
                         =\frac1{49152n^3}.            \qquad(19)
$$

The smaller offset domain exactly pays for refining the proof
partition from four to sixteen cells. There is no character
equidistribution assertion about either CRT factor.

Every counted preimage passes both gcd gates. Consequently
(18)--(19) hold for source outcomes in the actual single proposal
even when a proper gcd elsewhere is taken as an earlier factor
exit. Those additional terminal outcomes only improve the
source-or-factor stopping time.

A proposal uses boundedly many modular multiplications and
inversions, two gcds, at most three exact primality tests on
$O(n)$-bit candidates, and uniform sampling. The offsets have
$O(\log(n+1))$ bits; every unreduced arithmetic expression has
polynomial bit length. Each complete proposal thus has an
unconditional polynomial mean cost in $n$, with a fixed
polynomial bound after the ordinary random-sampling padding
overhead is separated.

Fresh repetitions terminate at a source or factor in at most
$49152n^3$ proposals in expectation on the continuing
preprocessing branch. Including the preprocessing and finite
fallback gives polynomial COMPLETE expected bit work for every
distinct-odd-prime semiprime. This includes all rejected
parameters, offsets, gcds and primality tests.
No independence between a proposal's running time and its
outcome is needed: its unconditional mean work can be summed
against the geometric probability that preceding fresh trials
failed.

## 6. The complete public law and all sixteen private fibers

For any fixed eligible ordered public triple, the offsets and
square images are determined, and all sixteen root choices give
different private parameters by (10). Every one has the same
original proposal mass $1/(Nm(m-1))$ and passes all acceptance
decisions. There are no other accepted parameter preimages.

Thus, conditional on a proposal returning a source, its PUBLIC
triple is exactly uniform on the set of all eligible ordered
prime triples: the coordinates lie in $(N/2,N)$, $v$ is the
minimum, the two offsets are distinct members of $\mathcal D$,
and both prime ratios are square modulo $N$.
This public law is correlated; independent public prime samples
are not asserted.

Conditional on any one such public output, the PRIVATE law is
exactly uniform on the Cartesian product of the two complete
four-root fibers. In particular, the saved roots are conditionally
independent even though their squares and their pre-rejection
conic points are not independently distributed.

The same statement holds conditional on any publicly retained
history of earlier rejected trials: the successful proposal is
fresh, and replacing either of its roots by any other root
changes none of that earlier history or its public output.
Stopping at earlier factors gives no additional bias among
the sixteen accepted preimages. Further public-only choices
also preserve the product-fiber law.

Private conic parameters and arithmetic intermediates are NOT
part of this transcript. If operation timing is to be included,
pad the bounded private gcd, inverse and modular-arithmetic
steps to their fixed polynomial bounds. This preserves the
stated law and cost. Publishing $t$ or an intermediate such as
$D_t$ would be a different source and is not covered by
the fiber theorem.

## 7. Actual complete factorization of every pair determinant

On the source branch, the three nonzero determinants of the
affine prime anchors are

$$
               u_1-v=\Delta_1,\qquad
               u_2-v=\Delta_2,\qquad
               u_1-u_2=\Delta_1-\Delta_2.
$$

Their absolute values are at most $H=O(n^2)$, hence their bit
length is $O(\log(n+1))$. Trial division through $H$ acquires
their full prime-power records, including every factor of two;
ordinary product checks verify the records. This is polynomial
work in $n$. Any product of a bounded number of these
determinants is factored by adding the acquired exponents.
The earlier preprocessing already certifies that all determinants
are units modulo $N$.

The coordinates themselves remain full-size primes with
$n-1$ or $n$ bits. The theorem shortens their differences,
not the prime parents. No recursive factorer is called on a
determinant, coordinate, norm, discriminant or hidden cofactor.

## 8. Algebraic formalization and remaining scope

The
[Lean companion](../formalization/Wimmelbilder/ConicClusterSource.lean)
proves the conic identity, forward chart and line, unique parameter
recovery, square-only unit gates, shifted-root equations,
denominator identity with an explicit inverse, and the complete
inverse reconstruction over a commutative ring. It uses actual
inverse certificates, including reconstruction for arbitrary
choices of the published square roots.

The finite bin count, prime-count input, sampler law and complete
cost in this note are ordinary proofs. No machine-checked
prime-distribution, probability or expected-runtime theorem is
claimed.

This source can be used wherever three clustered known prime
anchors and two whole saved seeds are required. It does not
extend the same chart to three retained seeds: that would impose
an additional quadratic relation, and no sampler or paid rate
for it is asserted here.

The complete factor records are real arithmetic output, but
they do not imply that atoms built from these anchors have a
nonzero global square kernel. Common-field construction,
unit or ideal conditions, legal readout and useful-kernel
probabilities must still be proved for the downstream source.
No class-group law or overall factoring improvement is inferred
from short determinants alone.

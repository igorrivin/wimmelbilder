# Public shears with few distinct coefficient primes

For every fixed primitive canonical reduced positive binary quadratic
form, a public two-parameter shear makes the expected number of
distinct prime divisors of each coefficient $O(\log n)$. The estimate
is uniform over the parent form and uses elementary finite-field
counts. It is not an assertion about a typical discriminant.

The coefficients remain shorter than $3n/4$ bits. Factoring the three
coefficients and retaining only shears with at most
$200\mathrm{bitlength}(n)$ distinct prime occurrences gives an actual
constant-admission operation. Its complete mean cost is

$$
\mathrm{poly}(n)+O\left(\mathcal T_A(\lfloor3n/4\rfloor)\right),
$$

where $A$ is a factorer for arbitrary positive integers and
$\mathcal T_A(\ell)$ is its maximum expected complete work on
$\ell$-bit inputs. Every failed shear and coefficient factorization
is included. The operation preserves the same proper ideal class and
any saved private class-root fiber.

The returned representation is deliberately not reduced again. A
consumer must accept that supplied form with its coefficient factor
records. Reducing first restores the original canonical form and
discards this coefficient randomization. No class-halving or conic
solution is acquired by the shear.

## 1. Parent guard and the actual public operation

Let $n\ge256$ be the input bit parameter, let
$m_b=\mathrm{bitlength}(n)$, and fix a primitive canonical reduced
positive form

$$
F(X,Y)=aX^2+bXY+cY^2,\qquad
0\lt a\le c,\qquad |b|\le a,\qquad \gcd(a,b,c)=1.
$$

Require the computable coefficient-size guard

$$
H=\max(a,|b|,c)\le2^{\lfloor5n/8\rfloor}.
$$

Set $L=\lfloor n/128\rfloor$ and $T=2^L$. Choose $t,u$ independently
and exactly uniformly from $\{1,\ldots,T\}$ using $L$ random bits
each, and publish the matrix

$$
M(t,u)=
\begin{pmatrix}1&t\\u&1+ut\end{pmatrix}.
$$

It has determinant one. Substitute
$(X,Y)=(x+ty,ux+(1+ut)y)$ and retain the supplied coefficients

$$
\begin{aligned}
A&=a+bu+cu^2,\\
B&=b+2cu+2tA,\\
C&=c+t(b+2cu)+t^2A.
\end{aligned}
$$

All operations have polynomial bit cost and use no factorization
calls. Each retry below starts from this same canonical parent, with
fresh $t,u$; it does not keep shearing the preceding unreduced output.

The inverse matrix
$\left(\begin{smallmatrix}1+ut&-t\\-u&1\end{smallmatrix}\right)$ has
integer entries. Thus primitivity is preserved, as is the proper
class in any quadratic order. Direct expansion gives

$$
B^2-4AC=b^2-4ac.
$$

This algebra does not require a fundamental discriminant or its
factorization.

## 2. Positivity and the written child bound

For $u\ge1$ and a reduced parent,

$$
b+cu\ge-a+c\ge0,\qquad b+2cu\ge-a+2c\ge a>0.
$$

Hence $A=a+u(b+cu)>0$, $B=b+2cu+2tA>0$, and
$C=c+t(b+2cu)+t^2A>0$. There is no zero coefficient requiring an
interpretation of $\omega(0)$.

The reduced-parent hypothesis is important. For an arbitrary positive
form the middle coefficient can be zero after this shear; definiteness
alone does not imply the displayed positivity.

The actual integer coefficients satisfy

$$
|A|\le3HT^2,\qquad |B|\le9HT^3,\qquad |C|\le7HT^4,
$$

and in particular are bounded by $16HT^4$. For example,
$|b+2cu|\le3HT$, and the stated bounds follow from the three literal
formulas. Consequently

$$
\log_2\max(A,B,C)
\le4+\lfloor5n/8\rfloor+4\lfloor n/128\rfloor
\le4+\frac{21n}{32}.
$$

Each coefficient's bit length is at most $5+21n/32\lt3n/4$ for
$n\ge256$. Thus every optional coefficient-factorization operand has
at most $\lfloor3n/4\rfloor$ bits and is strictly smaller than an
$n$-bit parent integer.

The preceding size guard can be checked on any actual canonical
parent. If an earlier class source only proves height
$n/2+O(n/\log n)$, that bound implies the guard eventually. A fallback
for finitely many failures handles this size issue only; it does not
supply a missing halving algorithm.

For composition with the [all-order class source](all-order-class-source.md),
the guard can be tested before any class sampling. For both multiplier
choices $\nu=1,3$, compute that source's public integers
$J_\nu$ and $S_\nu=\lceil\sqrt{\Delta_\nu}\rceil$, and require

$$
S_\nu J_\nu\le2^{\lfloor5n/8\rfloor}.
$$

Every returned canonical parent then satisfies the required height
bound. The source's uniform $\log J_\nu=o(n)$ estimate makes both
tests pass eventually. Failed initial tests use the existing finite
fallback; the program does not keep resampling classes when all
possible outputs might fail its size guard.

## 3. A local zero bound for every prime

Fix a prime $p$. Reduce the three parent coefficients modulo $p$ and
write

$$
P(U)=a+bU+cU^2.
$$

Primitivity means that $P$ is not the zero polynomial over
$\mathbb F_p$. It therefore has at most two roots. Over
$\mathbb F_p^2$, each of the three shear coefficients has at most
$4p$ zeros:

* For $A=P(u)$ there are at most $2p$ zero pairs.
* For $p\ge5$, at every $u$ with $P(u)\ne0$, the expression
  $B=b+2cu+2tP(u)$ has exactly one zero in $t$.
  At the at most two exceptional $u$ there are at most $p$.
  Thus there are at most $3p$ zero pairs.
* For $C=c+t(b+2cu)+t^2P(u)$ and $P(u)\ne0$, there are at most
  two roots in $t$. The at most two exceptional $u$ contribute at
  most $p$ each, giving at most $4p$ zero pairs.
* For $p=2,3$, the trivial bound $p^2\le4p$ handles every coefficient.
  In particular the middle coefficient is allowed to vanish
  identically modulo two.

These are bounds for each fixed parent, including primes dividing
its discriminant. They do not appeal to distribution of prime
factors of the parent coefficients.

## 4. The integer box, including its residue imbalance

For $p\le T$, any residue class modulo $p$ occurs at most $T/p+1$
times in $\{1,\ldots,T\}$. If $Q$ denotes any one of the three
positive transformed coefficients, the preceding finite-field
bound therefore gives

$$
\begin{aligned}
\Pr(p\mid Q)
&\le\frac{4p}{T^2}\left(\frac Tp+1\right)^2\\
&=\frac4p+\frac8T+\frac{4p}{T^2}
\le\frac4p+\frac{12}{T}.
\end{aligned}
$$

This estimate keeps the complete integer-box error. Summing the
second term over all primes up to $T$ costs at most 12, since
$\pi(T)\le T$.

Primes larger than $T$ have a deterministic bound. If $r$ distinct
such primes divide $Q\ge1$, then $T^r\le Q$. Since
$L=\lfloor n/128\rfloor\ge n/256$ for $n\ge256$,

$$
r\le\frac{\log Q}{\log T}
\le\frac{4+21n/32}{n/256}
=168+\frac{1024}{n}
\le172\le174.
$$

For $Q=1$ the same conclusion is immediate.

## 5. An explicit prime-harmonic estimate

No asymptotic prime-distribution theorem is needed for the mean.
For $T\ge4$ put $\sigma=1+1/\log T$. For every prime $p\le T$,
$p^{\sigma-1}\le e\lt3$. The positive finite Euler product and the
integral bound for its containing Dirichlet series give

$$
\begin{aligned}
\sum_{p\le T}\frac1p
&\le3\sum_{p\le T}p^{-\sigma}\\
&\le3\log\prod_{p\le T}(1-p^{-\sigma})^{-1}\\
&\le3\log\sum_{m\ge1}m^{-\sigma}\\
&\le3\log\left(1+\frac1{\sigma-1}\right)
=3\log(1+\log T).
\end{aligned}
$$

Here the finite Euler product expands into the positive terms whose
prime divisors are at most $T$, so it is bounded by the full series.
Also $1+\log T\le n$ in the present range. Thus

$$
\sum_{p\le T}\frac1p\le3\log n.
$$

Linearity of expectation, the small-prime box estimate and the
deterministic large-prime bound now prove the explicit uniform result

$$
\mathbb E\,\omega(Q)\le12\log n+186
\qquad(Q=A,B,C).
$$

The coefficients can be dependent; the argument does not multiply
their probabilities. The bound concerns distinct prime factors,
with $\omega(1)=0$, rather than prime factors counted with multiplicity.

## 6. A paid cap on all three coefficient supports

Factor $A,B,C$ completely, using a correct complete factorer for
arbitrary integer inputs, with fresh helper coins and no saved-root
input. The records have known positive operands
of fewer than $3n/4$ bits. Let

$$
W=\omega(A)+\omega(B)+\omega(C).
$$

Count a prime occurring in two coefficients twice in $W$. This only
makes the eventual support cap more conservative. Since $m_b\ge9$
and $\log n\le m_b$,

$$
\mathbb EW\le36\log n+558\le98m_b.
$$

Accept the public shear only if $W\le200m_b$. Markov's inequality gives

$$
\Pr(W>200m_b)\le\frac{49}{100},\qquad
\Pr(W\le200m_b)\ge\frac{51}{100}.
$$

All prime records are computed before testing this condition. Their
cost cannot be charged only on the accepted branch.

Conditional on every earlier failed shear, the same fixed-parent
estimate applies to the fresh draw. One trial has conditional mean
cost at most

$$
\mathrm{poly}(n)+3\mathcal T_A(\lfloor3n/4\rfloor).
$$

Summing this bound over reached trials gives fewer than two such
trial costs in expectation. No independence between running time and
the cap event is assumed. If a known prime in one of the public
factor records gives a proper gcd with the original integer, the
algorithm may return that factor immediately.

The cap also supplies a genuine bound when an application enumerates
binary choices at the coefficient primes:

$$
2^W\le2^{200m_b}\le(2n)^{200}.
$$

This statement is on accepted records. The mean bound on $W$ alone
would not justify a polynomial bound for the uncapped expectation
of $2^W$.

## 7. The retained class and private information

Every shear matrix is public, determinant one and invertible over
$\mathbb Z$. Thus the supplied unreduced form represents exactly the
same proper class as the original canonical parent, including in
nonmaximal quadratic orders.

Suppose the parent public class is $Y=I^2$ and its saved private root
$I$ has a specified conditional fiber law. The new matrices depend
only on public input and fresh public coins. The transformed
coefficients, their canonical complete factor records and the cap
event also depend only on that public data. Hence conditioning on
all this new data preserves the original private-root law exactly.
The same private preparation can be retained through every public
retry. No private root is used to choose the shear.

The operation changes a representation of one class; it does not
acquire additional independent classes or class roots. In particular,
the next arithmetic procedure must use the supplied unreduced
coefficients and their records. Any original-discriminant operation,
conic solution or class half required there retains its full cost
and correctness obligation.

The [finite Lean companion](../formalization/Wimmelbilder/RandomShearForm.lean)
proves the actual substitution, discriminant identity, three inverse
coefficient identities, simultaneous-zero equivalence over arbitrary
commutative rings, positivity for a reduced parent, and the common
integer height bound $16HT^4$. The finite-field root counts,
prime-divisor mean, bit-length conversion, capped sampling law,
class interpretation and expected-work conclusions above remain
ordinary mathematical proofs.

## 8. Conditional complete cost with an actual public root reader

The preceding shear and its paid coefficient cap are unconditional.
This section is conditional on an additional arithmetic algorithm,
which is not supplied by the shear or the class source.

Assume there is a reader with the following uniform guarantee. On
every promised square-class input produced by the all-order source
and the accepted public shear, it takes the supplied, possibly
nonreduced form and the complete factor records of its three
coefficients. Each fresh attempt uses only this public input and
independent coins, has polynomial conditional mean work, makes no
additional integer-factorization calls, and returns a verified class
root with probability at least $n^{-B_H}$ for one fixed $B_H$.
The guarantee holds after every previous failed attempt, on every
such input, including arbitrary-order inputs arising recursively.

All original-discriminant arithmetic is included in this reader
hypothesis. Supplying a local square root from the saved private class
would be a different interface. A promise of a verified root or merely
some proper factor is also insufficient for the following partition
argument.

Repeat reader attempts on the same supplied form, with the already
computed records cached. Ignore any factor-only outputs for this
experiment and continue until a verified class root is returned.
The inverse-polynomial root probability gives polynomial mean local
reader work. Crucially, its retries do not repeat the three
coefficient factorizations.

### Completed trials at the same original integer

Strip the known primes two and three, apply exact perfect-power
normalization and the polynomial input classifiers, and keep the
resulting fixed integer $N$ throughout this partition loop. A perfect
power $M^e$ is replaced by $M$, with the multiplicity $e$ stored for
the final answer. The complete cost of this power-base continuation
is explicitly bounded by

$$
P(n)+T(\lceil n/2\rceil+1,r)
$$

for a fixed polynomial $P$, since $e\ge2$. This is absorbed into the
smaller-input term below; it is not a factorer call on newly split
pieces. Removing the known primes and restoring their multiplicities
also takes polynomial work, and only decreases the remaining bit
length and prime count.

Each completed trial prepares a fresh saved private class at this
same $N$, acquires one accepted public shear and its three complete
coefficient records, obtains a verified reader root as above, and
performs the ambiguous-class comparison. Use the executable
unpreempted version of the class source: optional source factor exits
can be ignored and the stipulated source rejection continued.
This prevents a fixed early factor from being substituted for a fresh
random partition. Fresh private classes are used for new comparison
trials; an old private root is not reused after its comparison.

The all-order source proves a ratio-at-most-two law on the entire
class square-root fiber. Every later choice before the comparison
uses public information only, so that ratio bound survives the shear,
coefficient cap and verified reader retries. Its ambiguous-class
partition theorem has equal fibers onto unordered coprime partitions
of $N$. For each fixed pair of distinct prime-power atoms, exactly
half the uniform partitions separate the pair. A ratio-two law
therefore separates that pair with probability at least $1/3$,
conditional on all earlier history.

Maintain a list of pairwise coprime blocks with product $N$, and refine
every block by gcd with each returned partition divisor. Stop when
every block is certified to be a prime power. Exact integer roots
and exact primality tests give these certificates in polynomial work;
the algorithm need not know $r=\omega(N)$. There are no factorer calls
on the newly split blocks.

After $j$ completed trials, a fixed pair of prime-power atoms remains
unseparated with probability at most $(2/3)^j$. A union bound gives
for the stopping time $\tau$,

$$
\Pr(\tau>j)\le
\min\left(1,\binom r2(2/3)^j\right),\qquad
\mathbb E\tau=O(\log(r+1)).
$$

This uses conditional separation, not independence between pairs.
When all pairs have separated, the blocks are precisely prime powers.
Their total written bit length is $O(n)$, so even naive gcd,
certification, copying and multiplicity handling are polynomial per
trial. Inputs with at most one prime divisor are already completed
by preprocessing.

### The actual recursive coefficient distribution

Let $T(m,s)$ bound complete expected work for an $m$-bit integer with
$s$ distinct prime divisors. Suppose the smaller-input induction gives

$$
T(m,s)\le C_1\log(s+1)R(m),
$$

with $R$ nondecreasing. For each coefficient $Q$ in a fresh shear, the
proved estimate holds before the cap is tested:
$\mathbb E\omega(Q)\le12\log n+186$. Condition immediately before
its complete factorer call. Its actual input is fixed, and the
induction hypothesis applies pointwise to that arbitrary integer.
Taking expectations and using Jensen's inequality gives

$$
\begin{aligned}
\mathbb E\,T(\mathrm{bitlength}(Q),\omega(Q))
&\le C_1R(\lceil3n/4\rceil)\,
             \mathbb E\log(\omega(Q)+1)\\
&\le C_1R(\lceil3n/4\rceil)\log(12\log n+187)\\
&=O(1+\log\log(n+3))R(\lceil3n/4\rceil).
\end{aligned}
$$

Operands equal to one are handled directly. No distributional
assumption about recursive integers is used. Sequential coefficient
calls need not be independent.

All three calls on a rejected shear are completed and charged under
this same unconditional fresh-shear bound. Since the cap accepts
with probability at least $51/100$ after every earlier retry, summing
the conditional trial costs multiplies the displayed coefficient-call
bound by less than two. Conditioning on an accepted cap and then
discarding the costs of rejected shears would not justify it.

Source preparation has polynomial conditional mean. The reader
retries add polynomial work but no factorer calls. A completed
partition trial thus has a uniform conditional mean bounded by a
polynomial plus the displayed smaller-input term. Summing over its
$O(\log(r+1))$ mean number of reached trials gives the two-parameter
induction. Choose a sufficiently large finite base range and a
positive constant prefix for $R$. For larger $n$, define the comparison
envelope by the equality

$$
R(n)=(n+2)^B+
 C_2(1+\log\log(n+3))R(\lceil3n/4\rceil),
$$

with sufficiently large fixed $B,C_2\ge1$. This defines a nondecreasing
envelope which majorizes the induction's actual conditional cost.
The three coefficient calls, shear retries and partition
stopping constant are all included in $C_2$. The power-base
continuation also fits this recurrence, because
$\lceil n/2\rceil+1\le\lceil3n/4\rceil$ beyond its finite base range.

The polynomial inverse source admission multiplies only preparation
work before any coefficient call. The polynomial inverse reader-root
probability multiplies only reader work after the three records have
been cached. Only the constant-admission shear cap repeats those
three child calls.

At a coefficient call, the retained source form, saved class, shear
matrix and completed factor records have polynomial bit size. Source
and shear failures can be streamed and discarded, and failed reader
state is discarded between local retries. Archiving and restoring
one parent frame is polynomial work per actual child call; archived
ancestors are not recopied. Thus the recurrence accounts for bit
work and storage handling, rather than unit-cost oracle calls.

The initial source and height guards are computable and pass uniformly
eventually. A deterministic complete fallback handles their finite
base range, and every recursive operand is separately checked to be
smaller than its parent. The all-input source and the reader
hypothesis must apply to the arbitrary coefficient children. A
semiprime-only reader would not close this induction.

### Closing this conditional recurrence

There are $O(\log n)$ size levels. Each multiplicative factor is at
most $C_3(1+\log\log(n+3))$, and every additive term is bounded by a
fixed polynomial in the original $n$. Unrolling therefore gives

$$
\log R(n)=O\bigl(\log n\,[1+\log\log\log(n+16)]\bigr).
$$

The extra $\log(r+1)\le O(\log n)$ is absorbed, giving the conditional
complete bound

$$
T(n,r)=n^{O(1+\log\log\log n)}.
$$

This is a finite-mean, almost-surely terminating argument under the
stated reader hypothesis. The reader remains unacquired. The result
does not prove polynomial factoring or the iterated-logarithm target,
and it does not improve the unconditional complete factoring bound.

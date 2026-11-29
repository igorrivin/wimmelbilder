# Repeated operands in the actual rational-shape calls

Caching exact factor lists is valid, but under the charged cache bounds
below, the fresh rational-shape calls in the reviewed descent almost
never repeat an earlier operand. The bound
below concerns the actual source in §5.1 of the
[multilevel manuscript](https://crypto.sjtu.edu.cn/factoring.pdf), pinned in
the [recursive bootstrap review](recursive-factorization-bootstrap.md).
It also allows a cache populated by other earlier computations.

This is a source-specific occupancy estimate. It does not exclude shared
arithmetic on different integers, batch factoring, a joint relation
sampler, early factor exits, or a different source. It does not change the
complete factoring bound. No numerical experiment or new Lean claim is
used here.

## 1. The actual map from a fresh square to two operands

Let $N$ be odd, and put

$$
 M=\lceil\sqrt{2N}\rceil,
 \qquad G=\mathrm{QR}_N\subseteq(\mathbb Z/N\mathbb Z)^\times.
$$

The source reads a fresh fixed-width private block. Out-of-range draws
fail; nonunits in the admitted range give proper gcd exits. Conditional
on a unit draw, its exposed square $R$ is uniform in $G$, independently
of the entire earlier history. The initialization is padded as in the
source, so it releases no additional root-dependent information.

For this $R$ the program finds a shortest vector of

$$
 \mathcal L_R=\{(u,v)\in\mathbb Z^2:u\equiv Rv\pmod N\},
$$

using a fixed tie and sign rule. The source's bound is
$|u|,|v|<\sqrt{2N}$. It checks the gcd of their common divisor with
$N$ before dividing it out. A proper gcd is an exit; a gcd equal to
$N$ rejects; a unit common divisor permits division. It then rejects
zero coordinates and checks that both coordinates are units modulo
$N$. Thus every pair sent to the two recursive coordinate factorizations
is primitive and satisfies

$$
 0<|u|,|v|\le M,\qquad
 \gcd(uv,N)=1,\qquad u\equiv Rv\pmod N.
$$

The map from $R$ to this pair, or to failure, is public and deterministic.
Only these properties are needed below. In particular, no distribution
of shortest-vector lengths or of individual coordinates is assumed.

For a fixed signed pair with $v$ a unit, the congruence determines
$R=uv^{-1}\pmod N$ uniquely. Consequently, for every positive integer
$z$, at most $4M$ values of $R$ can produce $|u|=z$: there are two
signs for $u$ and at most $2M$ nonzero signed values of $v$. The same
bound holds for $|v|=z$. Failures and factor exits only remove pairs
from these counts.

## 2. An adaptively populated cache from earlier work

Fix the history immediately before a fresh private block. Let
$\mathcal C$ be the set of positive integer operands whose exact factor
lists are already cached, and let

$$
 K=|\mathcal C\cap[1,M]|.
$$

The cache can depend arbitrarily on earlier public results, failed
searches and completed recursive calls. It cannot depend on this new
private block. A union bound over its actual entries gives

$$
 \Pr\bigl[\{|u|,|v|\}\cap\mathcal C\ne\varnothing
       \text{ at this shape call}\mid\text{past, unit draw}\bigr]
 \le \min\{1,8MK/|G|\}.
$$

The same upper bound holds without conditioning on a unit draw, since
the raw probability of reaching that branch is at most one. There is no
conditioning on passing the later shape-prime or descent tests.

For at most $S_0$ raw private blocks, let $K_i$ be the relevant cache
size before block $i$, and put it equal to zero if that block is not
reached. If $H_{\rm old}$ counts blocks with such a hit, the tower
property gives the exact useful bound

$$
 \mathbb E H_{\rm old}
 \le \frac{8M}{|G|}\,
             \mathbb E\sum_{i=1}^{S_0}K_i.
$$

In particular a deterministic ceiling $K_i\le K_0$ gives
$\Pr(H_{\rm old}>0)\le8MS_0K_0/|G|$. A uniform bound
$\mathbb E K_i\le\overline K$ gives the same statement with
$K_0$ replaced by $\overline K$. These formulas allow adaptive stopping
and variable actual cache sizes; no independence between old cache
entries is needed. One must not condition the estimate on a future
event that the completed cache was small.

## 3. Entries created while factoring the first coordinate

The first coordinate itself becomes available before the second is
factored. A direct same-attempt equality $|u|=|v|$ forces $R=1$ or
$R=-1$, and therefore has conditional probability at most $2/|G|$.
Primitivity in fact makes both absolute coordinates one in this case.

There is a separate issue if the cache also records auxiliary operands
generated inside the first coordinate's recursive factorization. They
need not divide that coordinate, so equality of the two top operands
does not cover this case.

The source's call interface makes a precise extension possible. Once
the first absolute coordinate $a$ is given, its complete factorer uses
that input, the preceding public cache, and fresh internal coins; it is
not given the current $R$ or the other coordinate. The order of the two
top calls is fixed. For each possible $1\le a\le M$, let
$\mathcal C_a^{\rm new}$ be the additional positive operands at most
$M$ which this call would cache, excluding the top operand $a$ itself.
Suppose, conditional on the earlier history, that

$$
 \sup_{1\le a\le M}\mathbb E|\mathcal C_a^{\rm new}|
       \le K_{\rm new}.
$$

This can be a deterministic entry cap or a bound by the paid expected
work of the recursive factorer. It is not a factorization oracle.
Couple its fresh tapes for every hypothetical input $a$ independently
of the new private square. For any resulting tapes, an entry $b$ in
$\mathcal C_a^{\rm new}$ allows at most four signed pairs $(u,v)$
with $(|u|,|v|)=(a,b)$, and each pair determines at most one $R$.
Summing first over $a$, then averaging the tapes, gives

$$
 \Pr\bigl[|v|\in\mathcal C_{|u|}^{\rm new}
        \mid\text{past, unit draw}\bigr]
       \le \frac{4M K_{\rm new}}{|G|}.
$$

Thus, if the bounds in Sections 2 and 3 are uniform over the reached
histories, all three kinds of cache hit have total probability at most

$$
 \frac{8MS_0\overline K+4MS_0K_{\rm new}+2S_0}{|G|}.
$$

The extension does require the stated input-only recursive-call
interface. A helper allowed to inspect the current $R$ or $v$ can
deliberately insert $|v|$ and does not satisfy it. Similarly, a
data-dependent choice of which coordinate to factor first must be
analyzed separately. The basic preexisting-cache bound in Section 2
does not require this additional interface.

## 4. Consequence on the current complete cost scale

For odd $N$, the kernel of squaring on its unit group has size
$2^{\omega(N)}$, so

$$
 |G|=\varphi(N)/2^{\omega(N)}.
$$

On the source's rough-input branch all primes dividing $N$ exceed
$B$. Hence

$$
 \omega(N)\le\frac{\log N}{\log B},\qquad
 \frac{\varphi(N)}N
   \ge1-\frac{\omega(N)}B=1-o(1).
$$

With $\Lambda=(\log N)^{1/3}(\log\log N)^{2/3}$ and the actual
$\log B\asymp\Lambda$, this yields $|G|=N^{1-o(1)}$.
The retuned shape-attempt cap is $\exp(O(\Lambda))$. A cache with
$\exp(O(\Lambda))$ entries, or that many entries in the expectation
used above, therefore satisfies

$$
 \Pr(\text{any cached shape-operand hit in the epoch})
                         \le N^{-1/2+o(1)}.
$$

The same conclusion includes the recursive-operand extension when
$K_{\rm new}=\exp(O(\Lambda))$. The already acquired complete
factorer on inputs at most $M$ has such an expected-work envelope;
each new recorded operand requires at least one paid operation.
For an uncapped whole cache, its expected size must likewise be
charged by the expected completed work. The displayed estimate does
not posit a deterministic bound for an unbounded recursive run.

For a distinct semiprime $N=pq$ with $p,q\ge5$, the same conclusion
needs no rough-prime assumption at all. In that case
$|G|=\varphi(N)/4\ge6N/35$, since the smallest distinct allowed
primes are five and seven. The finite bound above is then directly
$O((S_0\overline K+S_0K_{\rm new}+S_0)/\sqrt N)$.

This concerns the fresh coordinate-factorization attempts, before the
rare prescribed-prime shape test. Selecting only successful shapes
and then applying the same uniform-$R$ calculation would be invalid.
Raw range failures and gcd exits are not filled for free, and a run
which exits early can only make fewer cache queries.

The source already permits relation reuse and counts occurrences in
its work bounds. Exact repeated operands cannot explain a large
reduction of its rational-coordinate call count under this source.
This does not show that each such factor call must take its upper-bound
time, nor that distinct operands cannot be processed jointly. A useful
tensor construction would have to share arithmetic across these
different operands, or acquire the fixed-field rational-and-algebraic
relation condition jointly; memoization alone supplies neither.

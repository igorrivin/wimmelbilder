# Many prime-coordinate representations of one retained square

For a distinct odd semiprime $N$ and any requested $m\ge1$, a
source-or-factor algorithm acquires one private root $h$ and $m$
distinct ordered pairs of known primes

$$
 (u_j,v_j)\in(N/2,N)^2,\qquad u_j\ne v_j,\qquad
 h^2=R=u_j/v_j\pmod N.
$$

Its expected bit work is polynomial in $n=\mathrm{bitlength}(N)$
and the requested output count $m$. Conditional on the complete
public transcript, $h$ is uniform on all four roots of $R$.
The later coordinate choices use only $R$, never the saved $h$.
No coordinate factorization, root extraction, prime enumeration or
prime-residue equidistribution theorem is used.

This supplies many public coordinate alternatives for the same saved
seed. It supplies one private direction, not $m$ directions. The new
source law favors squares with many prime-coordinate representations;
that bias is the reason repeated coordinate acquisition has a proved
polynomial cost. There is no assertion that an arbitrary externally
supplied square has this acquisition cost.

## 1. Finite guards and the prime pool

Preprocess even inputs, prime inputs and prime squares as in the
[prime-coordinate source](prime-coordinate-private-source.md).
On the remaining branch assume $N=pq$ with distinct odd primes;
the algorithm does not know them. Require

$$
                      N\ge2^{200},\qquad N\ge512mn^2.
$$

Below the first threshold, complete trial division is a charged
fixed finite fallback. If the second guard fails, trial division
uses fewer than $23n\sqrt m$ candidate divisors, since
$\sqrt{512}<23$. This is polynomial work in $(n,m)$, including
the integer division costs. Thus the statement covers every
requested output count, rather than assuming an eventual guard.

Let

$$
 \mathcal P=\{\ell\text{ prime}:N/2<\ell<N\},
 \qquad S=|\mathcal P|,
 \qquad I=(N-1)/2.
$$

The interval has exactly $I$ integer members. Every prime in it is
a unit modulo $N$, because each prime divisor of this odd composite
is at most $N/3$. The
[already proved interval estimate](full-size-prime-seed-source.md#1-finite-guards-and-polynomially-charged-fallback)
gives

$$
                         S\ge N/(8n),\qquad S\ge8.
$$

The set $\mathcal P$ and its size are proof objects, not inputs
or an enumerated base. The algorithm draws interval integers and
uses exact polynomial-time primality tests.

For a unit square $R\ne1\pmod N$, define

$$
 \mathcal C_R=
 \{(u,v)\in\mathcal P^2:u\ne v,\ u\equiv Rv\pmod N\},
 \qquad n_R=|\mathcal C_R|.
$$

The values $n_R$ are not computed. For each $v$, the canonical
residue $u=[Rv]_N$ is unique, so $n_R\le S$. Also different
representations have different denominators and different
numerators. Numerators can equal denominators of other pairs;
no unnecessary cross-pair disjointness is imposed.

Partition $\mathcal P$ into its four square classes modulo $N$.
If the class populations are $S_a$, then

$$
 Z:=\sum_{R\in\mathrm{QR}_N\setminus\{1\}}n_R
     =\sum_a S_a(S_a-1)
     \ge S^2/4-S\ge S^2/8.
$$

This is a Cauchy--Schwarz count, independent of any assertion about
the individual prime classes. There are at most $\varphi(N)/4$
values with $n_R>0$.

## 2. The initial seed is sampled through a complete pair

One initial proposal draws independently

$$
 v\text{ uniformly from the interval integers},\qquad
 h\text{ uniformly from }\{1,\ldots,N-1\}.
$$

Compute $u=[vh^2]_N$. Accept precisely when $u,v\in\mathcal P$
and $u\ne v$. Otherwise draw both values afresh. On acceptance,
retain $h$ privately, publish $(u,v)$ and $R=u/v$, and regard this
as the first representation. The inverse of $v$ is acquired by
extended Euclid. Accepted $h$ is automatically a unit: a nonunit
$h$ would make $u$ a nonunit, whereas every prime in $\mathcal P$
is a unit.

For the exact reference law, do not preempt this procedure with a
gcd of a rejected private proposal. Such factor exits may be added
later by coupling, but then pure-source probabilities are replaced
by source-or-factor statements.

Each ordered pair in $\mathcal C_R$ has exactly four equally
likely private preimages. Therefore the initial success probability
is

$$
 \frac{4Z}{I(N-1)}
   \ge\frac{S^2}{(N-1)^2}
   \ge\frac1{64n^2}.
$$

Every failed primality test and rejected proposal is paid. The
initial acquisition has polynomial expected work and its exact
returned square law is

$$
                         \Pr(R=r)=\frac{n_r}{Z}.
$$

Conditional on $R=r$, the first pair is uniform on $\mathcal C_r$.
This is different from choosing a square uniformly and assuming
that it has many representations.

An elementary cancellation already explains the benefit. Given
this $R$, a fresh uniform interval denominator produces a prime
representation with probability $n_R/I$. Its conditional mean
waiting time is $I/n_R$. Averaging under the actual initial law
gives

$$
 \mathbb E[I/n_R]
     =\frac{I\,\#\{r:n_r>0\}}Z
     \le\frac{I\varphi(N)}{4Z}
     \le\frac{N^2}{S^2}
     \le64n^2.
$$

Thus repeated representations with replacement are already acquired
at polynomial total mean cost. The capped construction below
also guarantees that the requested representations are distinct.

## 3. A constant-mass set of useful squares

For the analysis only, put

$$
                         T=\frac{S^2}{4\varphi(N)}.
$$

Call $R$ good when $n_R\ge T$. Under the initial returned law,

$$
 \Pr(n_R<T)
   =\frac1Z\sum_{n_r<T}n_r
   \le\frac{T\varphi(N)}{4Z}
   =\frac{S^2}{16Z}\le\frac12.
$$

The algorithm neither recognizes this event nor computes
$\varphi(N)$. Its probability concerns the actual sampled square.
The finite guard implies

$$
              m\le\frac{N}{512n^2}
                  \le\frac{S^2}{8\varphi(N)}=T/2.
$$

Suppose a good square has already returned $j<m$ distinct pairs.
Draw a fresh uniform integer $v'$ from the interval and put
$u'=[Rv']_N$. Accept the new representation precisely when both
numbers are prime and its denominator has not been used. There
are exactly $n_R-j$ successful denominator values. Hence at
every reached history for this fixed good $R$,

$$
 \Pr(\text{new pair})
    =\frac{n_R-j}{I}
    \ge\frac{T}{2I}
    =\frac{S^2}{8\varphi(N)I}
    \ge\frac1{256n^2}.
$$

Distinct denominators suffice because multiplication by $R$ is a
permutation modulo $N$. The primality and repetition tests use
only public data.

## 4. The actual capped epoch and complete work

Set

$$
 \ell_m=\mathrm{bitlength}(2m),\qquad
                       L=512n^2\ell_m.
$$

An epoch first acquires the initial pair and its saved root by
Section 2. It then requests $m-1$ further distinct representations,
using at most $L$ fresh interval proposals for each row. If any
row times out, discard the epoch and start with a fresh initial
pair and fresh private root. Otherwise return all $m$ pairs and
the one saved root.

For a good square and every reached row, timeout probability is
at most

$$
 \left(1-\frac1{256n^2}\right)^L
       \le e^{-2\ell_m}<2^{-\ell_m}<\frac1{2m}.
$$

A conditional union bound over the at most $m-1$ rows shows that
they all complete with probability at least $1/2$. Since the
initial square is good with probability at least $1/2$, a whole
epoch returns the requested source with probability at least $1/4$.
For $m=1$ the additional loop is empty and this lower bound remains
valid.

Let $P(n)$ bound exact primality tests, modular arithmetic and the
mean bit cost of an exact uniform interval draw. The initial phase
costs $O(n^2P(n))$ in expectation. The remaining phase has at most
$(m-1)L$ proposals. Even a list scan for repeated denominators
costs only $O(mn)$ per proposal. Thus one epoch has unconditional
mean work

$$
 O\!\left(n^2P(n)+mn^2\log(2m)\bigl(P(n)+mn\bigr)\right).
$$

Uniform interval sampling may use padded rejection with its
constant expected overhead; no deterministic raw-bit time cap is
claimed. All numbers in the source have $O(n)$ bits apart from
counters and the written list. The constant epoch success bound
multiplies the displayed mean by at most four. This argument needs
no independence between an epoch's duration and its outcome.
The finite fallbacks in Section 1 complete the polynomial
source-or-factor guarantee.

## 5. Exact public and private laws

For a fixed $R$ and fixed previous distinct pairs, each eligible
next denominator has the same proposal probability. Conditional
on returning a pair within its cap, the row is exactly uniform
on the remaining representations. Its completion probability
depends only on $n_R-j$, not on the identities of previous pairs.
Consequently, conditional on a fixed $R$ and completion, the
entire ordered list is uniform among the $m$ distinct ordered
representations from $\mathcal C_R$.

The terminal square law has its actual extra bias. If

$$
 C_m(t)=\prod_{j=1}^{m-1}
       \left(1-\left(1-\frac{t-j}{I}\right)^L\right)
       \quad(t\ge m),
$$

and $C_m(t)=0$ for $t<m$, its weights are proportional to
$n_R C_m(n_R)$. For $m=1$, use the empty product $C_1(t)=1$
on the nonempty representation sets. No uniform terminal-square
law or independence of the returned pairs is asserted.

The saved-root law is simpler and stronger. Every test in the
initial phase depends on $h$ only through $h^2$, and every later
test depends only on $R$ and fresh public proposals. Replacing
an accepted $h$ by any of the other three roots changes no public
data, rejection history or completion event, and has the same
initial proposal mass. Therefore the saved $h$ is uniform on
its complete four-element fiber conditional on the entire public
transcript. Fresh complete invocations give the corresponding
product-fiber law for distinct retained seeds. Public selection
among their coordinate alternatives does not spend a relative-sign
direction.

## 6. What this can replace

The [original short-coordinate source](prime-coordinate-private-source.md)
acquires one prime pair for a fresh square by two-dimensional
lattice reduction. The source here instead acquires many prime
pairs for each fresh square, and every later pair is obtained by
public modular arithmetic and primality tests. Recursive
factorization of alternative coordinates is unnecessary.

This is useful when a later point or field construction benefits
from a choice of parent labels for the same saved seed. All pairs
have the literal same image $u_j/v_j=R$ and known prime
factorizations. The enlarged point constructions can accept these
full-size parent labels, with their own stated guards and costs.
Repeated rows still carry the same original seed incidence; they
cannot be counted as independent retained-root directions.

There is also a size mismatch with the old complete descent.
These primes lie above $N/2$, whereas its original top point box
has rational values bounded by $MV_0=N^{O(1/d)}$ in the retained
degree range. The present source cannot be substituted into that
box or its old conditional field law without a separate change and
cost proof. The one-point planted smooth-value sampler changes a
new field's law at one supplied point; it does not make all these
coordinate alternatives smooth in one shared field, or convert an
odd-degree field into a quadratic one.

Thus the proved gain is polynomial expected acquisition of many
factored coordinate alternatives while retaining the same private
fiber. Useful field admission, a nonzero pooled seed parity and
any improvement to the complete factoring bound remain separate
arithmetic requirements. The
[finite Lean companion](representation-reuse-formalization.md)
checks the actual fiber weights, reciprocal-cost cancellation,
good-set mass and distinct-proposal count. The source and
expected-work interpretation above remain ordinary proofs.

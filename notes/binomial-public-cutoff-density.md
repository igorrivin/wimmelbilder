# A constant-density public cutoff law

The [boundary-binomial reduction](binomial-boundary-factor-reduction.md) factors a distinct odd semiprime from a public list of exact scalar contractions. Here a single random public cutoff already has a uniformly positive chance of giving a proper factor. The success probability is proved arithmetically; the remaining hypothesis is the joint mean cost of acquiring the scalar under this specific public law. No numerical computation or polynomial scalar evaluator is asserted.

Let $N=pq$ with distinct odd primes $p<q$, let $n$ be its bit length, and put $S=\lfloor\sqrt N\rfloor$. For $0\le B\le S$, write

$$
A_N(B)=\sum_{k=1}^{B}(-1)^{k-1}\binom Nk
       =1-(-1)^B\binom{N-1}{B}\pmod N.
$$

Since $p\le S<q$, every such scalar is divisible by $q$. Consequently an exact acquired scalar has gcd either $q$ or $N$ with $N$. Call a cutoff **good** if its gcd is $q$.

## 1. Zero blocks cannot be adjacent

Write $B=pj+r$, with $0\le r<p$. Over $\mathbb F_p$,

$$
(1+T)^{pq-1}=(1+T^p)^{q-1}(1+T)^{p-1}.
$$

Taking the coefficient of $T^B$ and using $\binom{p-1}{r}=(-1)^r\pmod p$ gives

$$
A_N(B)=a_j\pmod p,\qquad
a_j=1-v_j,\qquad
v_j=(-1)^j\binom{q-1}{j}\pmod p.
$$

Here $p$ is odd, so $(-1)^B(-1)^r=(-1)^j$. This is a proof using the unknown prime, not an algorithm that obtains $j=\lfloor B/p\rfloor$ for free.

The integer binomial recurrence implies

$$
(j+1)v_{j+1}=(j+1-q)v_j\pmod p.
$$

If $a_j=a_{j+1}=0$, both $v_j$ and $v_{j+1}$ equal one, forcing $q=0\pmod p$, which is impossible. No inversion of $j+1$ is used, so this argument also applies when $p\mid j+1$. In addition,

$$
a_0=0,\qquad a_1=q\ne0\pmod p.
$$

Thus good/bad cutoff status is constant on each full block of $p$ consecutive indices, the initial block is bad, the next block is good, and two bad blocks cannot be consecutive. This is not monotonicity of the scalar or of its zero set.

## 2. At least one third of a sufficiently long public prefix is good

Let $G$ and $Z$ be the numbers of good and bad cutoffs in $\{1,\ldots,S\}$. The initial bad cutoffs are $1,\ldots,p-1$. Every bad cutoff $B\ge p$ maps injectively to a good cutoff $B-p$: its block cannot be the good block $j=1$, and the preceding block must be good. The image remains in $\{1,\ldots,S\}$, including when the final block is only partially present. Therefore

$$
Z\le p-1+G,\qquad
G\ge\frac{S-p+1}{2}.
$$

If $S\ge2p$, the entire good block $\{p,\ldots,2p-1\}$ is present,
so $G\ge p$. Combining this with the injection gives
$S\le2G+p-1\le3G-1$, and hence

$$
\boxed{\quad S\ge2p\ \Longrightarrow\ G/S\ge1/3.\quad}
$$

The complementary case is already solved by one endpoint: if $S<2p$, then $p\le S<\min(2p,q)$, so $A_N(S)=q\pmod N$ by the exact thin-band identity.

## 3. One public mixture, one scalar, constant success

Use the following distribution, which does not know either factor:

* With probability $1/4$, choose $B=S$.
* With probability $3/4$, choose $B$ uniformly from $\{1,\ldots,S\}$.

Two fair bits implement these branch probabilities exactly. Acquire the single scalar $1-(-1)^B\binom{N-1}{B}\pmod N$, compute its gcd with $N$, and return only a proper divisor verified by division. If $S<2p$, the first branch alone succeeds with probability $1/4$. Otherwise the second branch succeeds with probability at least $(3/4)(1/3)$. Thus for every fixed promised $N$,

$$
\boxed{\quad \Pr(\text{verified factor from an exact scalar})\ge1/4.\quad}
$$

Exact uniform sampling has a paid short implementation. Put $\ell=\lceil\log_2 S\rceil$, draw $\ell$ fair bits to obtain $R\in\{0,\ldots,2^\ell-1\}$, and repeat until $R<S$, then use $B=R+1$. The expected number of draws is $2^\ell/S<2$ (or exactly one when $S$ is a power of two). Each comparison and stored word has $O(n)$ bits. The mixture coins, rejected draws, square root, gcd and verification all have to be included in the cost ledger. The loop terminates almost surely; it is not a deterministic all-outcome bit cap.

If a bounded sampling transcript is required, use one such draw and treat $R\ge S$ as a failed trial. The uniform branch then has the same successful-cutoff law multiplied by $S/2^\ell>1/2$, or by one in the exact-power case. The full mixture still succeeds with probability at least $1/8$ using at most $2+\ell$ random bits. A padding failure is charged and is not an acquired scalar answer.

## 4. The expected-work target is a joint mean, not a worst cutoff

An evaluator may also return a verified proper factor instead of the
scalar. Such a factor-or-value contract preserves the same cutoff
success bound: every good cutoff still succeeds, and some other cutoffs
may now succeed too. The cost is that of reaching either valid output;
no computation of a scalar after an early factor return is required.

Suppose a fresh trial using the exact-uniform mixture acquires its scalar correctly, with finite mean total charged work $\mu_N$. This includes sampler work, every internal failed or retried computation, readout, gcd and verification. The cost may depend arbitrarily on $B$ and may be correlated with whether its scalar is good. Fresh whole-trial restarts have expected total work

$$
\frac{\mu_N}{\Pr(\text{success})}\le4\mu_N.
$$

For example, if $T_N(B)$ is the conditional mean cost of exact scalar acquisition at $B$, the required mean is bounded by

$$
\mu_N\le\mathrm{poly}(n)
+\frac14 T_N(S)
+\frac{3}{4S}\sum_{B=1}^{S}T_N(B),
$$

with any non-amortized preparation and retained output costs included. This is a mathematical average over exponentially many possible cutoffs, not a request to enumerate them. Rare expensive cutoff profiles are permitted if this actual weighted mean remains polynomial; in particular the endpoint $S$ carries mass at least one quarter and cannot be omitted from the accounting.

To justify the restart identity, the work of trial $i$ is independent of the outcomes of prior fresh trials, even though its own work and success may be correlated. Summing the nonnegative trial costs over the event that each trial is reached gives the geometric series $\mu_N\sum_{i\ge0}(1-\rho_N)^i=\mu_N/\rho_N$. No product of marginal cost and progress means is substituted for a joint bound.

If a proposed scalar procedure can abort, return an unverified residue, or be wrong, the arithmetic cutoff probability alone is insufficient: its actual joint probability of producing a verified proper factor and its full mean work must instead be supplied. Likewise, this theorem does not prove polynomial $\mu_N$ from a short power circuit or a rank-one masked tensor. It removes the separate useful-cutoff probability hypothesis for an exact scalar evaluator, while leaving that evaluator's acquisition cost as the central task.

[BinomialBlockCutoffDensity.lean](../formalization/Wimmelbilder/BinomialBlockCutoffDensity.lean) checks the actual binomial block recurrence and initial values, the absence of adjacent zeros, the positive floor-shift injection and both finite cardinal bounds, culminating in the endpoint-or-density alternative. Its [scope note](binomial-block-cutoff-density-formalization.md) separates these nine checked statements from the ordinary Frobenius identification, semiprime gcd readout, public sampling law and expected-work conclusions here.

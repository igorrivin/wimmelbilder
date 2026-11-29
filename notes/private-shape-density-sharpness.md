# The actual density of the prescribed private shapes

Appendix D.4's dyadic-product bucket can be removed from the
private-shape count. This improves its polynomial prefactor.
The leading loss is different: under the actual uniform-unit
source, counting every accepted narrow-prime shape gives a
matching upper bound of the form

$$
               \log \Pr(\text{shape})^{-1}
                         =2k\log n+O(k).
$$

This statement concerns the prescribed nonfactor shape event.
It is not an upper bound on proper-factor exits, a lower bound
on the work of a general factoring algorithm, or a restriction
on a changed source law.

The reference is Appendix D.4 and Section 5.1 of the pinned
[multilevel manuscript](https://crypto.sjtu.edu.cn/factoring.pdf),
SHA-256
2b534eaf77fb2b9712018879059d8d4667c40c0a4adf2fff90efc22fb356cfc9.
Its prime-supply and good-pool hypotheses are retained. The
[retuned source](rational-character-range-retuning.md) changes
the constants but uses these same initial shapes.

## 1. The actual event and its exact floor bounds

Let $N=pq$ for distinct odd primes and let
$n=\mathrm{bitlength}(N)$, so

$$
                         2^{n-1}\le N<2^n.
$$

For a positive integer $k$, use the source's actual integer rule

$$
 e_0=\left\lfloor\frac{n-5}{2k}\right\rfloor-1,\qquad
 Y=2^{e_0}.
$$

Assume $e_0\ge1$, as holds in the retained asymptotic range.
The exact upper inequality is

$$
 16(2Y)^{2k}
   =2^{4+2k\lfloor(n-5)/(2k)\rfloor}
   \le2^{n-1}\le N.
$$

For the lower inequality, write
$n-5=2kq+r$ with integers $0\le r\le2k-1$. Then

$$
 2ke_0=n-5-r-2k\ge n-4-4k,
$$

and therefore

$$
              Y^{2k}\ge2^{n-4-4k}>
                    \frac{N}{16\cdot16^k}.
$$

Equivalently $Y^k>\sqrt N/(4\cdot4^k)$, exactly the companion
bound used in Appendix D.4. Keeping the integral remainder is
necessary for this constant.

Condition on a fixed public field pool and a uniform private
unit $H$ modulo $N$. The public image $R=H^2$ is uniform on
$\mathrm{QR}_N$, with each image having probability
$4/\varphi(N)$. Section 5.1 computes a canonical shortest
nonzero vector of

$$
 \mathcal L_R=\{(u,v)\in\mathbb Z^2:u\equiv Rv\pmod N\}.
$$

After its stated gcd handling and primitive division, it
accepts a shape when both absolute coordinates are squarefree
products of at most $k$ primes in $(Y,2Y]$. The empty product
is allowed. All retained coordinates and their prime factors
are units modulo $N$.

Write $\mathcal E_{\rm shape}$ for this prescribed shape event
on the nonfactor branch, before the further top searches.
This is the underlying algebraic shape condition, not the
success of the recursive calls used to discover its factors.
Proper gcd exits during private-unit acquisition, coordinate
handling or recursive factoring are additional success events;
none is bounded above by the shape estimates below.

## 2. Count all good prime products, without a bucket

Let $\mathcal J$ be the fixed set of good primes supplied by
the existing pool theorem, all coprime to $N$, and put
$L=|\mathcal J|$. Retain the pinned prime-supply bound

$$
                       L\ge\frac{Y}{10\log Y}.
$$

The following proof only needs $L\ge8k^2$. The reference's
stronger hypothesis $L\ge2k^3\,2^{\omega(N)}=8k^3$ supplies it.

Let $\mathcal S$ contain **all** products of exactly $k$
distinct primes of $\mathcal J$, and put
$S=|\mathcal S|=\binom Lk$. Unique factorization identifies
these products with their prime subsets. There is no need
to select one of the $k$ dyadic intervals occupied by them.

The unit group modulo $N$ has four square classes.
Cauchy--Schwarz therefore gives at least $S^2/4$ ordered
pairs from $\mathcal S^2$ in the same class. For each
$\ell\in\mathcal J$, the number divisible by $\ell$ is
exactly

$$
                 s_\ell=\binom{L-1}{k-1}=\frac{k}{L}S.
$$

The number of ordered pairs sharing any prime is at most

$$
            \sum_{\ell\in\mathcal J}s_\ell^2
                       =\frac{k^2}{L}S^2\le\frac18S^2.
$$

Thus at least $S^2/8$ ordered pairs are coprime and have
square quotient modulo $N$.

Every coordinate in these pairs is at most $(2Y)^k$.
If two quotients agree modulo $N$, their cross-difference
is divisible by $N$ and has absolute value less than
$(2Y)^{2k}\le N/16$. It is zero. Coprime positive fractions
then coincide, so all counted modular quotients are distinct.

For a counted pair $v=(u,v_2)$, its squared Euclidean norm
is at most $2(2Y)^{2k}\le N/8$. Any independent lattice vector
of no greater norm would give a nonzero determinant
divisible by $N$, of absolute value at most $N/8$.
That is impossible. Since the pair is primitive, every
dependent integral vector of no greater nonzero norm is
it or its negative. It is therefore the canonical shortest
vector up to sign. Both signs have the required absolute
coordinates.

The actual acceptance rule has no requirement that the
two products belong to the same dyadic interval. Removing
the bucket changes neither this shortest-vector argument
nor the event being counted.

## 3. The improved lower bound

Let $\mathcal E_{\mathcal J}$ be the counted event with
both coordinates products of exactly $k$ good primes.
Then $\mathcal E_{\mathcal J}\subseteq\mathcal E_{\rm shape}$,
and uniformity of the released square gives

$$
 \Pr(\mathcal E_{\mathcal J})
    \ge\frac4{\varphi(N)}\frac{S^2}{8}
    =\frac{S^2}{2\varphi(N)}
    \ge\frac{S^2}{2N}.
$$

The elementary bound $\binom Lk\ge(L/k)^k$, the retained
prime supply, and Section 1 give

$$
 \begin{aligned}
 \Pr(\mathcal E_{\mathcal J})
 &\ge\frac{Y^{2k}}{2N(10k\log Y)^{2k}}\\
 &>\frac1{32(40k\log Y)^{2k}}.
 \end{aligned}
$$

This reproduces the constant 32 using the exact floor bound.
The reference's selected bucket contributes an extra factor
$k^2$ in the denominator of this last expression.

In particular its conservative displayed probability

$$
                 p_*=\frac1{128k^2(64n)^{2k}}
$$

can be replaced in this counting lemma by

$$
                 p_*^{\,\rm count}
                         =\frac1{128(64n)^{2k}}.
$$

Indeed $k\log Y\le(\log N)/2<n/2$, which leaves more than
the required slack. This is a valid lower-bound improvement
for the same public pool and the same uniform private source.
It does not acquire the good-prime set algorithmically.
The original algorithm already finds shapes without knowing
that set.

All private signs remain untouched: the pool is fixed before
the private unit, and the shape test uses its public square.
The subsequent top-search success estimate and every gcd,
recursive call and failed search still have their existing
costs. No new execution cap or complete ledger is asserted
in this note.

## 4. A matching upper bound for every accepted shape

Let $L_{\rm all}$ be the number of all primes in $(Y,2Y]$,
including any that would be excluded from a retained shape.
Each such prime divides $\binom{2Y}{Y}$. Hence

$$
 L_{\rm all}\log Y
   \le\log\binom{2Y}{Y}
   \le2Y\log2<2Y,
 \qquad
 L_{\rm all}\le\frac{2Y}{\log Y}.
$$

This upper estimate is elementary; it does not use a prime
distribution theorem or enumerate those primes.
The good-prime hypothesis implies $L_{\rm all}\ge3k$.

The number $T$ of positive squarefree products of at most
$k$ primes from this interval, including one, satisfies

$$
 T=\sum_{j=0}^k\binom{L_{\rm all}}j
       \le2\binom{L_{\rm all}}k
       \le2\left(\frac{eL_{\rm all}}k\right)^k.
$$

For the first bound, consecutive terms below the largest
have ratio at most
$k/(L_{\rm all}-k+1)<1/2$. The second is the usual elementary
factorial bound $k!\ge(k/e)^k$.

Every accepted primitive signed shape represents one of at
most $2T^2$ modular fractions $\pm u/v$. Counting extra
nonunits or repeated fractions only enlarges this bound.
Therefore

$$
 \begin{aligned}
 \Pr(\mathcal E_{\rm shape})
 &\le\frac{8T^2}{\varphi(N)}\\
 &\le\frac{32}{\varphi(N)}
           \left(\frac{2eY}{k\log Y}\right)^{2k}\\
 &\le2\frac N{\varphi(N)}
           \left(\frac{e}{k\log Y}\right)^{2k}\\
 &\le\frac92
           \left(\frac{e}{k\log Y}\right)^{2k}.
 \end{aligned}
$$

The third line uses $16(2Y)^{2k}\le N$.
The last uses $N/\varphi(N)\le(3/2)^2$ for an odd semiprime.
The right side may of course be replaced by its minimum
with one.

This counts the algorithm's larger family with at most
$k$ factors, not just the exact-$k$ subset used for the lower bound.
It is an upper bound on the prescribed nonfactor shape
event, not on all ways an attempt can return a factor.

## 5. What the bounds do and do not improve

Together the two estimates give

$$
 2k\log(k\log Y)-2k-\log(9/2)
 \le\log\Pr(\mathcal E_{\rm shape})^{-1}
 \le2k\log(k\log Y)+2k\log40+\log32.
$$

In the actual regime $k=o(n)$, the exact floor rule implies

$$
                   k\log Y=\left(\frac12+o(1)\right)n\log2.
$$

Thus the leading logarithmic density loss is $2k\log n$.
The bucket loss, the binomial estimate and fixed constants
can change only the $O(k)$ remainder. For $k=\kappa d$ in
the reviewed source, this retains the leading
$(2\kappa+o(1))\Lambda_b$ loss. The improved count alone
does not lower its complete leading constant or its
one-third growth exponent.

There is a limited exact statement about sharing.
Take a fixed list of $M$ primitive integer exponent vectors
on independent uniform private units, chosen before those
units or using only independent public coins. Each
corresponding product is itself uniform on the unit group:
Bezout's identity makes the exponent homomorphism surjective.
Its square therefore has the same marginal shape bound.
Without any independence between the products, the chance
that at least one hits the shape family is at most
$M\Pr(\mathcal E_{\rm shape})$. This does not rule out a
new shared computation that processes such a list more
efficiently, or an adaptive construction whose marginals
are no longer uniform.

Two arithmetic changes escape this particular density
bound. One can accept a larger factorization family than
products from a single narrow prime interval, or acquire
a genuinely biased joint source of factored $u,v$ and a
private $H$ with $H^2=u/v\bmod N$ whose full conditional
root fibers are retained. Sampling factored $u,v$ first
does not supply that root. Sampling a uniform root first
and rejecting by the old shape test pays the density
just proved.

The existing [smooth-shell sampler](tilted-smooth-shell-source.md)
acquires a factored marginal at polynomial expected cost,
but not this joint modular-root coupling or the required
common good-parent law. No improvement in those missing
operations, and no lower bound for other factoring
constructions, is inferred here.

The existing
[ClassSquareCancellation core](class-square-cancellation-formalization.md)
proves the actual finite same-square-class count and square-root
fiber cardinalities used here. The CRT specialization to four
classes, subset-incidence calculation, shortest-vector argument,
prime counts and asymptotic probability comparison remain the
ordinary proofs above. No new Lean target or runtime theorem is
claimed by this note.

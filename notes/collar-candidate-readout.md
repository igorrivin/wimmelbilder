# Acquired candidate counts and readout from a collar

The [tangent–secant collars](tangent-secant-fourier-collars.md) permit a
readout that avoids their Fourier grid. Acquire their actual lattice-point
counts by elementary floor sums, then enumerate or sample the candidates.
For the full factor interval this gives a proved useful sampling law,
with all preparation and access costs retained. The resulting
$N^{1/3+o(1)}$ bound improves this collar route's earlier square-root
bound; it is slower than the already established blocked-selector route
and does not improve the best global factoring bound.

The subsequent [adaptive endpoint construction](adaptive-collar-refinement.md)
resolves all collinear candidate sets together. Its area argument gives
$O(N^{1/3}\,\mathrm{poly}(n))$ work without the divisor-growth factor.
The enumeration and sampling results below remain valid for the original
midpoint-tangent collars.

## 1. The acquired list and its physical candidates

Handle even semiprimes and prime squares by the usual polynomial-time
tests. Otherwise let $N=pq$ with distinct odd primes $p<q$, put
$n=\mathrm{bitlength}(N)$ and $T=2^n>N$, and supply
$I\subseteq[2,\lfloor\sqrt N\rfloor]$ and an integer $K\ge1$.
Use the original disjoint **midpoint-tangent** collars; no changed mask
or nesting assertion is needed here.

For each dyadic source band $[A,2A)$ and each of its $K$ rational bins,
write its endpoints as $a<b$ and its midpoint as $c$. Assign exactly
$\lceil a\rceil\le P\le\lceil b\rceil-1$, intersected with $I$ and odd
$P$. Retain $1\le Q<T$ and

$$
             \frac{N(2c-P)}{c^2}\le Q
                    \le\frac{N(a+b-P)}{ab}.
$$

Let $B=O(nK)$ be the number of supplied nonempty-source descriptors,
and let $\mathcal C$ be their disjoint union of integer points. Some
descriptors may contain no integer point. The existing collar proof gives

$$
 (p,q)\in\mathcal C\ \Longleftrightarrow\ p\in I,
 \qquad |PQ-N|\le H:=N/(4K^2)\quad((P,Q)\in\mathcal C).
$$

The first equivalence concerns the original target pair; every retained
pair has positive coordinates. Set $M=|\mathcal C|$. This symbol denotes
the candidate count, not a Fourier modulus.

Oddness is retained by $P=2u+1$. Coordinate-interval cuts preserve a
constant number of facets, and all query data have
$O(n+\log(K+1))$ bits. The following elementary algorithm acquires
their exact counts; the general analytic theta evaluator is not needed.

Write the lower bounds on $Q$ as a maximum of a fixed list of rational
affine functions of $u$, and the upper bounds as a minimum of another
fixed list. Vertical inequalities give integer bounds on $u$. Split
that range at every pairwise line intersection, including lower/upper
crossings; isolate integer ties or use consistent half-open integer
cells. There are only constantly many cells. On each, the active bounds
$L(u),U(u)$ are affine. Discard cells with $L>U$. On all others the
number in row $u$ is the nonnegative integer

$$
        \lfloor U(u)\rfloor-\lceil L(u)\rceil+1
       =\lfloor U(u)\rfloor+\lfloor-L(u)\rfloor+1.
$$

Empty integer rows and equality of real bounds are included. Two affine
floor sums and the cell length therefore give its exact count.

For completeness define
$F(\ell,m,a,b)=\sum_{i=0}^{\ell-1}\lfloor(ai+b)/m\rfloor$,
where $m>0$ and $a,b$ are integers. Return zero at $\ell=0$.
Euclidean division reduces $a=q_am+a_0$, $b=q_bm+b_0$, with
$0\le a_0,b_0<m$, adding
$q_a\ell(\ell-1)/2+q_b\ell$ to the answer. The residual is zero if
$a_0=0$. Otherwise put $y=\lfloor(a_0(\ell-1)+b_0)/m\rfloor$; counting
the levels $1,\ldots,y$ gives

$$
 F(\ell,m,a_0,b_0)
   =\ell y-F(y,a_0,m,m-b_0+a_0-1).
$$

Indeed the $r$th level contains
$\ell-\lceil(mr-b_0)/a_0\rceil$ indices. Moduli follow Euclid's
algorithm, lengths do not increase, and all integer heights stay
polynomial in the input bit length. This proves polynomial bit cost
for the exact count, including signed affine slopes. No factorization,
approximate sign decision or lattice-point oracle is used.

For sampling, construct all $O(nK)$ bins and prepare the retained
descriptor/count list and its prefix sums in
$O(nK\,\mathrm{poly}(n+\log(K+1)))$ bit work, including empty-bin scans.
The source bins are disjoint, so their counts add without duplicated
boundary points. Since $\mathcal C\subseteq[1,T)^2$, every count and
prefix sum has $O(n)$ bits. The deterministic method need not store
this list.

## 2. Deterministic output-sensitive readout on every prefix

Generate the descriptors sequentially and count each piece once.
Within each piece, bisect the
integer coordinate ranges and use the acquired exact count to discard
empty children. Once a unit cell remains, emit its physical pair. Keep
only the current piece and the depth-first stack while visiting its
children. Updating a coordinate bound does not accumulate new facets.

The coordinate ranges have $O(n)$ binary depth in total. At any one
depth, the nonempty nodes have disjoint sets of integer points, so there
are at most as many as the piece's candidate count. Empty children add
at most a constant factor to the number of queries. Over the list, the
number of count queries is therefore

$$
                            O(B+nM).
$$

Every count uses exact integer arithmetic. All node data, stack access
and emitted coordinates have polynomial bit cost. After a piece is
processed, discard it and generate the next. The depth-first stack has
$O(n)$ entries, so working storage is $\mathrm{poly}(n+\log(K+1))$;
neither the complete descriptor list nor the candidate set is stored.
No free random access to a numerical-size table is assumed.

Test each emitted pair for $PQ=N$. Finding one gives the exact original
prefix answer one and a verified factor. Exhausting the list gives
answer zero. This works for every requested prefix, including empty
lists and prefixes without the smaller factor. Its deterministic cost is

$$
                O\bigl((K+M)\,\mathrm{poly}(n+\log(K+1))\bigr).
$$

The enumeration can stop at a verified factor; the displayed bound
charges the entire candidate set if necessary.

## 3. A paid uniform sampler on the full interval

Now take $I=[2,\lfloor\sqrt N\rfloor]$. There is exactly one target
pair $(p,q)$, so the acquired count satisfies $M\ge1$.
An integer rank uniform in $\{1,\ldots,M\}$ selects a uniform physical
candidate. Generate it by drawing $\lceil\log_2M\rceil$ bits and rejecting
values at least $M$, then add one to the accepted value; the expected
number of draws is less than two.
For $M=1$ no random bits are needed.

Within a known piece, a local rank can be unranked using $O(n)$ exact
coordinate-cut counts: compare with the left child's count, then either
keep the rank or subtract that count and take the right child. This
constructs the actual point with that rank. Each coordinate bit, count
and subtraction is charged. The success probability of one uniform
candidate is exactly $1/M$ when success means $PQ=N$; a separate verified
gcd test could only increase it.

For a strict sequential bit-machine implementation, do not give each
draw free indexed access to the prefix table. Instead draw a batch of
$M$ independent uniform ranks, sort them by sequential merges, and
merge-scan the stored prefix counts once. While the current descriptor
is retained, unrank each assigned rank and verify its point. Repeated
ranks may be processed separately; this still satisfies the bound.

Rank generation has expected $O(Mn)$ bit cost, including rejections.
Sorting, the sequential scan, all unranking queries and verification
cost $O((B+M)\,\mathrm{poly}(n+\log(K+1)))$. Counts and descriptors are
retained from preparation rather than reacquired at each draw. The
batch succeeds with probability

$$
                  1-(1-1/M)^M\ge1-e^{-1}.
$$

Fresh batches therefore give almost-sure termination and expected total
work $O((K+M)\,\mathrm{poly}(n+\log(K+1)))$, including preparation,
sorting, rescanning the table, rejected ranks and unsuccessful batches.
Every returned factor is verified. Cost and success within a batch need
not be independent. The saved preparation is fixed; all fresh batches
have the same law for this fixed $N$.

This sampler is stated for the full interval with its guaranteed target.
A failed batch does not certify a zero count on an arbitrary prefix.
The deterministic enumeration in §2 supplies that readout instead.

## 4. A self-contained bound on the actual candidate count

Write $\tau(m)$ for the number of positive divisors of $m$. The defect
bound gives the exact upper bound

$$
 M\le\sum_{|d|\le\lfloor H\rfloor}\tau(N+d)
 \le(2\lfloor H\rfloor+1)\max_{1\le m\le2N}\tau(m).
$$

All $N+d$ are positive, since $H\le N/4$. Every candidate is one
physical divisor pair of its actual product, so no collision or
independence assumption enters this estimate.

For completeness, fix any $\varepsilon>0$. In the prime factorization
$m=\prod_r r^{e_r}$, split primes at $R_\varepsilon=2^{2/\varepsilon}$.
For primes at least this threshold,

$$
                  e_r+1\le2^{e_r}\le r^{\varepsilon e_r/2}.
$$

There are only a fixed finite number $c_\varepsilon$ of smaller primes,
and every exponent is at most $\log_2m$. Hence

$$
 \tau(m)\le m^{\varepsilon/2}
                   (1+\log_2m)^{c_\varepsilon}
          \le C_\varepsilon m^\varepsilon.
$$

The final constant is finite because a fixed power of a logarithm is
bounded by a fixed positive power of $m$, after enlarging the constant
for the finite initial range. This is a proof estimate; the algorithm
does not factor any of the neighboring integers or compute this bound.
It uses the exact acquired $M$.

Consequently, for each fixed $\varepsilon>0$,

$$
 M\le C_\varepsilon(2N)^\varepsilon
                         \left(1+\frac{N}{2K^2}\right).
$$

Choose the public integer $K=\lceil N^{1/3}\rceil$, computed by integer
root search. Both the deterministic full-interval enumeration and the
batched sampler then have respectively worst-case and expected work
$N^{1/3+o(1)}$. The program and the choice of $K$ do not depend on
$\varepsilon$; that parameter only expresses the proved subpolynomial
divisor bound. All input preprocessing is included.

This changes the acquired collar readout from a piece-by-frequency
product to a piece-by-candidate readout. It does not make the candidate
set polynomial in $n$, and it does not beat the numerical $N^{1/4}$
scale already available from the blocked selector. A further improvement
would have to aggregate or eliminate these actual candidates more
cheaply, rather than name their count or reuse an unacquired sampler.

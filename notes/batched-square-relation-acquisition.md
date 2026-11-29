# Batched acquisition of square relations

The [separated-prime-bin density proof](separated-prime-product-density.md)
now sharpens this construction's complete constant from $\sqrt6$ to
$\sqrt{3/2}$. The batch algorithm and fresh-root law below remain the
ones used by that improvement; Sections 4--7 retain the earlier density
derivation for comparison.

The later [sparse-kernel construction](sparse-square-relation-kernel.md)
retains this batch test, collects a whole independent block per trial,
and replaces cubic elimination by quadratic work in the base size.
Its retuned separated bins give complete coefficient $2/\sqrt3$.

For a fixed odd semiprime $N=pq$, $p\ne q$, batching shares the cost of testing fresh square residues for smoothness. It gives a complete expected bit bound

$$
T_{\mathcal F}+\widetilde O\!\left(\mathrm{poly}(n)\left(\frac h{\rho_N}+h^3\right)\right),
\qquad n=\mathrm{bitlength}(N),
$$

where $T_{\mathcal F}$ pays for constructing the base, $h\ge1$ is its number of primes, and $\rho_N$ is the actual acceptance probability on this fixed input. Independent testing by trial division has $h^2/\rho_N$ in place of $h/\rho_N$. The batch construction retains the fresh-root law: each tested dependency succeeds with conditional probability exactly $1/2$.

An elementary full-range parameter choice below gives a complete bound

$$
\exp\!\left((3+o(1))\sqrt{\log N\log\log N}\right).
$$

Composing the same batch engine with the audited classical small-square sampler gives the stronger complete bound

$$
\exp\!\left((\sqrt6+o(1))\sqrt{\log N\log\log N}\right).
$$

This is a classical sharing mechanism and a fully priced consequence of it, not a new best factoring bound. It does not remove smoothness rejection or acquire the proposed tensor-based conditioned sampler. The [Lean companion](batched-smooth-part-formalization.md) checks the actual smooth-part and shared-residue arithmetic. The probability, density and bit-cost arguments below are ordinary proofs; no numerical experiment or implemented batch engine is claimed.

## 1. The actual batch test

First handle even inputs and perfect squares. Let $\mathcal F$ consist of $h\ge1$ distinct primes smaller than $N$. Its construction cost is charged separately. Check their gcds with $N$; a nonunit prime gives a proper divisor immediately. Otherwise every factor-base prime is a unit modulo $N$.

Put

$$
Y=\prod_{\ell\in\mathcal F}\ell,\qquad
k_0=\lceil\log_2 n\rceil.
$$

The product $Y$ has at most $hn$ bits. Generate a batch of $h$ independent uniform units $x_i\bmod N$, and retain their residues

$$
w_i=[x_i^2]_N\in\{1,\ldots,N-1\}.
$$

Uniform units require no supplied factorization: draw uniformly in $[0,N)$, compute the gcd, and reject nonunits. Since $\varphi(N)/N\ge4/9$, this costs a constant expected number of draws. The real algorithm returns a proper gcd when found; an analysis that discards all nonunits only increases its work. Uniform integer draws themselves use binary rejection with constant expected repetitions.

A product tree for the $w_i$, followed by a remainder tree, computes $Y\bmod w_i$ for every index. At each index square this residue $k_0$ times modulo $w_i$ and compute

$$
g_i=\gcd\!\left(w_i,Y^{2^{k_0}}\bmod w_i\right).
$$

This is exactly the largest $\mathcal F$-smooth divisor of $w_i$. Indeed, for a prime $\ell\in\mathcal F$, the exponent of $\ell$ in $Y^{2^{k_0}}$ is $2^{k_0}\ge n$, which is at least its exponent in $w_i<2^n$. For every other prime that exponent is zero. The gcd takes the minimum of these exponents. In particular,

$$
g_i=w_i\quad\Longleftrightarrow\quad w_i\text{ is }\mathcal F\text{-smooth}.
$$

The case $w_i=1$ is accepted with its zero exponent vector. The procedure never constructs the integer $Y^{2^{k_0}}$.

Both the product of the batch residues and $Y$ have $O(hn)$ bits. Fast multiplication and division give the product/remainder trees cost $\widetilde O(hn)$; the $h$ lists of $O(\log n)$ modular squarings and gcds cost $h\,\mathrm{poly}(n)$. Repeated residues cause no difficulty: remainder trees do not require coprime moduli. Trees and their temporary storage are explicitly acquired.

This is the smooth-part construction described in [Bernstein, *Integer factorization*, Section 14.5](https://swc-math.github.io/aws/2006/06BernsteinNotes.pdf). The source supplies fast batch arithmetic, not an assumption about smoothness probabilities. The valuation proof above establishes the exact test used here.

## 2. Processing accepted relations without biasing their roots

Process accepted batch entries in their original index order. Trial division by the factor base now acquires each accepted residue's full exponent vector

$$
w_i=\prod_{j=1}^h\ell_j^{e_{ij}}.
$$

Keep an independent basis of the parity vectors $(e_{ij}\bmod2)$, together with the corresponding **original** roots and full exponent vectors. There are at most $h$ basis rows. An independent new row is retained. A dependent new row has a unique expression as a sum of the retained basis vectors. Use that expression to select a nonempty relation set $S$ containing the new row, and form

$$
X=\prod_{i\in S}x_i\pmod N,
\qquad
E_j=\frac12\sum_{i\in S}e_{ij},
\qquad
Z=\prod_{j=1}^h\ell_j^{E_j}\pmod N.
$$

Then $X^2\equiv Z^2\pmod N$. Compute the gcds of $X-Z$ and $N$ (or also $X+Z$). If neither yields a proper factor, discard the dependent row and retain the old independent basis.

All choices of dependencies use exponent vectors, not the new root representative, its generation time, or any auxiliary sampler data. It is harmless to compute the entire batch in advance: its roots can be exposed to this processing rule one at a time.

Condition on the complete previous history, including old roots and previous failed gcds, and on the new residue $w$. A uniform unit has exactly four equally likely roots over this fixed unit square. The new row appears to the first power in $X$. Thus $X/Z$ is uniform on the four roots of $1$ modulo $N$, regardless of the fixed product contributed by old rows. Two roots are $\pm1$ and yield trivial gcds; the other two yield $p$ or $q$. Hence the conditional success probability is exactly $1/2$.

This argument does not assert fresh symmetry for an arbitrary reuse of old relations after their root-dependent failures. The newly accepted row is essential. It also shows that duplicate square residues are permitted: their fresh root choices remain independent.

The same protocol tolerates controlled bias. Suppose that, conditional on
the full past and each newly accepted residue, the probabilities of its
four roots are positive and their largest-to-smallest ratio is at most
$D$. Pair each of the two bad roots with one of the two good roots.
The bad total weight is at most $D$ times the good total weight, so the
conditional split probability is at least $1/(D+1)$. There are then at
most $h$ independent insertions and an expected at most $D+1$ dependent
trials. This conclusion permits arbitrary past failures; it requires
the stated bound on the fresh conditional law.

This is compatible with positive tensor contraction. For a proposal
weight $q(x)$, let an auxiliary witness $z$ have nonnegative weight
$A(w,z)$, where $w=[x^2]_N$. Summing witnesses gives the marginal
$q(x)\sum_z A(w,z)$. For two roots of the same $w$, the extra factor
is identical, so their probability ratio is unchanged whenever that
factor is positive. Smoothness witnesses, residue-dependent masks and
their shared positive contractions therefore preserve the root law
if the joint distribution is actually sampled. This identity does
not compute the required contraction. Restricting the root itself to
an interval can instead delete some of the four roots; adding a
random global sign alone does not restore the missing pair.

## 3. Total expected bit work

Let

$$
\rho_N=Pr_{x\ \mathrm{uniform\ in}\ (\mathbb Z/N\mathbb Z)^\times}
\bigl([x^2]_N\text{ is }\mathcal F\text{-smooth}\bigr).
$$

This is positive, since the residue $1$ is smooth. At most $h$ accepted rows can enter the independent basis. The conditional success law bounds the expected number of tested dependent rows by two. Thus the expected number of processed accepted relations is at most $h+2$.

Fresh unit draws have independent acceptance events with probability $\rho_N$. Conditional waiting times between accepted rows have mean $1/\rho_N$, even though the later stopping decision uses the roots. Therefore the expected stopping index in the unbatched stream is at most $(h+2)/\rho_N$. Finishing its containing batch adds fewer than $h$ draws. Since a batch has $h$ entries, the expected number of acquired batches is

$$
O(1+1/\rho_N).
$$

This charges every failed smoothness test and all unused entries of the final batch. Batch testing consequently costs $\widetilde O(\mathrm{poly}(n)h/\rho_N)$.

Factoring the processed accepted residues by trial division costs $O(h^2\mathrm{poly}(n))$ in expectation. Incremental dense Gaussian elimination, including dependency coordinates, costs $O(h^3\mathrm{poly}(n))$. Full exponent sums have entries at most $(h+1)n$; compute $Z$ by modular exponentiation and never write the possibly enormous integer product defining its unreduced square root. The roots, exponent vectors, bit matrices and all intermediate arithmetic have charged polynomial bit lengths in $h,n$. Since $h<N$, logarithms of table sizes are also $O(n)$.

Including the factor-base construction cost $T_{\mathcal F}$, the complete bound is

$$
T_{\mathcal F}+
\widetilde O\!\left(\mathrm{poly}(n)
\left(\frac h{\rho_N}+h^3\right)\right).
$$

Without the batch tree, trial-dividing every tested residue incurs $h$ prime tests per draw and yields $h^2/\rho_N$ instead. Batching changes the acquisition cost, not the probability law.

## 4. A uniform density bound from weighted products

Here is a finite inequality that needs no equidistribution hypothesis for smooth quadratic residues. Put

$$
X_0=\lfloor\sqrt{N-1}\rfloor,
\qquad
\mathcal A=\{a\le X_0:a\text{ is }\mathcal F\text{-smooth}\},
\qquad m=|\mathcal A|.
$$

All these integers are units after the factor-base gcd tests. Write $\tau(a)$ for the number of positive divisors of $a$, and set

$$
S=\sum_{a\in\mathcal A}\frac1{\tau(a)},\qquad
S'=\sum_{a\in\mathcal A}\tau(a).
$$

Cauchy--Schwarz and the elementary divisor-sum estimate give

$$
m^2\le SS',\qquad
S'\le\sum_{a\le X_0}\tau(a)
=\sum_{d\le X_0}\lfloor X_0/d\rfloor
\le X_0(1+\log X_0).
$$

Partition $\mathcal A$ by its four square classes in the unit group modulo $N$, and let $S_i$ denote each class's sum. This partition is used only in the proof; the algorithm neither acquires it nor knows $p,q$. Then

$$
\sum_{i=1}^4S_i^2\ge S^2/4.
$$

Every same-class product $ab$ is a quadratic residue, remains smooth, and is strictly below $N$. The total ordered weight assigned to any one product $t$ is at most one, because

$$
\tau(a)\tau(b)\ge\tau(ab),\qquad
\sum_{ab=t}\frac1{\tau(a)\tau(b)}\le1.
$$

Consequently the number of smooth unit square residues below $N$ is at least $m^4/(4S'^2)$. Each has four roots, so

$$
\boxed{\quad
\rho_N\ge
\frac{m^4}{N X_0^2(1+\log X_0)^2}.
\quad}
$$

This is the weighted-product mechanism in [Dixon, *Asymptotically fast factorization of integers*, Lemma 2, pages 258--259](https://pages.cs.wisc.edu/~cs812-1/dixon.pdf), specialized here with a complete finite derivation. Existence of these same-class products is not being used as an unpriced sampler for their square roots.

## 5. An explicit complete subexponential specialization

All logarithms in asymptotic expressions are natural. Let

$$
u=\log N,\qquad t=\sqrt{u\log u}.
$$

Choose an integer

$$
k\sim\frac12\sqrt{u/\log u},\qquad
y=\lfloor X_0^{1/k}\rfloor,
$$

and use all primes at most $y$ as the factor base. These are public parameters. For example, for sufficiently large $n$, the exact choice

$$
k=\max\left(1,
\left\lfloor\sqrt{\left\lfloor
\frac{n}{4\lceil\log_2 n\rceil}\right\rfloor}\right\rfloor\right)
$$

has the required asymptotic. Integer square and $k$th roots construct the parameters with polynomial overhead. A sieve and the factor-base gcd tests cost $y\,\mathrm{poly}(\log y,n)$. A discovered divisor finishes the task. Finite small inputs can be handled by trial division.

Otherwise Section 4 applies. The elementary Chebyshev estimate $\pi(y)\ge c y/\log y$ for all sufficiently large $y$, together with $\pi(y)\le y$, gives

$$
\log y=(1+o(1))t,\qquad \log h=(1+o(1))t.
$$

No prime number theorem with an error term is needed. Products of exactly $k$ factor-base primes, with repetition, are at most $y^k\le X_0$. Unique prime factorization therefore gives

$$
m\ge\binom{h+k-1}{k}\ge\frac{h^k}{k!}.
$$

Since $k\log y=\log X_0+o(1)$ and
$k\log(k\log y)=(1/2+o(1))t$, it follows that

$$
\log m\ge\frac u2-\left(\frac12+o(1)\right)t.
$$

The floor in $y$ loses only $O(k/y)=o(1)$ in $k\log y$; choosing the integer $k$ first avoids a loss of one full factor-base logarithm from rounding a product length. The bound $\log(k!)\le k\log k$ already suffices for the displayed estimate.

The finite density inequality now yields

$$
\rho_N\ge\exp\!\left(-(2+o(1))t\right).
$$

Thus both $h/\rho_N$ and $h^3$ are at most $\exp((3+o(1))t)$. Factor-base preparation, accepted factorization and all polynomial bit overhead fit within the same bound. This proves the complete fixed-input expected bound stated at the start. It improves the constant $3\sqrt2$ in the directly cited 1981 implementation, while remaining weaker than later classical factoring bounds; no historical novelty is claimed.

## 6. What the audited small-square sampler supplies

[Vallée's author-uploaded paper](https://www.researchgate.net/publication/253163661_Generation_of_elements_with_small_modular_squares_and_provably_fast_integer_factoring_algorithms), Theorem 5 and Sections 3.4--3.5, gives a polynomial-time sampler for roots whose centered modular squares have absolute value at most $4N^{2/3}$, with probabilities comparable to uniform by absolute constants. Gentry's own chapter, *The Geometry of Provable Security*, pages 415--416 in [*The LLL Algorithm*](https://www.ionica.nl/wp-content/uploads/2019/04/the-LLL-Algorithms.pdf), explains a perfectly uniform correction: compute the point's proposal probability and reject to a common lower probability. Its expected repetition count is constant. His half-interval root representatives can be completed with an independent random sign. Unit-root fibers are then exactly uniform, so the fresh-relation $1/2$ law is preserved. This is an audited classical sampler, not a newly constructed one here.

The geometric scale is identifiable. With residue half-width $H=4N^{2/3}$ and Farey order $K=N/H$, a drawer centered at $aN/(2q)$ has radius $H/(2q)$. Its lattice lines have horizontal spacing $q$ and vertical spacing $N/q$. The long region between the two parabolas uses line indices between approximately

$$
\frac{4Hq}{N}\quad\hbox{and}\quad\frac{H^2}{4qN}.
$$

For every $q<K$, the upper index is at least

$$
\frac{H^3}{4N^2}=16,
$$

while the lower threshold is at most four. This gives the source's uniform long-region margin; each selected line has an exactly countable union of at most two arithmetic-progression intervals. The algorithm chooses a Farey drawer using continued fractions, then a line through explicit approximate cumulative weights. It does not list all Farey fractions or all lattice lines.

For a proposed $H=N^\alpha$ with $\alpha<2/3$, this margin disappears. In drawers with $q$ comparable to $N/H$, the expected-density reference count is of order $H^3/N^2$, which tends to zero. An integer count cannot remain bounded above and below by positive constant multiples of that quantity. Therefore replacing a local line calculation by our exact polygon counter does not preserve the source's occupied-drawer selection proof at the smaller scale. It would require a new acquired method of selecting and weighting the occupied drawers. This is a specific failed transfer of the displayed construction, not a lower bound for other samplers.

The completed result in this note is paid batching with the unchanged square-root symmetry. Neither the weighted-product existence argument nor the presently acquired partial tensor joins provide a nonrejection sampler conditioned on factor-base smoothness.

## 7. Complete composition at the two-thirds scale

The classical small-square sampler can replace the uniform-unit proposals in Sections 1--3. This is a complete acquisition improvement within that batch construction, with every proposal and all subsequent screening paid. It does not improve the best known classical factoring bound.

Choose the public integers

$$
H=4\lceil\sqrt[3]{N}\rceil^2,
\qquad X_H=\lfloor\sqrt{H-1}\rfloor.
$$

Use the following branch when $2H<N$; the excluded inputs lie below an absolute constant and can be handled by trial division. All roots and comparisons defining these parameters are exact integer operations. The interval $[-H,H)$ has width at least $8N^{2/3}$. Gentry's high-level sampler on page 412 allows this width or larger; its pages 415--416 give the exact-probability correction described in Section 6. The sampler's lattice operations and correction do not require the factors of $N$ or a congruence restriction on its odd prime factors. In particular, the later cryptographic use of specially chosen moduli is not a hypothesis of these sampling operations.

Let $[x^2]^{\mathrm{cen}}_N$ be the representative in $[-(N-1)/2,(N-1)/2]$. Start with the exact uniform law on the half-root representatives

$$
\mathcal R_H^{1/2}
=\{x\in\mathbb Z:0\le x<N/2,\ -H\le[x^2]^{\mathrm{cen}}_N<H\}.
$$

Reject the representative zero, then choose independently and uniformly between $x$ and $N-x$. Rejecting zero costs at most two repetitions in expectation, because both zero and one belong to the half-root set. For odd $N$, every nonzero sign orbit has exactly one half-root representative and has size two. The resulting law is therefore exactly uniform on

$$
\mathcal R_H
=\{x\in\{1,\ldots,N-1\}:-H\le[x^2]^{\mathrm{cen}}_N<H\}.
$$

For the squarefree semiprime under consideration, each residue has at most four roots, including nonunit residues. There are $2H$ integer residue values in the window, so

$$
                         |\mathcal R_H|\le8H.
$$

Write $A_H(N)$ for the expected bit work of one such full-root proposal, including the uniform correction and sign convention. The source construction gives $A_H(N)=\mathrm{poly}(n)$. This notation keeps the proposal work visible in the composition; no unit-conditioned small-square oracle is assumed.

As before, acquire the prime base and test its gcds with $N$ first. For each fresh proposal compute $w=[x^2]^{\mathrm{cen}}_N$. Keep a smoothness candidate only when $1\le w<H$. Negative residues are rejected, and zero is absent after the representative convention because $N$ is squarefree. A nonzero nonunit proposal gives a proper gcd and may terminate the algorithm immediately. For an upper bound we may ignore that exit. No rejection loop to obtain a uniformly random *unit* from the small-square set is needed: every positive base-smooth candidate is already a unit when the base-prime gcd tests have passed.

Let $\rho_H$ be the probability that one full-root proposal has a positive base-smooth square below $H$. Batches still contain $h$ proposals. Their positive candidates form a product/remainder tree with at most $h$ leaves; flags keep rejected proposals out of the accepted-row stream. Thus the original order and the fresh-root conditioning are unchanged. Every accepted residue has all four unit roots in $\mathcal R_H$, with equal probabilities. The expected number of accepted rows remains at most $h+2$.

Charging every proposal in the final batch, and performing only the same accepted-row factorization and linear algebra, gives

$$
\mathbb E T_N
\le T_{\mathcal F}
+\widetilde O\!\left(
\frac{h\bigl(A_H(N)+\mathrm{poly}(n)\bigr)}{\rho_H}
+h^3\mathrm{poly}(n)\right).
$$

The sampler's duration may be correlated with its output. This does not change the bound: the event that a new batch is started depends only on preceding batches, while every new batch has the same expected proposal cost. No root or elapsed-time selection is used inside a batch.

Here is the finite density bound used to price $\rho_H$. Let $m_H$ count the base-smooth positive integers at most $X_H$. The weighted four-square-class proof in Section 4 gives at least

$$
\frac{m_H^4}{4X_H^2(1+\log X_H)^2}
$$

distinct unit quadratic residues that are products of two such integers. Their positive products are at most $X_H^2\le H-1<N$, so none wraps modulo $N$ and all belong to the accepted positive window. Each contributes four roots. Dividing by the bound on $|\mathcal R_H|$ proves

$$
\rho_H\ge
\frac{m_H^4}{8H X_H^2(1+\log X_H)^2}.
$$

The same conclusion up to an absolute factor also follows directly from Vallée's quasi-uniform sampler. Its root-probability ratio is bounded by an absolute constant, so the robust dependency law in Section 2 changes only constant factors in the expected accepted-row count. The exact-uniform version above retains the simpler $1/2$ law.

Finally choose the base with the integer schedule of Section 5, now at the window's bit length:

$$
n_H=\mathrm{bitlength}(H),\qquad
k_H=\max\left(1,\left\lfloor
\sqrt{\frac{n_H}{4\lceil\log_2 n_H\rceil}}\right\rfloor\right),
\qquad y_H=\lfloor X_H^{1/k_H}\rfloor,
\qquad\mathcal F=\{\ell\le y_H:\ell\text{ prime}\}.
$$

The schedule uses $n_H$; the cost of modular arithmetic and sampling remains charged at the original input length $n$. With $v=\log H$ and $t_H=\sqrt{v\log v}$, the same integer-root and Chebyshev estimates give

$$
\log h=(1+o(1))t_H,
\qquad
\log m_H\ge v/2-(1/2+o(1))t_H,
\qquad
\rho_H\ge\exp(-(2+o(1))t_H).
$$

Sieve preparation, the polynomial expected proposal work, and both $h/\rho_H$ and $h^3$ consequently fit within $\exp((3+o(1))t_H)$. Since $\log H=(2/3)\log N+O(1)$,

$$
\mathbb E T_N
\le\exp\!\left((\sqrt6+o(1))
                  \sqrt{\log N\log\log N}\right).
$$

This is a fixed-input expected factoring bound obtained by composing an existing direct small-square sampler with the paid batch test. Rejection by factor-base smoothness remains. No new small-square sampler, smaller-than-two-thirds window, tensor contraction, or Lean runtime theorem is asserted.

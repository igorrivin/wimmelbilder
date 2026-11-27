# A fixed image forest gives independent kernel ratios

The [single-collision pool](image-collision-pool.md) can use every redundant
sample in an equal-image class. Sharing its anchor does not introduce
dependence among the resulting kernel ratios: a change of coordinates proves
their joint independence, conditional on the complete image list.

This yields an exact factor-probability improvement and a bounded expected
readout cost. The small-image premise remains unchanged. The portable code is
[image_collision_forest.py](../code/image_collision_forest.py), with separate
[saved checks](../code/results/image-collision-forest-checks.json). The stable
single-collision implementation is not imported or modified by this code.

## 1. Fix the forest using only the images

Let $\phi:G\to H$ be a homomorphism of finite groups, with kernel $J$ and
image size $K$. Sample $X_1,\ldots,X_m$ independently and uniformly in $G$.
Write $Y_i=\phi(X_i)$, and condition on the entire image tuple.

In each equal-image class, designate its earliest index as anchor. Every
other index in that class is a leaf, joined to that anchor. If $D$ distinct
images occur, this fixes a forest with exactly $r=m-D$ edges. The public
readout order is increasing leaf index. No original unit, ratio, Jacobi
symbol, gcd outcome, or halving result is used to select the forest.

For a class with anchor $a$, use the ratios

$$
                          H_j=X_jX_a^{-1},\qquad j\ne a.
$$

Fix an arbitrary kernel element $h_j$ for each leaf. The anchor can be any
one of the $|J|$ lifts in its specified image fiber, and then
$X_j=h_jX_a$ determines every leaf uniquely. Thus the assignments of the
class's lifts are in bijection with its anchor lift and its kernel-ratio
tuple. This argument does not require commutativity.

Across all $D$ image classes, every prescribed tuple of $m-D$ kernel ratios
has exactly $|J|^D$ lift assignments out of $|J|^m$. Therefore

$$
\Pr((H_j)_j=(h_j)_j\mid(Y_i)_i)=|J|^{-(m-D)}.       \tag{1}
$$

All forest ratios are jointly iid uniform in $J$, conditional on the image
list, even when they share anchors. The anchors themselves remain additional
free coordinates. This proves independence; it is not an assumption about
random graph edges.

The Lean module
[CollisionStar.lean](../formalization/Wimmelbilder/CollisionStar.lean)
checks `collisionStarEquiv`, `collisionStarRatioFiberEquiv`, and
`collision_star_ratio_fiber_card` for a star with an arbitrary index type in
a possibly noncommutative group. These are the algebraic equivalence and
cardinality statements. The iid conditioning, product across image classes,
occupancy probabilities, and expected algorithmic work are ordinary proofs
here, not claims that those probability statements have been formalized.

The entire forest must be fixed before inspecting the ratios. The code does
so, then stops execution at the first checked factor. Early execution stopping
does not change the predeclared set. Identical original samples are retained;
their ratio is the identity, part of the uniform kernel law. Ratios formed
from correlated single-source powers are outside the iid premise.

## 2. Exact success and a nonnegative occupancy recurrence

For $N=pq$ with distinct odd primes, fix a positive even $E$ before the fresh
pool and use $\phi(x)=x^E$ on the unit group. Write

$$
\gcd(E,p-1)=2^\alpha o_p,\qquad
\gcd(E,q-1)=2^\beta o_q,
$$

where $o_p,o_q$ are odd and $\alpha,\beta\ge1$. The probability that
ordinary **halving only** misses on a uniform kernel element is

$$
\gamma=\frac{4^{\min(\alpha,\beta)}+2}{3\,2^{\alpha+\beta}}
          \le\frac12.                              \tag{2}
$$

The implementation first verifies $H_j^E=1$, computes its odd-part power,
and squares to the first identity, with one gcd of the predecessor minus
one when applicable. It does not add a preliminary $\gcd(H_j-1,N)$ test.
Thus (2), including its odd-order misses, is the exact readout law.

Conditional on the images, (1) gives failure probability $\gamma^{m-D}$.
With $S(m,d)$ denoting the number of partitions of $m$ labeled positions
into $d$ nonempty blocks, the exact occupancy distribution is

$$
\Pr(D=d)=\frac{(K)_d S(m,d)}{K^m}.
$$

Consequently the forest failure and success probabilities on unit samples are

$$
F_m=\sum_{d=0}^{\min(m,K)}
       \frac{(K)_dS(m,d)}{K^m}\gamma^{m-d},
\qquad s_m^{\rm forest}=1-F_m.                    \tag{3}
$$

For $m=0$ the empty pool has $F_0=1$. The actual public interface requires
$m\ge1$. Its diagnostic recurrence also handles the empty case.

There is no need to evaluate an alternating formula for Stirling numbers.
If $\gamma=A/B$ in lowest terms, initialize $W_{0,0}=1$, with unavailable
entries zero, and use

$$
W_{j+1,d}=B(K-d+1)W_{j,d-1}+A d W_{j,d}.          \tag{4}
$$

The first term adds a new image and the second reuses an occupied image,
incurring another failure factor $\gamma$. Every integer is nonnegative and

$$
F_m=\frac{\sum_d W_{m,d}}{(KB)^m},\qquad
W_{m,d}=(K)_d S(m,d)A^{m-d}B^d.                   \tag{5}
$$

The code saves this exact integer recurrence and a separate occupancy-count
recurrence. It uses no floating point or subtractive cancellation to compute
$F_m$. Its numerical $m$, coefficient-bit and total-state-bit caps are checked
before DP allocation. The diagnostic parameters $K,\gamma$ require factors
or another supplied justification; the public algorithm does not compute them.

The first two nontrivial cases are

$$
s_2^{\rm forest}=\frac{1-\gamma}{K},\qquad
s_3^{\rm forest}=\frac{(1-\gamma)(3K-2+\gamma)}{K^2}. \tag{6}
$$

The single-collision success at $m=3$ is
$(1-\gamma)(3K-2)/K^2$. The exact forest gain is therefore
$\gamma(1-\gamma)/K^2$. If $K=1$, every image agrees and
$s_m^{\rm forest}=1-\gamma^{m-1}$ for $m\ge1$.

## 3. Cost of stopping after the first factor

Given $r=m-D$ predeclared ratios, their iid readout success probability is
$1-\gamma$. The number of executed readouts is at most $r$, with expectation

$$
\sum_{j=0}^{r-1}\gamma^j=\frac{1-\gamma^r}{1-\gamma}.
$$

Averaging gives the exact identity

$$
\mathbb E[\text{ratio readouts}]
       =\frac{s_m^{\rm forest}}{1-\gamma}\le2.       \tag{7}
$$

All $m$ images are nevertheless acquired first on the all-unit path.
A complete miss executes all $m-D$ readouts. Neither fact is hidden by (7).
At most one inverse is computed for each used star anchor; it is stored in
an index-addressed array, so there is no hash lookup assumption. The number
of inversions is at most both the number of executed ratios and
$\lfloor m/2\rfloor$.

On the same complete unit list, the forest's first ratio is the inverse of
the single-pool ratio, which has the same intrinsic two-depths. Hence the
forest never loses that first halving success. If
$c_m=1-(K)_m/K^m$ is the collision probability, then

$$
(1-\gamma)c_m\le s_m^{\rm forest}\le c_m.          \tag{8}
$$

For positive $c_m$, the ratio of forest to single-collision success is at
most $1/(1-\gamma)\le2$. This bounds the gain for this readout; it is not
a bound on raw nonunit exits or on unrelated acquisition algorithms.

## 4. Public sampling, caps, and bit complexity

The public sampler draws uniformly from $1,\ldots,N-1$, checking each raw
gcd. A proper factor stops immediately. On the all-unit path, it computes
the full pool, sorts by **(image, index)**, constructs every star, and only
then examines ratios. Let $w=(p-1)(q-1)/(N-1)$. Coupling to a virtual list
of $m$ raw draws gives exact probability and expected readout count

$$
\Pr(\text{factor})=1-w^m+w^m s_m^{\rm forest},
\quad
\mathbb E[\text{ratio readouts}]
 =w^m\frac{s_m^{\rm forest}}{1-\gamma}.             \tag{9}
$$

The raw draw law does not condition on an observed completion event. A
resource exit is unresolved, not a completed mathematical miss; the formulas
apply when the announced arithmetic caps permit the whole pool. Fixed seeds
are reproducibility controls. Independent fair randomness is the theorem's
premise; uniform range generation has expected polynomial bit work.

Write $n=\operatorname{bitlength}N$ and
$\ell=\operatorname{bitlength}E$. Worst-case work includes $m$ image powers,
up to $2(m-1)$ ratio/odd-part powers, $(m-1)\ell$ squarings, and at most
$2m-1$ gcds. Sorting uses at most
$m\lceil\log_2m\rceil$ comparisons and moves, followed by linear scans.
The odd part of $E$ is obtained once by low-bit extraction and a right shift,
in $O(\ell)$ bit work. No repeated large-integer division loop is assumed free.

Using schoolbook arithmetic and a conservative cubic Euclid bound, (7)
gives the following safe expected bit cost, including the full image pool:

$$
O\!\left(m\ell n^2+mn^3+
 m\log(m)(n+\log m)+\ell n^2+n^3\right).           \tag{10}
$$

The worst-case ratio work is also explicitly capped. Stored pool, sort
buffers, forest, inverse cache and saved readout records require polynomial
space in $m,n,\ell$. The conservative bit budget in the plan covers the
integer payload, with ordinary container overhead additional. Source and
exponent construction are separate costs.

If a public, polynomial-bit $E$ has a proved polynomial image-size bound
$K\le U$, choosing $m=\lceil\sqrt{2U}\rceil+1$ already gives unit success
greater than $1/4$ by (8) and the birthday bound from the single-pool note.
Fresh attempts therefore yield a polynomial expected-time factor finder on
that promise class. The same statement permits old-history-dependent filters
when the bounds hold conditionally before each fresh pool.

The forest improves the readout's constant, not the image-size premise.
For $E=N-1$ there is still no general polynomial bound on $K$. The existing
fixed-$E$ local-hit method already handles polynomial $K$; no new general
factorability class or acquisition-density theorem is claimed here.

## 5. Exact bounded verification

Run:

```sh
python3 code/image_collision_forest.py check
python3 code/image_collision_forest.py run 15 2 4 --seed 1
```

The eight diagnostic unit models enumerate 36,432 tuples. All 374 image
tuples and all 1,884 joint kernel-ratio tuple fibers satisfy the exact count
$|J|^D$ from (1). They also check (3), the first-ratio comparison, and the
expected-readout identity (7).

| $N$ | $E$ | $m$ | $K$ | single-collision success | forest success |
|---:|---:|---:|---:|---:|---:|
| 15 | 2 | 4 | 2 | $1/2$ | $49/64$ |
| 15 | 8 | 4 | 1 | $3/4$ | $63/64$ |
| 21 | 2 | 3 | 3 | $7/18$ | $5/12$ |
| 35 | 2 | 3 | 6 | $2/9$ | $11/48$ |
| 55 | 6 | 2 | 10 | $1/20$ | $1/20$ |
| 77 | 10 | 2 | 3 | $1/6$ | $1/6$ |
| 65 | 12 | 2 | 1 | $5/8$ | $5/8$ |
| 91 | 6 | 2 | 2 | $1/4$ | $1/4$ |

Another 3,144 raw tuples check the actual sampler's factor and readout laws.
A 210-case DP grid checks the recurrence against independently generated
partition counts, including $\gamma=0,1$ and the exact $m=2,3$ formulas.
Those endpoint values are diagnostic controls, not additional even-exponent
semiprime halving claims.

The scripted $N=15,E=2$ pool $[2,13,7]$ has one image class. Its first ratio
is $-1$ and misses; its second ratio is $11$ and yields factor $5$. Only one
anchor inverse is computed. A separate two-star control exercises a second
cached anchor. Other controls retain repeated original samples, all-miss
forests, no collisions, a single sample, and a raw factor.

All twelve predeclared random seeds are retained: six raw factors, five
kernel-halving factors, and one complete forest miss. Five preflight cap
records perform no modular work. No large benchmark or general probability
inference is made from these finite controls.

# Acquiring mixture weights for strongly centered coefficient fibers

The [dense-fiber sampler](affine-coefficient-fiber-sampling.md) can
also acquire the weights between a supplied family of fibers under
a stronger uniform center bound. Their integer cardinalities are
within fixed factors of one common convex-body volume. A polynomial
relative-count estimator and rejection sampling then approximate the
uniform law on their union with constant expected rejection overhead.
The target family and its exact uniform sampler remain inputs.

All polynomial bounds below include inverse accuracy. This is not an
exact sampler, a bound polynomial in the logarithm of inverse error,
or a way to acquire compatible targets from their individual marginals.
No previous common-field distribution estimate is transferred without
charging the new total variation error.

## 1. Exact cardinality comparison

Let $\mathcal T$ be a finite nonempty set of distinct target vectors.
For each $t\in\mathcal T$, suppose the complete integer fiber is acquired
as

$$
 \mathcal F_t=\{c_t+Bz:z\in\mathbb Z^r,\quad
                              \|c_t+Bz\|_\infty\le H\}.
$$

Here $B\in\mathbb Z^{D\times r}$ is the same full-column-rank basis
of the entire integer kernel for every target, and $c_t$ is an actual
integral particular solution. Assume $r\ge1$. Distinct target vectors
are required to have disjoint coefficient fibers, as happens when
the target is the value of a fixed evaluation map.

Put

$$
 \rho=\frac12\max_i\sum_j|B_{ij}|,\qquad
 K_0=\{u\in\mathbb R^r:\|Bu\|_\infty\le H\},\qquad
 V_0=\mathrm{vol}_r(K_0).
$$

For every target acquire a rational $z_t^*$ such that

$$
 \rho\le\frac{H}{16r},\qquad
 c_t^*=c_t+Bz_t^*,\qquad
 \|c_t^*\|_\infty\le\frac{H}{16r}.
$$

The basis and all centers have polynomial binary descriptions.
The following comparison is exact, without a sampling theorem:

$$
       \frac78V_0\le N_t:=|\mathcal F_t|<\frac87V_0.
$$

To prove it, let $U_t$ be the union of the half-open unit cubes
centered at the admissible integer kernel coordinates $z$. These
cubes have disjoint interiors, so $\mathrm{vol}(U_t)=N_t$.
Writing $a_t=\|c_t^*\|_\infty$, rounding changes each coefficient
by at most $\rho$. Therefore, up to boundaries of measure zero,

$$
 z_t^*+\left(1-\frac{a_t+\rho}{H}\right)K_0
       \subseteq U_t
       \subseteq
 z_t^*+\left(1+\frac{a_t+\rho}{H}\right)K_0.
$$

For the first inclusion, round a point in the smaller body to
an integer $z$ and use
$\|c_t+Bz\|_\infty\le a_t+(H-a_t-\rho)+\rho=H$.
For the second, every point in a valid cube has
$\|B(x-z_t^*)\|_\infty\le H+a_t+\rho$.
Since $(a_t+\rho)/H\le1/(8r)$, taking volumes gives

$$
 \left(1-\frac1{8r}\right)^rV_0
 \le N_t\le
 \left(1+\frac1{8r}\right)^rV_0.
$$

Bernoulli's inequality gives the lower factor $7/8$. The upper
factor is at most $e^{1/8}<8/7$, because
$\log(8/7)=\int_7^8 dx/x>1/8$.
Full column rank makes $K_0$ bounded and full dimensional, so
$0<V_0<\infty$. The same guards also give an actual admissible
integer point by rounding $z_t^*$.

The case $r=0$ needs no volume operation: every consistent fiber
has exactly one point, tested directly.

## 2. A relative-count estimator with paid accuracy

Fix a target and let

$$
 K_t^+=\{x:\|c_t+Bx\|_\infty\le H+\rho\},\qquad
 V_t^+=\mathrm{vol}_r(K_t^+).
$$

Every valid integer cell is wholly contained in $K_t^+$.
Consequently a cell obtained by rounding a uniform continuous point
in this body passes the exact coefficient test with probability

$$
                         q_t=N_t/V_t^+.
$$

The previous sampler's hypotheses hold, since its center condition
was only $\|c_t^*\|_\infty\le H/4$. Its contraction argument gives
$q_t\ge5/6$.

Use exactly the finite volume algorithm and cell sampler acquired
in [the dense-fiber proof, Section 3](affine-coefficient-fiber-sampling.md#3-a-finite-implementation-using-rational-volume-estimates).
In particular the pre-rejection cell sampler has a distribution
within any requested inverse-polynomial total variation error of
the ideal rounded law. It always returns a finite integer cell
label. No continuous random-real oracle is used.

For $0<\eta,\beta\le1/4$, estimate $V_t^+$ to relative error
$\eta/8$, with failure probability at most $\beta/2$.
Independently obtain

$$
       L\ge \frac{128}{\eta^2}\log\frac4\beta
$$

fresh pre-rejection cell samples, each with total variation error
at most $\eta/16$. Let $\widehat q_t$ be the proportion passing
the exact coefficient test. Hoeffding's inequality shows, except
with probability $\beta/2$, that
$|\widehat q_t-q_t|\le\eta/8$: its two contributions are the
$\eta/16$ sampling bias and the $\eta/16$ empirical error.
The samples use independent fresh coins; no assertion about
independent arithmetic targets is involved.

Set $\widehat N_t=\widehat V_t^+\widehat q_t$, treating an
invalid or nonpositive volume output as zero. With probability at
least $1-\beta$,

$$
                  (1-\eta)N_t\le\widehat N_t\le(1+\eta)N_t.
$$

Indeed the relative error in $\widehat q_t$ is at most
$3\eta/20$ because $q_t\ge5/6$; multiplying it by the
$\eta/8$ volume estimate has relative error less than $\eta$.
All tests, estimates and the final product use finite rational
arithmetic. Their expected work is polynomial in the input encoding,
$1/\eta$ and $\log(1/\beta)$, using the amplified rational-volume
algorithm. This is an approximation to a count, not an exact
enumeration or a claim that a tiny relative error is free.

The external ingredient is the same primary rational-polytope volume
theorem already checked in the linked proof:
[Lovász--Simonovits, Sections 0(b) and 4](https://faculty.washington.edu/harin/LS1.pdf).
Every positive-volume body here has the acquired rational inner and
outer ball bounds required there. Zero-volume cut children are
detected by rational linear programming.

## 3. Approximate union-conditioned sampling

Assume an exact uniform sampler for $\mathcal T$ is already acquired.
For every sampled target it must provide its compatible particular
solution and strong center in polynomial expected work, with uniform
polynomial bounds on their encodings. The target sampler's work is
included below; no enumeration of $\mathcal T$ is required.

Given $0<\varepsilon\le1/4$, put
$\eta=\beta=\varepsilon/256$ and
$\delta=\varepsilon/64$. Repeat the following entire trial with
fresh public coins:

1. Draw $t$ uniformly from $\mathcal T$.
2. Estimate $V_0$ to relative error $\eta$ and failure probability
   $\beta$, and acquire $\widehat N_t$ as in Section 2.
3. If the volume output is nonpositive, reject. Otherwise accept
   this target with the exact rational probability
   $\min\{1,\widehat N_t/(2\widehat V_0)\}$.
4. On acceptance, invoke the approximate uniform sampler for
   $\mathcal F_t$ with total variation error at most $\delta$,
   using fresh coins, and return its always-valid coefficient vector.

Volume and count estimates are refreshed after every rejection.
Thus an unusually poor one-time estimate is not retained through
an unbounded sequence of later trials. The common volume need not
be recomputed in an optimized implementation, but any such change
must preserve its own cost and error guarantees.

For the ideal trial, the target acceptance probability would be

$$
              a_t=\frac{N_t}{2V_0},\qquad
              \frac7{16}\le a_t<\frac47.
$$

The ideal successful output gives the same mass
$1/(2|\mathcal T|V_0)$ to every point of the disjoint union.
Its normalized law is therefore exactly uniform on that union.

On the event that both actual estimates are accurate, clipping
does not occur and the acceptance probability differs from $a_t$
by at most $2\eta$. Including their failure events, its expectation
differs by at most $2\eta+2\beta$, uniformly in $t$.
The actual trial accepts with probability greater than $1/4$.
There are fewer than four trials on average, and all unsuccessful
estimates and target draws are charged.

For completeness, compare the successful-output subprobability
measures of one ideal and one actual trial. Their $\ell^1$
distance is at most

$$
                    E=2\eta+2\beta+2\delta=3\varepsilon/64.
$$

The first two terms control target acceptance, and the last term
controls the conditional fiber law. The actual successful mass is
at least $7/16-2\eta-2\beta>1/4$. Normalizing changes total
variation by at most $4E<\varepsilon$. Repeating independent
whole trials gives exactly that normalized actual law.

The result is supported on the exact union and lies within
$\varepsilon$ of its uniform distribution. Expected work is
polynomial in the expanded input and $1/\varepsilon$, in addition
to the charged uniform-target acquisition work.

If the original public coefficient law is uniform on a common
integer box, and each coefficient vector determines its target
uniquely, this is precisely an approximation to that original law
conditioned on its target lying in $\mathcal T$ (and on any common
linear constraints already built into the fibers).
Additional nonlinear admission gates require their own acceptance
and error analysis.

## 4. Source-specific center and multiplier guards

For $1\le m<d$ supplied distinct primitive projective points with
slopes $0<a_i/b_i\le11/12$ separated by at least $\sigma>0$,
the acquired kernel has $r=d-m$. The same Lagrange argument
in the dense-fiber proof gives the stronger center when each
normalized residual is at most

$$
 \frac{H}{T_{\rm strong}},\qquad
 T_{\rm strong}=16r\,m(2/\sigma)^{m-1}.
$$

The sum of the absolute coefficients of each Lagrange basis
polynomial is at most $(2/\sigma)^{m-1}$, so every interpolant
coefficient is at most $H/(16r)$. Place the interpolant in the
last $m$ correction coefficients and solve for its rational kernel
coordinates. This is an actual center acquisition, not a volume
oracle premise.

The source's previous offset estimate remains sufficient after
replacing its cap parameter by $T_{\rm strong}$: require
$T_{\rm strong}\le E^4$ and the correspondingly smaller target caps.
For polynomially separated slopes and $m\le d$,
$\log T_{\rm strong}=O(d\log d)$, whereas
$\log E^4=4d^2m_b\log2$. The earlier mesh guard is unchanged.
Thus the stronger center is compatible with the previously stated
small-box range. It does not cure the growing-point mesh issue in
the top boxes or acquire compatible targets there.

The first application fixes the source multiplier $w$.
Uniformly mixing separate fixed-$w$ outputs does not generally
give the required multiplier law. To include $w$, acquire the
complete joint integer kernel and apply the same theorem to its
actual rectangular box. More generally, for a fixed rational box
center $o$ and positive row halfwidths $H_i$, replace the two guards
by

$$
 \frac12\sum_j|B_{ij}|\le\frac{H_i}{16r},\qquad
 |c_{t,i}^*-o_i|\le\frac{H_i}{16r}\quad\text{for every }i.
$$

Use $K_0=\{u:|(Bu)_i|\le H_i\ \forall i\}$ and the expanded
row widths $H_i+\frac12\sum_j|B_{ij}|$. The same inclusions,
volume estimates and rejection proof apply literally.
The multiplier width may be the restrictive row; it is tested,
not inferred from the much larger coefficient width.

This closes the fiber-cardinality weighting step only for a supplied
strongly centered compatible target family. Exact uniform target
acquisition, sufficient useful atoms in one field and their private
seed incidence remain separate. All randomness used here is public
conditional on released seed squares, so the conditional private
root fibers remain exact even though the public field law is
approximate. Any use of a rare public event must still pay an
appropriately smaller total variation error.

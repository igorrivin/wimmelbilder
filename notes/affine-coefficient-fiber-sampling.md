# Approximate sampling in a dense affine coefficient fiber

The exact [two-point construction](planted-two-smooth-values.md) uses a
triangular sampler. Its constant-probability proof does not extend
automatically to a growing number of points. There is a different,
acquired operation for a supplied affine fiber with a verified central
real point and a sufficiently fine integer kernel. It gives approximate
uniformity, with all errors and work charged. It supplies neither the
smooth targets nor their compatibility or frequency.

## 1. A finite fiber and two checkable guards

Suppose integer linear algebra has acquired

$$
 \mathcal F=\{c^{(0)}+Bz:z\in\mathbb Z^r,
                  \|c^{(0)}+Bz\|_\infty\le H\},
 \qquad B\in\mathbb Z^{D\times r},
$$

where $B$ has full column rank. It must be a basis of the complete
integer kernel, not merely a finite-index sublattice. Integer normal
form tests feasibility and acquires such a basis with polynomial binary
cost in the supplied linear system. The case $r=0$ is a direct test of
the unique coefficient vector, so assume $r\ge1$.

Compute

$$
             \rho=\frac12\max_i\sum_{j=1}^r|B_{ij}|.
$$

Require the two explicit guards

$$
 H\ge16r\rho,\qquad
 \exists z_*\in\mathbb Q^r:
                  \|c^{(0)}+Bz_*\|_\infty\le H/4.
$$

The second condition is a rational linear-feasibility problem. It is
tested and a rational solution is acquired. Small individual target
values do not imply it: interpolation can magnify them. If either guard
fails, the operation makes no sampling claim.

Define the full-dimensional bounded rational polytope

$$
 K^+=\{x\in\mathbb R^r:
                  \|c^{(0)}+Bx\|_\infty\le H+\rho\}.
$$

For each $z\in\mathbb Z^r$, use its half-open unit cube
$C_z=z+[-1/2,1/2)^r$. If $c^{(0)}+Bz\in\mathcal F$, then

$$
                    C_z\subseteq K^+.
$$

Indeed moving by at most $1/2$ in each kernel coordinate changes every
coefficient by at most $\rho$. Thus every acceptable rounding cell has
exactly the same volume, namely one.

## 2. Constant acceptance from a genuine interior point

Write $c_*=c^{(0)}+Bz_*$ and set

$$
 \eta=\frac{2\rho}{3H/4+\rho},\qquad
 K^- =z_*+(1-\eta)(K^+-z_*).
$$

For $x\in K^-$ the coefficient norm is at most

$$
 (1-\eta)(H+\rho)+\eta H/4=H-\rho.
$$

Coordinatewise rounding of $x$ therefore belongs to $\mathcal F$.
The first guard gives $\eta\le1/(6r)$. Consequently

$$
 \frac{\mathrm{vol}(K^-)}{\mathrm{vol}(K^+)}
       =(1-\eta)^r\ge1-r\eta\ge5/6.
$$

An ideal uniform continuous draw from $K^+$, followed by rounding and
the exact coefficient-bound test, succeeds with probability at least
$5/6$. By the full-cell containment, its accepted integer output is exactly uniform on
$\mathcal F$. In particular the guards prove that $\mathcal F$ is
nonempty; this is not an additional integer-feasibility premise.

For clarity, this continuous description is a reduction, not a
unit-cost real-number implementation. The next section gives a finite
random-bit implementation that avoids claiming total-variation
closeness between a discrete output and a continuous distribution.

## 3. A finite implementation using rational volume estimates

The only external randomized primitive used here is the classical
relative-volume approximation algorithm for bounded, full-dimensional
rational polytopes. Its cost is polynomial in the dimension, rational
encoding and ball-bound lengths, the reciprocal relative error, and
the logarithm of the inverse failure probability. The
[Lovász--Simonovits primary paper](https://faculty.washington.edu/harin/LS1.pdf)
specifies well-guaranteed weak separation in Section 0(b), proves the
volume algorithm in Section 4, and treats finite-precision arithmetic
in the numerical-error part of that section. We use this volume result,
not an oracle for uniformly sampling arbitrary integer points.

All hypotheses of that primitive can be acquired here. A nonsingular
$r$-row minor $B_I$ gives the explicit bound

$$
 \|x-z_*\|_\infty
 \le \|B_I^{-1}\|_\infty(5H/4+\rho)\qquad(x\in K^+).
$$

The inverse and its binary length are computed exactly. The central
point also gives an inner Euclidean ball of rational radius at least
$3H/(8\rho)$. Choose an integer $U$ of polynomial binary length with
$K^+\subseteq[-U-1/2,U+1/2]^r$.

Partition this box into its integer-centered unit cells by recursive
binary cuts at half-integers. Split each coordinate's consecutive
integer-index interval into two parts until a single cell remains.
Every path uses at most

$$
                       L=r\lceil\log_2(2U+1)\rceil
$$

cuts. No list of its $(2U+1)^r$ cells is constructed.

At a cut, estimate the two child volumes and choose the child with
probability proportional to its estimated volume. These estimates are
finite rational outputs; the resulting rational branch probability is
sampled by integer rejection, with its binary cost charged. A child of zero
volume is recognized exactly by rational linear programming and given
weight zero. For a positive-volume child, an inner ball is acquired by
maximizing a common rational inequality slack. Such a linear program
has a positive rational optimum of polynomial encoding length.
The inherited outer box and this ball supply the volume algorithm's
guarantees even for a thin child. The new inequalities have only
half-integer endpoints of $O(\log U)$ bits.

For requested output error $0<\varepsilon\le1/4$, use relative error
$\varepsilon/(64L)$ and failure probability
$\varepsilon/(64L)$ for each nonzero child-volume estimate. Confidence
amplification uses independent runs and a median. A failed estimate
can be clamped to any positive rational weight; it is included in
the error analysis. If precisely one child has positive volume, choose
it without a random estimate.

On successful estimates the chosen branch probability differs from
the exact volume ratio by at most twice their relative-error bound.
There are at most $2L$ estimates. Sequential coupling and a union bound
therefore put the selected-cell distribution within $\varepsilon/8$
in total variation of the ideal cell-volume distribution. This
argument conditions on the actual reached history; it needs no
independence between the successive child polytopes.

Return the selected cell's integer center only when its coefficient
vector passes the exact bound. Its acceptance probability is at least
$5/6-\varepsilon/8>3/4$. Repeat the entire finite trial after rejection.
Conditioning changes total variation by at most

$$
       \frac{2(\varepsilon/8)}{5/6-\varepsilon/8}<\varepsilon.
$$

Thus the output is supported entirely on $\mathcal F$ and is within
$\varepsilon$ of its uniform distribution. The expected binary work
is polynomial in the complete input length, $D,r$, and
$1/\varepsilon$. This statement deliberately does not replace
$1/\varepsilon$ by $\log(1/\varepsilon)$. Requesting exponentially
small error can have an exponential cost under this implementation.

All accepted outputs satisfy the exact equations. Only their
probabilities are approximate. For a sequence of adapted uses,
history-uniform errors $\varepsilon_j$ can be charged by
$\sum_j\varepsilon_j$; there is no automatic preservation of an
exponentially small source probability under a fixed additive error.

## 4. The actual homogeneous coefficient kernel

Fix the source multiplier $w$ and supply primitive points
$P_i=(a_i,b_i)$, with nonzero $b_i$, pairwise distinct rational slopes
$a_i/b_i$, and compatible prescribed values.
The resulting conditions on the degree-$(d-1)$ correction $R_c$ are
integer linear equations. With $m<d$ points, the complete integer
kernel consists of multiples of

$$
                  L(X,Y)=\prod_{i=1}^{m}(b_iX-a_iY).
$$

Each primitive linear factor divides a vanishing form over
$\mathbb Q$; distinctness and Gauss's lemma give integral divisibility
by their product. Shifts of $L$ give an explicit basis with
$r=d-m$ columns. Its row sums satisfy

$$
                 2\rho\le\prod_{i=1}^{m}(|a_i|+|b_i|).
$$

Hence a sufficient mesh guard is
$H\ge8(d-m)\prod_i(|a_i|+|b_i|)$, together with the separately
verified central linear program. These are finite integer/rational
tests. They contain no Vandermonde acceptance factor. Under them,
the sampler's degree dependence is polynomial, even when $m$ grows.

For the retained positive point boxes $a_i,b_i\le V$, the product bound is at most
$(2V)^m$. If $\log_2V\le A d m_b$ for a fixed constant $A$, the
source bound $H\ge2^{4d^2m_b}$ makes the mesh guard hold eventually
for $m\le d/(A+1)$. This allows a growing number of points in
sufficiently small boxes, conditional on compatibility and the
central linear-program guard.

The top boxes have $\log_2V=\Theta(d^2m_b)$. For points all in one
such denominator band, the constant coefficient of every kernel form
is a multiple of $\prod_i b_i$. Any full integer kernel basis
therefore has a row with absolute sum at least $\prod_i|b_i|$.
The present dense-mesh criterion cannot then be inferred for an
unbounded $m$ merely from the original
$\log H=O(d^2m_b)$. This is a limitation of this sufficient sampling
criterion, not a lower bound for every integer-fiber algorithm.

If $m=d$, the coefficient vector is unique over $\mathbb Q$ and is
checked directly for integrality and the box bound. More equations
are handled by exact consistency tests; no positive-dimensional
sampling theorem is needed for a zero-dimensional fiber.

## 5. Acquiring the center from separated slopes

There is a direct source-specific alternative to the central linear
program. Write $n=d-1$ and suppose

$$
 0<\rho_i=a_i/b_i\le11/12,\qquad
 |\rho_i-\rho_j|\ge\sigma>0\quad(i\ne j),\qquad 1\le m\le d.
$$

For the fixed compatible multiplier, let the required normalized
correction values be

$$
 y_i=\frac{\xi_i}{b_i^n},\qquad
 \xi_i=\frac{v_i-F_0(P_i)-2w\widehat F(P_i)}{2G(P_i)}.
$$

Set $T=4m(2/\sigma)^{m-1}$ and test $|y_i|\le H/T$.
The exact rational Lagrange polynomial

$$
 p(Z)=\sum_{i=1}^{m}y_i
                  \prod_{j\ne i}\frac{Z-\rho_j}{\rho_i-\rho_j}
$$

has degree less than $m$. The coefficient $\ell^1$ norm of each
Lagrange basis polynomial is at most
$(1+11/12)^{m-1}/\sigma^{m-1}\le(2/\sigma)^{m-1}$.
Every coefficient of $p$ consequently has absolute value at most
$H/4$. Put these coefficients into the last $m$ correction
coordinates, in the order making

$$
       R_{c_*}(a_i,b_i)/b_i^n=p(\rho_i)=y_i.
$$

All other coordinates are zero. This constructs the required central
rational coefficient vector. Since it and the acquired integer
particular solution have the same evaluations, their difference lies
in the rational span of the complete kernel basis. A nonsingular
minor recovers the actual $z_*$ with
$c_*=c^{(0)}+Bz_*$. Products of $m$ supplied rational differences
have polynomial binary length, so this construction has polynomial
expanded-input cost. It does not assume an integer interpolant.

The retained source has enough slack for this smaller target cap.
Write $A_i=\widehat F(P_i)$, $f_i=F_0(P_i)$ and $G_i=G(P_i)$.
Its actual point-box estimates, including the original binary
correction vector, give

$$
 \frac{|A_i|}{|G_i|b_i^n}\le12d(d+1)2^d,\qquad
 \frac{|R_{c^{\rm bin}}(P_i)|}{b_i^n}\le12.
$$

For $W\ge1$ and $d\ge3$ these imply

$$
 \frac{|f_i|+4W|A_i|}{|G_i|b_i^n}
 \le72W d(d+1)2^d.
$$

The executed window
$H=2^{d+20}d^{10}WE^4$, $E=2^{d^2m_b}$, therefore implies

$$
             |f_i|+4W|A_i|
                  \le H|G_i|b_i^n/E^4.
$$

Thus the two tested conditions

$$
            T\le E^4,\qquad |v_i|\le H|G_i|b_i^n/T
$$

ensure $|y_i|\le H/T$ uniformly for every compatible
$W<w\le2W$. For any fixed $A>0$, polynomial separation
$\sigma\ge d^{-A}$ and $m\le d$ give
$\log T=O_A(d\log d)$, whereas $\log E^4=4d^2m_b\log2$;
the first condition holds for sufficiently large retained inputs.
For finite inputs it is checked exactly.

This removes the center-feasibility gap for these supplied separated
points and smaller targets. It leaves the independent mesh guard
unchanged. It also does not supply compatible factored targets or a
frequency for the point configuration. Any smooth-shell sampling
conditions after shrinking the cap must still be checked.

## 6. Multiplier and source-law boundaries

Section 4 fixes an acquired compatible multiplier. It does not draw a
multiplier uniformly and then assert that its bounded coefficient
fiber has the correct weight. For several prescribed values, the
allowed multiplier classes and their fiber sizes must still be
acquired. Selecting a multiplier with the wrong weights changes the
joint field law.

Likewise this theorem samples a fixed target vector. Drawing target
vectors uniformly and then sampling each fiber uniformly generally
does not reproduce the original field law conditioned on their union:
that law weights targets by their integer fiber cardinalities.
Such target-weight acquisition is not included here.

The same geometric proof works directly for a supplied full integer
kernel in the joint variables $(w,c)$ and its actual rectangular
window: subtract its rational midpoint, use each row's half-width $H_i$, and verify a center within
$H_i/4$, and require $\rho_i\le H_i/(16r)$ in every row, where
$\rho_i=\frac12\sum_j|B_{ij}|$. Binary subdivision and volume
estimation are unchanged. This supplies an alternative when those
joint guards are actually verified; it does not assume they hold.

No smooth-value generator, separated-point acquisition, multiplier
compatibility frequency, incoming-ideal admission, shared relation
rank, or old common-pool comparison is proved here. The exact
two-point theorem remains separate. Every operation in the present
sampler is public, so the original conditional private-root fibers
remain exact even though the public coefficient distribution is only
approximately uniform. A complete factoring-cost improvement would
still need an admissible source whose paid probabilities survive the
chosen approximation error.

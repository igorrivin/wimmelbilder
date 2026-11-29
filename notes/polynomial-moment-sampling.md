# Acquired polynomial moment sampling

This working note constructs two exact samplers from acquired polynomial
moments. The first minimizes squared polynomial mass subject to value
one at product defect zero. The second is a public multivariate leverage
sampler: for every candidate point simultaneously, it loses at most the
feature rank compared with the best squared polynomial of the selected
degree. Neither construction is supplied the factors.

Both samplers have polynomial per-draw cost in the full binary input and
the numerical degree. A separate elementary estimate shows that the
defect-only minimizer still has large normalization on the current
coarse collars. That estimate does not cover the full multivariate
sampler, rational-function weights, or additional factor-producing exits.

## 1. Input and acquired weighted counts

Let $N=pq$ be a distinct odd semiprime and $T=2^n>N$, where $n$ is
its bit length. Let $S$ be the physical integer candidates in a supplied
rational polygon, or a supplied polynomial-size disjoint union of such
polygons, with

$$
       2\le P\le\lfloor\sqrt N\rfloor,\quad P\text{ odd},
                         \quad 1\le Q<T.
$$

Disjointness is on the actual integer points; half-open source ownership
is sufficient. There is at most one target pair $(p,q)$ in $S$.
Let $L$ include the entire binary description, $N$ and the binary box
bound $T$. A public integer $D\ge1$ is a numerical cost parameter.

The variable-degree mixed-floor construction in
[algebraic collar leaf search](algebraic-collar-leaf-search.md)
acquires every planar moment of total degree at most $k$ with
$\mathrm{poly}(L,k)$ bit work. It has one Euclidean recursion on a
vector of $O(k^2)$ floor moments; it does not enumerate the polygon's
integer points. Adding a source or cofactor cut preserves this input
class. Summing the answers over a disjoint list is paid in its total
description length.

Consequently, for an explicitly acquired integer polynomial $W(P,Q)$
of polynomial degree and coefficient height, the sum of $W$ on every
coordinate-prefix restriction is computable in polynomial bit work.
When $W\ge0$ on $S$ and its total $Z>0$, these sums give an exact
weighted sampler. Draw a uniform integer rank in $\{0,\ldots,Z-1\}$,
then bisect the source and cofactor ranges, using the acquired left
mass to choose the next half and update the rank. After $O(n)$ cuts,
the returned point has probability $W(P,Q)/Z$. Zero-mass branches are
never followed. Rejection from the least power of two at least $Z$
uses fewer than two rank draws in expectation; $Z=1$ needs no random
bits. This charges every weighted query, bit draw and branch decision.

## 2. Acquire the optimal defect-polynomial weight

Write $d(P,Q)=PQ-N$, let $e=(1,0,\ldots,0)^{\mathsf T}$, and acquire
the integer matrix

$$
 B_{rs}=\sum_{S}d(P,Q)^{r+s},\qquad 0\le r,s\le D.
$$

Expanding these powers needs planar moments only through degree $4D$.
Every entry has $O((D+1)n)$ bits. For a rational vector $c$, let
$F_c(X)=\sum_{r=0}^D c_rX^r$. The actual identity

$$
                    c^{\mathsf T}Bc=\sum_S F_c(d(P,Q))^2
$$

makes $B$ positive semidefinite. Exact rational linear algebra gives
the following complete case distinction.

If some vector $v\in\ker B$ has $v_0\ne0$, normalize its polynomial
to $F(0)=1$. It vanishes at every candidate, so $S$ has no target pair.
This is an acquired exclusion certificate, including the empty-set
case. Finding such a vector or verifying that every kernel vector has
zero constant coordinate is an exact linear-algebra operation.

Otherwise $e$ is orthogonal to $\ker B$, hence lies in the range of
the symmetric matrix $B$. Solve $Bz=e$. Then

$$
                 \mu=e^{\mathsf T}z=z^{\mathsf T}Bz>0,
                 \qquad c=z/\mu,
                 \qquad \lambda=1/\mu.
$$

Positivity follows because a zero squared norm would put $z$ in
$\ker B$, contradicting $Bz=e\ne0$. The value $\mu$ does not depend
on the choice of solution. The polynomial $F=F_c$ satisfies $F(0)=1$
and

$$
 \lambda=\sum_S F(d)^2
       =\min_{\substack{\deg H\le D\\H(0)=1}}\sum_S H(d)^2.
$$

For example, the minimum follows by expanding the nonnegative norm of
any feasible vector minus $c$: its cross term vanishes because
$Bc=e/\mu$ and both constant coordinates are one. Thus no numerical
matrix inversion or assumed optimizer is used.

Clear coefficient denominators with a positive integer $C$ and set
$G=CF$, so $G(0)=C$. The integer weight

$$
                         W(P,Q)=G(PQ-N)^2
$$

has acquired total $Z=C^2\lambda>0$. Exact kernel solving, determinant
bounds and denominator clearing give coefficient bit lengths polynomial
in $L,D$. The composed weight has planar degree at most $4D$; its
values and total also have polynomial bit length. Section 1 therefore
samples it exactly in polynomial expected bit work per draw, with all
initial matrix work paid once and reused.

If the target pair belongs to $S$, its probability is exactly

$$
                              \Pr(PQ=N)=1/\lambda.
$$

In particular $\lambda\ge1$. Repeating fresh draws and accepting only
a pair with $PQ=N$ has expected total work at most
$\mathrm{poly}(L,D)(1+\lambda)$. This repeat-until-success assertion
uses a known target-containing input, such as the complete collar cover;
it is not a termination promise on an arbitrary zero-target prefix.
For a general prefix the sampler and its public normalization are still
acquired, but rejection does not certify absence. Extra gcd or
source-divisibility exits may succeed on nontarget pairs and are not
included in the displayed exact success probability.

## 3. A public sampler competing with every squared polynomial

There is a broader acquired construction. Take all bivariate monomials
of total degree at most $D$ and their actual evaluation Gram matrix on
$S$. If $S$ is empty, report that condition. Otherwise select a maximal
independent set of evaluation columns, including the constant column,
by exact rational elimination of the full Gram matrix. Its kernel is
exactly the kernel of the evaluation map, because its quadratic form is
the sum of squared polynomial evaluations. Thus this selection does not
require acquiring the individual evaluation rows. Write the resulting feature vector as
$v(x)$, its length as $r\le(D+1)(D+2)/2$, and put

$$
                   G=\sum_{x\in S}v(x)v(x)^{\mathsf T},
                   \qquad C=\det G>0.
$$

The selected integer matrix $G$ is positive definite. Acquire its
adjugate and the explicit integer polynomial

$$
 W(x)=v(x)^{\mathsf T}\,\mathrm{adj}(G)\,v(x),
             \qquad \ell(x)=W(x)/C=v(x)^{\mathsf T}G^{-1}v(x).
$$

This polynomial is nonnegative for every real feature vector. It is
strictly positive on $S$ because the constant function belongs to the
selected span. Exact trace expansion gives

$$
                     \sum_{x\in S}W(x)=Cr,
                     \qquad \sum_{x\in S}\ell(x)=r.
$$

All degree-$D$ polynomial restrictions are in that span. For any such
polynomial $g$ with nonzero squared norm and any $x\in S$, the finite
Cauchy inequality in the $G$ inner product gives

$$
                      \frac{g(x)^2}{\sum_S g^2}\le\ell(x).
$$

The upper bound is attained by the polynomial
$g_x(y)=v(y)^{\mathsf T}G^{-1}v(x)$: its squared norm and its value
at $x$ are both $\ell(x)$. Since its own squared value is one term
of that norm, $\ell(x)^2\le\ell(x)$ and $0<\ell(x)\le1$.

The actual finite reproduction, squared norm, mass, nonnegativity and
domination identities are
[Lean-checked](finite-feature-leverage-formalization.md). The source
verifies these consequences from a left-inverse equation for the actual
feature Gram; it does not assume the resulting normalization or
comparison. Monomial-span selection, inverse acquisition, the integer
adjugate construction and the sampling algorithm remain ordinary.

The exact sampler of Section 1 applied to $W$ thus has law

$$
                   \Pr(x)=\ell(x)/r
                   \ge\frac1r\frac{g(x)^2}{\sum_Sg^2}
$$

simultaneously for every candidate $x$ and every squared polynomial
weight of degree at most $2D$ arising from a degree-$D$ polynomial.
It does not need to know the candidate to attain this comparison.

The full Gram uses moments through degree $2D$, has $O(D^2)$ rows,
and has entry height $O((D+1)n)$. Exact rank selection, determinant,
adjugate and expansion have polynomial bit cost in $L,D$. The integer
minors have bit length $O(r(D+1)n+r\log(r+1))$. The normalizer $Cr$
has polynomial bit length, as do all weights and range sums. During
coordinate unranking, use this one fixed acquired polynomial $W$ on
every subpolygon; do not recompute a new Gram matrix or weight for a
child. The sampler therefore preserves the displayed law and has
polynomial expected per-draw cost.
These are paid construction and comparison theorems. No inverse-
polynomial lower bound for the target's leverage is asserted.

One useful consequence needs only a concentration theorem, not acquisition
of its witnessing polynomial. If the supplied family contains its unique
target $x_*$, and some real polynomial $g$ of degree at most $D$ has
$g(x_*)=1$ and $\sum_S g^2\le R$, then the public sampler above succeeds
at $x_*$ with probability at least $1/(rR)$. Fresh repetition with the
exact target test has expected total work at most
$\mathrm{poly}(L,D)(1+rR)$. The sampler uses neither the unknown target
nor the coefficients of $g$. The same statement holds for a finite sum
of squared degree-$D$ polynomials whose target value is at least one
and whose total mass is at most $R$: sum the pointwise comparison over
its squares. No such small-mass witness is asserted for the present
candidate family.

The expected-time route also permits fresh random families. In one
trial, a public seed $\alpha$ constructs a family $S_\alpha$, acquires
its feature sampler, draws once, and tests $PQ=N$. An empty family
returns failure immediately. Let $r_\alpha$ and $\ell_\alpha$ be the
actual rank and leverage for a nonempty family. With a zero summand
when the target is absent, the exact trial success probability is

$$
 s_N=\mathbb E_\alpha\left[
       [x_*\in S_\alpha]\frac{\ell_\alpha(x_*)}{r_\alpha}
                         \right].
$$

Let $\mu_N$ be the expected total trial work, including family
construction, all moments, the draw, failures and verification. Fresh
independent restarts have expected work $\mu_N/s_N$ when $s_N>0$;
cost and success within one trial need not be independent. For
example, if a set of seeds of probability at least $\eta$ produces a
target-containing family with a degree-$D$ concentration witness of
mass at most $R$, and every rank is at most $r_{\max}$, then

$$
               s_N\ge\frac{\eta}{r_{\max}R},\qquad
               \mathbb E W_N\le\frac{\mu_N r_{\max}R}{\eta}.
$$

This does not require every seed to retain the target, or a witness on
unsuccessful families. Polynomial expected preparation and polynomial
degree and description bounds suffice to bound $\mu_N$; those costs
must be proved for the proposed public family constructor. The missing
arithmetic statement is a useful value of $\eta/R$ for such a
constructor. Averaging here is over seeds for each fixed $N$.

## 4. An elementary shifted-grid norm bound

The defect-only sampler has a quantitative obstruction on coarse caps.
The following proof uses only elementary polynomial and trigonometric
identities.

Let $D\ge1$, let $m\ge16D^3$ be an integer, and let $f$ be a real
polynomial of degree at most $D$ with $f(0)=1$. For every
$0\le\theta<1$,

$$
                         \sum_{j=0}^{m-1}f(j+\theta)^2
                                 \ge\frac{m}{64D^3}.
$$

To prove this, put $H=\max_{[0,m]}|f|\ge1$ and
$h(t)=f(m(t+1)/2)$. The polynomials $T_k$ defined by
$T_k(\cos\phi)=\cos(k\phi)$ form a degree-ordered basis; the usual
two-term cosine identity gives their polynomial recurrence. Write
$h=\sum_{k=0}^D a_kT_k$. Integrating the finite cosine expansion on
$[0,\pi]$ gives $|a_0|\le H$ and $|a_k|\le2H$ for $k\ge1$.
Also

$$
 T_k'(\cos\phi)=k\frac{\sin(k\phi)}{\sin\phi},
                     \qquad \max_{[-1,1]}|T_k'|\le k^2.
$$

The latter bound follows from $|\sin(k\phi)|\le k|\sin\phi|$,
by induction from the sine addition identity; continuity covers the
endpoints. It follows that

$$
                   \max_{[0,m]}|f'|
                      \le\frac{4H}{m}\sum_{k=1}^D k^2
                      \le\frac{4HD^3}{m}.
$$

Within distance $\delta=m/(8D^3)$ of a maximizer, intersected with
$[0,m]$, the absolute value of $f$ is at least $H/2$. This interval
has length at least $\delta$. The shifted unit grid
$\{\theta+j:0\le j<m\}$ has at least $\delta-1\ge\delta/2$
points in it. Their squared values are at least $1/4$, proving the
claim. No approximation to the coefficients or root locations enters
this argument.

## 5. The actual cap forces large defect normalization

Suppose $S$ contains the physical upper cap of a full dyadic band
$[A,2A)$, where $A$ is a power of two, $2A\le\lfloor\sqrt N\rfloor$,
and

$$
                              A\ge256D^3.
$$

The cap is

$$
               N/P\le Q\le U(P)=\frac{N(3A-P)}{2A^2}.
$$

It is contained in every retained root mask by the
[upper-cap invariant](coarse-collar-noncollinearity.md).
There are exactly $A/4$ odd sources in
$[5A/4,7A/4)$. For each such $P$,

$$
 U(P)-N/P
   =\frac{N(P-A)(2A-P)}{2A^2P}
   \ge\frac{3N}{56A}\ge\frac{3A}{14}.
$$

Set $m=A/16$. Thus all $m$ points

$$
                      Q_j=\lceil N/P\rceil+j,
                            \qquad 0\le j<m,
$$

are actual retained candidates: $Q_j\le N/P+m<U(P)$ and
$U(P)\le N/A<T$. Their defects are

$$
              PQ_j-N=P(j+\theta_P),\qquad
              \theta_P=\frac{P\lceil N/P\rceil-N}{P}\in[0,1).
$$

Apply Section 4 to $f(x)=F(Px)$ for any degree-$D$ polynomial with
$F(0)=1$. The guard gives $m\ge16D^3$. Summing the resulting norm
bound over these disjoint columns gives

$$
                   \sum_S F(PQ-N)^2
                         \ge\frac{A^2}{4096D^3}.
$$

This holds for every feasible polynomial, hence for the acquired
minimizer $\lambda$ in Section 2. If the band is balanced in the
sense $A>\sqrt N/8$, then

$$
                     \lambda>\frac{N}{2^{18}D^3},
                     \qquad \Pr(PQ=N)<\frac{2^{18}D^3}{N}
$$

when the unique target is in $S$. The complete original collar cover
contains such a full band for sufficiently large $N$; for a degree
bound polynomial in $n$, the width guard eventually holds. The bound
does not require the target itself to lie in the displayed cap.

Thus optimizing every squared polynomial of polynomial degree in the
single defect variable does not produce a polynomial-in-$n$ exact-target
success probability on this candidate family. It is a bound for that
specific weight class and acceptance event. The full bivariate leverage
sampler has a larger feature space and is not bounded by this argument.
Rational-function filters would require a separately acquired weighted
sum and sampling law; the finite moment inverse does not supply those
denominators for free. No general factoring-time lower bound is claimed.

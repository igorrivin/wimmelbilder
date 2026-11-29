# A paid random-offset refinement law for actual collar points

This note gives an exact pointwise retention law for a public randomized
collar refinement. It applies conditionally to the actual candidate set
at any visited node, with a finite random-bit implementation and charged
counting work. Exact affine leaf resolution gives a separate pathwise
$O(N^{1/3}\,\mathrm{poly}(n))$ work bound for every choice of offsets.
The retention law does not yet yield polynomial expected work in the
bit length.

Use the exact affine-floor counter and coordinate unranking from
[collar candidate readout](collar-candidate-readout.md). No analytic
approximation, unacquired lattice-count oracle, or numerical observation
is used here.

## 1. An actual finite refinement policy

Let $N=pq$ for distinct odd primes $p<q$, let $n$ be its bit length,
and put $T=2^n$. Start from the original midpoint-tangent collar on each
dyadic source band $[A,2A)$, intersected with the requested interval
$I\subseteq[2,\lfloor\sqrt N\rfloor]$. Its physical candidates have
odd $P$, $1\le Q<T$, and

$$
                         |PQ-N|\le N/4.
$$

At a visited node let its half-open source interval be $[a,b)$ within
the original band. Its current polygon is the intersection of all masks
retained along this path. Let $S$ be its integer candidate set and
$M=|S|$, acquired exactly. Discard a node with $M=0$. If $M=1$, unrank
its point, test $PQ=N$, and discard it if it is not the target.

For $M\ge2$, unrank two distinct points $(P_1,Q_1),(P_2,Q_2)$. Put
$\lambda=Q_2-Q_1$, $\mu=P_1-P_2$ and
$\nu=\lambda P_1+\mu Q_1$. The pair $(\lambda,\mu)$ is nonzero.
Acquire the count after imposing $\lambda P+\mu Q=\nu$. If that count
is $M$, every candidate lies on this line. Its possible target points
are resolved by

$$
                       \lambda P^2-\nu P+\mu N=0.
$$

When both coefficients are nonzero, exact discriminant-square and
integer-divisibility tests give at most two possible $P$ values. When
$\lambda=0$ the coordinate $Q$ is fixed; when $\mu=0$ the coordinate
$P$ is fixed. Test the resulting points against the original polygon,
integer/odd restrictions and $PQ=N$. Return a verified factor if one
passes; otherwise the whole node is resolved. This is the
[affine leaf resolver](adaptive-collar-refinement.md), and its counting
and integer-root operations cost polynomial bit work.

Only an unresolved, noncollinear node is refined. Set $w=(b-a)/2$,
choose the least power of two
$G\ge32M$, draw $J$ uniformly from $\{0,\ldots,G-1\}$, and set

$$
                        \theta=wJ/G.
$$

The shifted grid has nodes $a+\theta+kw$, $k\in\mathbb Z$. At most
three of its cells meet $[a,b)$ in a nonempty source interval. For each
such cell $[\alpha,\beta)$, where $\beta-\alpha=w$, retain the old
polygon intersected with that source interval and the endpoint collar

$$
 \max\left\{\frac{N(2\alpha-P)}{\alpha^2},
             \frac{N(2\beta-P)}{\beta^2}\right\}
       \le Q\le\frac{N(\alpha+\beta-P)}{\alpha\beta}.
$$

The grid endpoints satisfy $\alpha\ge a-w\ge A/2>0$.
Every target pair survives, because each tangent lies below $N/P$ and
the secant lies above it on its cell. Intersecting with the old polygon
ensures actual nestedness even for the two clipped edge cells. Assign
integer sources by ceiling the lower endpoint and subtracting one from
the ceiling of the upper endpoint. Thus the children are disjoint on
integer sources and each has assigned source width at most half its
parent's width. Acquire all of these at most three child counts before
applying their leaf tests; their sum is the actual one-step mass used
below.

This policy uses a fresh offset at each expanded node. It does not
assume that three children give a binary tree, or that independent
points experience independent retention events.

## 2. Exact survival of a fixed nuisance point

Fix a current point $(x,y)\in S$ and write $d=xy-N$. For a continuously
uniform offset, the point's position in its new cell has the form

$$
                   [x-u,x+w-u),\qquad u\text{ uniform in }[0,w).
$$

Here $w\le a/2\le x/2$ and $|d|\le N/4$. Let $p_w(x,y)$ be its
probability of belonging to the new endpoint collar. Then

$$
 p_w(x,y)=
 \begin{cases}
 1,&d=0,\\[2mm]
 \sqrt{\max\{0,\,1-4Nd/(y^2w^2)\}},&d>0,\\[2mm]
 \max\{0,\,1-2\sqrt{N|d|}/(yw)\},&d<0.
 \end{cases}
$$

These are actual mask probabilities, including both tangent restrictions
and the secant restriction.

For $d>0$, the tangent inequalities hold automatically. The secant
condition is equivalent to

$$
 d(x-u)(x+w-u)\le Nu(w-u).
$$

When its discriminant is nonnegative, its allowed interval has endpoints

$$
 \frac w2+\frac d y
       \;\mathbin{\pm}\;\frac12\sqrt{w^2-4Nd/y^2}.
$$

This interval lies within $[0,w]$. For the right endpoint, after noting
$d/y\le w/2$ whenever the discriminant is nonnegative, the required
squared inequality reduces to $w\le x$. The left endpoint is
nonnegative directly. Dividing the interval length by $w$ proves the
positive-defect formula. A zero discriminant gives a singleton, with
continuous probability zero.

For $d=-e<0$, the secant condition holds automatically. The two tangent
conditions respectively require

$$
 u\ge\frac{\sqrt{Ne}-e}{y},\qquad
 u\le w-\frac{\sqrt{Ne}+e}{y}.
$$

The endpoints are within $[0,w]$ whenever the interval is nonempty,
since $0<e<N$. Its length is $\max\{0,w-2\sqrt{Ne}/y\}$, which proves
the other formula. At $d=0$, every offset retains the point, including
an offset placing it exactly on a grid node.

## 3. Finite coins and the conditional mass identity

For the actual finite offset distribution, the positions $u$ form $G$
equally spaced points on the length-$w$ circle, with a fixed rotation
depending on $x$. Each nuisance survival set above is a single interval,
possibly empty or a singleton. Counting equally spaced points gives

$$
              |p_{w,G}(x,y)-p_w(x,y)|\le2/G.
$$

Here $p_{w,G}$ is defined by the exact rational collar tests on the
$G$ offsets. Boundary equality is retained; the discrepancy estimate
also covers those discrete boundary hits. No irrational comparison is
needed by the algorithm. The displayed square roots describe the
continuous reference law only.

Condition on the complete history before this node's fresh draw. The
polygon, its candidates, $w$, $M$ and $G$ are then fixed. Let $M_{\rm new}$
be the sum of the three child counts immediately before leaf resolution.
Disjointness and linearity of expectation give the exact identity

$$
 \mathbb E[M_{\rm new}\mid\text{history}]
              =\sum_{(x,y)\in S}p_{w,G}(x,y).
$$

Consequently the selected public $G$ gives

$$
 \left|\mathbb E[M_{\rm new}\mid\text{history}]
                   -\sum_{(x,y)\in S}p_w(x,y)\right|
       \le 2M/G\le1/16.
$$

After the exact affine leaf tests, the candidate mass still awaiting
refinement is at most $M_{\rm new}$. This is a conditional law for each fixed input,
not an average over $N$, its primes, or candidate locations.

It does not imply a uniform fractional decrease. The positive-defect
survival tends to one when $4Nd\ll y^2w^2$; the negative-defect survival
does so when $2\sqrt{N|d|}\ll yw$. A bound on candidate-mass decrease
would in any case have to be combined with the number and cost of
children. No subcritical branching assertion follows from these formulas.

## 4. The finite policy has paid per-node work

Every candidate lies in $[1,T)^2$, so $M<T^2$ and the selected $G$ has
$O(n)$ bits. Its uniform draw uses exactly $\log_2G=O(n)$ fair bits.
All new inequalities have rational coefficients and are constructed
explicitly. At depth $r$ there are $O(r+1)$ retained affine bounds;
the source bounds themselves are replaced by the current interval.

The affine-floor counter extends directly to this polynomial-size list:
split at its pairwise line intersections, select the active lower and
upper lines, and use the exact Euclidean floor sums on each integer
cell. Coordinate cuts used in unranking remain affine. Thus each count
and terminal unranking costs polynomial work in the actual coefficient
lengths and $r$.

Every child source width is at most half its parent's. A newly imposed
cell at depth $r\ge1$ has width at most $A/2^r$ and left endpoint at
least $A/2$. The endpoint tangent/secant defect bounds therefore give

$$
                         |PQ-N|\le N/4^r.
$$

After $O(n)$ levels this is less than one. Every surviving integer pair
then has product $N$, so there is at most one such point in this factor
interval, and the leaf rules stop. Along these levels, rational
denominator bit lengths grow by at most $O(n)$ per new offset. All
coefficient lengths and the depth-first stack are polynomial in $n$.
This prices each visited node; it does not yet bound their total number
by a polynomial in $n$.

## 5. A pathwise bound that charges all three children

The three-child policy with affine leaves has a deterministic
$O(N^{1/3}\,\mathrm{poly}(n))$ work bound. The following analysis uses
an arbitrary threshold $K_0\ge1$; the algorithm need not choose it.

Within one root band, classify a node by its assigned source width in
$(A/2^{j+1},A/2^j]$. Two nodes in one class cannot be ancestors of one
another, because widths at least halve. Their source intervals are
therefore disjoint, and there are fewer than $2^{j+1}$ of them.
There are $O(K_0)$ nodes of width greater than $A/K_0$, and at most
$O(K_0)$ first nodes at or below that threshold. This conclusion is
pathwise; it does not replace the actual tree by a binary tree.

Refine each nonterminal threshold node once more. Its new grid width
is at most $A/(2K_0)$, with every new left endpoint at least $A/2$.
The endpoint collar on $[\alpha,\beta]$ is the triangle with vertices

$$
 (\alpha,N/\alpha),\quad(\beta,N/\beta),\quad
 \left(\frac{2\alpha\beta}{\alpha+\beta},
                        \frac{2N}{\alpha+\beta}\right).
$$

Its area is exactly

$$
 \frac{N(\beta-\alpha)^3}{2\alpha\beta(\alpha+\beta)}
       \le\frac{2Nw^3}{A^3}
       \le\frac{N}{4K_0^3}.
$$

The actual child, after intersection with its old polygon and source
range, has no larger area. This extra refinement is necessary: a narrow
clipped edge interval may have inherited a wider triangle at its birth.
The estimate uses the triangle actually imposed at the next step.

Take the proof threshold $K_0=\lceil N^{1/3}\rceil$. Every such child
has area at most $1/4$. Three noncollinear integer points span a triangle
of area at least $1/2$, by the nonzero integer determinant formula.
Thus all integer points in a child lie on one line, and its exact leaf
test resolves it without enumerating its possibly large population.

There are only $O(K_0)$ wide nodes and threshold nodes per root band,
and each threshold node creates at most three final children. Summing
over $O(n)$ bands and multiplying by the proved polynomial per-node
cost gives the stated pathwise bound. It includes all rational data,
count calls, two-point unrankings, root tests and random-bit draws, and
requires no divisor-function estimate. It applies to every offset
sequence and uses polynomial working space.

A better expected bound would need an additional arithmetic estimate
for the actual conditional law and the number of noncollinear children.
Neither random offsets nor logarithmic depth supplies that estimate by
itself. The present numerical cube-root bound is not a polynomial in
$n$ or an improvement over the stronger factoring bounds already
available in the repository.

The [coarse-cap test](coarse-collar-noncollinearity.md) now rules out a
polynomial mean for the variant with uniform root order and only the
stated target exits: a false balanced band requires
$\Omega(N^{1/4})$ work whenever visited before the target root.
This holds for every offset sequence. Additional factor tests or a
collective noncollinear resolver are outside that bound. The subsequent
[Gram law](collar-gram-refinement.md) retains the shared-offset
correlations of actual triples; it does not by itself remove this
completed-band cost.

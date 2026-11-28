# Protected boundary acquisition and certified moment pruning

The protected compiler should acquire all factor-readout information in
one contraction of a public length class. Global affine refresh and
private-variable elimination preserve the boundary function exactly.
A further, separately justified optimization may preserve only its total,
first and second moments. These are different interfaces: the latter
can be sufficient for factoring without retaining an exact boundary
indicator.

This note gives the proof protocol and a public early-pruning certificate.
It reports no experiment and claims no uniform arithmetic growth bound.
The scalar refresh implementation and the earlier conditional growth
bound are described in [global affine refresh](global-affine-refresh-path.md).

## 1. The exact protected protocol

Use the parsimonious public [carry-state source](carry-state-compiler-path.md)
for a declared length class. Its original factor bits have IDs below
$\alpha$; every private state bit has a larger ID. All source restrictions
and current query pins are included before contraction. No diagnostic
factorization supplies a length class, source coefficient, or reconstruction.

Initial affine preprocessing gives RREF equations and an affine
reconstruction for every original factor bit. Retain highest-coordinate
pivots throughout. A row pivoting on a factor coordinate then contains
only factor coordinates: a nonzero private coefficient would have been
a higher pivot. Thus the original factor bits remain affine forms
$\theta_i(y)$ in the remaining factor coordinates $y$, independent of all
remaining private coordinates $z$.

A singleton parity factor $[Ax=b]$ may be consumed globally by solving
its pivots and applying the same affine substitution to every other
factor and every tracked $\theta_i$. Removed pivots are forced, not free;
they must be removed from the live-variable set. A private coordinate
may be summed only after all factors incident to it have been consumed
in its bucket. A genuinely free private coordinate contributes zero
in characteristic two. A protected coordinate is never privately summed,
even when it occurs in no factor scope.

For the original indicator $f(a,c)$, maintain the stronger identity
\[
 \sum_{a,c} f(a,c)H(a)
 =\sum_{y,z} F(y,z)H(\theta(y))\quad\text{in }\mathbb F_2
 \qquad\text{for every }H.
\]
Exact singleton substitution preserves this identity; a private sum
commutes with its observable because $\theta$ is state-free. Each live
factor coordinate is itself an original coordinate, so $\theta$ is
injective. After all private sums, unique partner and auxiliary extension
in the multiplication source imply that the acquired boundary function
is exactly the valid-first-factor indicator on this chart, with no valid
factor outside its image.

[BoundaryObservable](../formalization/Wimmelbilder/BoundaryObservable.lean)
checks the finite all-observable characterization for a supplied
injective map. The supplied-graph substitution theorem is in
[GlobalAffineRefresh](../formalization/Wimmelbilder/GlobalAffineRefresh.lean).
Neither module acquires a chart or establishes a Python work bound.

After private sums, several boundary factors may remain. Their product
is not yet one XOR list. The exact-list protocol charges every final
boundary join, normalization and cancellation before calling the
termwise moment reader. No independent pinned contractions are then
needed.

## 2. What the one-time reader needs

Write a completed boundary list as $M(y)=\sum_t[A_t y=b_t]$. A reader
can enumerate at most four chart points for each term of dimension at
most two and transport them through $\theta$. Repeated points contribute with XOR
multiplicity. Terms of dimension greater than two contribute zero to
all total, first and second moments, since these observables have
Boolean degree at most two on the term's affine chart.

A first pass computes
\[
 Z=\sum_a f_B(a),\qquad A_i=\sum_a f_B(a)a_i.
\]
For a singleton class, $Z=1$ and $A$ is its factor. For a class containing
the two distinct ordered factors $p,q$, $Z=0$ and $A=p+q\ne0$. Choose
any $h$ with $A_h=1$. A second pass computes
\[
 B_{h,j}=\sum_a f_B(a)a_h a_j,
\]
which is exactly one of $p,q$. Integer division verifies the result.
The anchor is adaptive, but preserving **all** first and second moments
before choosing it is enough. There is no need to retain or compute the
entire second-moment matrix: replay the same supplied list after $h$ is
known. The empty class has $Z=A=0$ under the distinct-semiprime promise.

These are moments of the original class, not counts of distinct points
in an overlapping term list. They also determine every pin of at most
two original factor bits, including pins to zero. The supplied local
line/plane formulas in
[AffineSmallMoments](../formalization/Wimmelbilder/AffineSmallMoments.lean)
count parameter multiplicities; a chart used as a point enumeration must
have independent free directions.

The [direct reader](../code/affine_boundary_moments.py) uses the equivalent
point/line/plane formulas rather than materializing those point sets.
With canonical supports already acquired and factor IDs below $\alpha$,
validation, at most two free directions and their affine transports cost
$\widetilde O((T+1)(\alpha+1)^2)$ bit operations for both passes together.
Integer divisor verification is separate (for example, $O(n^2)$ with
schoolbook division). This bound does not include acquiring or joining
the boundary message.

There is a particularly sharp endpoint under this promise. A nonempty
unequal-length class is one affine point. A balanced class is the affine
line $p+t(p+q)$, $t\in\mathbb F_2$, comprising its two distinct factors.
In the exact protocol, injective affine $\theta$ gives the corresponding
point or line on the acquired chart. Thus an optimal exact final list
needs at most one affine term. This semantic fact gives no acquisition
bound: finding that point or line already supplies the factors. A large
intermediate representation cannot be judged by the tiny optimal endpoint.

## 3. Exact affine XOR compression before moment-only pruning

Let $A,B$ be two nonempty affine supports, and let $R_A,R_B$ be their
spaces of augmented affine equations, each written as a form equal to
zero. Gaussian row-space intersection acquires
$R_H=R_A\cap R_B$. Its zero set $H$ is the affine hull of $A\cup B$:
an affine equation vanishes on the union exactly when it belongs to
both equation spaces.

Suppose both rank differences are at most one:
\[
       \dim R_A-\dim R_H\le1,\qquad
       \dim R_B-\dim R_H\le1.
\]
Choose an extra affine form $u$ spanning $R_A/R_H$, or $u=0$ if this
quotient is zero; define $v$ similarly. Then
$[A]=[H][u=0]$ and $[B]=[H][v=0]$. In characteristic two,
\[
               [A]+[B]=[H]\bigl([u=0]+[v=0]\bigr)
                       =[H][u+v=1].
\]
The right side is one affine indicator or zero. This single test covers
duplicate cancellation, distinct parallel halves, a parent plus one
of its codimension-one children, and equal-dimensional spaces whose
intersection has codimension one in each. It uses no factor information.

This rewrite preserves the full pointwise message, hence all later
joins and observables. It is stronger in scope than the moment-only
deletion below. [AffineXorCompression](../formalization/Wimmelbilder/AffineXorCompression.lean)
checks the supplied scalar identity, an arbitrary common parity weight
or support, and its functional pullback. Acquiring $H,u,v$ and the
rank criterion are ordinary Gaussian linear algebra, not formalized by
that module.

Each pair test and parent acquisition cost conservatively
$\widetilde O((V+1)^3)$ bit work from canonical rows. For an input list
of $T_0$ terms, a deterministic greedy policy can insert one term, scan
the retained list for an eligible partner, and restart with the merged
parent if one is found. Every merge decreases total term count; there
are at most $T_0-1$ merges and $O(T_0)$ created parent/input objects.
Thus at most $O(T_0^2)$ pair tests suffice for one exhausted pass, with
$\widetilde O((T_0+1)^2(V+1)^3)$ work and $O((T_0+1)(V+1)^2)$ live
coefficient bits, plus separately charged indices and chosen certificates.
Only newly created supports require new comparisons; unaffected pairs
cannot change their eligibility. Rank buckets can reject pairs whose
equation ranks differ by more than one before the intersection test.

Greedy exhaustion is not a minimum-size or confluent representation
theorem. Its whole cost must be charged on every use, and no polynomial
bound on arithmetic list growth follows. This is a next implementation
direction; the current protected compiler has not implemented this
general affine-hull pair test.

## 4. A public degree certificate before the last join

Consider a current expression on the **entire live domain**
$x\in\mathbb F_2^v$,
\[
 F(x)=F_i(x)\prod_{j\ne i}F_j(x),\qquad
 F_j(x)=\sum_{B\in\mathcal B_j}[B(x)].
\]
Choose one consistent affine term $A\in\mathcal B_i$. Its support has
dimension $d=v-\mathrm{rank}(A)$. The use of the entire live domain is
essential: variables absent from $A$ are free chart directions, including
protected coordinates. Parametrize this support by an injective affine
map $\rho_A:\mathbb F_2^d\to\mathbb F_2^v$.

For another term $B$, consistency and Gaussian ranks decide whether
$A\cap B$ is empty. If it is nonempty, put
\[
 r_{A,B}=\mathrm{rank}(A\cup B)-\mathrm{rank}(A).
\]
On the chart of $A$, its indicator is a product of $r_{A,B}$ affine
Boolean functions, so has degree at most $r_{A,B}$. Redundant equations
are not counted twice. If every term of one other factor misses $A$,
then this entire contribution is already identically zero.
Otherwise define the cheaply acquired upper bound
\[
 d_j(A)=\max_{B\in\mathcal B_j,\ A\cap B\ne\varnothing}r_{A,B},
 \qquad D_A=\sum_{j\ne i}d_j(A).
\]
Addition and Boolean reduction do not increase degree. Consequently the
**whole remaining product**, restricted to $A$, has degree at most $D_A$.
No cancellation calculation or independent-source hypothesis is used.

Each original factor observable $1,\theta_h,\theta_h\theta_k$ is of
degree at most two after composition with $\rho_A$. Therefore
\[
                  d>D_A+2
 \quad\Longrightarrow\quad
 \sum_x[A(x)]\prod_{j\ne i}F_j(x)H(\theta(x))=0
\]
for every required observable. The elementary reason is that a Boolean
polynomial of degree less than $d$ sums to zero over $d$ free bits: each
monomial omits a coordinate whose sum gives a factor two.

There is another public upper bound. Take the span of all nonconstant
row normals of the restricted, consistent terms $B\circ\rho_A$, and
let its dimension be $s_A$. The remaining product is a Boolean function
of $s_A$ linear forms, so its degree is at most $s_A$. Thus
$D_A$ can be replaced by $\min(D_A,s_A)$. This requires an additional
Gaussian span computation, not enumeration of its $2^{s_A}$ values.
Neither bound is guaranteed small on arithmetic inputs.

The latter rank can be acquired without expanding a chart. Let $U_A$
span all affine equation rows of the other terms consistent with $A$,
and let $\mathbf 1$ denote the constant affine form. Then exactly
\[
 s_A=\dim\bigl(R_A+U_A+\langle\mathbf 1\rangle\bigr)
                      -\dim R_A-1.
\]
Restriction to $A$ has kernel $R_A$ on affine forms; quotienting further
by constants keeps precisely their linear parts. Consistency of $A$
ensures $\mathbf 1\notin R_A$, which explains the final subtraction.
The constant row is used only in this vector-space rank computation,
not imposed as the contradictory equation $1=0$ on the support.

[BooleanDegreeCancellation](../formalization/Wimmelbilder/BooleanDegreeCancellation.lean)
checks the finite semantic core: a monomial omitting a Boolean coordinate
has zero sum, as does any supplied finite combination of such monomials.
The rank-based degree bound and its acquisition cost here remain ordinary
proofs.

For $T$ total supplied live terms, ranks and restrictions for one
candidate cost conservatively
$\widetilde O((T+1)(V+1)^3)$ bit operations, where $V$ bounds original
as well as live coordinates. Computing the optional normal span fits
that bound. Testing every candidate naively costs
$\widetilde O((T+1)^2(V+1)^3)$ per scan. Pair-intersection ranks may be
shared, but cache construction, invalidation after substitution, and
storage are charged. A large number of repeat scans is not covered by
one such bound. These costs depend on the actual supplied representation,
not on its unknown minimum size.

## 5. The invariant after early deletion

Delete a certified term from its own XOR list. The expression changes
pointwise, but all its total, first and second original-factor moments
remain correct. After this step the compiler must stop claiming the
all-observable identity or an exact boundary indicator. Its invariant is
instead the finite family
\[
 \sum_{a,c}f(a,c)H(a)
   =\sum_xF(x)H(\theta(x)),
 \qquad H\in\{1,a_i,a_i a_j\}.
\]
Exact joins, private sums and global singleton refreshes preserve this
weaker invariant too. Reconstruction remains affine and state-free;
the affine degree bound can therefore be checked again in the new chart.
The two-pass reader still returns a verified factor under the original
zero/one/two-factor class promise.

A safe protocol certifies and installs deletions sequentially against
the current remaining product. Do not extend a certificate obtained by
cancellation to unrelated simultaneous changes in other factors.
The particular syntactic degree bound above remains valid under merely
deleting more terms from other lists, because their maximum restricted
codimensions cannot increase. Exact transformations and fresh chart
changes may warrant recomputing the convenient bound even when the
underlying moment identity is still valid.

The certificate must include all unconsumed factors and every source or
query pin affecting its live variables. It cannot justify a later pin
on a discarded private variable, nor moments of arbitrarily high degree.
For at most $h$ affine bit pins the corresponding sufficient threshold
is $d>D_A+h$; the present readout uses $h=2$.

## 6. Avoiding a final boundary list without hiding join work

If the final boundary joins are the bottleneck, a different exact
interface is available. Traverse the product of the remaining lists
by affine intersections. A traversal node holds the intersection of
one selected term from each already consumed factor. Extend it by each
term of the next factor; an inconsistent intersection closes that
branch. At a leaf all factors have been consumed, so its moments are
computed directly by the small-chart rule. XOR all leaf contributions.
This is distributivity with multiplicities, not a claim that different
leaves are disjoint.

The degree certificate above may prune an internal node, taking its
current intersection as $A$ and **all still-unconsumed factors** as the
remaining product. Perform one traversal for $Z,A$; if an anchor is
needed, replay the same declared traversal for $B_h$. A certificate
preserving all second moments is valid for either selected anchor.

Let $J$ count visited intersection attempts and let $Q$ be the total
number of term restrictions inspected for pruning certificates over
the traversal. A conservative cost is
$\widetilde O((J+Q+1)(V+1)^3)$ plus point transport/readout. Replay costs
another such traversal, not another acquisition of the private-state
contraction. Depth-first storage is the supplied input lists plus
$O(I(V+1)^2)$ scratch for the intersection stack and polynomial moment
accumulators. It need not store the final expanded XOR list.

This can reduce final materialization memory. It does not by itself
bound $J$ or $Q$: without pruning, the number of leaves can be the
product of the list sizes, even if subsequent XOR simplification would
have made a short list. A cap gives an inconclusive moment result, not
a zero. This traversal is an alternative interface, not a description
of an already implemented protected compiler.

## 7. The remaining arithmetic complexity target

The least demanding useful cost condition concerns complete charged
work, rather than a maximum intermediate rank alone. For an exact-list
run, charge source acquisition and preprocessing, every generated join
pair, every private term sum, every globally substituted term, all
normalization/scan/index work, all final boundary joins, and the reader.
A dense conservative bound is a polynomial in $V$ times that operation
ledger. Add all actual degree-certificate inspections if early deletion
is used. For a final traversal use $J,Q$ and its input acquisition cost
instead of silently substituting a small final list size.

A uniform polynomial bound on this full ledger for a factor-containing
public length class would suffice. More weakly, a fresh public trial
can choose a length class and presentation, use bounded work, and return
only a division-verified factor. If its expected cost is $\mu_N$ and
success probability is $s_N>0$, independent restarts cost $\mu_N/s_N$ in
expectation. A uniform polynomial bound on that ratio for every promised
fixed input is sufficient. A single actual class with conditional useful
acquisition probability $\rho_N$ loses only the polynomial number of
public classes under uniform class selection; empty classes and failed
attempts remain charged. Rare costly attempts need not be excluded if
their contribution to $\mu_N$ is controlled.

The next priority is exact affine XOR compression **before expensive
private bucket joins**, using shared row-space data when it is cheaper
than generating the cross-product. The restricted-degree certificate
then offers a separate way to remove an entire moment-invisible
contribution without generating that cross-product.
The final depth-first reader is a fallback if final boundary joins
actually become a measured bottleneck; it cannot improve a run that
caps earlier in private contraction. Likewise, a cheap reader and a
one-term endpoint do not bound the work needed to reach them.

The measurable questions are whether these certificates reduce the
charged private-join ledger, rather than merely certify zero after
expansion, and whether their complete expected work/success ratio or a
uniform conditional progress rate can be proved. The local identities
settle correctness; none settles these arithmetic growth questions.
